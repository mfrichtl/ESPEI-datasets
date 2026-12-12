"""Replay neutral atomic Al spectroscopy and evaluated gas references."""

import argparse
import csv
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SYSTEM = Path("1-unary/Al")
NOTE = "source-data/Al-gas-spectroscopy-and-thermochemistry.md"
BASIS = "per mole of Al atoms"
ASD_QUERY = (
    "https://physics.nist.gov/cgi-bin/ASD/energy1.pl?spectrum=Al+I&units=0"
    "&format=2&output=0&page_size=15&multiplet_ordered=0&conf_out=on"
    "&term_out=on&level_out=on&j_out=on&unc_out=1&biblio=on"
)
HANDBOOK = {
    "reference": "NIST Handbook, Energy Levels of Neutral Aluminum (Al I)",
    "bibtex": "NISTHandbook_AlI",
    "source_url": "https://physics.nist.gov/PhysRefData/Handbook/Tables/aluminumtable5.htm",
    "source_snapshot_sha256": "67a6ea371cd0f43bdc6a9bddab799fc2a9d21b30c4d04b080409609a0ac163fe",
    "transcription": "source-data/AlI-NIST-Handbook.csv",
}
ASD = {
    "reference": "NIST Atomic Spectra Database v5.12, Al I energy levels",
    "bibtex": "NISTASD_v5_12",
    "source_url": ASD_QUERY,
    "source_snapshot_sha256": "9d876cfd8457e29b57849a808a61eb83f92e0c65711bcc8da02120b563b0f980",
    "transcription": "source-data/AlI-NIST-ASD-v5.12.csv",
}
CODATA = {
    "reference": "CODATA Key Values for Thermodynamics (1989), elemental Al rows",
    "bibtex": "Cox_1989_CODATA_key_values_for",
    "source_url": "https://codata.info/resources/databases/key1.html",
    "source_snapshot_sha256": "88049de2c7700bf44d233dacee019ac70c9b46ad280596270ebb3d5d0235d460",
    "transcription": "source-data/CODATA-Al.tsv",
}


def read_rows(source, delimiter=","):
    with (HERE.parent / source["transcription"]).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def record(output, temperatures, values, units, provenance, *, phases=("GAS",), pressure=100000, **extra):
    data = {
        "disabled": True,
        "components": ["AL", "VA"] if phases == ("FCC_A1",) else ["AL"],
        "phases": list(phases),
        "conditions": {"P": pressure, "T": temperatures},
        "output": output,
        "values": [[[value] for value in values]],
        "units": units,
        "basis": BASIS,
        "source_note": NOTE,
        "reported_uncertainty": None,
        **provenance,
        **extra,
    }
    if len(phases) == 1:
        data["solver"] = {
            "mode": "manual",
            "sublattice_site_ratios": [1] if phases == ("GAS",) else [1, 1],
            "sublattice_configurations": [["AL"]] if phases == ("GAS",) else [["AL", "VA"]],
        }
    else:
        data["conditions"]["X_AL"] = [1.0]
    return data


def level_record(values, spins, source, **extra):
    return record(
        "LEVEL_WAVENUMBER", [0] * len(values), values, "cm^-1", source,
        pressure=101325, basis="per neutral Al atom, excitation wavenumber above the ground level",
        J=[float(Fraction(j)) for j in spins], **extra,
    )


def spectroscopic_records():
    handbook = read_rows(HANDBOOK)
    yield "NISTHandbook-AlI", level_record(
        [float(row["level_cm-1"]) for row in handbook], [row["J"] for row in handbook],
        HANDBOOK,
        handbook_rows=[int(row["handbook_row"]) for row in handbook],
        asd_rows=[int(row["asd_row"]) for row in handbook],
        comments="Fixed-input comparison subset of ASD; do not pool the lists. "
        "The joint 5g row specifies two J levels at the same printed energy. "
        "T=0 and P=101325 Pa are archive indices, not spectroscopic conditions.",
    )
    asd = read_rows(ASD)
    first_limit = next(row for row in asd if row["term"] == "Limit")
    bound = [
        row for row in asd if Decimal(row["level_cm-1"]) < Decimal(first_limit["level_cm-1"])
    ]
    yield "NISTASD-v5.12-AlI", level_record(
        [float(row["level_cm-1"]) for row in bound], [row["J"] for row in bound], ASD,
        asd_rows=[int(row["source_row"]) for row in bound],
        estimated_levels=[row["prefix"] == "[" and row["suffix"] == "]" for row in bound],
        reported_uncertainty=[
            float(row["uncertainty_cm-1"]) if row["uncertainty_cm-1"] else None for row in bound
        ],
        first_ionization_limit_cm_1=float(first_limit["level_cm-1"]),
        comments="Fixed spectroscopic input inventory; T=0 and P=101325 Pa are archive indices. "
        "Limit rows and assignments above the first threshold remain in the transcription only. "
        "The 11 bracketed series estimates are marked; no level uncertainties were inferred. "
        "Do not pool with the Handbook or append the Brown–Evenson measurement as a new level.",
    )
    yield "BrownEvenson1999-AlI", level_record(
        [112.06495], ["3/2"],
        {
            "reference": "Brown and Evenson (1999), printed p. 956 (PDF p. 1), abstract",
            "bibtex": "BrownEvenson1999AlI",
            "source_url": "https://tf.nist.gov/general/pdf/1352.pdf",
            "source_snapshot_sha256": "69c347817d308a2ba0b2bbc48c2cb7863269a09c343d0a5486d4ea4969ae3074",
        },
        reported_uncertainty=[0.00006], reference_J=0.5, isotope_mass_number=27, asd_rows=[2],
        comments="Measured ground-term fine-structure interval, 112.06495(6) cm^-1. "
        "An alternative to ASD row 2, not an additive level. T=0 and P=101325 Pa are archive indices.",
    )


def janaf_source(number, transcription, digest):
    return {
        "reference": f"NIST–JANAF Al-{number}, June 1983 evaluation (1 bar)",
        "bibtex": "Chase_1998_NISTJAN-Thermoc-Tables",
        "source_url": f"https://janaf.nist.gov/tables/Al-{number}.html",
        "source_snapshot_sha256": digest,
        "transcription": f"source-data/JANAF-Al-{number}-{transcription}.tsv",
    }


def janaf_records():
    gas = janaf_source(
        "005", "gas", "03f10ef6d3c065033aafc4e1f62f9d440e786bcbb67108c66a6e4db66bd3c754",
    )
    rows = read_rows(gas, "\t")
    note = "Evaluated JANAF comparison at 1 bar; its thermodynamic columns share the same evaluation."
    for output, col, scale, units, extra in (
        ("CPM", "Cp", 1, "J/(mol Al K)", {}),
        ("SM", "S", 1, "J/(mol Al K)", {}),
        ("DH", "H-H(Tr)", 1000, "J/mol Al",
         {"source": {"reference_phase": "GAS", "reference_temperature_K": 298.15}}),
        ("GM_H298_OVER_T", "-[G-H(Tr)]/T", 1, "J/(mol Al K)",
         {"source": {"reference_phase": "GAS", "reference_temperature_K": 298.15},
          "quantity": "−[G°(T) − H°(298.15 K)]/T"}),
    ):
        finite = [row for row in rows if row[col] != "INFINITE"]
        yield "JANAF-Al005", record(
            output, [float(row["T(K)"]) for row in finite],
            [float(scale * Decimal(row[col])) for row in finite], units, gas,
            comments=f"{note} Finite printed T=0 values are archival only.", **extra,
        )
    formation = [row for row in rows if Decimal(row["T(K)"]) < Decimal("2790.812")]
    temperatures = [float(row["T(K)"]) for row in formation]
    for output, col in (("HM_FORM", "delta-f H"), ("GM_FORM", "delta-f G")):
        yield "JANAF-Al005", record(
            output, temperatures, [float(1000 * Decimal(row[col])) for row in formation],
            "J/mol Al", gas,
            source={
                "reaction": "Al in its stable elemental standard state → Al(g)",
                "reference_phase_by_temperature": [
                    "FCC_A1" if temperature < 933.450 else "LIQUID" for temperature in temperatures
                ],
            },
            comments=f"{note} The missing values at boiling and zero entries above boiling "
            "where GAS becomes the elemental reference are retained in the transcription.",
        )
    transition = janaf_source(
        "001", "boiling", "b363e922cad190fe9293a602e0dcb698b3859cf57a66f9c44cf6f8c3d5a57ce6",
    )
    liquid, vapor = read_rows(transition, "\t")
    delta_h = 1000 * (Decimal(vapor["H-H(Tr)"]) - Decimal(liquid["H-H(Tr)"]))
    for output, value in (("GM_VAP", 0.0), ("HM_VAP", float(delta_h))):
        yield "JANAF-Al001", record(
            output, [float(vapor["T(K)"])], [value], "J/mol Al", transition,
            phases=("LIQUID", "GAS"),
            source={"reaction": "Al(l) → Al(g)", "reference_phase": "LIQUID"},
            comments="Evaluated 1-bar coexistence. GM_VAP uses the stated transition; "
            "HM_VAP subtracts the two enthalpies on the common Al1(ref) baseline. "
            "Al-005 shares the gas branch; neither record is a separate measured anchor.",
        )


def codata_records():
    for row in read_rows(CODATA, "\t"):
        phase = {"g": "GAS", "cr": "FCC_A1"}[row["state"]]
        for output, col, scale, units, extra in (
            ("SM", "S_298.15_J_mol_K", 1, "J/(mol Al K)", {}),
            ("DH", "H_298.15_minus_H_0_kJ_mol", 1000, "J/mol Al",
             {"source": {"reference_phase": phase, "reference_temperature_K": 0.0}}),
            ("HM_FORM", "formation_H_298.15_kJ_mol", 1000, "J/mol Al",
             {"source": {"reaction": "Al(cr) → Al(g)", "reference_phase": "FCC_A1",
                         "reference_temperature_K": 298.15}}),
        ):
            reported = row[col]
            if reported == "0":  # The elemental reference-state convention.
                continue
            value, uncertainty = (float(scale * Decimal(part.strip())) for part in reported.split("±"))
            yield "CODATA1989", record(
                output, [298.15], [value], units, CODATA, phases=(phase,),
                reported_uncertainty=[uncertainty],
                comments="Evaluated CODATA key value, with the published uncertainty limit "
                "in the same units as the ordinate; no confidence factor assigned.", **extra,
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for records in (spectroscopic_records(), janaf_records(), codata_records()):
        for edition, data in records:
            output = data["output"]
            phases = "-".join(data["phases"])
            folder = "LEVELS" if output == "LEVEL_WAVENUMBER" else output
            if len(data["phases"]) == 1:
                directory = SYSTEM / "non-equilibrium-thermochemical" / phases / folder
            else:
                directory = SYSTEM / "equilibrium-thermochemical"
            path = args.datasets_dir / directory / f"AL-{output}-{phases}-{edition}.json"
            text = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
            if args.check or path.exists():
                if not path.is_file() or path.read_text(encoding="utf-8") != text:
                    raise SystemExit(f"Missing or different source record: {path}")
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
