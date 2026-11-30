"""Replay Hawkes and Morris's reported assays, digitized EMFs, and reductions."""

import argparse
import csv
import json
from collections import defaultdict
from math import exp
from pathlib import Path


HERE = Path(__file__).resolve().parent
REFERENCE = "Hawkes and Morris (1968)"
INDEX = "https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol242.html"
SHA256 = "f4bdf6ec848db194c61e9a8ca786675334444245fc8c8cde7580ca26882e10ff"
AUDIT = "source-data/Hawkes1968-austenite.md"
BINARY = Path("2-binary/C-Fe")
TERNARY = Path("3-ternary/C-Fe-Mn")
P = 101325
F = 96485.33212  # C/mol of charge
R = 8.3145  # J/(mol K), pycalphad convention
MASS = {"C": 12.011, "FE": 55.845, "MN": 54.938044}
# Affine maps from cropped pixel centers; calibration picks are in the audit.
DEGC = (0.161326909, -0.00123766915, 795.371161)
MILLIVOLTS = (-0.00418323217, -0.409863745, 354.028508)


def raw_path(locator):
    return f"source-data/Hawkes1968-{locator}.csv"


def read(locator):
    with (HERE / Path(raw_path(locator)).name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def atomic_fractions(assay, retain_mn=False):
    carbon = float(assay["C_wt_pct_weighted"])
    manganese = float(assay["Mn_wt_pct"]) if retain_mn else 0.0
    moles = {
        "C": carbon / MASS["C"],
        "FE": (100.0 - carbon - manganese) / MASS["FE"],
        "MN": manganese / MASS["MN"],
    }
    total = sum(moles.values())
    return {element: round(moles[element] / total, 12) for element in ("C", "MN")}


def dataset(output, conditions, values, locator, raw, comments, *, ternary=False, disabled=True):
    return {
        "disabled": disabled,
        "components": ["C", "FE", *(["MN"] if ternary else []), "VA"],
        "phases": ["FCC_A1"],
        "output": output,
        "conditions": conditions,
        "values": values,
        "reference": f"{REFERENCE}, {locator}",
        "bibtex": "HawkesMorris1968",
        "comments": comments,
        "source": {
            "url": INDEX,
            "snapshot_sha256": SHA256,
            "locator": locator,
            "raw": raw_path(raw),
            "audit": AUDIT,
        },
    }


def hold_reason(sample, t_deg_c, emf_m_v):
    if sample == "24":
        return "Authors questioned the entire 0.18 wt% C trace; no expected ferrite onset was resolved."
    if sample in {"21", "22"} and t_deg_c < 820:
        return "Near the ferrite/austenite boundary given the reported carbon and temperature precision."
    if emf_m_v <= 4:
        return "Near zero EMF; graphite saturation cannot be separated at this graph resolution."
    return None


def activity_records(assays):
    groups = defaultdict(list)
    for row_no, row in enumerate(read("fig-2"), start=1):
        px, py = int(row["x_px"]), int(row["y_px"])
        a, b, c = DEGC
        t_deg_c = round(a * px + b * py + c, 1)
        a, b, c = MILLIVOLTS
        e = round(a * px + b * py + c, 1)
        t = round(t_deg_c + 273.15, 2)
        sample = row["sample"]
        hold = hold_reason(sample, t_deg_c, e)
        groups[sample, bool(hold)].append((
            t, round(exp(-F * e / (1000 * R * t)), 10),
            {"csv_row": row_no, "emf_mV": e, "hold": hold},
        ))

    for (sample, held), points in groups.items():
        assay = assays[sample]
        temperatures = [t for t, _, _ in points]
        conditions = {"P": P, "T": temperatures, "X_C": [atomic_fractions(assay)["C"]]}
        comments = (
            "Electrochemical activity relative to graphite at the same T and P. "
            "Digitized measurement crosses, not the fitted lines, Eq. [18], or Fig. 3. "
            "Binary projection as in the paper; use an explicit unary graphite reference. "
            "Rows sharing an electrode also share the composition assay."
        )
        if held:
            comments += " Phase assignment held; see row reasons."
        record = dataset(
            "ACR_C", conditions, [[[value] for _, value, _ in points]],
            f"Fig. 2, p. 1086 (PDF p. 4), electrode {sample}", "fig-2",
            comments, disabled=held,
        )
        record["reference_state"] = {
            "phases": ["GRAPHITE"],
            "conditions": {"P": P, "T": temperatures, "X_C": 1.0},
        }
        record["source"].update({
            "assays": raw_path("table-I"),
            "sample": int(sample),
            "C_wt_pct": float(assay["C_wt_pct_weighted"]),
            "C_wt_pct_uncertainty": float(assay["C_wt_pct_uncertainty"]),
            "Mn_wt_pct": float(assay["Mn_wt_pct"]),
            "observations_in_array_order": [meta for _, _, meta in points],
        })
        tag = f"fig-2-electrode-{sample}" + ("-held" if held else "")
        yield BINARY / f"activity/FCC_A1/C-FE-ACR_C-FCC_A1-Hawkes1968-{tag}.json", record


def table_records(assays):
    rows = read("table-II")
    conditions = {
        "P": P, "T": 1173.15,  # index only: Table II describes entire traces
        "X_C": [atomic_fractions(assays[row["sample"]])["C"] for row in rows],
    }
    locator = "Table II, p. 1085 (PDF p. 3)"
    for output, column, transform, comment in (
        ("DELTA_H_PARTIAL_C_GRAPHITE", "H_cal_per_mol_C", lambda h: h * 4.184,
         "J/mol C relative to graphite; derived from the published EMF fits."),
        ("DELTA_S_PARTIAL_C_GRAPHITE", "S_cal_per_mol_C_K", lambda s: s * 4.184,
         "J/(mol C K) relative to graphite; derived from the published EMF fits."),
        ("T_ZERO_EMF_K", "t_zero_degC", lambda t: t + 273.15,
         "Published zero crossings in K, mostly outside the measured span and partly "
         "metastable. These are not measured graphite solubilities or ZPF constraints."),
    ):
        values = [[[round(transform(float(row[column])), 6) for row in rows]]]
        record = dataset(
            output, conditions, values, locator, "table-II",
            f"{comment} Not independent of Fig. 2. T is an index only, not a state point.",
        )
        record["source"]["sample_ids_in_array_order"] = [int(row["sample"]) for row in rows]
        if output == "DELTA_H_PARTIAL_C_GRAPHITE":
            record["source"]["published_mean_and_uncertainty_cal_per_mol_C"] = [10610, 93]
            record["source"]["eq_13_cal_per_mol_C"] = {"intercept": 10560, "Z_C_slope": 1840, "Z_C_slope_uncertainty": 3390}
        yield BINARY / f"evaluated/C-FE-{output}-FCC_A1-Hawkes1968-table-II.json", record

    slopes = read("table-III")
    conditions = {"P": P, "T": [round(float(row["t_degC"]) + 273.15, 2) for row in slopes], "X_C": [0.0]}
    record = dataset(
        "D_LN_PSI_C_D_Z_C", conditions, [[[float(row["d_ln_psi_d_Z"])] for row in slopes]],
        "Table III, p. 1087 (PDF p. 5)", "table-III",
        "Published dimensionless isothermal regression slopes across each composition series, "
        "from the same smoothed EMF data. X_C=0 indexes the series; it is not an infinite-dilution datum.",
    )
    record["source"]["slope_uncertainties_in_array_order"] = [float(row["slope_uncertainty"]) for row in slopes]
    yield BINARY / "evaluated/C-FE-D_LN_PSI_C_D_Z_C-FCC_A1-Hawkes1968-table-III.json", record

    rows = list(assays.values())
    coords = [atomic_fractions(assay, retain_mn=True) for assay in rows]
    conditions = {"P": P, "T": 1173.15, **{f"X_{el}": [x[el] for x in coords] for el in ("C", "MN")}}
    record = dataset(
        "BULK_C_ASSAY_WT_PCT", conditions,
        [[[float(row["C_wt_pct_weighted"]) for row in rows]]],
        "Table I, p. 1084 (PDF p. 2)", "table-I",
        "Weighted bulk carbon assays in wt%, with measured Mn retained and unquantified minor "
        "elements omitted from the Fe balance. No equilibrium phase composition or separate "
        "ternary activity series. FCC_A1 is the authors' intended test phase; T and P index the "
        "cell campaign, not the assay conditions.", ternary=True,
    )
    record["source"].update({
        "sample_ids_in_array_order": [int(row["sample"]) for row in rows],
        "C_wt_pct_uncertainty": 0.02,
        "Mn_wt_pct_in_array_order": [float(row["Mn_wt_pct"]) for row in rows],
        "shared_emf_observations": raw_path("fig-2"),
    })
    yield TERNARY / "assays/C-FE-MN-BULK_C_ASSAY_WT_PCT-Hawkes1968-table-I.json", record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    assays = {row["sample"]: row for row in read("table-I")}
    for relative, record in (*activity_records(assays), *table_records(assays)):
        path = args.datasets_dir / relative
        expected = json.dumps(record, indent=4, ensure_ascii=False, allow_nan=False) + "\n"
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Hawkes–Morris record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
