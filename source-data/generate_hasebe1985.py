"""Replay the Hasebe (1985) tables as source records; never fit a model."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
BIBTEX = "HasebeOhtaniNishizawa1985"
MASS = {"C": 12.011, "Co": 58.933194, "Fe": 55.845, "Ni": 58.6934}
NICKEL_HEADERS = ("0", "19.7", "39.2", "59.8", "81.1", "100")
GRAPHITE = "GRAPHITE"
BCC = "BCC_A2"
FCC = "FCC_A1"
CEMENTITE = "CEMENTITE_D011"
TABLES = {"I": (915, 3), "II": (915, 3), "III": (916, 4), "IV": (918, 6)}


def table_basename(table):
    return f"Hasebe1985-table-{table}.csv"


def read_table(table):
    with (HERE / table_basename(table)).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def solid_composition(carbon_pct, metals):
    """Insert the final carbon assay at unchanged host-metal mass ratios."""
    carbon = float(carbon_pct) / 100
    moles = {el: (1 - carbon) * ratio / MASS[el] for el, ratio in metals.items()}
    moles["C"] = carbon / MASS["C"]
    total = sum(moles.values())
    return {el.upper(): round(amount / total, 12) for el, amount in moles.items()}


def endpoint(phase, coordinates, composition=None):
    values = [None if composition is None else composition[c] for c in coordinates]
    return [phase, coordinates, values]


def zpf_record(system, phases, table, points, comments, *, disabled=False, suffix=""):
    locator = f"Table {table}, p. {TABLES[table][0]} (PDF p. {TABLES[table][1]})"
    category = "3-ternary" if system == "C-Co-Ni" else "2-binary"
    tag = "-".join(sorted(phases))
    path = Path(category) / system / "zpf" / f"{system.upper()}-ZPF-{tag}-Hasebe1985-table-{table}{suffix}.json"
    record = {
        "disabled": disabled,
        "components": [*system.upper().split("-"), "VA"],
        "phases": phases,
        "output": "ZPF",
        "broadcast_conditions": False,
        "conditions": {"P": 101325, "T": [round(int(row["T_C"]) + 273.15, 2) for row, _ in points]},
        "values": [value for _, value in points],
        "reference": f"Hasebe, Ohtani and Nishizawa (1985), {locator}",
        "bibtex": BIBTEX,
        "comments": comments,
        "source": {
            "doi": "10.1007/BF02814843",
            "snapshot_sha256": "5ca20304cbb2bd7e6afc61e16a8648fe0e58e6386c93637f717d064be1ba483e",
            "locator": locator,
            "audit": "source-data/Hasebe1985-carbon-solubility.md",
            "raw_table": f"source-data/{table_basename(table)}",
            "pressure_convention": "Equilibration pressure unreported; 101325 Pa is a nominal index only.",
        },
    }
    return path, record


def iron_records():
    table_i = read_table("I")
    for partner, prefix, meaning in (
        (GRAPHITE, "graphite", "Graphite-buffered via a layered Fe–Si diffusion couple at unit carbon activity."),
        (CEMENTITE, "cementite", "Metastable ferrite/cementite solvus; graphite suppressed in comparisons."),
    ):
        points = []
        for row in table_i:
            carbon = row[f"{prefix}_C_wt_pct"]
            if carbon:
                solid = solid_composition(carbon, {"Fe": 1})
                points.append((row, [endpoint(BCC, ["C"], solid), endpoint(partner, ["C"])]))
        yield zpf_record(
            "C-Fe", [BCC, partner], "I", points,
            f"{meaning} Only ferrite carbon was assayed for these endpoints; X_C is converted from wt%.",
        )

    points = []
    for row in read_table("II"):
        alpha = solid_composition(row["alpha_C_wt_pct"], {"Fe": 1})
        gamma = solid_composition(row["gamma_C_wt_pct"], {"Fe": 1})
        points.append((row, [endpoint(BCC, ["C"], alpha), endpoint(FCC, ["C"], gamma)]))
    yield zpf_record(
        "C-Fe", [BCC, FCC], "II", points,
        "Paired ferrite/austenite endpoints at a common temperature. Convert both assayed wt% C columns; "
        "the printed austenite X_C at 750 °C disagrees with the wt% assay and is retained only in the raw table.",
    )


def cobalt_nickel_records():
    groups = defaultdict(list)
    for row in read_table("III"):
        for header in NICKEL_HEADERS:
            ni = float(header) / 100
            if ni == 0:
                system, metals = "C-Co", {"Co": 1}
            elif ni == 1:
                system, metals = "C-Ni", {"Ni": 1}
            else:
                system, metals = "C-Co-Ni", {"Co": 1 - ni, "Ni": ni}
            coordinates = ["C", "NI"] if system == "C-Co-Ni" else ["C"]
            solid = solid_composition(row[f"{header}_C_wt_pct"], metals)
            held = header == "39.2" and row["T_C"] == "1100"
            tie_line = [endpoint(FCC, coordinates, solid), endpoint(GRAPHITE, coordinates)]
            groups[system, held].append((row, tie_line, header))
    for (system, held), observations in groups.items():
        comment = ("Graphite-saturated FCC carbon assays, not gas activities. Table III's Ni headers are "
                   "wt% Ni on the host-metal basis; no graphite composition was assayed.")
        if held:
            comment += " Held: the 1100 °C/39.2 wt% Ni assay conflicts with Fig. 10; no replacement inferred."
        path, record = zpf_record(
            system, [FCC, GRAPHITE], "III", [(row, tie_line) for row, tie_line, _ in observations],
            comment, disabled=held, suffix="-held" if held else "",
        )
        record["source"]["Ni_host_wt_pct_in_array_order"] = [float(header) for _, _, header in observations]
        yield path, record


def comparison_records():
    groups = defaultdict(list)
    for row in read_table("IV"):
        value = endpoint(BCC, ["C"], {"C": float(row["X_C"])})
        groups[row["arm"]].append((row, [value, endpoint(GRAPHITE, ["C"])]))
    for arm, points in groups.items():
        yield zpf_record(
            "C-Fe", [BCC, GRAPHITE], "IV", points,
            "Hypothetical graphite-saturation values from the authors' thermodynamic reduction, "
            "not measurements. Retains the printed atom fraction column; several rows disagree "
            "with the paired printed wt% column. Do not use alongside the underlying equilibria.",
            disabled=True, suffix=f"-from-{arm}",
        )


def render(record):
    fields = []
    for key, value in record.items():
        if key == "values":
            rows = [json.dumps(row, allow_nan=False) for row in value]
            encoded = "[\n        " + ",\n        ".join(rows) + "\n    ]"
        else:
            indent = 4 if key == "source" else None
            encoded = json.dumps(value, ensure_ascii=False, indent=indent, allow_nan=False)
            encoded = encoded.replace("\n", "\n    ")
        fields.append(f'    "{key}": {encoded}')
    return "{\n" + ",\n".join(fields) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    for relative, record in (*iron_records(), *cobalt_nickel_records(), *comparison_records()):
        path = args.datasets_dir / relative
        expected = render(record)
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Hasebe record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
