"""Replay the checked Swartz (1969) Fe–C source records."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SYSTEM = Path("2-binary/C-Fe")
BIBTEX = "Swartz1969"
AUDIT = f"source-data/{BIBTEX}-carbon-solubility.md"
URL = "https://www.onemine.org/documents/part-v-may-1969-papers-the-solubility-of-graphite-and-cementite-in-alpha-delta-iron"
SHA256 = "0ac38d80847ba9f7eb16d9625ff23d535f89bcf2909864e14aa5829183f15ace"
BCC = "BCC_A2"
CEMENTITE = "CEMENTITE_D011"
ATMOSPHERE = "Furnace gas at atmospheric pressure. No run-resolved barometry; use nominal 101325 Pa."
MASS_CONVERSION = "w_C = wt ppm C / 1e6; X_C = (w_C/12.011)/((w_C/12.011)+(1-w_C)/55.845)."


def read_rows(table):
    with (HERE / f"{BIBTEX}-{table}.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def printed_number(value):
    return float(value.replace("^", ""))


def carbon_fraction(ppm):
    mass_fraction = ppm * 1e-6
    carbon = mass_fraction / 12.011
    return carbon / (carbon + (1 - mass_fraction) / 55.845)


def record(output, locator, comments, **source):
    return {
        "components": ["C", "FE", "VA"],
        "phases": [BCC],
        "output": output,
        "reference": f"Swartz (1969), {locator}",
        "bibtex": BIBTEX,
        "comments": comments,
        "source": {
            "url": URL, "snapshot_sha256": SHA256, "locator": locator, "audit": AUDIT,
            **source,
        },
    }


def activity_records(treatments, peaks, calibrations, grades):
    # Other combustion values lack a dissolved-carbon assignment, duplicate
    # peak evidence, or touch/cross the cementite break.
    combustion_runs = {"10", "17", "32", "41"}
    for row in treatments:
        treatment = row["treatment"]
        observations = []
        for specimen, peak in peaks.get(treatment, {}).items():
            if peak:
                ppm = round(printed_number(peak) * float(calibrations[specimen]), 8)
                observations.append({
                    "specimen": int(specimen), "iron_grade": grades[specimen],
                    "peak_times_1e4_as_printed": peak,
                    "k_wt_pct": float(calibrations[specimen]), "carbon_wt_ppm": ppm,
                })
        if observations:
            method = "Table III, p. 1087 (PDF p. 5), Snoek peaks reduced with the printed specimen k"
            conversion = "Eq. (1): wt ppm dissolved C = k times the displayed 10^4 Q^-1. " + MASS_CONVERSION
        elif treatment in combustion_runs:
            observations = [{"carbon_wt_ppm": float(row["combustion_wt_ppm"])}]
            method = "Table II combustion assay, nominal single-phase alpha ferrite"
            conversion = MASS_CONVERSION
        else:
            continue
        temperature = round(float(row["T_C"]) + 273.15, 2)
        activity = printed_number(row["activity_times_1000"]) / 1000
        held = {
            "3": "Author excluded the uncatalyzed water-gas treatment.",
            "37": "Table II/III imply a dilute run, but p. 1088 attributes about 130 wt ppm to this treatment.",
        }.get(treatment)
        caveats = []
        if row["phase"] == "delta":
            caveats.append("The post-quench Snoek estimate uses a common alpha-field calibration; "
                           "the bulk combustion measurement contains excess carbon and is excluded.")
        if activity > 1:
            caveats.append("Graphite-supersaturated ferrite; use a single-phase BCC calculation.")
        if treatment in {"15", "16", "20", "21"}:
            caveats.append("Possible low battery noted by the author; retain the uncorrected peak.")
        if held:
            caveats.append(held)
        dataset = record(
            "ACR_C", f"Table II, p. 1086 (PDF p. 4), treatment {treatment}; {method}",
            "Graphite-referenced activity in nominal binary ferrite. " + " ".join(caveats),
            raw_treatments=f"source-data/{BIBTEX}-table-II.csv",
            raw_peaks=f"source-data/{BIBTEX}-table-III.csv" if treatment in peaks else None,
            treatment=row, observations=observations, pressure=ATMOSPHERE,
            composition_conversion=conversion,
            activity_conversion="Use the printed 10^3 a_C divided by 1000; no new gas calculation.",
            gas_reference="Wagman1945",
            common_snoek_calibration=(
                "0.019 wt% graphite saturation at 1000 K, from Swartz and prior combustion data, "
                "and the common slope in Figs. 6–7."
                if treatment in peaks else None
            ),
        )
        dataset.update({
            "conditions": {"P": 101325, "T": temperature, "X_C": [
                carbon_fraction(obs["carbon_wt_ppm"]) for obs in observations
            ]},
            "reference_state": {"phases": ["GRAPHITE"], "conditions": {"P": 101325, "T": temperature, "X_C": 1.0}},
            "values": [[[activity] * len(observations)]],
        })
        if held:
            dataset["disabled"] = True
        suffix = f"{row['phase']}-t{int(treatment):02d}"
        yield SYSTEM / "activity/BCC_A2" / f"C-FE-ACR_C-BCC_A2-{BIBTEX}-{suffix}.json", dataset


def archive(output, locator, points, comments, **source):
    dataset = record(
        output, locator, comments + " X_C=-1 indexes an unassigned homogeneous composition.", **source,
    )
    dataset.update({
        "disabled": True,
        "conditions": {"P": 101325, "T": [point[0] for point in points], "X_C": [-1]},
        "values": [[[point[1]] for point in points]],
    })
    return SYSTEM / "activity/BCC_A2" / f"C-FE-{output}-BCC_A2-{BIBTEX}.json", dataset


def assay_archives(treatments):
    gas_runs = [row for row in treatments if row["activity_times_1000"]]
    yield archive(
        "GAS_C_ACTIVITY", "Table II, p. 1086 (PDF p. 4)",
        [(round(float(row["T_C"]) + 273.15, 2), printed_number(row["activity_times_1000"]) / 1000)
         for row in gas_runs],
        "Published gas activities, including the uncatalyzed run; not additional ferrite observations.",
        raw_table=f"source-data/{BIBTEX}-table-II.csv", units="dimensionless, graphite-relative",
        treatment_order=[int(row["treatment"]) for row in gas_runs], pressure=ATMOSPHERE,
    )
    assays = [(row, float(ppm)) for row in treatments for ppm in row["combustion_wt_ppm"].split(";") if ppm]
    yield archive(
        "COMBUSTION_C_TOTAL", "Table II, p. 1086 (PDF p. 4); treatments 34–35 discussed on p. 1088 (PDF p. 6)",
        [(round(float(row["T_C"]) + 273.15, 2), ppm) for row, ppm in assays],
        "Bulk carbon including traps or precipitates where present. At 802 °C the 68 wt ppm rod "
        "was previously treated in delta, and the 46 wt ppm rod was fresh.",
        raw_table=f"source-data/{BIBTEX}-table-II.csv", units="wt ppm C",
        treatment_order=[int(row["treatment"]) for row, _ in assays], pressure=ATMOSPHERE,
    )
    yield archive(
        "GRAPHITE_SATURATION_CALIBRATION", "p. 1087 (PDF p. 5), Eq. (12) and calibration text",
        [(1000, 190)],
        "Author's shared Snoek calibration, based on present and earlier combustion evidence.",
        units="wt ppm C at unit graphite activity", pressure=ATMOSPHERE,
        activity_equation="ln(a_C at 0.01 wt% C) = 24000/(R*T) - 12.72, R in cal/(mol K).",
        equation_reference_wt_pct_C=0.01, equation_enthalpy_cal_per_mol_C=24000,
        equation_log_activity_intercept=-12.72, heat_of_solution_reported_spread_cal_per_mol_C=500,
    )
    yield archive(
        "CEMENTITE_BUFFERED_C_ACTIVITY", "Figs. 9–10 and text, pp. 1088–1089 (PDF pp. 6–7)",
        [(862.15, 1.8), (862.15, 1.9), (754.15, 4.9)],
        "Authors' estimates at the metastable alpha/cementite boundary. No separate homogeneous "
        "composition for these gas estimates; overlaps the Table II/III observations and Fig. 11 squares.",
        units="dimensionless, graphite-relative", reported_plus_minus=[0.1, 0.1, 0.4],
        method_order=["Fig. 9 combustion", "Fig. 9 Snoek/combustion", "Fig. 10 Snoek plateau extrapolation"],
        pressure=ATMOSPHERE,
    )


def zpf(locator, suffix, comments, *, points, disabled, **source):
    dataset = record("ZPF", locator, comments, units="K, mol C/mol atoms", **source)
    dataset.update({
        "disabled": disabled,
        "phases": [BCC, CEMENTITE],
        "conditions": {"P": 101325, "T": [temperature for temperature, _ in points]},
        "broadcast_conditions": False,
        "values": [[[BCC, ["C"], [carbon_fraction(ppm)]], [CEMENTITE, ["C"], [None]]] for _, ppm in points],
    })
    return SYSTEM / "zpf" / f"C-FE-ZPF-BCC_A2-CEMENTITE_D011-{BIBTEX}-{suffix}.json", dataset


def cementite_records():
    rows = read_rows("fig-11")
    for series in ("internal", "external"):
        selected = [row for row in rows if row["series"] == series]
        points = []
        for row in selected:
            x, y = int(row["x_px"]), int(row["y_px"])
            reciprocal_temperature = 1 + (x - 160) * 0.5 / (982 - 160)
            temperature = float(row["reported_T_C"]) + 273.15 if row["reported_T_C"] else 1000 / reciprocal_temperature
            ppm = f"{10**(1 + (699 - y) / (699 - 330)):.2g}"
            points.append((round(temperature, 2 if row["reported_T_C"] else 0), float(ppm)))
        yield zpf(
            "Fig. 11, p. 1090 (PDF p. 8), with methods on p. 1084 (PDF p. 2)", f"fig-11-{series}",
            "Graphite suppressed. Ferrite endpoint from a digitized plotted average; cementite endpoint unmeasured. "
            + ("Held: internal self-stressed precipitates do not define a stress-free solvus."
               if series == "internal" else "External cementite buffered by iron III milling chips."),
            points=points, disabled=series == "internal",
            raw_file=f"source-data/{BIBTEX}-fig-11.csv", pixel_points=selected,
            digitized_wt_ppm_C=[ppm for _, ppm in points], conversion=MASS_CONVERSION,
            pressure=(
                "Internal aging in evacuated capsules, pressure at T not reported; 101325 Pa is nominal."
                if series == "internal" else
                "Capsule sealed with 250 torr H2; pressure at equilibration T not reported. 101325 Pa is nominal."
            ),
        )
    rows = read_rows("table-IV")
    for arm, reason in {
        "present": "Smoothed curve through the present observations, anchored at 218 wt ppm.",
        "previous_B": "Smoothed Swartz (1967) B-specimen reanalysis using k=1.07 wt% and the same anchor.",
        "calculated_delta_Cp_0": "Calculated using graphite solubility and Darken–Gurry formation Gibbs energy, delta Cp=0.",
        "calculated_delta_Cp_5": "Same reduction with delta Cp=+5 cal/(mol C K).",
    }.items():
        yield zpf(
            "Table IV, p. 1090 (PDF p. 8)", f"table-IV-{arm.replace('_', '-')}",
            reason + " Comparison only; no additional measured tie lines.",
            points=[(round(1000 / float(row["1000_over_T_K"]), 2), float(row[f"{arm}_wt_ppm"])) for row in rows],
            disabled=True, raw_file=f"source-data/{BIBTEX}-table-IV.csv", conversion=MASS_CONVERSION,
            pressure="Nominal indexing pressure; this is a curve comparison.",
        )
    yield zpf(
        "Summary, p. 1091 (PDF p. 9)", "summary",
        "Self-stressed comparison values from the same evidence; 400 and 700 °C lie outside the stated 415–625 °C interval.",
        points=[(673.15, 6.3), (773.15, 23.2), (873.15, 68), (973.15, 168)],
        disabled=True, conversion=MASS_CONVERSION, pressure="Nominal indexing pressure; no new runs.",
    )


def render(dataset):
    fields = []
    for key, value in dataset.items():
        if key == "values":
            encoded = "[\n        " + ",\n        ".join(json.dumps(row, allow_nan=False) for row in value) + "\n    ]"
        else:
            encoded = json.dumps(value, ensure_ascii=False, allow_nan=False, indent=4 if key == "source" else None)
            encoded = encoded.replace("\n", "\n    ")
        fields.append(f'    "{key}": {encoded}')
    return "{\n" + ",\n".join(fields) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    args = parser.parse_args()
    treatments = read_rows("table-II")
    peaks = {row.pop("treatment"): row for row in read_rows("table-III")}
    grades, calibrations = peaks.pop("iron"), peaks.pop("k_wt_pct")
    expected_paths = set()
    for relative, dataset in (
        *activity_records(treatments, peaks, calibrations, grades),
        *assay_archives(treatments),
        *cementite_records(),
    ):
        path = args.datasets_dir / relative
        expected_paths.add(path)
        expected = render(dataset)
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Swartz record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")
    extra = set((args.datasets_dir / SYSTEM).rglob(f"*{BIBTEX}*.json")) - expected_paths
    if extra:
        raise SystemExit(f"Unexpected Swartz records: {sorted(extra)}")


if __name__ == "__main__":
    main()
