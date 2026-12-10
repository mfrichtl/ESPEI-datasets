"""Replay the Lu–Selleby–Sundman volume records from checked transcriptions."""

import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path


HERE = Path(__file__).resolve().parent
AUDIT = "source-data/Lu2005-volume.md"
PAPERS = {
    "atmospheric": ("LuSellebySundman2005Volume", "05",
                    "d02a81320c6d63c539879ea5760d1d4872fb09883920c71fa88f6092e01c0572", 67),
    "pressure": ("LuSellebySundman2005Pressure", "04",
                 "29cce0dab307ad68f6f3262f39247c8677b930c83154f3451f11f55dbf5f6d8b", 48),
}
PHASES = {"bcc": "BCC_A2", "fcc": "FCC_A1", "hcp": "HCP_A3", "liquid": "LIQUID",
          "solid MgO": "MGO_SOLID", "solid Fe unspecified": "FE_SOLID_UNASSIGNED"}
UNREPORTED = -1  # Numeric archive index; never an evaluation condition.
PROPERTIES = {
    "VM": ("m^3/mol", Decimal("1e-6"), "molar volume"),
    "ALPHA_LINEAR": ("K^-1", Decimal("1e-6"), "linear thermal expansivity"),
    "ALPHA_VOLUME": ("K^-1", Decimal("1e-6"), "volumetric thermal expansivity"),
    "BULK_MODULUS": ("Pa", Decimal("1e9"), "bulk modulus"),
    "DENSITY": ("kg/m^3", Decimal(1), "mass density"),
    "LINEAR_EXPANSION": ("1", Decimal("0.01"), "relative linear expansion"),
    "LINEAR_EXPANSION_PRINTED_PCT": ("printed % scale", Decimal(1), "linear expansion"),
    "LATTICE_PARAMETER_A_NM": ("nm", Decimal("0.1"), "cubic lattice parameter"),
}


def read_rows(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def converted(value, scale):
    return float(Decimal(value) * scale)


def record(paper, system, structure, output, conditions, values, locator, pdf_page,
           raw_file, comments):
    key, doi_part, snapshot, page_offset = PAPERS[paper]
    components = system.upper().split("-")
    phase = PHASES[structure]
    return {
        "disabled": True,
        "components": components,
        "phases": [phase],
        "output": output,
        "conditions": conditions,
        "solver": {
            "mode": "manual",
            "sublattice_site_ratios": [1] * len(components),
            "sublattice_configurations": [components],
        },
        "values": values,
        "reference": f"Lu, Selleby and Sundman (2005), {locator}",
        "bibtex": key,
        "comments": comments,
        "source": {
            "doi": f"10.1016/j.calphad.2005.{doi_part}.001",
            "snapshot_sha256": snapshot,
            "printed_page": pdf_page + page_offset,
            "pdf_page": pdf_page,
            "locator": locator,
            "raw_file": f"source-data/{raw_file}",
            "audit": AUDIT,
            "basis": "per mol MgO formula units where molar" if system == "Mg-O"
            else "per mol atoms where molar",
        },
    }


def path_for(system, dataset, name, *, folder="volume"):
    order = "2-binary" if "-" in system else "1-unary"
    phases = "-".join(dataset["phases"])
    return Path(order) / system / folder / (
        f"{system.upper()}-{dataset['output']}-{phases}-Lu2005-{name}.json"
    )


def coefficients():
    atmospheric = "Lu2005-atmospheric-table-1.csv"
    for row in read_rows(atmospheric):
        system, structure = row["element"], row["structure"]
        v0 = converted(row["V0_1e-6_m3_mol"], Decimal("1e-6"))
        dataset = record(
            "atmospheric", system, structure, "VOLUME_MODEL_V0",
            {"P": 101325, "T": UNREPORTED}, [[[v0]]],
            f"Table 1, row {row['row']}", 2, atmospheric,
            "Published fitted volume prefactor in m^3/mol, with expansivity coefficients in "
            "source.parameters_si. Atmospheric pressure indexed nominally as 1 atm. "
            "T=-1 is an archive index: no numerical reference T0 is specified for the row. "
            "Comparison only; the solver supplies only the archive array layout.",
        )
        terms = {}
        for name, column, scale in (
            ("a", "a_1e-5_K-1", "1e-5"), ("b", "b_1e-8_K-2", "1e-8"),
            ("c", "c_1e-11_K-3", "1e-11"), ("d", "d_K", "1"),
        ):
            terms[name] = None if row[column] == "–" else converted(row[column], Decimal(scale))
        if row["footnote"]:
            terms["omega"] = float(row["omega_K_Pa-1"])
            dataset["source"]["footnote"] = row["footnote"]
        dataset["source"].update({
            "kind": "published model parameters",
            "equations": "Eqs. (1)–(2); Eqs. (3)–(5) for magnetic contribution where used",
            "parameters_si": {"V0": v0, **terms},
            "parameter_units": {"V0": "m^3/mol", "a": "K^-1", "b": "K^-2", "c": "K^-3",
                                "d": "K", "omega": "K/Pa"},
        })
        yield path_for(system, dataset, "atmospheric-table-1"), dataset

    pressure = "Lu2005-pressure-tables-1-2.csv"
    for row in read_rows(pressure):
        system, structure = row["system"], row["structure"]
        v0 = float(row["V0_m3_mol"])
        table = int(row["table"])
        dataset = record(
            "pressure", system, structure, "VOLUME_MODEL_V0",
            {"P": 100000, "T": UNREPORTED}, [[[v0]]],
            f"Table {table}, {structure}", table + 3, pressure,
            "Published equation-of-state parameters, with the exact temperature expressions in "
            "source.parameters_si. P=1 bar is the model reference pressure; T=-1 is an archive "
            "index, not the temperature of an observation. Disabled because these are fitted "
            "parameters and the current pycalphad pressure model is incomplete.",
        )
        dataset["source"].update({
            "kind": "published model parameters",
            "equations": "Section 4; Eqs. (2), (9)–(12), (19)–(20)",
            "parameters_si": {"V0": v0, "VA": row["VA_1"], "VC": row["VC_m3_mol"],
                              "VK": row["VK_Pa-1"]},
            "parameter_units": {"V0": "m^3/mol", "VA": "1", "VC": "m^3/mol", "VK": "Pa^-1"},
        })
        yield path_for(system, dataset, f"pressure-table-{table}"), dataset


def text_values():
    raw = "Lu2005-atmospheric-text.csv"
    for row in read_rows(raw):
        system, structure = row["system"], row["structure"]
        if row["property"] == "density":
            output = "DENSITY"
            factor = Decimal(1000 if row["units"] == "g/cm^3" else 1)
        else:
            output = "LATTICE_PARAMETER_A_NM"
            factor = Decimal("0.1")  # Å to nm.
        dataset = record(
            "atmospheric", system, structure, output,
            {"P": 101325, "T": int(row["T_K"]) if row["T_K"] else UNREPORTED},
            [[[converted(row["value"], factor)]]], f"§4, text row {row['row']}",
            int(row["printed_page"]) - 67, raw,
            f"{row['context']}. Secondary source record for comparison. "
            "Pressure is nominal atmospheric pressure. T=-1 indicates no numeric temperature. "
            "The solver describes the archive layout only.",
        )
        dataset["source"].update({
            "kind": row["kind"],
            "cited_reference_number": int(row["source_reference"]) if row["source_reference"] else None,
            "units": PROPERTIES[output][0],
            "reported_uncertainty": converted(row["uncertainty"], factor) if row["uncertainty"] else None,
        })
        yield path_for(system, dataset, f"atmospheric-text-{row['row']}"), dataset


def interpolate(pixel, start, end, low, high):
    return low + (Decimal(pixel) - start) * (high - low) / (end - start)


def figure_values():
    raw = "Lu2005-figure-markers.csv"
    panels = {row["panel"]: row for row in read_rows("Lu2005-figure-axes.csv")}
    for series in read_rows(raw):
        panel = panels[series["panel"]]
        paper, system = panel["paper"], panel["system"]
        page, output = int(panel["pdf_page"]), panel["output"]
        axes = [Decimal(panel[key]) for key in
                ("x0_px", "x1_px", "x0", "x1", "y0_px", "y1_px", "y0", "y1")]
        pixels = [point.split(":") for point in series["pixels"].split()]
        x = [interpolate(px, *axes[:4]) for px, _ in pixels]
        y = [interpolate(py, *axes[4:]) for _, py in pixels]
        locator = f"Fig. {panel['figure']}, {series['label']}"
        if output == "ZPF":
            temperatures = [round(float(t), 1) for t in y]
            phases = sorted(PHASES[name] for name in series["structure"].split("/"))
            # Pure Fe has no independent composition coordinates.
            dataset = {
                "disabled": True, "components": ["FE"], "phases": phases, "output": "ZPF",
                "conditions": {"P": [round(float(p * Decimal("1e9")), -7) for p in x], "T": temperatures},
                "broadcast_conditions": False,
                "values": [[[phase, [], []] for phase in phases] for _ in x],
                "reference": f"Lu, Selleby and Sundman (2005), {locator}", "bibtex": PAPERS[paper][0],
                "comments": "Paired P/T markers for the labelled pure-Fe boundary. Secondary "
                "comparison only: the required pressure-dependent Gibbs-energy model is unavailable.",
                "source": {"doi": "10.1016/j.calphad.2005.04.001",
                           "snapshot_sha256": PAPERS[paper][2], "printed_page": page + 48,
                           "pdf_page": page, "locator": locator, "raw_file": f"source-data/{raw}",
                           "audit": AUDIT, "units": {"P": "Pa", "T": "K"}},
            }
        else:
            if panel["x_quantity"] == "P_GPa":
                conditions = {"P": [round(float(p * Decimal("1e9")), -7) for p in x],
                              "T": int(series["fixed_condition"])}
            else:
                conditions = {"P": int(series["fixed_condition"]),
                              "T": [round(float(t), 1) for t in x]}
            units, scale, property_name = PROPERTIES[output]
            values = [float(round(val, int(panel["y_decimal_places"])) * scale) for val in y]
            shaped_values = [[[val]] for val in values] if panel["x_quantity"] == "P_GPa" else [
                [[val] for val in values]
            ]
            dataset = record(
                paper, system, series["structure"], output, conditions, shaped_values,
                locator, page, raw,
                f"Digitized {property_name} ({units}). {series['note']} Disabled secondary "
                "comparison; ESPEI cannot use this property in the present fitting workflow. "
                "The solver supplies only the archive array layout.",
            )
            dataset["source"]["units"] = units
            if series["X_ZR_at_pct"]:
                zr_fraction = converted(series["X_ZR_at_pct"], Decimal("0.01"))
                dataset["solver"].update({
                    "sublattice_site_ratios": [1],
                    "sublattice_configurations": [[["HF", "ZR"]]],
                    "sublattice_occupancies": [[[round(1 - zr_fraction, 3), zr_fraction]]],
                })
                dataset["source"]["composition_basis"] = "Zr atomic percent quoted in §4 divided by 100."
        dataset["source"].update({
            "kind": series["kind"],
            "cited_reference_number": int(series["ref"]) if series["ref"] else None,
            "panel": series["panel"],
            "series": series["id"],
            "calibration": "source-data/Lu2005-figure-axes.csv",
        })
        folder = "zpf" if output == "ZPF" else "volume"
        yield path_for(system, dataset, f"{paper}-{series['panel']}-{series['id']}", folder=folder), dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    seen = set()
    for records in (coefficients(), text_values(), figure_values()):
        for path, dataset in records:
            target = args.datasets_dir / path
            if target in seen:
                raise ValueError(f"Duplicate record path: {target}")
            seen.add(target)
            contents = json.dumps(dataset, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
            if target.exists():
                if target.read_text(encoding="utf-8") != contents:
                    raise SystemExit(f"Record differs: {target}")
            elif args.check:
                raise SystemExit(f"Missing record: {target}")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(contents, encoding="utf-8")
    print(f"{len(seen)} Lu et al. records {'checked' if args.check else 'written or matched'}")


if __name__ == "__main__":
    main()
