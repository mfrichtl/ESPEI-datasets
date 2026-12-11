"""Archive the Esser–Müller lattice tables and dependent volume comparisons."""

import argparse
import json
from itertools import chain
from pathlib import Path


HERE = Path(__file__).resolve().parent
RAW = "Esser1933-fe-c-lattice.json"
UNARY = Path("1-unary/Fe/volume")
BINARY = Path("2-binary/C-Fe/volume")
AVOGADRO = 6.02214076e23
PHASES = {"BCC_A2": (2, [1, 3]), "FCC_A1": (4, [1, 1])}
LENGTH_SCALE = "The original labels the values Å. No historical wavelength or kX rescaling was applied."


def kelvin(temperature_c):
    return round(temperature_c + 273.15, 2)


def record(raw, table, specimen, phase, output, temperatures_c, values, units, comments, **source):
    page = raw[f"table_{table}"]["printed_page"]
    binary = table == 4
    conditions = {"T": [kelvin(t) for t in temperatures_c], "P": 101325}
    locator = f"Table {table}, {specimen}"
    dataset = {
        "disabled": True,
        "components": ["C", "FE"] if binary else ["FE", "VA"],
        "phases": [phase],
        "output": output,
        "conditions": conditions,
        "reference": f"Esser and Müller (1933), {locator}, p. {page}",
        "bibtex": "EsserMueller1933",
        "comments": f"Disabled: {comments}",
        "source": {
            "doi": raw["doi"],
            "snapshot_sha256": raw["snapshot_sha256"],
            "printed_page": page,
            "pdf_page": page - 264,
            "locator": locator,
            "specimen": specimen,
            "units": units,
            "temperature_C_as_printed": temperatures_c,
            "pressure_convention": "Evacuated camera; residual pressure unreported. 101325 Pa is a nominal index; no pressure correction.",
            "audit": "source-data/Esser1933-lattice-expansion.md",
            "raw_file": f"source-data/{RAW}",
            **source,
        },
        "values": [[[value] for value in values]],
    }
    if binary:
        conditions["X_C"] = [-1]
        dataset["source"]["composition_convention"] = (
            "X_C=-1 is an archive index for unknown FCC composition, not an evaluation condition. "
            "Table 3 lists bulk assays."
        )
    else:
        dataset["solver"] = {
            "mode": "manual",
            "sublattice_site_ratios": PHASES[phase][1],
            "sublattice_configurations": [["FE", "VA"]],
        }
        dataset["source"]["specimen_details"] = raw["near_pure_fe_specimens"][specimen]
    folder, system = (BINARY, "C-FE") if binary else (UNARY, "FE")
    return folder / f"{system}-{output}-{phase}-Esser1933-table-{table}-{specimen}.json", dataset


def lattice_records(raw, table, specimen, phase, rows, **source):
    temperatures_c, lattice = zip(*rows, strict=True)
    common = {
        "a_as_printed": lattice,
        "lattice_unit_as_printed": raw[f"table_{table}"]["lattice_unit_as_printed"],
        "length_scale": LENGTH_SCALE,
        "shared_evidence": "The lattice data and the converted volumes represent the same diffraction results.",
        **source,
    }
    yield record(
        raw, table, specimen, phase, "LATTICE_PARAMETER_A_NM", temperatures_c,
        [round(a / 10, 5) for a in lattice], "nm on the printed Å scale",
        "No native lattice-parameter fitting step.", **common,
    )
    sites, _ = PHASES[phase]
    if table == 1:
        output, basis = "VM", "m^3/mol atoms (unary approximation)"
        comments = (
            "Comparison on the printed length scale with uncertain absolute calibration. "
            "Projection treats the near-pure specimen as Fe and includes the room-temperature calibration "
            "where tabulated and the two-phase observation where reported."
        )
    else:
        output, basis = "VOLUME_PER_MOL_METAL_SITES", "m^3/mol substitutional lattice sites"
        comments = (
            "Comparison on the printed length scale. This geometric volume is per mole of metal sites; "
            "an atom-basis VM needs the FCC interstitial content, which was not measured."
        )
    yield record(
        raw, table, specimen, phase, output, temperatures_c,
        [AVOGADRO * (a * 1e-10)**3 / sites for a in lattice], basis, comments,
        conversion=f"N_A*(a_as_printed*1e-10)^3/{sites}; {sites} metal sites per conventional cell.",
        **common,
    )


def unary_records(raw):
    table = raw["table_1"]
    expansion = raw["table_2"]
    phase_blocks = {
        "BCC_A2": table["left_block_bcc"] + table["right_block_bcc"],
        "FCC_A1": table["right_block_fcc"],
    }
    for column, specimen in enumerate(table["columns"][1:], start=1):
        for phase, block in phase_blocks.items():
            rows = [(row[0], row[column]) for row in block if row[column] is not None]
            notes = [note for note in table["footnotes"] if note["specimen"] == specimen and note["phase"] == phase]
            rows.extend((note["T_C"], note["a"]) for note in notes)
            yield from lattice_records(
                raw, 1, specimen, phase, sorted(rows), table_footnotes=notes,
                two_phase_temperature_C=[880] if specimen == "probe-3" else [],
            )

            intervals = expansion["bcc_intervals" if phase == "BCC_A2" else "fcc_intervals"]
            low, high, coefficients = zip(
                *((row[0], row[1], row[column + 1]) for row in intervals if row[column + 1] is not None),
                strict=True,
            )
            yield record(
                raw, 2, specimen, phase, "MEAN_LINEAR_EXPANSION", high,
                [value * expansion["scale_per_C"] for value in coefficients], "1/K",
                "Interval-mean linear expansion derived from the lattice results; T selects the upper endpoint. "
                "This is neither an instantaneous derivative nor an independent dilatometry measurement.",
                lower_endpoint_K=[kelvin(t) for t in low],
                interval_C_as_printed=list(zip(low, high, strict=True)),
                coefficients_as_printed=coefficients,
            )


def alloy_records(raw):
    table = raw["table_4"]
    for column, specimen in enumerate(table["columns"][1:], start=1):
        cells = [(index, row[0], row[column]) for index, row in enumerate(table["rows"], start=1)
                 if row[column] is not None]
        row_numbers, temperatures, lattice = zip(*cells, strict=True)
        yield from lattice_records(
            raw, 4, specimen, "FCC_A1", zip(temperatures, lattice, strict=True),
            table_row_numbers=row_numbers,
            bulk_mass_percent_as_printed=raw["table_3"]["assays"][specimen],
            room_temperature_a_calibration_assumed=table["room_temperature_a_calibration_assumed"],
            treatment_at_720_C=table["720_C_preparation"],
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = json.loads((HERE / RAW).read_text(encoding="utf-8"))
    for relative, dataset in chain(unary_records(raw), alloy_records(raw)):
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
