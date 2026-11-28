"""Generate or check the comparison-only Drowart datasets from the source CSVs."""

import argparse
import csv
from decimal import Decimal
import json
import math
from pathlib import Path
from statistics import mean

from pycalphad import variables as v


ROOT = Path(__file__).resolve().parent.parent
DESTINATION = ROOT / "datasets/1-unary/C/non-equilibrium-thermochemical"
CLUSTERS = ("C2", "C3", "C4", "C5")
CALIBRATION = {
    "x_px": [84.5, 728.0], "inverse_T_times_1e4": [3.6, 5.6],
    "y_px": [45.5, 957.8], "log10_ordinate": [-5, -12],
}
RESPONSE_FACTORS = {"C2": 2.30, "C3": 3.66, "C4": 4.96, "C5": 6.30}
# Printed C(g) reference line, not experimental points. Same raster as the markers.
ATOMIC_LINE_PIXELS = (
    (100, 104), (150, 180.5), (250, 332), (375, 522),
    (525, 749), (650, 938.5), (700, 1012.5),
)


def read_rows(name):
    with (ROOT / "source-data" / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def dataset(species, output, temperatures, values, comments, **metadata):
    phase = "GAS" if species == "C" else f"GAS_{species}_DROWART1959"
    return {
        "disabled": True,
        "components": [species],
        "phases": [phase],
        "solver": {
            "mode": "manual",
            "sublattice_site_ratios": [1],
            "sublattice_configurations": [[species]],
        },
        "conditions": {"P": 101325, "T": temperatures},
        "output": output,
        "values": [[[value] for value in values]],
        "reference": "Drowart et al. (1959)",
        "bibtex": "Drowart1959",
        "author": "OpenAI assistant (transcription and digitization)",
        **metadata,
        "comments": comments + " P is nominal only. See source-data/Drowart1959-carbon-vapor.md.",
    }


def joules(value):
    return float(Decimal(value) * 4184)


def formation_data(species, rows):
    by_estimate = {}
    for method in ("second_law", "third_law"):
        for row in rows:
            if row["species"] != species or row.get(f"{method}_relation", "=") != "=":
                continue
            value = row[f"{method}_kcal_per_mol"]
            uncertainty = row[f"{method}_plus_minus_kcal_per_mol"]
            # The second-law estimate is repeated across alternative third-law
            # rows for C4 and C5, not independently measured each time.
            by_estimate.setdefault((method, value, uncertainty), []).append(int(row["printed_row"]))
    estimates = [{
        "method": method,
        "printed_rows": row_ids,
        "original_kcal_per_mol_formula": value,
        "original_plus_minus_kcal_per_mol_formula": uncertainty,
        "reported_plus_minus_J_per_mol_formula": joules(uncertainty),
    } for (method, value, uncertainty), row_ids in by_estimate.items()]
    return dataset(
        species, "HM_FORM", [0] * len(estimates),
        [joules(row["original_kcal_per_mol_formula"]) for row in estimates],
        "Table I: derived 0 K sublimation enthalpies from graphite to neutral clusters. "
        "Methods and alternative third-law values are correlated, not replicate measurements. "
        "Converted with 4184 J/kcal without division by the number of C atoms. "
        "The phase and whole-formula constituent are placeholders, not LC-steels GAS models.",
        basis=f"J per mole of {species} molecules",
        source_rows=estimates,
    )


def linear(value, domain, target):
    return target[0] + (value - domain[0]) * (target[1] - target[0]) / (domain[1] - domain[0])


def marker_data(species, rows):
    points = [(float(row["x_px"]), float(row["y_px"])) for row in rows if row["species"] == species]
    x = [linear(px, CALIBRATION["x_px"], CALIBRATION["inverse_T_times_1e4"]) for px, _ in points]
    y = [linear(py, CALIBRATION["y_px"], CALIBRATION["log10_ordinate"]) for _, py in points]
    return dataset(
        species, "FIG1_LOG10_ORDINATE", [round(10000 / value) for value in x],
        [round(value, 2) for value in y],
        "Selected identifiable 17 eV Fig. 1 marker centers. The output is a local comparison "
        "label for positions on the printed log scale, not an absolute partial pressure, "
        "a pressure ratio, or a direct intensity ratio. No fitted-line points were digitized.",
        plotted_quantity="base-10 logarithmic ordinate of Figure 1",
        electron_energy_eV=17,
        original_pixel_centers=points,
        axis_calibration=CALIBRATION,
    )


def reaction_data(species, markers):
    """Convert relative neutral partial pressures to reaction Gibbs energies."""
    xs, ys = zip(*ATOMIC_LINE_PIXELS)
    x_bar, y_bar = mean(xs), mean(ys)
    slope = sum((x - x_bar) * (y - y_bar) for x, y in ATOMIC_LINE_PIXELS) / sum(
        (x - x_bar) ** 2 for x in xs
    )
    y_per_decade = (
        (CALIBRATION["y_px"][1] - CALIBRATION["y_px"][0])
        / (CALIBRATION["log10_ordinate"][0] - CALIBRATION["log10_ordinate"][1])
    )
    temperatures = markers["conditions"]["T"]
    response = RESPONSE_FACTORS[species]
    r = float(v.R)
    energies, ion_ratios, pressure_ratios = [], [], []
    for temperature, (x, y) in zip(temperatures, markers["original_pixel_centers"]):
        if not xs[0] <= x <= xs[-1]:
            raise ValueError(f"{species}: marker lies outside the sampled atomic reference line")
        y_atomic = y_bar + slope * (x - x_bar)
        log_ion_ratio = (y_atomic - y) / y_per_decade
        log_pressure_ratio = log_ion_ratio - math.log10(response)
        ion_ratios.append(round(log_ion_ratio, 4))
        pressure_ratios.append(round(log_pressure_ratio, 4))
        energies.append(round(-r * temperature * math.log(10) * log_pressure_ratio, -2))
    return dataset(
        species, "DG_REACTION", temperatures, energies,
        "Derived standard reaction Gibbs energy, not an absolute formation Gibbs energy "
        "or an atomic-carbon fit target. Assumes that the log ordinate offset from the "
        "printed C(g) line is the log ion intensity ratio. Divides by the paper's response "
        "factor and uses ideal neutral vapor in equilibrium with pure graphite. "
        "Correlated with both the Fig. 1 markers and Table I enthalpies.",
        basis="J per mole of reaction as written",
        reaction_stoichiometry={
            "C(g)": -1, "C(graphite)": 1 - int(species[1:]), f"{species}(g)": 1,
        },
        source_marker_dataset=f"C-FIG1_LOG10_ORDINATE-{species}-Drowart1959.json",
        atomic_reference_line_pixel_centers=ATOMIC_LINE_PIXELS,
        ion_to_partial_pressure_ratio_divisor=response,
        log10_ion_intensity_ratio=ion_ratios,
        log10_neutral_partial_pressure_ratio=pressure_ratios,
        gas_constant_J_per_mol_K=r,
    )


def records():
    yield DESTINATION / "GAS/HM_FORM/C-HM_FORM-GAS-Drowart1959-adopted-0K.json", dataset(
        "C", "HM_FORM", 0, [joules("169.58")],
        "Pages 1131–1132: adopted graphite-to-C(g) 0 K atomization standard from earlier "
        "work. This value was held fixed to analyze the relative cluster signals; it is "
        "not a new Drowart measurement or an independent Gibbs-reference target.",
        basis="J per mole of C atoms",
        original_kcal_per_gram_atom=169.58,
    )
    table = read_rows("Drowart1959-table-I.csv")
    markers = read_rows("Drowart1959-fig1-markers.csv")
    for species in CLUSTERS:
        marker = marker_data(species, markers)
        for record in (formation_data(species, table), marker, reaction_data(species, marker)):
            yield DESTINATION / f"Drowart1959/C-{record['output']}-{species}-Drowart1959.json", record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    for path, record in records():
        text = json.dumps(record, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                parser.exit(1, f"Dataset does not match source: {path.relative_to(ROOT)}\n")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
