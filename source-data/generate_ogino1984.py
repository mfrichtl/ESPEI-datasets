"""Archive the Ogino et al. Figure 1 markers and Table 2 density regressions."""

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
RAW = "Ogino1984-fe-c-density.json"
AUDIT = "source-data/Ogino1984-liquid-density.md"
DOI = "10.2320/jinstmet1952.48.10_1004"
SHA256 = "cc9d36703f120ed0467920eb1532d95203f9b63502b79e814589db6c40356495"
BINARY = Path("2-binary/C-Fe/volume")
UNARY = Path("1-unary/Fe/volume")
MOLAR_MASSES = {"C": 0.012011, "FE": 0.055845}
RUNS = ("run_1_filled_circle", "run_2_open_circle", "run_3_open_triangle")


def figure_points(panel):
    # Project along the two calibrated axes to remove the scan's small skew.
    (tx0, ty0, t0), (tx1, ty1, t1) = panel["T_K_ticks"]
    (dx0, dy0, d0), (dx1, dy1, d1) = panel["density_kg_m3_ticks"]
    t_axis_x, t_axis_y = tx1 - tx0, ty1 - ty0
    d_axis_x, d_axis_y = dx1 - dx0, dy1 - dy0
    determinant = t_axis_x * d_axis_y - t_axis_y * d_axis_x
    for run, series in enumerate(RUNS, start=1):
        for x, y in panel[series]:
            t_fraction = ((x - tx0) * d_axis_y - (y - ty0) * d_axis_x) / determinant
            d_fraction = (t_axis_x * (y - dy0) - t_axis_y * (x - dx0)) / determinant
            yield run, round(t0 + t_fraction * (t1 - t0)), round(d0 + d_fraction * (d1 - d0))


def archive(output, components, conditions, locator, comments, values, **source):
    return {
        "disabled": True,
        "components": components,
        "phases": ["LIQUID"],
        "output": output,
        "conditions": {"P": 101325, **conditions},
        "reference": f"Ogino, Nishiwaki and Hosotani (1984), {locator}",
        "bibtex": "OginoNishiwakiHosotani1984FeCDensity",
        "comments": comments,
        "source": {
            "doi": DOI,
            "snapshot_sha256": SHA256,
            "printed_page": 1005,
            "pdf_page": 2,
            "locator": locator,
            "audit": AUDIT,
            "raw_file": f"source-data/{RAW}",
            "pressure_convention": "Absolute measurement pressure not reported; 101325 Pa is a nominal ambient index.",
            **source,
        },
        "values": [values],
    }


def records(raw):
    assays = {
        row[0]: dict(zip(raw["table_1_columns"], row, strict=True))
        for row in raw["table_1"]
    }
    regressions = [dict(zip(raw["table_2_columns"], row, strict=True)) for row in raw["table_2"]]
    for sample, assay in assays.items():
        panel = raw["figure_1"][sample]
        runs, temperatures, densities = zip(*figure_points(panel), strict=True)
        x_c = assay["C_at_pct"] / 100
        molar_mass = (1 - x_c) * MOLAR_MASSES["FE"] + x_c * MOLAR_MASSES["C"]
        suffix = f"Ogino1984-fig-1-{assay['C_mass_pct'].replace('.', 'p')}wtpctC"
        for output, units, kind, values, reason in (
            ("DENSITY", "kg/m^3", "digitized manometric density observation", densities,
             "ESPEI has no density fitting step."),
            ("VM", "m^3/mol atoms", "converted digitized density observation",
             [molar_mass / density for density in densities],
             "The detached Fe–C MQMQA liquid has no native ESPEI volume fitting path."),
        ):
            record = archive(
                output, ["C", "FE"], {"T": list(temperatures), "X_C": [x_c]},
                f"Figure 1, {sample}",
                f"Disabled: {reason} DENSITY and VM use the same Figure 1 markers.",
                [[value] for value in values], kind=kind, units=units, table_1=assay,
                run_by_row=list(runs), method="X-ray manometric liquid density",
                digitization="Manual marker centers, independently calibrated per panel; integer K and kg/m^3.",
                uncertainty="No pointwise uncertainties; Table 2 reports one density scatter per composition.",
                composition_basis="Table 1 atomic percent, divided by 100; Fe by balance on a binary basis.",
            )
            if output == "VM":
                record["source"].update(
                    molar_masses_kg_mol=MOLAR_MASSES,
                    conversion="VM = ((1-X_C)*M_FE + X_C*M_C) / rho, rho in kg/m^3.",
                )
            yield BINARY / f"C-FE-{output}-LIQUID-{suffix}.json", record

    for directory, system, components, conditions, rows, overlap in (
        (UNARY, "FE", ["FE"], {}, regressions[:1],
         "Pure iron* is repeated from the companion paper (ref. 1), Eq. (2)."),
        (BINARY, "C-FE", ["C", "FE"],
         {"X_C": [assays[row["sample"]]["C_at_pct"] / 100 for row in regressions[1:]]},
         regressions[1:], "The alloy regressions reduce the Figure 1 observations."),
    ):
        record = archive(
            "DENSITY_MODEL_INTERCEPT", components, {"T": 0, **conditions}, "Table 2",
            "Disabled published regressions; T=0 indexes the fitted intercepts and is not a liquid state. " + overlap,
            [[row["intercept_kg_m3"] for row in rows]],
            kind="published density regression coefficients", units="kg/m^3",
            equation="rho(T) = intercept + slope*T (T in K); +/- sigma denotes density scatter.",
            table_2=rows, overlap=overlap,
        )
        if system == "FE":
            record["solver"] = {
                "mode": "manual",
                "sublattice_site_ratios": [1],
                "sublattice_configurations": [["FE"]],
            }
            record["source"]["original_source_doi"] = "10.2320/jinstmet1952.48.10_996"
        yield directory / f"{system}-DENSITY_MODEL_INTERCEPT-LIQUID-Ogino1984-table-2.json", record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    raw = json.loads((HERE / RAW).read_text(encoding="utf-8"))
    for relative, record in records(raw):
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
