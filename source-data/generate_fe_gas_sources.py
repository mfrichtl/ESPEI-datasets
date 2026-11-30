"""Replay neutral iron levels and evaluated JANAF Fe vapor records."""

import argparse
import csv
from decimal import Decimal
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
NIST_LEVELS = "https://physics.nist.gov/PhysRefData/Handbook/Tables/irontable5_a.htm"
NAVE = "https://articles.adsabs.harvard.edu/pdf/1994ApJS...94..221N"
NAVE_AAS = "https://aasfiles.blob.core.windows.net/files/archive/cdrom/volume4/volume3/apjs/v94/p221"
NOTE = "source-data/Fe-gas-spectroscopy-and-JANAF.md"
GAS = "1-unary/Fe/non-equilibrium-thermochemical/GAS"
JANAF_KEY = "Chase_1998_NISTJAN-Thermoc-Tables"
JANAF_SNAPSHOTS = {
    "Fe-003": "45f0482d04a071cfa335c65be80f248df47f9e217fab253f5bbd77bfb725cb93",
    "Fe-008": "9b9dc08f49b6330581c336f45a2a6866224e4b5c4603ba81308f5a2f4c3dda8b",
}


def record(output, temperatures, values, units, basis, phases=("GAS",), pressure=100000, **source):
    data = {
        "disabled": True,
        "components": ["FE"],
        "phases": list(phases),
        "conditions": {"P": pressure, "T": temperatures},
        "output": output,
        "values": [[[value] for value in values]],
        "units": units,
        "basis": basis,
        "source_note": NOTE,
        "reported_uncertainty": None,
        **source,
    }
    if phases == ("GAS",):
        data["solver"] = {
            "mode": "manual",
            "sublattice_site_ratios": [1],
            "sublattice_configurations": [["FE"]],
        }
    else:
        data["conditions"]["X_FE"] = [1.]
    return data


def levels():
    filename = "FeI-NISTHandbook-Nave1994.csv"
    with (HERE / filename).open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    return record(
        "LEVEL_WAVENUMBER", [0] * len(rows), [float(row["handbook_cm-1"]) for row in rows],
        "cm^-1", "per neutral Fe atom, measured from the ground level", pressure=101325,
        J=[int(row["J"]) for row in rows],
        reference="NIST Handbook of Basic Atomic Spectroscopic Data, neutral Fe I, NJLT94 rows",
        bibtex="NISTHandbook_FeI",
        source_url=NIST_LEVELS,
        source_snapshot_sha256="6ae8e7090bd4e3692f1d6bad2c8877966e057e790ada4e094127d590926ec436",
        primary_reference={"bibtex": "NaveEtAl1994FeI", "url": NAVE, "locator": "Table 1, pp. 224–225",
                           "sha256": "6c337186c71be50b65c0333018d300647d79090754bd73b25e6a3f725c334fcf"},
        transcription=f"source-data/{filename}",
        comments="Spectroscopic inputs outside ESPEI fitting. T=0 and P=101325 Pa are archive indices; "
        "exclude the Fe II limit. Primary RMS errors apply to primary values; see the transcription "
        "for three Handbook values that differ slightly from the primary table.",
    )


def nave_levels():
    filename = "Nave1994-FeI-Table1.csv"
    with (HERE / filename).open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    return record(
        "LEVEL_WAVENUMBER", [0] * len(rows), [float(row["wavenumber_cm-1"]) for row in rows],
        "cm^-1", "per neutral Fe atom, measured from the ground level", pressure=101325,
        J=[int(row["J"]) for row in rows],
        reported_uncertainty=[
            float(row["reported_error_cm-1"]) if row["reported_error_cm-1"] else None
            for row in rows
        ],
        new_level_flags=[row["new_level_flag"] == "*" for row in rows],
        reference="Nave et al. (1994), Fe I, Table 1, printed pp. 224–230 (PDF pp. 4–10)",
        bibtex="NaveEtAl1994FeI",
        source_url=NAVE,
        source_snapshot_sha256="6c337186c71be50b65c0333018d300647d79090754bd73b25e6a3f725c334fcf",
        electronic_table={
            "url": f"{NAVE_AAS}/table1.dat",
            "sha256": "566d800c258686159b6745ab36fd52e2c76e348cafca2d3c256d5c77033b8873",
        },
        transcription=f"source-data/{filename}",
        comments="Fixed spectroscopic inputs; stock ESPEI does not fit this observable. "
        "T=0 and P=101325 Pa are archive indices, not measurement conditions. Row-aligned "
        "errors are in cm^-1 (null when blank); flags mark levels reported as new in 1994. "
        "The 148 Handbook levels are a subset; use either edition without pooling.",
    )


def janaf_record(table, locator, output, temperatures, values, units, basis, **kwargs):
    return record(
        output, temperatures, values, units, basis,
        reference=f"NIST–JANAF {table}, March 1978 evaluation (1 bar), {locator}",
        bibtex=JANAF_KEY, source_url=f"https://janaf.nist.gov/tables/{table}.html",
        source_snapshot_sha256=JANAF_SNAPSHOTS[table],
        transcription=f"source-data/JANAF-{table}-{'boiling' if table == 'Fe-003' else 'gas'}.tsv",
        **kwargs,
    )


def datasets():
    yield f"{GAS}/LEVELS/FE-LEVEL_WAVENUMBER-GAS-NISTHandbook-FeI.json", levels()
    yield f"{GAS}/LEVELS/FE-LEVEL_WAVENUMBER-GAS-Nave1994-FeI.json", nave_levels()
    gas_rows = [line.split("\t") for line in
                (HERE / "JANAF-Fe-008-gas.tsv").read_text(encoding="utf-8").splitlines()[2:]]
    for output, col, factor, units, basis in (
        ("CPM", 1, 1, "J/(mol Fe K)", "molar heat capacity of ideal monatomic Fe"),
        ("SM", 2, 1, "J/(mol Fe K)", "absolute standard molar entropy of ideal monatomic Fe"),
        ("DH", 4, 1000, "J/mol Fe", "H°(T) − H°(298.15 K), same ideal monatomic gas"),
        ("GM_H298_OVER_T", 3, 1, "J/(mol Fe K)", "−[G°(T) − H°(298.15 K)]/T, same ideal monatomic gas"),
    ):
        rows = [row for row in gas_rows if row[col] != "INFINITE"]
        data = janaf_record(
            "Fe-008", "Fe1(g)", output, [float(row[0]) for row in rows],
            [float(factor * Decimal(row[col])) for row in rows], units, basis,
            comments="Evaluated comparison series; shared tabulation, not independent experimental "
            "constraints. The printed T=0 values are archival only; the divergent Gibbs function is "
            "preserved in the transcription, not represented as a finite value.",
        )
        yield f"{GAS}/{output}/FE-{output}-GAS-JANAF-Fe008.json", data
    liquid, gas = [line.split("\t") for line in
                   (HERE / "JANAF-Fe-003-boiling.tsv").read_text(encoding="utf-8").splitlines()[2:]]
    assert gas[0] == liquid[0] == "3133.345"
    for output, value, basis in (
        ("GM_VAP", 0., "G°(GAS) − G°(LIQUID) at reported coexistence"),
        ("HM_VAP", float(1000 * (Decimal(gas[4]) - Decimal(liquid[4]))),
         "H°(GAS) − H°(LIQUID), common Fe1(ref) enthalpy at 298.15 K"),
    ):
        data = janaf_record(
            "Fe-003", "paired LIQUID and IDEAL GAS rows", output, [float(gas[0])], [value],
            "J/mol Fe", basis, phases=("LIQUID", "GAS"),
            comments="Evaluated Fe(l) → Fe(g) transition. Stock ESPEI cannot fit these "
            "custom interphase observables. Both values refer to one coexistence, at 1 bar.",
        )
        yield (f"1-unary/Fe/equilibrium-thermochemical/"
               f"FE-{output}-LIQUID-GAS-JANAF-Fe003.json"), data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in datasets():
        path = args.datasets_dir / name
        text = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=4) + "\n"
        if args.check or path.exists():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Missing or different source record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
