"""Replay Scheil, Schmidt and Wünning's Table 1–6 evidence; do not fit."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DOI = "10.1002/srin.196103213"
SHA256 = "d8c005696ef45fd7f2d69407b698d76233345bdd5811b7621e378d57874a366b"
AUDIT = "source-data/Scheil1961-gas-equilibria.md"
WAGMAN = Path("1-unary/C/equilibrium-thermochemical/Wagman1945"
              "/C-LOG10_KP_CO_GRAPHITE-GRAPHITE-Wagman1945-1000-1500K.json")
FE = Path("2-binary/C-Fe")
CO = Path("2-binary/C-O")
FCC, CEMENTITE, GRAPHITE = "FCC_A1", "CEMENTITE_D011", "GRAPHITE"
P0 = 101325
PAGES = {1: 254, 2: 256, 3: 256, 4: 257, 5: 257, 6: 257}


def read(table):
    with (HERE / f"Scheil1961-table-{table}.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def kelvin(row):
    return round(float(row["T_C"]) + 273.15, 2)


def pascals(row):
    return round(int(row["P_Torr"]) * P0 / 760, 8)


def wagman_log_k(temperature, nodes):
    for (t0, k0), (t1, k1) in zip(nodes, nodes[1:]):
        if t0 <= temperature <= t1:
            return k0 + (k1 - k0) * (1 / temperature - 1 / t0) / (1 / t1 - 1 / t0)
    raise ValueError(f"No Wagman Table 11 bracket at {temperature} K")


def dataset(system, phases, prop, table, conditions, values, comments, *, disabled=True):
    page = PAGES[table]
    locator = f"Table {table}, p. {page} (PDF p. {page - 250})"
    return {
        "disabled": disabled,
        "components": ["C", "FE", "VA"] if system == FE else ["C", "O"],
        "phases": phases,
        "output": prop,
        "conditions": conditions,
        "values": values,
        "reference": f"Scheil, Schmidt and Wünning (1961), {locator}",
        "bibtex": "ScheilSchmidtWuenning1961",
        "comments": comments,
        "source": {
            "doi": DOI,
            "snapshot_sha256": SHA256,
            "locator": locator,
            "raw_table": f"source-data/Scheil1961-table-{table}.csv",
            "audit": AUDIT,
        },
    }


def activity_records(nodes):
    for row in read(1):
        t, p = kelvin(row), pascals(row)
        log_q = float(row["log10_Q"])
        log_k = wagman_log_k(t, nodes)
        activity = 10 ** (log_q - log_k)
        hold = None
        if row["surface"]:
            hold = "Fe3C on foil surface, explicitly outside homogeneous FCC (footnote 2)."
        elif activity >= 1.0:
            hold = "At or above graphite saturation on the adopted Wagman calibration; single FCC not established."
        conditions = {"P": p, "T": t, "X_C": [round(float(row["final_C_at_pct"]) / 100, 5)]}
        record = dataset(
            FE, [FCC], "ACR_C", 1, conditions, [[[round(activity, 12)]]],
            "Reported foil carbon and gas quotient at the measured barometric pressure and unshifted T, "
            "reduced against pure graphite using Wagman 1945 Table 11. Use an explicit unary graphite reference. "
            "The tabulated pressure-corrected plotting temperatures are not activities or run conditions.",
            disabled=hold is not None,
        )
        record["reference_state"] = {"phases": [GRAPHITE], "conditions": {"P": p, "T": t, "X_C": 1.0}}
        record["source"].update({
            "row": int(row["row"]),
            "P_Torr": int(row["P_Torr"]),
            "log10_Q": log_q,
            "log10_K_graphite": round(log_k, 12),
            "calibration_bibtex": "Wagman1945",
            "calibration_dataset": (Path("datasets") / WAGMAN).as_posix(),
            "hold": hold,
        })
        tag = f"table-1-row-{int(row['row']):02d}" + ("-held" if hold else "")
        yield FE / f"activity/FCC_A1/C-FE-ACR_C-FCC_A1-Scheil1961-{tag}.json", record


def raw_record(system, phases, prop, table, column, coord, comments):
    rows = read(table)
    # Rectangular ESPEI archival index; the aligned actual pressures, where
    # reported, are carried separately and are not homogenized.
    conditions = {"P": P0, "T": [kelvin(row) for row in rows], **coord}
    values = [[[float(row[column].replace("±", ""))] for row in rows]]
    record = dataset(system, phases, prop, table, conditions, values, comments)
    record["source"]["rows_in_array_order"] = [int(row["row"]) for row in rows]
    if "P_Torr" in rows[0]:
        record["source"]["P_Torr_in_array_order"] = [int(row["P_Torr"]) for row in rows]
        record["source"]["P_Pa_in_array_order"] = [pascals(row) for row in rows]
        record["source"]["log10_Q_in_array_order"] = [float(row["log10_Q"]) for row in rows]
        record["source"]["series_in_array_order"] = [int(row["series"]) for row in rows]
    return record


def solvus(table, rows, partner, comments):
    values = [
        [[FCC, ["C"], [round(float(row["C_at_pct"].strip("()")) / 100, 4)]], [partner, ["C"], [None]]]
        for row in rows
    ]
    record = dataset(
        FE, [FCC, partner], "ZPF", table, {"P": P0, "T": [kelvin(row) for row in rows]},
        values, f"{comments} Pressure is a nominal index; no second phase composition was assayed.",
    )
    record["broadcast_conditions"] = False
    return record


def other_records():
    prop = "BULK_C_ASSAY_WT_PCT"
    record = raw_record(
        FE, [FCC, CEMENTITE], prop, 2, "final_C_wt_pct", {"X_C": [0.0]},
        "Whole-foil carbon after a cementite growth/dissolution trial. The initial foil contained cementite. "
        "Bulk assays are not FCC endpoint compositions. ESPEI has no residual for the signed bracket test; "
        "P and X_C index the archive only. See raw Table 2 for duration, starting assay and microscopy.",
    )
    yield FE / f"evaluated/C-FE-{prop}-Scheil1961-table-2.json", record

    table3 = solvus(
        3, read(3), CEMENTITE,
        "Metastable FCC/cementite solvus derived from Table 2 transition brackets with Table 1's "
        "composition interpolation. Comparison only, not independent FCC compositions or direct tie lines.",
    )
    table3["source"]["underlying_tables"] = [1, 2]
    yield FE / "zpf/C-FE-ZPF-CEMENTITE_D011-FCC_A1-Scheil1961-table-3-evaluated.json", table3

    prop = "MELT_OBSERVATION_CODE"
    record = raw_record(
        FE, [FCC, CEMENTITE, "LIQUID"], prop, 4, "melt_code", {"X_C": [0.0]},
        "Pure-CO carburization: code 0 no melt reported, 1 locally melted surface, 2 melted specimen. "
        "P and X_C index the archive only; no pressure or melt assay was reported. Not an equilibrium ZPF.",
    )
    record["source"]["author_ledeburite_eutectic_C"] = 1150
    record["source"]["author_partial_to_bulk_melting_bracket_C"] = [1149.9, 1150.5]
    yield FE / f"evaluated/C-FE-{prop}-Scheil1961-table-4.json", record

    table5 = read(5)
    for arm in ("Wagman", "own"):
        rows = [row for row in table5 if row["calibration"] == arm]
        record = solvus(
            5, rows, GRAPHITE,
            f"Authors' calculated FCC/graphite solvus, {arm} calibration; combines Table 1 "
            "interpolation with a gas/graphite reference. No direct FCC/graphite observation.",
        )
        record["source"]["calibration_arm"] = arm
        record["source"]["parenthesized_T_C"] = [float(row["T_C"]) for row in rows if row["C_at_pct"].startswith("(")]
        if arm == "own":
            record["source"]["underlying_tables"] = [1, 6]
        else:
            record["source"]["underlying_tables"] = [1]
            record["source"]["calibration_dataset"] = (Path("datasets") / WAGMAN).as_posix()
        yield FE / f"zpf/C-FE-ZPF-FCC_A1-GRAPHITE-Scheil1961-table-5-{arm.lower()}-evaluated.json", record

    prop = "GRAPHITE_MASS_CHANGE_MG"
    record = raw_record(
        CO, [GRAPHITE], prop, 6, "mass_change_mg", {"X_O": [0.0]},
        "Graphite-rod mass gain/loss in CO/CO2 with finely dispersed Fe catalyst. "
        "Actual gas pressures are aligned in source metadata; P is an archive index and X_O "
        "indexes the nominal graphite matrix, not the gas. Mass change is a reaction direction, not equilibrium log K.",
    )
    yield CO / f"equilibrium-thermochemical/GRAPHITE/C-O-{prop}-Scheil1961-table-6.json", record

    rows = [row for row in table5 if row["calibration"] == "own"]
    prop = "LOG10_KP_CO_GRAPHITE"
    record = dataset(
        CO, [GRAPHITE], prop, 5, {"P": P0, "T": [kelvin(row) for row in rows], "X_O": [0.0]},
        [[[float(row["log10_K_graphite"])] for row in rows]],
        "Four evaluated Boudouard nodes from the Table 6 graphite-rod brackets. P is the 1 atm "
        "standard state for the quotient, not the run pressure. Custom reference data, not a graphite or GAS phase fit.",
    )
    record["source"]["log10_K_reaction"] = "C(graphite) + CO2(g) -> 2 CO(g)"
    record["source"]["underlying_tables"] = [6]
    yield CO / f"equilibrium-thermochemical/GRAPHITE/C-O-{prop}-Scheil1961-table-5-own.json", record

    prop = "DELTA_FORM_H_CEMENTITE_FCC_GRAPHITE"
    record = dataset(
        FE, [CEMENTITE], prop, 5,
        {"P": P0, "T": 298.15, "X_C": [0.25]}, [[[5500 * 4.184 / 4]]],
        "Room-temperature estimate on p. 260 from differentiating the solvus-derived formation potential "
        "and applying Kelley thermal functions. J/mol atoms relative to FCC Fe and graphite. "
        "Authors specify no exact room temperature; 298.15 K is an archive index only, not a measurement.",
    )
    record["reference"] = "Scheil, Schmidt and Wünning (1961), p. 260 (PDF p. 10), text following Fig. 10"
    record["source"]["locator"] = "p. 260 (PDF p. 10), text following Fig. 10"
    del record["source"]["raw_table"]
    record["source"]["reported_cal_per_mol_Fe3C_formula_units"] = 5500
    record["source"]["underlying_tables"] = [1, 2, 3, 5, 6]
    yield FE / f"evaluated/C-FE-{prop}-Scheil1961-fig-10-text.json", record


def render(record):
    lines = []
    for key, value in record.items():
        indent = 4 if isinstance(value, dict) and key == "source" else None
        text = json.dumps(value, ensure_ascii=False, indent=indent, allow_nan=False)
        lines.append(f'    "{key}": ' + text.replace("\n", "\n    "))
    return "{\n" + ",\n".join(lines) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    wagman = json.loads((args.datasets_dir / WAGMAN).read_text(encoding="utf-8"))
    nodes = list(zip(wagman["conditions"]["T"], (row[0] for row in wagman["values"][0]), strict=True))
    for name, record in (*activity_records(nodes), *other_records()):
        path = args.datasets_dir / name
        expected = render(record)
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Scheil–Schmidt–Wünning record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
