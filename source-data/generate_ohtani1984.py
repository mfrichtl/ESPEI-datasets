"""Replay the Ohtani (1984) figure and table transcriptions, without fitting."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREFIX = "Ohtani1984"
MODEL = f"{PREFIX}-model-transcription.json"
MARKERS = f"{PREFIX}-ref42-markers.csv"
INVARIANTS = f"{PREFIX}-invariants.csv"
MASS = {"C": 12.011, "Co": 58.933194, "Fe": 55.845, "Ni": 58.6934}
PHASES = ("BCC_A2", "FCC_A1", "LIQUID")
LOCATORS = {8: "p. 862 (PDF p. 6)", 9: "p. 862 (PDF p. 6)",
            11: "p. 863 (PDF p. 7)", 12: "p. 863 (PDF p. 7)"}
# (x at 0 wt% near bottom, x at top, y bottom, y top, x span,
#  wt% span, temperature bottom, temperature top), in local crop pixels.
AXES = {
    8: (29, 29, 1114, 42, 813, 2.5, 700, 1200),
    9: (44, 43, 1091, 36, 800, 0.030, 500, 1000),
    11: (98.5, 90.5, 990.5, 37, 771, 4, 800, 1800),
    12: (73, 72, 1178, 50, 855, 3, 800, 1800),
}


def read_rows(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def temperature_k(celsius):
    return round(celsius + 273.15, 2)


def carbon_mole_fraction(wt_pct, metal):
    carbon_moles = wt_pct / MASS["C"]
    return round(carbon_moles / (carbon_moles + (100 - wt_pct) / MASS[metal]), 10)


def marker_point(row):
    figure = int(row["figure"])
    x0, x_top, y0, y_top, dx, wt_span, t0, t_top = AXES[figure]
    fraction_up = (y0 - int(row["y_px"])) / (y0 - y_top)
    x_at_zero = x0 + fraction_up * (x_top - x0)
    wt_pct = (int(row["x_px"]) - x_at_zero) * wt_span / dx
    plot_temperature = t0 + fraction_up * (t_top - t0)
    table_temperature = row["T_C_table_1"]
    if table_temperature and abs(plot_temperature - int(table_temperature)) > 5:
        raise ValueError(f"Marker does not match the tabulated temperature: {row}")
    t_c = int(table_temperature) if table_temperature else round(plot_temperature)
    digits = 4 if figure == 9 else 2
    return t_c, round(wt_pct, digits)


def make_record(model, system, phases, temperatures, compositions, locator, kind, comments):
    return {
        "disabled": True,
        "components": [*system.upper().split("-"), "VA"],
        "phases": phases,
        "output": "ZPF",
        "broadcast_conditions": False,
        "conditions": {"P": 101325, "T": [temperature_k(t) for t in temperatures]},
        "values": [
            [[phase, ["C"], [x]] for phase, x in zip(phases, xs, strict=True)]
            for xs in compositions
        ],
        "reference": f"Ohtani, Hasebe and Nishizawa (1984), {locator}",
        "bibtex": model["bibtex"],
        "comments": comments,
        "source": {
            **{key: model[key] for key in ("doi", "snapshot_sha256", "audit")},
            "locator": locator,
            "evidence_type": kind,
            "pressure_convention": "Pressure unreported; 101325 Pa is a nominal index, not a correction.",
        },
    }


def marker_records(model):
    groups = defaultdict(list)
    for row in read_rows(MARKERS):
        groups[row["system"], int(row["figure"]), row["branch"]].append(row)
    for (system, figure, branch), rows in groups.items():
        phases = branch.split("-")
        metal = system.split("-")[1]
        points = [marker_point(row) for row in rows]
        locator = f"Fig. {figure}, {LOCATORS[figure]}, symbols attributed to ref. 42"
        record = make_record(
            model, system, phases, [t for t, _ in points],
            [(carbon_mole_fraction(w, metal), None) for _, w in points],
            locator, "digitized diffusion-couple results attributed to ref. 42",
            "Held until the companion primary study verifies specimens, exact conditions, and "
            "overlap. Only the indicated solution-side composition was read; no paired endpoint "
            "is inferred. Compare separately from the curves fitted to these same points.",
        )
        record["source"].update({
            "transcription": f"source-data/{MARKERS}",
            "likely_primary_bibtex": "HasebeOhtaniNishizawa1985",
            "temperature_basis": (
                "Table 1 discrete temperatures matched to marker positions" if metal == "Fe"
                else "Read from the Celsius plot axis and rounded to the nearest degree; approximate"
            ),
            "digitized_C_wt_pct_in_array_order": [w for _, w in points],
        })
        yield dataset_path(system, phases, f"fig-{figure}-ref42"), record


def invariant_records(model):
    for row in read_rows(INVARIANTS):
        system, kind = row["system"], row["evidence"]
        metal = system.split("-")[1]
        phases = [phase for phase in PHASES if row.get(f"{phase}_C_wt_pct")]
        if kind == "secondary-summary":
            phases = ["FCC_A1", "LIQUID"]
        if row["other_phase"]:
            phases.append(row["other_phase"])
        printed = {phase: row.get(f"{phase}_C_wt_pct") for phase in phases}
        xs = [carbon_mole_fraction(float(w), metal) if w else None for w in printed.values()]
        locator = row["locator"]
        if kind == "calculated":
            locator += ", pp. 861–862 (PDF pp. 5–6)" if metal == "Fe" else ", p. 863 (PDF p. 7)"
            comments = ("Calculated invariant, not a measurement or an independent fit input. "
                        "Only explicitly labelled compositions are given.")
        else:
            locator += ", p. 859 (PDF p. 3)"
            comments = ("Secondary summary of Turkdogan, Hancock and Herlitz (1956). "
                        "No phase-specific composition is assigned until the primary source is checked.")
        record = make_record(
            model, system, phases, [int(row["T_C"])], [xs], locator, kind, comments,
        )
        record["source"].update({
            "transcription": f"source-data/{INVARIANTS}",
            "printed_C_wt_pct": {phase: w for phase, w in printed.items() if w},
        })
        if row["unassigned_C_wt_pct"]:
            record["source"]["unassigned_C_wt_pct"] = row["unassigned_C_wt_pct"]
        tag = row["branch"] if kind == "calculated" else "table-1-ref47"
        yield dataset_path(system, phases, tag), record


def dataset_path(system, phases, tag):
    branch = "-".join(sorted(phases))
    filename = f"{system.upper()}-ZPF-{branch}-{PREFIX}-{tag}.json"
    return Path("2-binary") / system / "zpf" / filename


def render(record):
    fields = []
    for key, value in record.items():
        if key == "values":
            rows = [json.dumps(row, allow_nan=False) for row in value]
            encoded = "[\n        " + ",\n        ".join(rows) + "\n    ]"
        else:
            indent = 4 if key == "source" else None
            encoded = json.dumps(value, indent=indent, ensure_ascii=False, allow_nan=False)
            encoded = encoded.replace("\n", "\n    ")
        fields.append(f'    "{key}": {encoded}')
    return "{\n" + ",\n".join(fields) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    model = json.loads((HERE / MODEL).read_text(encoding="utf-8"))
    records = [*marker_records(model), *invariant_records(model)]
    if len({path for path, _ in records}) != len(records):
        raise ValueError("Duplicate output file")
    for relative, record in records:
        path = args.datasets_dir / relative
        expected = render(record)
        if path.exists() or args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Missing or different Ohtani record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
