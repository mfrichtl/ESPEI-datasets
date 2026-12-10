"""Replay checked Fe–C transcriptions of Schneider and Inden (2007)."""

import argparse
import csv
import json
from decimal import Decimal
from pathlib import Path


HERE = Path(__file__).resolve().parent
ARCHIVE = Path("2-binary/C-Fe")
AUDIT = "source-data/Schneider2007-carbides.md"
CARBIDES = ["CEMENTITE_D011", "M5C2"]
LAYER_SYSTEM = ["BCC_A2", *CARBIDES, "GRAPHITE_A9"]
UNKNOWN = -1
CARBURIZATION_K = 773.15

# Embedded image indices from pdfimages -j; x=0, x at t_max, y=0, y at z_max.
FIGURES = {
    1: (3, 3, 93, 649, 362, 13, 100, 0.25),
    3: (3, 5, 79, 628, 407, 39, 300, 1.0),
    5: (4, 7, 106, 602, 361, 10, 80, 0.025),
    7: (4, 9, 97, 653, 361, 10, 80, 0.04),
}


def rows(table):
    with (HERE / f"Schneider2007-{table}.csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def convert(as_printed, factor):
    return float(Decimal(as_printed) * Decimal(factor))


def record(output, phases, values, temperature, units, page, locator, kind, *,
           x_c=UNKNOWN, comments, **source):
    dataset = {
        "disabled": True,
        "components": ["C", "FE"],
        "phases": phases,
        "output": output,
        "conditions": {"P": UNKNOWN, "T": temperature},
        "reference": f"Schneider and Inden (2007), {locator}",
        "bibtex": "SchneiderInden2007",
        "comments": comments + " P=-1 indexes unreported pressure.",
        "source": {
            "doi": "10.1016/j.calphad.2006.07.008",
            "snapshot_sha256": "cf8335e32ca9d5678ae9e108de407882345332e202a0a835d168081e45882ba9",
            "printed_page": 140 + page,
            "pdf_page": page,
            "locator": locator,
            "kind": kind,
            "units": units,
            "audit": AUDIT,
            **source,
        },
    }
    if phases == ["CEMENTITE_D011"]:
        dataset["solver"] = {
            "mode": "manual",
            "sublattice_site_ratios": [3, 1],
            "sublattice_configurations": [["FE", "C"]],
        }
    else:
        dataset["conditions"]["X_C"] = [x_c]
        if x_c == UNKNOWN:
            dataset["comments"] += " X_C=-1 is a shape index; no homogeneous phase composition is assigned."
    dataset["values"] = values
    return dataset


def file_for(dataset, suffix, folder="kinetics"):
    phases = "-".join(dataset["phases"])
    return ARCHIVE / folder / f"C-FE-{dataset['output']}-{phases}-Schneider2007-{suffix}.json"


def table_records():
    for row in rows("table-3"):
        phase = row["phase"]
        x_c = {"Fe3C": 1 / 4, "Fe5C2": 2 / 7}[row["formula"]]
        for output, field, factor, unit, temperature, kind, note in (
            ("VM", "VM_cm3_mol_atoms", "1e-6", "m^3/mol atoms", UNKNOWN,
             "crystallographic calculation from handbook data",
             "Table 3 footnote a credits Pearson [32]; no volume temperature or pressure is reported. "
             "T=-1 indexes an unknown temperature. Disabled secondary volume evidence."),
            ("CARBON_SELF_DIFFUSIVITY", "D_C_star_cm2_s", "1e-4", "m^2/s", CARBURIZATION_K,
             "derived kinetic result", "Derived from growth slopes using Eqs. (5) and (6); "
             "not a tracer measurement. Disabled kinetic evidence."),
            ("PARABOLIC_GAIN_SLOPE", "dk_p_dln_a_C_g2_cm-4_s-1", "1e2", "kg^2/(m^4 s)",
             CARBURIZATION_K, "author regression of kinetic observations",
             "Slope with respect to ln of graphite-referenced gas activity. "
             "Derived from the Table 2 growth series, not an independent experiment. Disabled."),
        ):
            dataset = record(
                output, [phase], [[[convert(row[field], factor)]]], temperature, unit, 6,
                f"Table 3, {row['formula']}", kind, x_c=x_c, comments=note,
                raw_file="source-data/Schneider2007-table-3.csv", as_printed=row,
                composition_basis="nominal stoichiometry",
            )
            folder = "volume" if output == "VM" else "kinetics"
            yield file_for(dataset, "table-3", folder), dataset

    growth = rows("table-2")
    dataset = record(
        "PARABOLIC_MASS_GAIN_CONSTANT", LAYER_SYSTEM,
        [[[convert(row["k_p_g2_cm-4_s-1"], "1e2")] for row in growth]],
        [CARBURIZATION_K] * len(growth), "kg^2/(m^4 s)", 2, "Table 2",
        "derived growth constant from thermogravimetric observations",
        comments="Different runs may share the same gas activity. See row-level XRD and "
        "conditions; phase names list the study scope, not an assemblage per run. Disabled kinetics.",
        values_axis="sample order, not a temperature series",
        activity_reference="graphite",
        raw_file="source-data/Schneider2007-table-2.csv",
        sample_assays="source-data/Schneider2007-table-1.csv",
        runs=growth,
    )
    yield file_for(dataset, "table-2"), dataset


def trace_records():
    for row in rows("traces"):
        figure = int(row["figure"])
        page, image, x0, x1, y0, y1, t_max, z_max = FIGURES[figure]
        assert int(row["image_index"]) == image
        activity, sulfur = row["a_C"], row["H2S_ppm"]
        squared = figure in {5, 7}
        scale = 1e-4 if squared else 1e-2
        x_y = [tuple(map(int, point.split(":"))) for point in row["pixel_centers_x_y"].split()]
        elapsed = [round((x - x0) * t_max * 3600 / (x1 - x0)) for x, _ in x_y]
        values = [[float(f"{(y0 - y) * z_max * scale / (y0 - y1):.6g}")] for _, y in x_y]
        phases = LAYER_SYSTEM if figure in {3, 7} else [
            "BCC_A2", "CEMENTITE_D011", "GRAPHITE_A9",
        ]
        dataset = record(
            "SQUARED_MASS_GAIN_PER_AREA" if squared else "MASS_GAIN_PER_AREA",
            phases, [values], [CARBURIZATION_K] * len(values),
            "kg^2/m^4" if squared else "kg/m^2", page,
            f"Fig. {figure}, a_C={activity}, H2S={sulfur} ppm",
            "digitized displayed kinetic trace" if squared else "digitized kinetic trace replotted from ref. [21]",
            comments="Samples along the displayed trace, not raw time-series acquisition points. "
            "Detected phases and deposit contributions are not resolved pointwise. Disabled.",
            values_axis="elapsed time in source.elapsed_s, not temperature",
            elapsed_s=elapsed,
            activity_reference="graphite",
            a_C=float(activity),
            H2S_ppm=float(sulfur),
            possible_table_2_sample=int(row["table_2_sample"]) if row["table_2_sample"] else None,
            raw_file="source-data/Schneider2007-traces.csv",
            image_index=image,
        )
        name = f"fig-{figure}-a{activity}-h2s{sulfur.replace('.', 'p')}"
        yield file_for(dataset, name), dataset


def comparison_records():
    # The older diffusivities are reported in the introduction and reused in Fig. 11.
    older = record(
        "CARBON_SELF_DIFFUSIVITY", [CARBIDES[0]], [[[1.27e-14], [2e-19]]],
        [1138.15, 723.15], "m^2/s", 1, "Introduction, refs. [7–10]; reused in Fig. 11",
        "secondary literature comparison",
        comments="The first value is Schneider and Inden's conversion of Hillert and Sharp's "
        "activity diffusion coefficient; the second is the approximate range quoted for "
        "the Simkovich group. Disabled shared literature data.",
        as_printed={
            "Hillert_Sharp": {"D_C_star_cm2_s": 1.27e-10, "activity_coefficient_g_cm_s": 5e-11},
            "Simkovich_group": {"approximate_D_C_star_cm2_s": 2e-15},
        },
    )
    yield file_for(older, "literature-comparisons"), older

    arrhenius = record(
        "CARBON_DIFFUSION_ARRHENIUS_Q", [CARBIDES[0]], [[[172800]]],
        UNKNOWN, "J/mol", 7, "Eq. (8), discussion pp. 146–147",
        "published Arrhenius reduction",
        comments="T=-1 indexes a model coefficient, not an evaluation condition. "
        "Fit through related Table 3 and literature evidence. Disabled model comparison.",
        prefactor_m2_s=1.8e-6,
        alternate_two_point_Q_J_mol=146600,
        two_point_prefactor=None,
    )
    yield file_for(arrhenius, "eq-8"), arrhenius

    for phases, a_c, page, locator, kind, suffix in (
        (["BCC_A2", CARBIDES[0]], 3.4, 5, "Fig. 9, equilibrium diamond",
         "equilibrium comparison shown on a growth plot", "fig-9-reference"),
        (CARBIDES, 150, 6, "Sec. 4 and Figs. 9–10, estimated onset",
         "rounded kinetic onset and model interface activity", "onset"),
    ):
        activity = record(
            "CARBIDE_GAS_C_ACTIVITY", phases, [[[a_c]]], CARBURIZATION_K,
            "1", page, locator, kind,
            comments="Graphite-referenced gas carbon activity. This comparison is outside "
            "the equilibrium fitting scope; it does not supply two-phase compositions.",
            activity_reference="graphite",
        )
        yield file_for(activity, suffix), activity


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    expected = {}
    for path, dataset in (*table_records(), *trace_records(), *comparison_records()):
        assert path not in expected
        expected[path] = json.dumps(dataset, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if args.check:
        found = {path.relative_to(args.datasets) for path in args.datasets.rglob("*-Schneider2007-*.json")}
        differences = set(expected) ^ found
        differences.update(path for path in found & expected.keys()
                           if (args.datasets / path).read_text(encoding="utf-8") != expected[path])
        if differences:
            parser.exit(1, "\n".join(map(str, sorted(differences))) + "\n")
    else:
        for path, contents in expected.items():
            destination = args.datasets / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(contents, encoding="utf-8")
    print(f"{len(expected)} Schneider and Inden records {'checked' if args.check else 'written'}")


if __name__ == "__main__":
    main()
