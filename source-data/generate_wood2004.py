"""Archive Wood et al.'s cementite diffraction observations and reductions."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
FIGURES = "Wood2004-fe3c-figures.json"
STRUCTURE = "Wood2004-fe3c-structure.csv"
AUDIT = "source-data/Wood2004-cementite-volume.md"
PHASE = "CEMENTITE_D011"
AVOGADRO = 6.02214076e23


def ordinate(panel, pixel_y):
    y0, y1 = panel["ordinate_ticks_y_px"]
    value0, value1 = panel["ordinate_tick_values"]
    return value0 + (pixel_y - y0) * (value1 - value0) / (y1 - y0)


def atom_volume(cell_volume):
    return AVOGADRO * cell_volume * 1e-30 / 16


def record(raw, output, temperatures, values, locator, units, comments,
           *, disabled=True, raw_file=FIGURES, **source):
    return {
        "disabled": disabled,
        "components": ["C", "FE"],
        "phases": [PHASE],
        "output": output,
        "conditions": {"P": raw["he_exchange_gas_pressure_mbar"] * 100, "T": temperatures},
        "reference": f"Wood et al. (2004), {locator}",
        "bibtex": "Wood2004Cementite",
        "comments": comments,
        "source": {
            "doi": raw["doi"],
            "snapshot_sha256": raw["snapshot_sha256"],
            "locator": locator,
            "units": units,
            "audit": AUDIT,
            "raw_file": f"source-data/{raw_file}",
            "shared_evidence": "One HRPD heating series on the pooled Fe3C specimen.",
            "pressure_convention": "30 mbar helium exchange gas; no correction to 1 atm.",
            "composition_basis": "Nominal stoichiometric Fe3C, Pnma, Z=4.",
            **source,
        },
        "solver": {
            "mode": "manual",
            "sublattice_site_ratios": [3, 1],
            "sublattice_configurations": [["FE", "C"]],
        },
        "values": [[[value] for value in values]],
    }


def records(raw, structure):
    temperatures = raw["temperature_K"]
    panels = raw["digitization"]
    figure_page = {"printed_page": 85, "pdf_page": 4}
    digitized = {
        "method": "Digitized markers, backscattering CAILS (Pawley) refinement.",
        "temperature_control_K": 0.1,
    }
    for axis in "abc":
        panel = panels[f"figure_2{axis}"]
        centers = [round(ordinate(panel, point[1]) / 10, 6) for point in panel["markers"]]
        caps = [
            [None if y is None else round(ordinate(panel, y) / 10, 6) for y in point[2:]]
            for point in panel["markers"]
        ]
        output = f"LATTICE_PARAMETER_{axis.upper()}_NM"
        yield f"{output}-fig-2{axis}", record(
            raw, output, temperatures, centers, f"Figure 2, {axis} axis, p. 85", "nm",
            "Disabled: lattice lengths are unsupported observables. Volume from the same measurements is separate.",
            cap_values_nm_high_then_low=caps,
            uncertainty="The caps represent ±1 estimated standard uncertainty; null means obscured.",
            **digitized, **figure_page,
        )

    panel = panels["figure_3a"]
    volumes = [round(ordinate(panel, point[1]), 3) for point in panel["markers"]]
    volume_source = {
        **digitized, **figure_page,
        "uncertainty": "Estimated standard uncertainties are within the plotted symbols; exact values and axis covariance are unreported.",
    }
    locator = "Figure 3(a), p. 85"
    yield "CELL_VOLUME_A3-fig-3a", record(
        raw, "CELL_VOLUME_A3", temperatures, volumes, locator, "angstrom^3/unit cell",
        "Disabled: cell volumes and their matched VM conversions represent the same observations.",
        **volume_source,
    )
    for label, enabled, reason in (
        ("held-low-temperature", False, "Disabled: installed ESPEI parameter selection filters T below 298.15 K."),
        ("step-log-va", True, "Eligible for opt-in StepLogVA on a positive atom-basis V0 baseline."),
    ):
        indices = [i for i, t in enumerate(temperatures) if (t >= 298.15) == enabled]
        yield f"VM-fig-3a-{label}", record(
            raw, "VM", [temperatures[i] for i in indices], [atom_volume(volumes[i]) for i in indices],
            locator, "m^3/mol atoms", reason, disabled=not enabled, **volume_source,
            conversion="VM = V_cell(angstrom^3) * 1e-30 * N_A / 16; four Fe3C formula units per cell.",
        )

    yield "VM-cif-rietveld", record(
        raw, "VM", [float(row["T_K"]) for row in structure],
        [atom_volume(float(row["V_cell_A3"])) for row in structure],
        "supporting CIF, phase_1 blocks", "m^3/mol atoms",
        "Disabled: exact two-bank Rietveld cell volumes reduce the same patterns as the selected CAILS series.",
        raw_file=STRUCTURE, supplement_cif=raw["supplement_cif"], supplement_zip=raw["supplement_zip"],
        method="GSAS Rietveld refinement of 90-degree and backscattering banks; temperatures checked against ZIP EXP and pattern headers.",
        conversion="VM = CIF _cell_volume * 1e-30 * N_A / 16; four Fe3C formula units per cell.",
    )

    panel = panels["figure_3b"]
    intervals = list(zip(temperatures[:-1], temperatures[1:], strict=True))
    yield "VOLUMETRIC_THERMAL_EXPANSION-fig-3b", record(
        raw, "VOLUMETRIC_THERMAL_EXPANSION", [(lo + hi) / 2 for lo, hi in intervals],
        [round(ordinate(panel, point[1]), 3) * 1e-5 for point in panel["markers"]],
        "Figure 3(b), p. 85", "K^-1",
        "Disabled: the plotted symbols are numerical differences of the Figure 3(a) data; the fit line was excluded.",
        temperature_intervals_K=intervals, **figure_page,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = json.loads((HERE / FIGURES).read_text(encoding="utf-8"))
    with (HERE / STRUCTURE).open(encoding="utf-8", newline="") as stream:
        structure = list(csv.DictReader(stream))
    for name, dataset in records(raw, structure):
        output, suffix = name.split("-", 1)
        path = args.datasets / "2-binary/C-Fe/volume" / f"C-FE-{output}-{PHASE}-Wood2004-{suffix}.json"
        text = json.dumps(dataset, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                parser.error(f"missing or different: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
