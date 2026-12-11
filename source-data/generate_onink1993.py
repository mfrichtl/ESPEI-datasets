"""Archive Onink et al.'s resolved neutron-diffraction markers and volumes."""

import argparse
import json
from itertools import chain, pairwise
from pathlib import Path


HERE = Path(__file__).resolve().parent
RAW = "Onink1993-fe-c-lattice.json"
AUDIT = "source-data/Onink1993-lattice-volume.md"
UNARY = Path("1-unary/Fe/volume")
BINARY = Path("2-binary/C-Fe/volume")
AVOGADRO = 6.02214076e23


def interpolate(x, x0, x1, y0, y1):
    return y0 + (x - x0) * (y1 - y0) / (x1 - x0)


def calibrated_coordinate(pixel, transverse, axis_pixels, ticks):
    calibrated_ticks = [
        (interpolate(transverse, *axis_pixels, pos0, pos1), value)
        for value, pos0, pos1 in ticks
    ]
    if calibrated_ticks[0][0] > calibrated_ticks[-1][0]:
        calibrated_ticks.reverse()
    intervals = list(pairwise(calibrated_ticks))
    # Endpoint markers can sit outside the outer labeled tick by a few pixels.
    for (start, value0), (end, value1) in intervals:
        if pixel <= end:
            return interpolate(pixel, start, end, value0, value1)
    (start, value0), (end, value1) = intervals[-1]
    return interpolate(pixel, start, end, value0, value1)


def figure_points(panel, markers):
    for x, y in markers:
        temperature = calibrated_coordinate(
            x, y, panel["temperature_axis_y_top_bottom"], panel["temperature_ticks_K_top_bottom"],
        )
        lattice = calibrated_coordinate(
            y, x, panel["lattice_axis_x_left_right"], panel["lattice_ticks_nm_left_right"],
        )
        yield round(temperature), round(lattice, 5)


def record(raw, figure, specimen, phase, output, units, markers, values, comments, *, disabled=True, **metadata):
    panel = raw["digitization"][f"figure_{figure}"]
    temperatures, lattice = zip(*figure_points(panel, markers), strict=True)
    page = panel["printed_page"]
    locator = f"Figure {figure}, {specimen}"
    assays = raw["table_1"]
    return {
        "disabled": disabled,
        "components": ["C", "FE"],
        "phases": [phase],
        "output": output,
        "conditions": {"T": temperatures, "P": 0.003},
        "reference": f"Onink et al. (1993), {locator}, p. {page}",
        "bibtex": "Onink1993",
        "comments": comments,
        "source": {
            "doi": raw["doi"],
            "snapshot_sha256": raw["snapshot_sha256"],
            "printed_page": page,
            "pdf_page": page - 1010,
            "locator": locator,
            "units": units,
            "audit": AUDIT,
            "raw_file": f"source-data/{RAW}",
            "specimen": specimen,
            "bulk_mass_percent_as_printed": dict(zip(
                assays["columns_mass_percent"], assays["specimen_rows_as_printed"][specimen], strict=True,
            )),
            "bulk_C_uncertainty_mass_percent": assays["C_uncertainty_mass_percent"],
            "pressure_convention": "Typical reported furnace vacuum 3e-8 bar = 0.003 Pa; no pointwise pressure or correction.",
            "marker_pixel_xy": markers,
            "lattice_nm_digitized": lattice,
            "uncertainty": "Reported typical dispersion among reflections: 0.00005 nm (range 0.00001–0.0002 nm); "
            "no table of pointwise uncertainties. Temperature along specimen within 2–3 K.",
            "shared_evidence": "A lattice marker and its matching volume conversion represent one measurement.",
            **metadata,
        },
        "values": [[[value] for value in values]],
    }


def fcc_subset(raw, specimen, subset, markers, comment):
    panel = raw["digitization"]["figure_2"]
    _, lattice = zip(*figure_points(panel, markers), strict=True)
    atom_percent, atoms_per_100_fe, interval, _, _ = raw["table_2"]["specimen_rows"][specimen]
    known_composition = subset == "single-phase"
    x_c = atom_percent / 100 if known_composition else -1
    phase = "FCC_A1"
    mass_metadata = {
        "Table_2_bulk_C_atom_percent": atom_percent,
        "Table_2_bulk_C_atoms_per_100_Fe": atoms_per_100_fe,
        "Table_2_single_phase_fit_range_K": interval,
        "phase_assignment": comment,
    }
    filename = f"{phase}-Onink1993-fig-2-{specimen}-{subset}.json"
    raw_record = record(
        raw, 2, specimen, phase, "LATTICE_PARAMETER_A_NM", "nm", markers, lattice,
        "Disabled lattice representation of the paired volume series.", **mass_metadata,
    )
    raw_record["conditions"]["X_C"] = [x_c]
    yield BINARY / f"C-FE-LATTICE_PARAMETER_A_NM-{filename}", raw_record

    atom_factor = 1 - x_c if known_composition else 1
    volumes = [atom_factor * AVOGADRO * (a * 1e-9)**3 / 4 for a in lattice]
    if known_composition:
        volume = record(
            raw, 2, specimen, phase, "VM", "m^3/mol atoms", markers, volumes,
            "Opt-in ESPEI StepLogVA with positive seeded FCC V0. Bulk Table 2 atom fraction represents "
            "single-phase FCC on a binary Fe–C projection; the matched lattice rows reuse the same markers.",
            disabled=False, conversion="VM = (1-X_C)*N_A*(a_nm*1e-9)^3/4; four Fe sites per FCC cell.",
            X_C_binary_projection=x_c, **mass_metadata,
        )
        y_c = x_c / (1 - x_c)
        volume["components"].append("VA")
        volume["solver"] = {
            "mode": "manual",
            "sublattice_site_ratios": [1, 1],
            "sublattice_configurations": [["FE", ["C", "VA"]]],
            "sublattice_occupancies": [[1, [y_c, 1 - y_c]]],
        }
        yield BINARY / f"C-FE-VM-{filename}", volume
    else:
        volume = record(
            raw, 2, specimen, phase, "VOLUME_PER_MOL_METAL_SITES", "m^3/mol metal sites", markers, volumes,
            "Disabled comparison. X_C=-1 is an archive index; no local FCC composition assigned.",
            conversion="V_sites = N_A*(a_nm*1e-9)^3/4; four Fe sites per FCC cell.", **mass_metadata,
        )
        volume["conditions"]["X_C"] = [-1]
        yield BINARY / f"C-FE-VOLUME_PER_MOL_METAL_SITES-{filename}", volume


def fcc_records(raw):
    panel = raw["digitization"]["figure_2"]
    for specimen, markers in panel["markers"].items():
        low, _ = raw["table_2"]["specimen_rows"][specimen][2]
        subsets = {
            "single-phase": [],
            "below-fit-range": [],
            "lower-boundary": [],
            "high-end-discrepancy": [],
        }
        for marker, (t, _) in zip(markers, figure_points(panel, markers), strict=True):
            if t < low - 3:
                subsets["below-fit-range"].append(marker)
            elif t <= low + 3:
                subsets["lower-boundary"].append(marker)
            elif t > 1255:
                subsets["high-end-discrepancy"].append(marker)
            else:
                subsets["single-phase"].append(marker)
        comments = {
            "single-phase": "Single-phase FCC above the Table 2 lower fit boundary. "
            "Digitized upper readings within 2 K of the 1253 K observed maximum are retained.",
            "below-fit-range": "Below the Table 2 single-phase interval; austenite enrichment was not equilibrated.",
            "lower-boundary": "Within 3 K of the Table 2 lower boundary; single-phase assignment is unresolved.",
            "high-end-discrepancy": "The isolated high-end marker exceeds the reported measurement range after digitization.",
        }
        for subset, rows in subsets.items():
            if rows:
                yield from fcc_subset(raw, specimen, subset, rows, comments[subset])


def bcc_records(raw):
    panel = raw["digitization"]["figure_6"]
    for specimen, markers in panel["markers"].items():
        folder, prefix = (UNARY, "FE") if specimen == "Fe" else (BINARY, "C-FE")
        _, lattice = zip(*figure_points(panel, markers), strict=True)
        extras = {}
        if specimen == "Fe":
            extras["visible_error_bar_y_top_bottom"] = panel["Fe_visible_error_bar_y_top_bottom"]
        else:
            extras["excluded_from_equation_3"] = True
        for output, units, values, comment in (
            ("LATTICE_PARAMETER_A_NM", "nm", lattice, "Disabled lattice representation of the paired metal-site volume series."),
            ("VOLUME_PER_MOL_METAL_SITES", "m^3/mol metal sites", [AVOGADRO * (a * 1e-9)**3 / 2 for a in lattice],
             "Disabled comparison. Geometric volume N_A*(a_nm*1e-9)^3/2; two Fe sites per BCC cell."),
        ):
            data = record(
                raw, 6, specimen, "BCC_A2", output, units, markers, values,
                f"{comment} Local ferrite carbon was not measured.",
                phase_assignment="Alpha ferrite; neither a delta-ferrite observation nor a dissolved-carbon determination.",
                **extras,
            )
            if specimen == "Fe":
                data["components"] = ["FE"]
                data["conditions"]["X_FE"] = [-1]
                data["comments"] += " X_FE=-1 indexes the near-pure specimen with unmeasured phase composition."
            else:
                data["conditions"]["X_C"] = [-1]
                data["comments"] += " X_C=-1 indexes the unknown phase composition."
            yield folder / f"{prefix}-{output}-BCC_A2-Onink1993-fig-6-{specimen}.json", data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = json.loads((HERE / RAW).read_text(encoding="utf-8"))
    for relative, dataset in chain(fcc_records(raw), bcc_records(raw)):
        path = args.datasets / relative
        text = json.dumps(dataset, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                parser.error(f"missing or different: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
