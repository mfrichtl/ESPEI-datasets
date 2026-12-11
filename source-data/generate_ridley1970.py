"""Archive Ridley and Stuart's FCC lattice data and dependent comparisons."""

import argparse
import json
from itertools import chain
from pathlib import Path


HERE = Path(__file__).resolve().parent
RAW = "Ridley1970-fe-c-austenite.json"
AUDIT = "source-data/Ridley1970-austenite-volume.md"
BINARY = Path("2-binary/C-Fe/volume")
UNARY = Path("1-unary/Fe/volume")
AVOGADRO = 6.02214076e23
MOLAR_MASS = {"C": 12.011, "FE": 55.845}  # g/mol


def figure_1_points(panel, markers):
    # Project along the two axis directions to remove scan skew.
    (tx0, ty0, t0), (tx1, ty1, t1) = panel["temperature_C_ticks"]
    (ax0, ay0, a0), (ax1, ay1, a1) = panel["lattice_angstrom_ticks"]
    tx, ty = tx1 - tx0, ty1 - ty0
    ax, ay = ax1 - ax0, ay1 - ay0
    determinant = tx * ay - ty * ax
    for x, y in markers:
        t_fraction = ((x - tx0) * ay - (y - ty0) * ax) / determinant
        a_fraction = (tx * (y - ay0) - ty * (x - ax0)) / determinant
        yield round(t0 + (t1 - t0) * t_fraction), round(a0 + (a1 - a0) * a_fraction, 4)


def kelvin(temperature_c):
    return round(temperature_c + 273.15, 2)


def record(raw, output, components, conditions, values, page, locator, units, comments, *, disabled=True, **source):
    return {
        "disabled": disabled,
        "components": components,
        "phases": ["FCC_A1"],
        "output": output,
        "conditions": conditions,
        "reference": f"Ridley and Stuart (1970), {locator}, p. {page}",
        "bibtex": "RidleyStuart1970",
        "comments": comments,
        "source": {
            "doi": raw["doi"],
            "snapshot_sha256": raw["snapshot_sha256"],
            "printed_page": page,
            "pdf_page": page - 218,
            "locator": locator,
            "units": units,
            "audit": AUDIT,
            "raw_file": f"source-data/{RAW}",
            **source,
        },
        "values": [[[value] for value in values]],
    }


def figure_1_records(raw):
    panel = raw["figure_1"]
    for specimen, mass_percent in raw["table_1_mass_percent_c"].items():
        temperatures_c, lattice = zip(*figure_1_points(panel, panel["alloy_markers"][specimen]), strict=True)
        mass_fraction = mass_percent / 100
        c_over_fe = (mass_fraction / MOLAR_MASS["C"]) / ((1 - mass_fraction) / MOLAR_MASS["FE"])
        x_c = c_over_fe / (1 + c_over_fe)
        common = {
            "specimen": specimen,
            "C_mass_percent_as_printed": mass_percent,
            "X_C_binary_projection": x_c,
            "temperature_C_digitized": temperatures_c,
            "measurement": "In-situ high-temperature powder XRD of single-phase austenite.",
            "reproducibility": "Authors report ±0.0002 Å reproducibility and ±2 °C temperature control; no pointwise errors.",
            "pressure_convention": "Sealed evacuated capillaries; specimen pressure unreported. 101325 Pa is a nominal index without a pressure correction.",
            "shared_evidence": f"Figure 1 alloy markers for {specimen}; LATTICE_PARAMETER_A_NM and VM are alternate representations.",
        }
        temperatures = {"T": [kelvin(t) for t in temperatures_c], "P": 101325}
        lattice_record = record(
            raw, "LATTICE_PARAMETER_A_NM", ["C", "FE"], {**temperatures, "X_C": [x_c]},
            [round(a / 10, 5) for a in lattice], 220, f"Figure 1, {specimen}", "nm",
            "Disabled: ESPEI has no lattice-parameter fitting step. The matched VM record uses the same markers.",
            a_angstrom_digitized=lattice, **common,
        )
        yield BINARY / f"C-FE-LATTICE_PARAMETER_A_NM-FCC_A1-Ridley1970-fig-1-{specimen}.json", lattice_record
        volume_record = record(
            raw, "VM", ["C", "FE", "VA"], temperatures,
            [(1 - x_c) * AVOGADRO * (a * 1e-10)**3 / 4 for a in lattice],
            220, f"Figure 1, {specimen}", "m^3/mol atoms",
            "Opt-in FCC VM data for ESPEI StepLogVA with a supplied positive V0 model. "
            "Each row is the atom-basis conversion of one XRD marker.",
            disabled=False,
            conversion="VM = (1-X_C)*N_A*(a_angstrom*1e-10)^3/4; four Fe sites per FCC cell.",
            atomic_weights_g_mol=MOLAR_MASS, **common,
        )
        volume_record["solver"] = {
            "mode": "manual",
            "sublattice_site_ratios": [1, 1],
            "sublattice_configurations": [["FE", ["C", "VA"]]],
            "sublattice_occupancies": [[1, [c_over_fe, 1 - c_over_fe]]],
        }
        yield BINARY / f"C-FE-VM-FCC_A1-Ridley1970-fig-1-{specimen}.json", volume_record

    for citation, label in (("Basinski et al. [3]", "Basinski1955"), ("Goldschmidt [4]", "Goldschmidt1962")):
        temperatures_c, lattice = zip(*figure_1_points(panel, panel["pure_fe_markers"][citation]), strict=True)
        comparison = record(
            raw, "LATTICE_PARAMETER_A_NM", ["FE", "VA"],
            {"T": [kelvin(t) for t in temperatures_c], "P": 101325}, [round(a / 10, 5) for a in lattice],
            220, f"Figure 1, {citation}", "nm",
            "Disabled literature replot. Original pressure not specified here; P is a nominal index. "
            "The overlapping markers near the lower FCC boundary are excluded.",
            original_source=citation, temperature_C_digitized=temperatures_c, a_angstrom_digitized=lattice,
        )
        comparison["solver"] = {
            "mode": "manual", "sublattice_site_ratios": [1, 1], "sublattice_configurations": [["FE", "VA"]],
        }
        yield UNARY / f"FE-LATTICE_PARAMETER_A_NM-FCC_A1-Ridley1970-fig-1-{label}.json", comparison


def comparison_records(raw):
    model = raw["page_220_lattice_model"]
    yield BINARY / "C-FE-FCC_LATTICE_INTERCEPT_NM-Ridley1970-fig-2.json", record(
        raw, "FCC_LATTICE_INTERCEPT_NM", ["C", "FE"],
        {"T": [kelvin(row["T_C"]) for row in model], "P": 101325, "X_C": [0]},
        [round(row["a0_angstrom"] / 10, 5) for row in model], 220, "Figure 2, printed coefficients", "nm",
        "Disabled composition regressions derived from Figure 1 and its pure-Fe literature inputs. "
        "X_C=0 selects the intercept; P is a nominal index.",
        equation="a(angstrom) = a0 + slope * C_mass_percent; T selects the reported coefficient pair.",
        coefficients_as_printed=model,
    )
    comparison = raw["page_221_pressure_comparison"]
    conditions = {"T": kelvin(comparison["T_C"]), "P": 101325}
    for species in ("C", "FE"):
        units = f"m^3/mol {species}"
        key = f"partial_volume_{species.lower()}_cm3_per_mol_{species.lower()}"
        error = comparison[key.replace("_cm3", "_error_limit_cm3")]
        yield BINARY / f"C-FE-PARTIAL_VOLUME_{species}-FCC_A1-Ridley1970-eutectoid.json", record(
            raw, f"PARTIAL_VOLUME_{species}", ["C", "FE"], {**conditions, "X_C": [-1]},
            [comparison[key] / 1e6], 221, "austenite–cementite pressure calculation", units,
            "Disabled: published derivative of the fitted FCC volume, reused in the eutectoid pressure calculation. "
            "X_C=-1 is an archive index for an unspecified evaluation composition, not a material state.",
            reported_error_limit=error / 1e6,
            used_at_eutectoid_X_C=comparison["x_c_fcc"],
        )
    yield BINARY / "C-FE-D_LOG10_XC_DP-FCC_A1-Ridley1970-eutectoid.json", record(
        raw, "D_LOG10_XC_DP", ["C", "FE"], {**conditions, "X_C": [comparison["x_c_fcc"]]},
        [comparison["calculated_d_log_xc_d_p_per_kbar"] / 1e8], 221, "austenite–cementite pressure calculation",
        "1/Pa", "Disabled dependent calculation for FCC_A1 in equilibrium with CEMENTITE_D011; "
        "neither a new solvus observation nor a compressibility measurement.",
        basis="Base-10 log of FCC atom fraction; kbar to Pa by multiplication of the derivative by 1e-8.",
        reported_inputs_and_comparators=comparison,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = json.loads((HERE / RAW).read_text(encoding="utf-8"))
    for relative, dataset in chain(figure_1_records(raw), comparison_records(raw)):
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
