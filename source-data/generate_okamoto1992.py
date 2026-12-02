"""Replay the Okamoto (1992) comparison records from the checked transcriptions."""

import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path


HERE = Path(__file__).resolve().parent
SNAPSHOT = "706014e31bb5c04fa6269f0b296cd3e5a630bf0eafc6276f3d2260b688122cb3"
AUDIT = "source-data/Okamoto1992-C-Fe.md"
TABLE_1 = "Okamoto1992-table-1.csv"
TABLE_2 = "Okamoto1992-table-2.csv"
# ESPEI casts every condition to float on load, including disabled records.
UNREPORTED_CONDITION = -1

# The tuples preserve the phase order of the printed reaction/point labels.
REACTIONS = {
    1: ("Fe", "boiling", ("GAS", "LIQUID")),
    5: ("C-Fe", "peritectic", ("LIQUID", "BCC_A2", "FCC_A1")),
    6: ("C-Fe", "stable-eutectoid", ("FCC_A1", "BCC_A2", "GRAPHITE")),
    7: ("C-Fe", "stable-eutectic", ("LIQUID", "FCC_A1", "GRAPHITE")),
    8: ("C", "sublimation", ("GAS", "GRAPHITE_A9")),
    9: ("C-Fe", "metastable-eutectoid", ("FCC_A1", "BCC_A2", "CEMENTITE_D011")),
    10: ("C-Fe", "metastable-eutectic", ("LIQUID", "FCC_A1", "CEMENTITE_D011")),
    11: ("C-Fe", "congruent-cementite-melting", ("LIQUID", "CEMENTITE_D011")),
}
MODEL_POINTS = {
    5: ("B", "H", "J"),
    6: ("S'", "P'"),
    7: ("C'", "E'"),
    9: ("S", "P"),
    10: ("C", "E"),
}


def read_rows(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def kelvin(celsius):
    return float(Decimal(celsius) + Decimal("273.15"))


def mole_fraction(at_pct):
    return float(Decimal(at_pct) / 100)


def record(system, phases, output, conditions, values, locator, raw_table, comments):
    elements = system.upper().split("-")
    ir_ru = system in ("Ir-Ru", "Ir", "Ru")
    doi_suffix = "68" if ir_ru else "67"
    return {
        "disabled": True,
        "components": [*elements, "VA"] if len(elements) > 1 else elements,
        "phases": sorted(phases),
        "output": output,
        "conditions": conditions,
        "values": values,
        "reference": f"Okamoto (1992), {locator}",
        "bibtex": "Okamoto1992IrRu" if ir_ru else "Okamoto1992CFe",
        "comments": comments,
        "source": {
            "doi": f"10.1007/BF026657{doi_suffix}",
            "snapshot_sha256": SNAPSHOT,
            "locator": locator,
            "raw_table": f"source-data/{raw_table}",
            "audit": "source-data/Okamoto1992-Ir-Ru.md" if ir_ru else AUDIT,
        },
    }


def dataset_path(system, dataset, name):
    phases = "-".join(dataset["phases"])
    folder = "zpf" if dataset["output"] == "ZPF" else "evaluated"
    filename = f"{system.upper()}-{dataset['output']}-{phases}-Okamoto1992-{name}.json"
    systems_folder = "2-binary" if "-" in system else "1-unary"
    return Path(systems_folder) / system / folder / filename


def tie_line(system, phases, compositions):
    if system != "C-Fe":
        return [[phase, [], []] for phase in phases]
    return [[phase, ["C"], [x]] for phase, x in zip(phases, compositions, strict=True)]


def assessed_points():
    for row in read_rows(TABLE_1):
        row_number = int(row["row"])
        if row_number not in REACTIONS:  # The three Fe values already have equivalent records.
            continue
        system, name, phases = REACTIONS[row_number]
        compositions = [mole_fraction(row[f"C{i}_at_pct"]) for i in range(1, len(phases) + 1)
                        if row[f"C{i}_at_pct"]]
        if row["kind"] == "Congruent":
            compositions *= 2  # A single common composition for both phases.
        dataset = record(
            system, phases, "ZPF", {"P": 101325, "T": [kelvin(row["T_C"])]},
            [tie_line(system, phases, compositions)], "Table 1, p. 543 (PDF p. 1)",
            TABLE_1, "Selected historical diagram value. Comparison only; not a primary observation.",
        )
        dataset["broadcast_conditions"] = False
        dataset["source"].update({
            "raw_row": row_number,
            "diagram": row["diagram"],
            "lineage": row["lineage"],
            "conditions_basis": "1 atm = 101325 Pa; printed °C + 273.15; atomic percent divided by 100.",
        })
        yield dataset_path(system, dataset, f"table-1-{name}"), dataset


def model_comparisons():
    points = {row["point"]: row for row in read_rows(TABLE_2)}
    for model in ("79Sch1", "85Gus"):
        temperatures = []
        values = []
        point_groups = []
        reactions = []
        for row_number, labels in MODEL_POINTS.items():
            if model == "79Sch1" and row_number == 5:
                continue  # The same peritectic is already in Table 1.
            system, name, phases = REACTIONS[row_number]
            temperature, = {points[label][f"{model}_T_C"] for label in labels}
            compositions = [mole_fraction(points[label][f"{model}_C_at_pct"]) for label in labels]
            if len(labels) < len(phases):
                compositions.append(None)  # No third phase composition tabulated.
            temperatures.append(kelvin(temperature))
            values.append(tie_line(system, phases, compositions))
            point_groups.append(labels)
            reactions.append(name)
        dataset = record(
            "C-Fe", {endpoint[0] for line in values for endpoint in line}, "ZPF",
            {"P": 101325, "T": temperatures}, values, "Table 2, p. 545 (PDF p. 3)",
            TABLE_2, "Secondary transcription of model results; related comparisons only. "
            "Use the original assessment to verify the model, phase scope and printed values.",
        )
        dataset["broadcast_conditions"] = False
        dataset["source"].update({
            "model": model,
            "reactions_in_array_order": reactions,
            "points_in_array_order": point_groups,
            "conditions_basis": "Ambient diagram at 1 atm; printed °C + 273.15; atomic percent divided by 100.",
        })
        yield dataset_path("C-Fe", dataset, f"table-2-{model}"), dataset


def lattice_records():
    fe_table = "Okamoto1992-C-Fe-lattice.csv"
    fe = read_rows(fe_table)
    ir_ru_table = "Okamoto1992-Ir-Ru-table-2.csv"
    ir_ru = read_rows(ir_ru_table)
    series = [
        ("C-Fe", "FCC_A1", "C", fe_table, 4, "Table 4, p. 555 (PDF p. 13)",
         "a", fe[3:47]),
        ("C-Fe", "CEMENTITE_D011", "C", fe_table, 5, "Table 5, p. 557 (PDF p. 15)",
         "abc", [row for row in fe if row["phase"] == "Fe3C (θ)"]),
        ("Ir-Ru", "FCC_A1", "Ru", ir_ru_table, 2, "Ir–Ru Table 2, p. 565 (PDF p. 23)",
         "a", ir_ru[1:8]),
        ("Ir-Ru", "HCP_A3", "Ru", ir_ru_table, 2, "Ir–Ru Table 2, p. 565 (PDF p. 23)",
         "ac", ir_ru[8:13]),
    ]
    for system, phase, element, table, table_number, locator, axes, rows in series:
        fixed_composition = phase == "CEMENTITE_D011"
        if fixed_composition:
            # The first row supplies the nominal formula, not individual C assays.
            conditions = {
                "P": UNREPORTED_CONDITION,
                "T": [kelvin(row["T_C"]) if row["T_C"] else UNREPORTED_CONDITION for row in rows],
                "X_C": [mole_fraction(rows[0]["C_at_pct"])],
            }
        else:
            conditions = {"P": UNREPORTED_CONDITION, "T": UNREPORTED_CONDITION,
                          f"X_{element.upper()}": [mole_fraction(row[f"{element}_at_pct"]) for row in rows]}
        for axis in axes:
            lengths = [float(row[f"{axis}_nm"]) for row in rows]
            values = [[[length] for length in lengths]] if fixed_composition else [[lengths]]
            dataset = record(
                system, [phase], f"LATTICE_PARAMETER_{axis.upper()}_NM", conditions, values,
                locator, table, "Secondary lattice comparison in nm. ESPEI has no lattice-parameter "
                "likelihood. A temperature or pressure of −1 is an archive index for an unreported condition.",
            )
            dataset["source"].update({
                "raw_rows": [int(row["row"]) for row in rows],
                "original_citations_in_array_order": [row["citation"] for row in rows],
                "composition_basis": ("Nominal Fe3C (25 at.% C); individual assays are not supplied."
                                      if fixed_composition else "Printed atomic percent divided by 100."),
            })
            yield dataset_path(system, dataset, f"table-{table_number}"), dataset

    pure_entries = [
        ("Fe", "BCC_A2", fe_table, "Table 4, p. 555 (PDF p. 13)", "delta", fe[0]),
        ("Fe", "FCC_A1", fe_table, "Table 4, p. 555 (PDF p. 13)", "gamma-King2", fe[1]),
        ("Fe", "FCC_A1", fe_table, "Table 4, p. 555 (PDF p. 13)", "gamma-70Rid", fe[2]),
        ("Fe", "BCC_A2", fe_table, "Table 4, p. 555 (PDF p. 13)", "alpha", fe[47]),
        ("C", "GRAPHITE_A9", fe_table, "Table 4, p. 555 (PDF p. 13)", "graphite", fe[48]),
        ("Fe", "HCP_A3", fe_table, "Table 5, p. 557 (PDF p. 15)", "epsilon", fe[49]),
        ("C", "DIAMOND_A4", fe_table, "Table 5, p. 557 (PDF p. 15)", "diamond", fe[-1]),
        ("Ir", "FCC_A1", ir_ru_table, "Ir–Ru Table 2, p. 565 (PDF p. 23)", "Ir", ir_ru[0]),
        ("Ru", "HCP_A3", ir_ru_table, "Ir–Ru Table 2, p. 565 (PDF p. 23)", "Ru", ir_ru[-1]),
    ]
    for system, phase, table, locator, name, row in pure_entries:
        celsius, gigapascals = row.get("T_C"), row.get("P_GPa")
        conditions = {
            "T": kelvin(celsius) if celsius else UNREPORTED_CONDITION,
            "P": int(Decimal(gigapascals) * 10**9) if gigapascals else UNREPORTED_CONDITION,
        }
        for axis in ("a", "c"):
            if not row[f"{axis}_nm"]:
                continue
            dataset = record(
                system, [phase], f"LATTICE_PARAMETER_{axis.upper()}_NM", conditions,
                [[[float(row[f"{axis}_nm"])]]], locator, table,
                "Secondary lattice comparison in nm, unsupported in ESPEI. The single-component "
                "solver entry supplies the array layout only. A temperature or pressure of −1 "
                "is an archive index for an unreported condition.",
            )
            dataset["solver"] = {
                "mode": "manual", "sublattice_site_ratios": [1],
                "sublattice_configurations": [[system.upper()]],
            }
            dataset["source"].update({"raw_row": int(row["row"]), "original_citation": row["citation"]})
            yield dataset_path(system, dataset, name), dataset


def render(dataset):
    fields = []
    for name, value in dataset.items():
        if name == "values":
            rows = ",\n        ".join(json.dumps(row, allow_nan=False) for row in value)
            encoded = f"[\n        {rows}\n    ]"
        else:
            indent = 4 if name == "source" else None
            encoded = json.dumps(value, indent=indent, ensure_ascii=False, allow_nan=False)
            encoded = encoded.replace("\n", "\n    ")
        fields.append(f'    "{name}": {encoded}')
    return "{\n" + ",\n".join(fields) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    for relative, dataset in (*assessed_points(), *model_comparisons(), *lattice_records()):
        path = args.datasets_dir / relative
        expected = render(dataset)
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Okamoto record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
