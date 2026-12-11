"""Archive Jimbo and Cramb's liquid densities, atom-basis volumes and Eq. (5)."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DOI = "10.1007/BF02657866"
SHA256 = "9b747731320b123fabd43a17f1af2f5d9670c60f35fca20d0dcf3d186fd71bfb"
AUDIT = "source-data/Jimbo1993-liquid-density.md"
TABLE = "Jimbo1993-table-II.csv"
PRESSURE = "Absolute pressure not reported; 101325 Pa is a nominal ambient index."
MOLAR_MASS = {"C": 0.012011, "FE": 0.055845}
UNARY = Path("1-unary/Fe/volume")
BINARY = Path("2-binary/C-Fe/volume")


def archive(output, locator, page, components, conditions, values, comments, *, disabled, **source):
    return {
        "disabled": disabled,
        "components": components,
        "phases": ["LIQUID"],
        "output": output,
        "conditions": {"P": 101325, **conditions},
        "reference": f"Jimbo and Cramb (1993), {locator}",
        "bibtex": "JimboCramb1993",
        "comments": comments,
        "source": {
            "doi": DOI,
            "snapshot_sha256": SHA256,
            "printed_page": page,
            "pdf_page": page - 4,
            "locator": locator,
            "audit": AUDIT,
            "pressure_convention": PRESSURE,
            **source,
        },
        "values": [[[value] for value in values]],
    }


def table_records():
    compositions = {}
    with (HERE / TABLE).open(newline="") as stream:
        for row in csv.DictReader(stream):
            compositions.setdefault(row["C_wt_pct"], []).append(row)

    for composition, rows in compositions.items():
        w_c = float(composition) / 100
        n_c = w_c / MOLAR_MASS["C"]
        n_fe = (1 - w_c) / MOLAR_MASS["FE"]
        temperature = [float(row["T_degC"]) + 273.15 for row in rows]
        densities = [float(row["density_g_cm3"]) * 1000 for row in rows]
        conditions = {"T": temperature}
        directory, system, components = UNARY, "FE", ["FE"]
        if w_c:
            conditions["X_C"] = [n_c / (n_c + n_fe)]
            directory, system, components = BINARY, "C-FE", ["C", "FE"]

        suffix = "table-II" if not w_c else f"table-II-{composition.replace('.', 'p')}wtpctC"
        locator = f"Table II, {composition} wt pct C"
        for output, units, kind, values in (
            ("DENSITY", "kg/m^3", "measured mass density", densities),
            ("VM", "m^3/mol atoms", "converted measurement",
             [1 / ((n_c + n_fe) * density) for density in densities]),
        ):
            path = directory / f"{system}-{output}-LIQUID-Jimbo1993-{suffix}.json"
            if output == "DENSITY":
                eligibility = "Disabled: ESPEI has no mass-density fitting step."
            elif w_c:
                eligibility = "Disabled: the native ESPEI volume fit does not target the detached Fe–C MQMQA liquid."
            else:
                eligibility = "Unary volume anchor for opt-in ESPEI volume fitting with a supplied V0; not a standalone expansion series."
            record = archive(
                output, locator, 6, components, conditions, values,
                eligibility + " DENSITY and VM for the same Table II rows share measurement evidence.",
                disabled=output == "DENSITY" or bool(w_c),
                kind=kind, units=units, raw_file=f"source-data/{TABLE}", as_printed=rows,
                method="X-ray sessile-drop profiles, Young–Laplace volume reduction",
                composition_basis="Carbon assay of the mother alloy; Fe by balance on a binary basis.",
                uncertainty="Authors estimate absolute density error within 1.8%; no row uncertainties.",
                temperature_conversion="T_K = T_degC + 273.15",
            )
            if not w_c:
                record["solver"] = {
                    "mode": "manual",
                    "sublattice_site_ratios": [1],
                    "sublattice_configurations": [["FE"]],
                }
            if output == "VM":
                record["source"]["molar_masses_kg_mol"] = MOLAR_MASS
                record["source"]["conversion"] = (
                    "w_C = C_wt_pct / 100; VM = 1 / (rho * (w_C/M_C + (1-w_C)/M_FE)); "
                    "rho in kg/m^3; X_C = (w_C/M_C) / (w_C/M_C + (1-w_C)/M_FE)."
                )
            else:
                record["source"]["conversion"] = "rho_kg_m3 = 1000 * density_g_cm3"
            yield path, record


def correlation_record():
    path = BINARY / "C-FE-DENSITY_MODEL_RHO_REF-LIQUID-Jimbo1993-eq-5.json"
    return path, archive(
        "DENSITY_MODEL_RHO_REF", "Eq. (5)", 9, ["C", "FE"],
        {"T": 1823, "X_C": [0.0]}, [7100.0],
        "Disabled published model. The indexed value is the pure-Fe density intercept "
        "at the temperature pivot, not an observation. No sampled correlation values.",
        disabled=True,
        kind="published density correlation", units="kg/m^3",
        equation_as_printed="rho = (7.10 - 0.0732*c) - (8.28 - 0.874*c)*1e-4*(T - 1823)",
        equation_units={"rho": "g/cm^3", "c": "wt pct C", "T": "K"},
        reported_domain={"C_wt_pct": [0, 4], "T_degC": [1250, 1550], "phase": "liquid only"},
        overlap="Table II measurements and the Steinberg [32] evaluated pure-Fe temperature slope.",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for relative, record in (*table_records(), correlation_record()):
        path = args.datasets / relative
        text = json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                parser.error(f"missing or different: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
