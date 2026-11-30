"""Replay Wells's Fe–C and nominal Fe–C–Mn archives without fitting."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
KEY = "Wells1938"
AUDIT = f"source-data/{KEY}-graphitization.md"
ISSUE = (
    "https://archive.org/details/"
    "sim_american-society-for-metals-asm-transactions-quarterly_1938-06_26_2"
)
SHA = "95994fab6c0d761008a04e33f3fc2ca2b3c4e6babccad3164d3b2a877d8106e9"
FCC, BCC, GRAPHITE, CEMENTITE = "FCC_A1", "BCC_A2", "GRAPHITE", "CEMENTITE_D011"
BINARY = ["C", "FE", "VA"]
COMMERCIAL = ["C", "FE", "MN", "VA"]


def raw(table):
    with (HERE / f"{KEY}-{table}.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def mole_fractions(c, mn=0.0):
    n_c, n_fe, n_mn = c / 12.011, (100 - c - mn) / 55.845, mn / 54.938044
    total = n_c + n_fe + n_mn
    return round(n_c / total, 12), round(n_mn / total, 12)


def kelvin(t_c):
    return round(float(t_c) + 273.15, 2)


def record(locator, phases, output, temperatures, values, comments, *,
           commercial=False, x_c=0.0, disabled=True, **source):
    conditions = {"P": 101325, "T": temperatures}
    if output != "ZPF":
        conditions["X_C"] = [mole_fractions(0.15, 0.49)[0] if commercial else x_c]
        if commercial:
            conditions["X_MN"] = [mole_fractions(0.15, 0.49)[1]]
    return {
        "disabled": disabled,
        "components": COMMERCIAL if commercial else BINARY,
        "phases": phases,
        "output": output,
        "conditions": conditions,
        **({"broadcast_conditions": False} if output == "ZPF" else {}),
        "values": values if output == "ZPF" else [[[value] for value in values]],
        "reference": f"Wells (1938), {locator}",
        "bibtex": KEY,
        "comments": comments,
        "source": {
            "url": f"{ISSUE}/page/n4/mode/1up",
            "article_snapshot_sha256": SHA,
            "locator": locator,
            "audit": AUDIT,
            "pressure_convention": (
                "101325 Pa is a nominal archive/condensed-phase comparison index, not measured. "
                "Reported apparatus vacuum or gas atmosphere is described in the audit or run rows; "
                "no pressure correction or dependence is inferred."
            ),
            **source,
        },
    }


def figure_18_temperature(row):
    ticks = {"A": (170, 303, 435, 573), "B": (172, 304, 437, 571)}[row["panel"]]
    y = int(row["y_px"])
    for y0, y1, t0 in zip(ticks, ticks[1:], (860, 840, 820)):
        if y0 <= y <= y1:
            return round(t0 - 20 * (y - y0) / (y1 - y0))
    raise ValueError(f"Fig. 18 marker outside calibrated axis: {row}")


def datasets():
    solvus = record(
        "p. 314 (PDF p. 26); Figs. 17–18, p. 311 (PDF p. 23)",
        [FCC, GRAPHITE], "ZPF", [kelvin(840)],
        [[[FCC, ["C"], [mole_fractions(0.96)[0]]], [GRAPHITE, ["C"], [None]]]],
        "One author-reduced FCC-side equilibrium estimate from finite-rate dilatometry on "
        "two adjacent bulk compositions, not two independent equilibrium points or a direct phase "
        "assay. Complete dissolution assigns the FCC composition to the adopted bulk carbon. "
        "Use GRAPHITE_A9 explicitly for LC-steels comparisons.",
        disabled=False, evidence_type="experimentally based finite-rate extrapolation",
        bulk_C_wt_pct_used_as_FCC_C_wt_pct=0.96, T_C=840,
        accuracy_as_printed="±5 °C or 0.01 wt% C; not independent standard deviations",
        assay_alloys=[7, 8], post_test_bulk_C_wt_pct=[0.95, 0.972],
        supporting_figures=["source-data/Wells1938-finite-rates.csv", "source-data/Wells1938-fig-18.csv"],
    )
    yield "zpf", "FCC_A1-GRAPHITE-solvus", solvus

    invariant_phases = [BCC, FCC, GRAPHITE]
    yield "evaluated", "stable-eutectoid-temperature", record(
        "p. 314 (PDF p. 26), with method on p. 299 (PDF p. 11)",
        invariant_phases, "STABLE_EUTECTOID_T_K", [kelvin(738)], [kelvin(738)],
        "Microscopy-based author estimate of reaction temperature only; no coexisting endpoint "
        "was measured. Disabled because stock ESPEI does not fit a temperature-only invariant. "
        "2.98 wt% C is the bulk specimen; X_C is an archive index, not any phase composition.",
        T_C=738, reported_accuracy_K=3, alloy=9, bulk_C_wt_pct=2.98,
        phase_endpoint_X_C=dict.fromkeys(invariant_phases),
        raw_rows="source-data/Wells1938-holds.csv",
    )
    yield "evaluated", "stable-eutectoid-FCC", record(
        "Fig. 49 p. 331 (PDF p. 43), p. 333 (PDF p. 45), and author's closure p. 353 (issue leaf n68)",
        invariant_phases, "INFERRED_EUTECTOID_FCC_X_C", [kelvin(738)], [mole_fractions(0.69)[0]],
        "Comparison only. FCC composition is an intersection of the measured temperature "
        "with the assumed common GS/GS′ boundary, not a phase assay. X_C condition is an "
        "archive index. The associated temperature is already archived separately.",
        T_C=738, FCC_C_wt_pct=0.69, authors_closure_accuracy_wt_pct=0.015,
        Schwartz_estimated_precision_wt_pct=0.03,
        closure_url=f"{ISSUE}/page/n68/mode/1up",
        closure_leaf_jpeg_sha256="4a36f26d6b3038d2955289ab78dfd15e0d070a18bf8e2a758973d3ddafd08a8e",
        underlying_sources=[KEY, "Mehl1937"],
    )

    finite_rates = raw("finite-rates")
    for series, phases, x_c, locator in (
        ("graphite-solvus", [FCC, GRAPHITE], 0.95, "Fig. 17 p. 311 (PDF p. 23), labelled features"),
        ("binary-eutectoid", [BCC, FCC, GRAPHITE, CEMENTITE], 2.98,
         "Figs. 15–16, 50 and text, pp. 309–311, 316, 332–335 (PDF pp. 21–23, 28, 44–47)"),
        ("commercial", [BCC, FCC, GRAPHITE, CEMENTITE], 0.15,
         "Figs. 13–14, 53 and text, pp. 307–309, 341 (PDF pp. 19–21, 53); closure p. 354 (leaf n69)"),
    ):
        rows = [r for r in finite_rates if r["series"] == series]
        out = record(
            locator, phases, "DILATOMETRIC_RAMP_RATE_ABS_K_PER_MIN",
            [kelvin(r["T_C"]) for r in rows], [float(r["rate_K_per_min"]) for r in rows],
            "Finite-rate dilatometric features; branch and direction are in the raw rows. "
            "The composition is bulk, not a phase endpoint. Phase labels indicate possible "
            "reaction context, not joint presence. Not a thermodynamic equilibrium constraint.",
            commercial=series == "commercial", x_c=mole_fractions(x_c)[0],
            raw_rows="source-data/Wells1938-finite-rates.csv", series=series, rows=rows,
        )
        yield "non-equilibrium-thermochemical", series + "-finite-rates", out

    markers = raw("fig-18")
    for panel, c in (("A", 0.95), ("B", 0.972)):
        rows = [row for row in markers if row["panel"] == panel]
        yield "non-equilibrium-thermochemical", f"fig-18-{panel}", record(
            f"Fig. 18{panel}, p. 311 (PDF p. 23)", [FCC, GRAPHITE],
            "DILATOMETRIC_RAMP_RATE_ABS_K_PER_MIN", [kelvin(figure_18_temperature(r)) for r in rows],
            [float(r["rate_K_per_min"]) for r in rows],
            "Resolvable plotted markers only. Finite-rate evidence underlying the 840 °C "
            "estimate, not equilibrium data; some panel A markers replot Fig. 17. "
            "Composition is the Table II bulk assay.",
            x_c=mole_fractions(c)[0], bulk_C_wt_pct=c,
            raw_markers="source-data/Wells1938-fig-18.csv", rows=rows,
        )

    for system in ("binary", "commercial"):
        rows = [row for row in raw("holds") if row["system"] == system]
        yield "non-equilibrium-thermochemical", f"{system}-holds", record(
            "Hold observations; individual figure and page locators in raw rows",
            [BCC, FCC, GRAPHITE, CEMENTITE], "HEAT_TREATMENT_HOLD_H",
            [kelvin(r["T_C"]) for r in rows], [float(r["hold_h"]) for r in rows],
            "Finite heat treatments with qualitative post-treatment results, or dilatometric "
            "holds. A zero-hour entry means immediate cooling, not a zero phase fraction. "
            "For binary rows X_C is an archive index; use the actual bulk assays in each row. "
            "Phases indicate reaction context only; no liquid endpoint is identified.",
            commercial=system == "commercial", raw_rows="source-data/Wells1938-holds.csv", rows=rows,
        )

    yield "evaluated", "commercial-eutectoid-temperature", record(
        "pp. 314–316 (PDF pp. 26–28); Figs. 19–20 p. 313 (PDF p. 25)",
        invariant_phases, "STABLE_EUTECTOID_T_K", [kelvin(730)], [kelvin(730)],
        "Commercial low-Si steel. Reported apparent eutectoid temperature for this bulk specimen, "
        "not a ternary invariant or tie line; no phase compositions and no supported ESPEI objective. "
        "X_C and X_MN are nominal ternary bulk coordinates; see the Table II assay.",
        commercial=True, T_C=730, reported_accuracy_K=3,
        alloy=10, raw_rows="source-data/Wells1938-holds.csv",
    )

    assay = next(row for row in raw("table-II") if row["alloy"] == "10")
    yield "assays", "commercial-bulk-assay", record(
        "Table II p. 296 (PDF p. 8), alloy 10", invariant_phases, "BULK_C_ASSAY_WT_PCT",
        298.15, [float(assay["C_average"])],
        "Bulk composition, no phase attribution; phase labels are experimental context only. "
        "298.15 K is an archive index, not the unreported assay temperature. X_C/X_MN "
        "use Fe balance after C and Mn only; measured Si, S and P are preserved in the assay.",
        commercial=True, raw_table="source-data/Wells1938-table-II.csv",
        reported_bulk_assay_wt_pct=assay,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    for folder, label, data in datasets():
        system = "3-ternary/C-Fe-Mn" if data["components"] == COMMERCIAL else "2-binary/C-Fe"
        chemical = system.split("/")[-1].upper()
        path = args.datasets_dir / system / folder / f"{chemical}-{data['output']}-{KEY}-{label}.json"
        text = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=4) + "\n"
        if args.check or path.exists():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Missing or different Wells record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
