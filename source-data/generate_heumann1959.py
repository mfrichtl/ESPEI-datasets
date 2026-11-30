"""Replay Heumann and Große-Wördemann's primary Fe–C records without fitting."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREFIX = "Heumann1959"
BASE = Path("2-binary/C-Fe")
FCC, GRAPHITE, CEMENTITE = "FCC_A1", "GRAPHITE", "CEMENTITE_D011"
AUDIT = "source-data/Heumann1959-stable-metastable-equilibria.md"
PRESSURE = "Pressure at the observation was not reported; 101325 Pa is a nominal index only."


def raw(label):
    with (HERE / f"{PREFIX}-{label}.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def read_axis(coordinate, ticks, values):
    for (p0, v0), (p1, v1) in zip(zip(ticks, values), zip(ticks[1:], values[1:])):
        if p0 <= coordinate <= p1:
            return v0 + (v1 - v0) * (coordinate - p0) / (p1 - p0)
    raise ValueError(f"Pixel {coordinate} outside calibrated axis")


def mole_fraction(wt_pct):
    w = wt_pct / 100
    return round((w / 12.011) / (w / 12.011 + (1 - w) / 55.845), 12)


def kelvin(t_c):
    return round(t_c + 273.15, 2)


def record(label, locator, phases, output, temperatures, values, comments, *, disabled=True, x_index=0.0):
    return {
        "disabled": disabled,
        "components": ["C", "FE", "VA"],
        "phases": phases,
        "output": output,
        "conditions": {"P": 101325, "T": temperatures, **({"X_C": [x_index]} if output != "ZPF" else {})},
        "values": values if output == "ZPF" else [[[value] for value in values]],
        "reference": f"Heumann and Große-Wördemann (1959), {locator}",
        "bibtex": PREFIX,
        "comments": comments,
        "source": {
            "doi": "10.1002/srin.195902819",
            "snapshot_sha256": "3a8b379e95f27235aeba40fd9530c06c39d29eb3804c088dce242380e0235167",
            "locator": locator,
            "raw_table": f"source-data/{PREFIX}-{label}.csv",
            "audit": AUDIT,
            "pressure_convention": PRESSURE,
        },
    }


def datasets():
    for partner in (GRAPHITE, CEMENTITE):
        rows = [row for row in raw("fig-6") if row["partner"] == partner]
        wt_pct = [
            round(read_axis(int(row["x_px"]), (111, 325, 539, 752, 965), (0, .5, 1, 1.5, 2)), 2)
            for row in rows
        ]
        out = record(
            "fig-6", "Fig. 6, p. 38 (PDF p. 4), authors' own half-filled markers",
            [FCC, partner], "ZPF", [kelvin(int(row["T_C"])) for row in rows],
            [[[FCC, ["C"], [mole_fraction(w)]], [partner, ["C"], [None]]] for w in wt_pct],
            "FCC-side solvus from knees of high-temperature X-ray (311) film-spacing isotherms "
            "in Fig. 5. The second phase is assigned from the authors' specimen preparation and "
            "microstructure, not assayed. " + (
                "Stable graphite-buffered arm." if partner == GRAPHITE else
                "Metastable cementite arm; evaluate with graphite suppressed."
            ),
            disabled=False,
        )
        out["broadcast_conditions"] = False
        out["source"]["digitized_FCC_C_wt_pct"] = wt_pct
        out["source"]["graphic_read_resolution_wt_pct"] = 0.01
        yield BASE / f"zpf/C-FE-ZPF-{FCC}-{partner}-{PREFIX}-fig-6.json", out

    rows = raw("fig-5")
    out = record(
        "fig-5", "Fig. 5, p. 38 (PDF p. 4), open symbols", [FCC],
        "XRD_311_BACK_REFLECTION_LINE_SPACING_MM", [kelvin(int(row["T_C"])) for row in rows],
        [round(read_axis(int(row["y_px"]), (57, 200, 346, 491, 637), (264, 260, 256, 252, 248)), 1)
         for row in rows],
        "Distance between FCC (311) back-reflection lines on the film in mm, not lattice "
        "parameter or interplanar spacing. May contain other phases; the bulk alloy labels are "
        "aligned in source metadata rather than taken as FCC compositions. X_C is an archive "
        "index only. Unsupported structural observable underlying the Fig. 6 solvi.",
    )
    out["source"]["bulk_C_wt_pct_in_array_order"] = [float(row["bulk_C_wt_pct"]) for row in rows]
    yield BASE / f"evaluated/C-FE-{out['output']}-{PREFIX}-fig-5.json", out

    for specimen, phases in (("alloy", [FCC, "LIQUID", CEMENTITE]), ("cementite", [CEMENTITE, GRAPHITE, "LIQUID"])):
        rows = [row for row in raw("fig-4") if row["specimen"] == specimen]
        t_c = [
            round(read_axis(int(row["y_px"]), (69, 265, 462, 660, 859, 1060, 1257),
                            (1600, 1500, 1400, 1300, 1200, 1100, 1000)))
            for row in rows
        ]
        minutes = [
            round(read_axis(int(row["x_px"]), (137, 329, 519, 710), (0, 5, 10, 15)), 2)
            for row in rows
        ]
        out = record(
            "fig-4", "Fig. 4, p. 37 (PDF p. 3), " + ("open circles" if specimen == "alloy" else "filled circles"),
            phases, "HEATING_ELAPSED_TIME_MIN", [kelvin(t) for t in t_c], minutes,
            "Thermal-analysis heating trace; plotted elapsed time and temperature, not a Cp, "
            "enthalpy, or phase-equilibrium constraint. Phases name the process context only. "
            "X_C is an archive index; " + (
                "caption labels the alloy about 4.3 wt% C." if specimen == "alloy" else
                "sample is 6.5 g of isolated cementite with excess carbon and ~2–3% Fe, not pure Fe3C."
            ),
        )
        out["source"]["heating_rate_range_K_per_min"] = [30, 40]
        yield BASE / f"evaluated/C-FE-{out['output']}-{PREFIX}-fig-4-{specimen}.json", out

    for row in raw("printed-values"):
        kind, series = row["observand"], row["series"]
        t = kelvin(float(row["T_C"]))
        partner = GRAPHITE if series == "stable" else CEMENTITE
        value = float(row["value"])
        x_index = 0.0
        if kind == "cooling_arrest":
            phases = ["LIQUID", FCC, partner]
            output, value = "COOLING_ARREST_T_K", kelvin(value)
            comments = (
                "Cooling arrest at ~10–15 K/min assigned to the named eutectic reaction. "
                "Comparison only: no equilibrium temperature uncertainty or coexisting compositions reported."
            )
        elif kind.startswith("extrapolated"):
            phases = [FCC, partner, "BCC_A2" if kind.endswith("eutectoid_FCC") else "LIQUID"]
            output, value = "EXTRAPOLATED_FCC_SOLUBILITY_X_C", mole_fraction(value)
            comments = (
                "Authors' extrapolation beyond the five Fig. 6 isotherms; FCC composition only, "
                "not independently measured. For eutectics T is the associated cooling arrest."
            )
        else:
            phases, output = [FCC], "FCC_LATTICE_PARAMETER_KX"
            comments = (
                "Reported lattice parameter in historical kX. Unsupported structural comparison. " + (
                    "Carbon-saturated FCC; the text does not identify the saturation partner. "
                    "X_C is an archive index only." if series == "saturated" else
                    "Bulk composition 0.02 wt% C, not pure Fe."
                )
            )
            if series != "saturated":
                x_index = mole_fraction(0.02)
        page = int(row["printed_page"])
        out = record(
            "printed-values", f"text, p. {page} (PDF p. {page - 34})", phases, output, t,
            [value], comments, x_index=x_index,
        )
        out["source"].update({
            "series": series, "observand": kind, "reported_value": float(row["value"]), "reported_unit": row["unit"],
        })
        if kind == "cooling_arrest":
            out["source"]["cooling_rate_range_K_per_min"] = [10, 15]
        yield BASE / f"evaluated/C-FE-{output}-{PREFIX}-{kind}-{series}.json", out


def render(data):
    return "{\n" + ",\n".join(
        f'    "{key}": ' + json.dumps(
            value, ensure_ascii=False, allow_nan=False, indent=4 if key == "source" else None,
        ).replace("\n", "\n    ")
        for key, value in data.items()
    ) + "\n}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    for relative, data in datasets():
        path = args.datasets_dir / relative
        text = render(data)
        if args.check or path.exists():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Missing or different Heumann–Große-Wördemann record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
