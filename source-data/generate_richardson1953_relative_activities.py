"""Replay the selected Richardson–Dennis Table 1 relative carbon activities."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


RAW_TABLE = "source-data/Richardson1953-table-1.csv"
AUDIT = "source-data/Richardson1953-liquid-activities.md"
MOLAR_MASS = {"C": 12.011, "FE": 55.845}
PRESSURE = 101325  # nominal archive pressure, not the gas quotient
# First run of the reference group, then first runs of the fitted groups.
SERIES = (
    (1, (4, 6, 8, 10, 12, 14)),
    (15, (17,)),
    (21, (22, 23, 24)),
    (25, (28,)),
    (36, (37, 39, 41)),
    (45, (47, 49, 51)),
)


def read_groups():
    """Keep the quotient of every constituent run until group consistency is checked."""
    groups = defaultdict(list)
    with Path(__file__).with_name(Path(RAW_TABLE).name).open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            groups[int(row["equilibrium_group_first_run"])].append(row)
    return groups


def group_conditions(rows):
    first = rows[0]
    states = {(row["boat"], row["temperature_C"], row["pCO_squared_over_pCO2_atm"]) for row in rows}
    if len(states) != 1:
        raise ValueError(f"Group {first['run']} must have one boat, temperature and quotient.")
    boat, celsius, quotient = states.pop()
    wt_pct = float(first["C_equilibrium_wt_pct"])
    n_c = wt_pct / MOLAR_MASS["C"]
    n_fe = (100 - wt_pct) / MOLAR_MASS["FE"]
    return boat, float(celsius) + 273.15, float(quotient), n_c / (n_c + n_fe)


def records(groups):
    for reference_id, sample_ids in SERIES:
        boat, temperature, q_ref, x_ref = group_conditions(groups[reference_id])
        compositions, activities = [], []
        for group_id in sample_ids:
            sample_boat, sample_temperature, q, x = group_conditions(groups[group_id])
            if (sample_boat, sample_temperature) != (boat, temperature):
                raise ValueError(f"Group {group_id} must match reference group {reference_id}.")
            compositions.append(x)
            activities.append(q / q_ref)

        page, pdf_page = (175, 5) if boat == "magnesia" else (174, 4)
        locator = f"Table 1, p. {page} (PDF p. {pdf_page})"
        name = f"C-FE-ACR_C-LIQUID-{temperature:.2f}K-Richardson1953-table-1-{boat}-relative.json"
        yield name, {
            "components": ["C", "FE", "VA"],
            "phases": ["LIQUID"],
            "output": "ACR_C",
            "conditions": {"P": PRESSURE, "T": temperature, "X_C": compositions},
            "reference_state": {
                "phases": ["LIQUID"],
                "conditions": {"P": PRESSURE, "T": temperature, "X_C": x_ref},
            },
            "values": [[activities]],
            "reference": f"Richardson and Dennis (1953), {locator}, {boat} boats, relative to group {reference_id}",
            "bibtex": "Richardson1953",
            "comments": (
                "Relative to the measured-series liquid at the same temperature and nominal pressure. "
                "Use a LIQUID-only ESPEI activity calculation. Shared reference and gas preparation "
                "correlate the ratios. Alternative reduction of the same source as Figs. 3–4 and "
                "Table 2; select one Richardson representation for fitting."
            ),
            "source": {
                "doi": "10.1039/TF9534900171",
                "snapshot_sha256": "c95c31d31b730a632a190cf14c5afa9020ba513236fea6c578b2a15fbf32cb7d",
                "locator": locator,
                "raw_table": RAW_TABLE,
                "audit": AUDIT,
                "equation": "a_C(i)/a_C(ref) = q_i/q_ref, with q = p_CO^2/p_CO2 in atm",
                "composition_basis": "Nominal binary mole fraction from the authors' equilibrium wt% C, Fe by difference.",
                "molar_masses_g_per_mol": MOLAR_MASS,
                "pressure_basis": "Nominal 101325 Pa; Table 1 quotients are not total pressures.",
                "boat": boat,
                "reference_group_first_run": reference_id,
                "group_first_run_in_array_order": list(sample_ids),
                "asterisked_group_first_runs": [
                    group_id for group_id in sample_ids if groups[group_id][0]["equilibrium_flag"]
                ],
                "uncertainty": "Reported carbon assay reproducibility ±0.01 wt%-points; no groupwise activity uncertainty.",
            },
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory for replayed JSON files")
    args = parser.parse_args()
    args.output.mkdir()
    for name, record in records(read_groups()):
        (args.output / name).write_text(
            json.dumps(record, ensure_ascii=False, allow_nan=False, indent=4) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
