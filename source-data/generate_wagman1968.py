"""Generate disabled ESPEI comparison files from the reviewed Wagman CSV."""

import argparse
import csv
import json
import re
from decimal import Decimal
from pathlib import Path


SOURCE = Path(__file__).with_name("Wagman1968-tables-reviewed.csv")
COLUMNS = (
    ("HM_FORM", 0, "delta_hf_0_K_kcal_per_mol", "4184"),
    ("HM_FORM", 298.15, "delta_hf_298.15_K_kcal_per_mol", "4184"),
    ("GM_FORM", 298.15, "delta_gf_298.15_K_kcal_per_mol", "4184"),
    ("DH", 298.15, "h_298.15_minus_h_0_kcal_per_mol", "4184"),
    ("SM", 298.15, "s_298.15_K_cal_per_mol_K", "4.184"),
    ("CPM", 298.15, "cp_298.15_K_cal_per_mol_K", "4.184"),
)
STATES = {
    "g": "GAS",
    "c": "CRYSTAL",
    "aq": "AQUEOUS",
    "liq": "LIQUID",
    "amorp": "AMORPHOUS",
    "": "UNSPECIFIED",
}
SYSTEM_TYPES = {1: "unary", 2: "binary", 3: "ternary", 4: "quaternary"}


def dataset_records(row):
    formula = row["formula"]
    elements = sorted(set(re.findall(r"[A-Z][a-z]?", formula)))
    system_type = SYSTEM_TYPES[len(elements)]
    system = "-".join(elements)
    tag = f"P{int(row['page']):03d}R{int(row['row']):02d}"
    crystalline_al = (tag, formula, row["state"]) == ("P207R01", "Al", "c")
    phase = f"WAGMAN_{STATES[row['state']]}_{tag}"
    # ESPEI checks components against constituent labels, not elemental
    # decomposition. A placeholder therefore uses the entire formula as one
    # pseudo-component and is not a claim of compatibility with any model.
    configuration = [formula.upper()]
    site_ratios = [1]
    phase_context = (
        "Source-specific single-sublattice placeholder, not an existing CALPHAD phase. "
        "P is nominal; source state, solvent or concentration are not modeled."
    )
    if crystalline_al:
        phase = "FCC_A1"
        configuration = ["AL", "VA"]
        site_ratios = [1, 1]
        phase_context = (
            "Wagman's state c maps to stable elemental FCC Al at ambient pressure. "
            "P is nominal; one mole of formula is one mole of Al atoms."
        )
    reference = f"Wagman et al. (1968), Table {row['table']}"
    props = {}
    for output, temp, column, factor in COLUMNS:
        value = row[column]
        if value == "18.02+x" and (tag, output) == ("P022R01", "SM"):
            continue  # Symbolic source entry, retained in the CSV.
        if value:
            number = Decimal(value)
            if not number.is_finite():
                raise ValueError(f"{tag}: nonfinite {column}")
            props.setdefault(output, []).append((temp, float(number * Decimal(factor))))

    for output, points in props.items():
        basis = "J/(mol formula K)" if output in ("SM", "CPM") else "J/mol formula"
        metadata = {
            "table": row["table"],
            "printed_page": int(row["page"]),
            "pdf_page": int(row["page"]) + 6,
            "row": int(row["row"]),
            "formula": formula,
            "state": row["state"],
            "description": row["description"],
            "basis": basis,
            "source_csv": f"source-data/{SOURCE.name}",
        }
        if row["notes"]:
            metadata["notes"] = row["notes"]
        if output == "DH":
            convention = "Uses Wagman's tabulated 0 K enthalpy reference, not a formation value."
        elif output.endswith("_FORM"):
            convention = "Uses Wagman's formation convention at the tabulated temperature."
        else:
            convention = "Uses Wagman's tabulated standard-state convention."
        directory = (
            Path("datasets") / f"{len(elements)}-{system_type}" / system
            / "non-equilibrium-thermochemical"
        )
        if crystalline_al:
            directory = directory / phase / output
        else:
            directory = directory / "Wagman1968"
        path = directory / f"{system.upper()}-{output}-{tag}-Wagman1968.json"
        record = {
            "disabled": True,
            "components": configuration,
            "phases": [phase],
            "solver": {
                "mode": "manual",
                "sublattice_site_ratios": site_ratios,
                "sublattice_configurations": [configuration],
            },
            "conditions": {"P": 101325, "T": [temp for temp, _ in points]},
            "output": output,
            "values": [[[number] for _, number in points]],
            "reference": reference,
            "bibtex": "Wagman1968",
            "author": "OpenAI assistant (table transcription)",
            "wagman1968": metadata,
            "comments": (
                f"Comparison only. {phase_context} {convention} Converted thermochemical calories to SI "
                f"({basis}) without formula-unit, atomic-mass, or site-ratio normalization."
            ),
        }
        if crystalline_al and output == "DH":
            record["source"] = {"reference_phase": phase, "reference_temperature_K": 0}
        yield path, record


def render(record):
    """Keep large collections of small datasets readable without expanded arrays."""
    lines = ["{"]
    for key, value in record.items():
        if key in ("solver", "wagman1968"):
            lines.append(f"  {json.dumps(key)}: {{")
            fields = [f"    {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in value.items()]
            lines.append(",\n".join(fields))
            lines.append("  },")
        else:
            lines.append(f"  {json.dumps(key)}: {json.dumps(value, ensure_ascii=False, allow_nan=False)},")
    lines[-1] = lines[-1].removesuffix(",")
    return "\n".join([*lines, "}", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="repository root or empty output directory")
    parser.add_argument("--check", action="store_true", help="check generated files without writing")
    args = parser.parse_args()
    records = {}
    with SOURCE.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            if None in row or None in row.values():
                raise ValueError(f"Malformed original-unit row: {row}")
            for path, record in dataset_records(row):
                if path in records:
                    raise ValueError(f"Duplicate dataset path: {path}")
                records[path] = render(record)
    for path, text in records.items():
        output = args.destination / path
        if output.exists() or args.check:
            if not output.is_file() or output.read_text(encoding="utf-8") != text:
                raise ValueError(f"Missing or different dataset: {output}")
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("x", encoding="utf-8") as stream:
                stream.write(text)
    print(f"{len(records)} Wagman comparison datasets")


if __name__ == "__main__":
    main()
