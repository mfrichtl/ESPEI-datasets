"""Replay Bradley's source-derived records; does not run or select fits."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


SOURCE = Path(__file__).resolve().parent
AUDIT = "source-data/Bradley1978-nickel-alloys.md"
ASSAYS = "appendix-A-assays"
RUNS = "appendix-A-runs"
ALLOYS = "alloy-compositions"
URL = "https://inis.iaea.org/records/ra0m7-bbt09/files/9401111.pdf?download=1"
PDF_SHA256 = "48845fcd22e12e4cd9b5f8795eef1e48f8bd143b370ea2b68d078cfac6b8eaf8"
PRESSURE = 101325
MASS = {"C": 12.011, "Cr": 51.9961, "Fe": 55.845, "Mo": 95.95, "Ni": 58.6934, "Ti": 47.867}
SYSTEM_TYPES = {2: "binary", 3: "ternary", 4: "quaternary", 5: "quinary", 6: "senary"}

# Table A numbers of the independently Fe-standardized single-FCC subset.
# Table 6.1 supplies the separately published binary reductions.
DIRECT_FCC = {
    "7068": {13, 14, 17, 19, 23, 24, 25, 29, 30, 31, 32},
    "7261": {8, 11, 12, 13, 23, 24, 25, 29, 30, 31, 32},
    "7262": {8, 27, 29},
    "7263": {8, 11, 13, 24, 25, 29, 30, 31, 32},
    "7264": {9, 25, 29, 30, 31, 32},
    "7265": {9, 11, 12, 13, 23, 24, 25, 29, 30, 31, 32},
}


def csv_path(suffix):
    return f"source-data/Bradley1978-{suffix}.csv"


def read(suffix):
    with (SOURCE.parent / csv_path(suffix)).open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if any(None in row or None in row.values() for row in rows):
        raise ValueError(f"Malformed CSV: {suffix}")
    return rows


def key(row):
    return row["table"], row["row"]


def c_on_19e(row):
    factor = {"19E": 1, "121B": 0.966}[row["carbon_SRM"]]
    return factor * float(row["final_C_wt_percent"])


def composition(c_wt_pct, metals):
    """Normalize the published metal mass ratios, then insert assayed carbon."""
    metal_mass = sum(metals.values())
    moles = {e: (100 - c_wt_pct) * w / metal_mass / MASS[e] for e, w in metals.items()}
    moles["C"] = c_wt_pct / MASS["C"]
    n = sum(moles.values())
    return {e: x / n for e, x in moles.items()}


def fe_activity(t, fe_wt_pct):
    """Bradley Eq. (3.6), with gamma-Fe's carbon-to-iron atom ratio."""
    y = (fe_wt_pct / MASS["C"]) / ((100 - fe_wt_pct) / MASS["Fe"])
    return y * 10 ** (3981 / t * y - 0.8108 + 2212 / t)


def temperature_k(t_c):
    return round(float(t_c) + 273.15, 2)


def system(metals):
    return tuple(sorted((*metals, "C")))


def sample_metadata(row, run):
    result = {"id": f"{row['table']}:{row['row']}", "run": run["run"], "alloy": row["alloy"]}
    if row["note"]:
        result["note"] = row["note"]
    return result


def bulk_reason(row, run):
    if row["alloy"] == "Fe E":
        return "Co-carburized iron standard, not an independent Fe–C activity."
    if row["precipitate_wt_percent_or_TP"]:
        return "Extracted residue or source TP flag; bulk assay is not a phase composition."
    if row["note"]:
        return row["note"]
    if row["table"] == "A.33":
        return "Conflicting source temperatures, 990 versus 900 °C."
    if run["run_note"] and run["run_note"] != "decarburization":
        return run["run_note"]
    return "No independently established single-FCC point in this reduction."


def build_record(elements, t, output, points, comments, locator, *, phase=None, disabled=True):
    dependent = "Ni" if "Ni" in elements else "Fe"
    independent = [e for e in elements if e != dependent]
    conditions = {"P": PRESSURE, "T": t}
    for e in independent:
        conditions[f"X_{e.upper()}"] = [round(x[e], 12) for x, _, _ in points]
    record = {
        "disabled": disabled,
        "components": [e.upper() for e in elements],
        "phases": [phase] if phase else [],
        "output": output,
        "conditions": conditions,
        "values": [[[round(v, 12) for _, v, _ in points]]],
        "reference": f"Bradley (1978), {locator}",
        "bibtex": "Bradley1978Thesis",
        "author": "OpenAI assistant (source transcription and reduction)",
        "comments": comments,
        "source": {
            "doi": "10.2172/5004927",
            "url": URL,
            "snapshot_sha256": PDF_SHA256,
            "locator": locator,
            "audit": AUDIT,
            "observations_in_array_order": [row for _, _, row in points],
        },
    }
    if output == "ACR_C":
        record["components"].append("VA")
        record["reference_state"] = {
            "phases": ["GRAPHITE"],
            "conditions": {
                "P": PRESSURE, "T": t,
                **{f"X_{e.upper()}": float(e == "C") for e in independent},
            },
        }
    return record


def datasets():
    runs = {row["table"]: row for row in read(RUNS)}
    assays = {key(row): row for row in read(ASSAYS)}
    metals = defaultdict(dict)
    for row in read(ALLOYS):
        if row["alloy"] == "449" and row["table"] == "5.3":
            continue  # Preserve the discrepancy; use the appendix base chemistry.
        metals[row["alloy"]].update({
            e: float(row[f"{e}_wt_percent"]) for e in ("Cr", "Fe", "Mo", "Ni", "Ti")
            if row[f"{e}_wt_percent"]
        })
    metals.update({"Ni": {"Ni": 100}, "Ni-270": {"Ni": 100}, "Fe E": {"Fe": 100}})
    iron_rows = defaultdict(list)
    for row in assays.values():
        if row["alloy"] == "Fe E":
            iron_rows[row["table"]].append(row)

    binary = defaultdict(list)
    alloy_activity = defaultdict(list)
    bulk = defaultdict(list)
    used = set()
    for observation in read("table-6.1"):
        identifier = (observation["table_A"], observation["assay_row"])
        row = assays[identifier]
        run = runs[row["table"]]
        x = float(observation["Ni_C_atom_percent"]) / 100
        meta = sample_metadata(row, run)
        meta.update({"table_6_1_row": int(observation["row"]),
                     "decarburization": observation["decarburization"] == "yes"})
        t = temperature_k(observation["T_C"])
        held = observation["T_C"] != run["T_C_as_printed"]
        binary[t, held].append(({"C": x, "Ni": 1 - x}, float(observation["a_C_graphite"]), meta))
        used.add(identifier)

    for identifier, row in assays.items():
        if identifier in used or not row["final_C_wt_percent"]:
            continue
        run = runs[row["table"]]
        t = temperature_k(run["T_C_as_printed"])
        if row["table"] == "A.7":
            # Corroborated by Table 8.1 and the same specimen in Table 9.3.
            t = temperature_k(1215)
        alloy = row["alloy"]
        elements = system(metals[alloy])
        meta = sample_metadata(row, run)
        if int(row["table"].split(".")[1]) in DIRECT_FCC.get(alloy, ()):
            standards = iron_rows[row["table"]]
            if len(standards) != (2 if row["table"] == "A.17" else 1):
                raise ValueError(f"{identifier}: missing/unexpected iron standards")
            if row["precipitate_wt_percent_or_TP"]:
                raise ValueError(f"{identifier}: precipitate in direct FCC subset")
            # A.17 contains opposite-direction Fe specimens in a single run.
            fe_wt = sum(map(c_on_19e, standards)) / len(standards)
            meta["Fe_assay_rows"] = [f"{r['table']}:{r['row']}" for r in standards]
            x = composition(c_on_19e(row), metals[alloy])
            alloy_activity[elements, t].append((x, fe_activity(t, fe_wt), meta))
        else:
            meta["hold"] = bulk_reason(row, run)
            w = float(row["final_C_wt_percent"])
            bulk[elements, t].append((composition(w, metals[alloy]), w, meta))

    for (t, held), points in binary.items():
        comment = "Table 6.1 published activities relative to graphite and nickel atomic fractions."
        comment += (" Held: A.33 reports 990 °C but Table 6.1 reports 900 °C." if held else
                    " Use explicit unary graphite, not stock ESPEI ACR on the alloy component list.")
        record = build_record(("C", "Ni"), t, "ACR_C", points, comment,
                              "Table 6.1, pp. 89–90 (PDF pp. 118–119)", phase="FCC_A1", disabled=held)
        record["source"]["raw_table"] = csv_path("table-6.1")
        record["source"]["assays"] = csv_path(ASSAYS)
        record["source"]["runs"] = csv_path(RUNS)
        yield path_for(record, "activity/FCC_A1", "table-6.1" + ("-held" if held else "")), record

    for (elements, t), points in alloy_activity.items():
        record = build_record(
            elements, t, "ACR_C", points,
            "Direct iron-standard reduction of single-FCC specimens. Disabled: stock ESPEI cannot "
            "resolve the unary graphite reference in these alloy component lists; a supported "
            "multicomponent activity workflow has not been established.",
            "Tables A.1–A.33, pp. 222–242 (PDF pp. 239–259); Eq. (3.6), p. 31 (PDF p. 60)",
            phase="FCC_A1",
        )
        record["source"].update({
            "raw_table": csv_path(ASSAYS), "runs": csv_path(RUNS), "alloys": csv_path(ALLOYS),
            "activity_reduction": {
                "log10_a_C": "(A_K/T)*y_C + B + D_K/T + log10(y_C), y_C = n_C/n_Fe",
                "A_K": 3981, "B": -0.8108, "D_K": 2212, "SRM_121B_to_19E": 0.966,
                "standard_state": "Pure graphite at the same temperature and nominal pressure",
            },
        })
        yield path_for(record, "activity/FCC_A1", "appendix-A-Fe-standard"), record

    for (elements, t), points in bulk.items():
        record = build_record(
            elements, t, "BULK_C_ASSAY_WT_PCT", points,
            "Raw final bulk wt% C on the as-printed analytical standard. Not a phase composition "
            "or an activity. X coordinates describe the same bulk specimen, not a tie-line endpoint. "
            "A.33 is indexed at the disputed as-printed appendix temperature; see the audit.",
            "Tables A.2–A.33, pp. 223–242 (PDF pp. 240–259)",
        )
        record["source"].update({"raw_table": csv_path(ASSAYS), "runs": csv_path(RUNS),
                                 "alloys": csv_path(ALLOYS)})
        yield path_for(record, "non-equilibrium-thermochemical/Bradley1978", "appendix-A"), record

    yield from ancillary_records(metals)


def ancillary_records(metals):
    for suffix, output, column, locator, comments in (
        ("table-9.4", "EXTRACTED_RESIDUE_WT_PCT", "extracted_precipitate_wt_percent",
         "Table 9.4, p. 164 (PDF p. 183)",
         "Measured residue in wt% of annealed specimen, not a phase fraction at equilibrium. "
         "Free carbon and multicomponent carbides are not separated by this output."),
        ("table-9.5", "EVAL_C_SOLUBILITY_WT_PCT", "C_saturation_wt_percent",
         "Table 9.5, p. 169 (PDF p. 188)",
         "Evaluated intersection of fitted branches, not a measured FCC/carbide endpoint. "
         "Other components come from bulk metal ratios, not measured tie-line compositions."),
    ):
        groups = defaultdict(list)
        for i, row in enumerate(read(suffix), 1):
            alloy = row["alloy"]
            c = float(row.get("bulk_C_wt_percent", row[column]))
            meta = {"row": i, "alloy": alloy}
            if suffix == "table-9.5":
                meta["a_C_graphite_at_evaluated_saturation"] = float(row["a_C_saturation_graphite"])
            else:
                meta["specimen"] = row["specimen"]
            x = composition(c, metals[alloy])
            groups[system(metals[alloy]), temperature_k(row["T_C"])].append((x, float(row[column]), meta))
        for (elements, t), points in groups.items():
            record = build_record(elements, t, output, points, comments, locator)
            record["source"]["raw_table"] = csv_path(suffix)
            yield path_for(record, "non-equilibrium-thermochemical/Bradley1978", suffix), record


def path_for(record, category, tag):
    elements = [e.title() for e in record["components"] if e != "VA"]
    n = len(elements)
    name = "-".join(elements)
    t = f"{record['conditions']['T']:.2f}K"
    filename = f"{name.upper()}-{record['output']}-{t}-Bradley1978-{tag}.json"
    return Path(f"{n}-{SYSTEM_TYPES[n]}") / name / category / filename


def render(record):
    """Use one line per top-level entry and per source observation."""
    observations = record["source"]["observations_in_array_order"]
    lines = ["{"]
    for field, value in record.items():
        if field != "source":
            lines.append(f"    {json.dumps(field)}: {json.dumps(value, ensure_ascii=False)},")
    lines.append('    "source": {')
    for field, value in record["source"].items():
        if field != "observations_in_array_order":
            lines.append(f"        {json.dumps(field)}: {json.dumps(value, ensure_ascii=False)},")
    lines.append('        "observations_in_array_order": [')
    for i, row in enumerate(observations):
        comma = "," if i < len(observations) - 1 else ""
        lines.append(f"            {json.dumps(row, ensure_ascii=False)}{comma}")
    lines.extend(["        ]", "    }", "}", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    for relative, record in datasets():
        path = args.datasets_dir / relative
        expected = render(record)
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Bradley record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
