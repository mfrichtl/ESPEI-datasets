"""Reproduce the held Saito & Sakuma tables and figure readings."""

import argparse
import csv
import json
from pathlib import Path


STEM = "SaitoSakuma1967"
# Figure, intercept, slope magnitude in 10^-4, g/mol, x at 1000/2200 C,
# and two (y, g/cm^3) grid intersections, full 2000 px page.
LIQUID = {
    "Fe": (2, 8.50, 8.17, 55.845, 785, 1258, 460, 7.0, 578, 6.4),
    "Co": (3, 9.51, 9.88, 58.933194, 782, 1275, 878, 8.0, 1081, 7.0),
    "Ni": (4, 9.64, 10.00, 58.6934, 784, 1270, 1407, 8.0, 1568, 7.2),
}


def rows(name):
    with Path(__file__).with_name(f"{STEM}-{name}.csv").open() as stream:
        return list(csv.DictReader(stream))


def record(element, tag, output, unit, values, locator, comment, *,
           temperatures=None, phases=("LIQUID",), **metadata):
    symbol = element.upper()
    if temperatures is None:
        temperatures = list(range(1, len(values) + 1))
        metadata["temperature"] = "Ordinal index only; no absolute temperature assigned."
    if len(temperatures) != len(values):
        raise ValueError(f"Unaligned {element} {tag} {output}")
    source = dict(
        doi="10.2320/jinstmet1952.31.10_1140",
        snapshot_sha256="db8ccb9275e184ebbf65cbe995986e4f71ebaba404848caa6b76dc5131a34229",
        audit=f"source-data/{STEM}.md", units=unit,
        pressure="P=0 is an index, not vacuum; absolute pressure not assigned.",
        **metadata,
    )
    data = dict(
        disabled=True, components=[symbol], phases=phases, output=output,
        conditions={"P": 0, "T": temperatures, f"X_{symbol}": [1.0]},
        values=[[[value] for value in values]],
        reference=f"Saito and Sakuma (1967), {locator}", bibtex=STEM,
        comments=comment, source=source,
    )
    name = f"{symbol}-{output}-{'-'.join(phases)}-{STEM}-{tag}.json"
    return Path("1-unary") / element / "evaluated" / name, data


def table_records():
    estimates = rows("table3")
    for row in rows("table2"):
        el = row["metal"]
        solid = "BCC_A2" if el == "Fe" else "FCC_A1"
        tm = round(float(row["Tm_C"]) + 273.15, 2)
        printed = {key: float(value) if value else None
                   for key, value in row.items() if key != "metal"}
        for phase, col, kind in [
            (solid, "Vs_cm3_mol", "Solid volume quoted from earlier diffraction work"),
            ("LIQUID", "Vl_cm3_mol", "Liquid volume extrapolated to melting"),
        ]:
            yield record(el, "table2", "VM", "m^3/mol atoms", [printed[col] * 1e-6],
                         "Table 2 p. 1142 PDF 3", kind + "; not a measured liquid/solid pair.",
                         temperatures=[tm], phases=[phase], column=col,
                         printed_cm3_mol=printed[col], conversion="cm^3/mol times 1e-6",
                         raw_file=f"source-data/{STEM}-table2.csv")
        yield record(
            el, "table2", "FUSION_VOLUME_FRACTION", "dimensionless",
            [printed["volume_percent"] / 100], "Table 2 p. 1142 PDF 3",
            "Printed (Vl−Vs)/Vs as fraction. Preserve discrepancies, especially Ni. "
            "Heat and entropy are secondary; delta is their reported entropy/volume-fraction quotient.",
            temperatures=[tm], phases=[solid, "LIQUID"], as_printed=printed,
            raw_file=f"source-data/{STEM}-table2.csv",
            thermochemical_reference="ElliottGleiser1960" if el == "Fe" else "KubaschewskiEtAl1950Fusion",
            solid_volume_reference={"Fe": 8, "Co": 9, "Ni": 10}[el],
            delta_units="Table heading cal/mol; text cal/deg. See audit.",
        )
        density = [r[f"{el}_g_cm3"] for r in estimates]
        yield record(
            el, "table3", "CRITICAL_TEMPERATURE_ESTIMATE", "K",
            [int(r[f"{el}_K"]) for r in estimates], "Table 3 p. 1143 PDF 4",
            "Three alternative extrapolations, not observed critical states. Paired densities "
            "estimated by rectilinear diameter. Null denotes a printed dash.",
            phases=("LIQUID", "GAS"), methods=[r["method"] for r in estimates],
            critical_density_g_cm3=[float(d) if d else None for d in density],
            raw_file=f"source-data/{STEM}-table3.csv",
        )
    for row in rows("table4"):
        yield record(
            row["element"], "table4", "REDUCED_BOILING_GAP", "dimensionless",
            [float(row["fraction"])], "Table 4 p. 1143 PDF 4",
            "Calculated (Tc−Tbp)/Tc. Phase labels index the fluid pair only. "
            "No separate boiling point, pressure or critical temperature inferred.",
            phases=("LIQUID", "GAS"), raw_file=f"source-data/{STEM}-table4.csv",
        )


def figure_records():
    for row in rows("figures"):
        fig, el, series = int(row["figure"]), row["element"], row["series"]
        if series in {"ambiguous_scale", "unresolved_baseline"}:
            continue
        xy = [tuple(map(int, pair.split(":"))) for pair in row["x_y_pairs"].split()]
        tag = f"fig{fig}-{series}"
        page = 2 if fig < 5 else 4
        loc = f"Fig. {fig} p. {1139 + page} PDF {page}, {series}"
        provenance = dict(raw_file=f"source-data/{STEM}-figures.csv", series=series)
        if fig < 5:
            expected, a, b, mass, x0, x1, y0, d0, y1, d1 = LIQUID[el]
            if fig != expected:
                raise ValueError(f"Wrong element for Fig. {fig}")
            temps = [round((x - x0) * 1200 / (x1 - x0)) + 1273.15 for x, _ in xy]
            density = [round(d0 + (y - y0) * (d1 - d0) / (y1 - y0), 3) for _, y in xy]
            for prop, unit, values in [
                ("MASS_DENSITY", "g/cm^3", density),
                ("VM", "m^3/mol atoms", [mass * 1e-6 / d for d in density]),
            ]:
                yield record(
                    el, tag, prop, unit, values, loc,
                    "Approximate open-circle readings, nominal unary levitation. Likely shared "
                    "with Saito1969Levitation Fig. 8 LEV. No independent fit weight.",
                    temperatures=temps, molar_mass_g_mol=mass, conversion="VM = M * 1e-6 / rho_g_cm3",
                    assay=f"source-data/{STEM}-table1.csv",
                    regression=dict(equation=fig - 1, page="1142 PDF 3",
                                    expression="rho_g_cm3 = a - b*1e-4*T_K", a=a, b=b,
                                    range_degC=["melting point", 2200]), **provenance,
                )
        elif fig == 5:
            yield record(
                el, tag, "REDUCED_VAPORIZATION_ENTROPY_READOUT", "printed dHv/T axis; units unstated",
                [round(52 - (y - 1140) * 36 / 429, 1) for _, y in xy], loc,
                "Grosse [17] replot. Only the unambiguous upper scale; no SI conversion.",
                phases=("LIQUID", "GAS"), reduced_T=[round(.1 + (x - 216) * .9 / 420, 3)
                                                     for x, _ in xy], **provenance,
            )
        elif fig == 6:
            phase = "LIQUID" if series.endswith("upper") else "GAS"
            yield record(
                el, tag, "MASS_DENSITY", "g/cm^3",
                [round((1179 - y) * 14 / 320, 2) for _, y in xy], loc,
                "Mercury diagram: secondary replot for squares, calculated ideal gas for filled circles.",
                temperatures=[round((x - 779) * 2000 / 461) for x, _ in xy],
                phases=[phase], **provenance,
            )
        else:
            yield record(
                el, tag, "LIQUID_RANGE_DIAGRAM_DENSITY", "g/cm^3",
                [round((1681 - y) * 7 / 318, 2) for _, y in xy], loc,
                "Samples of a tentative model curve, not observations. Fluid pair indexes "
                "the diagram, not an equilibrium constraint. CG caption/branch ambiguous.",
                temperatures=[1000 + round((x - 780) * 5500 / 503) for x, _ in xy],
                phases=("LIQUID", "GAS"), **provenance,
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, data in (*table_records(), *figure_records()):
        dest = args.datasets / path
        text = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.check:
            if dest.read_text() != text:
                raise ValueError(f"Transcription mismatch: {path}")
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("x") as stream:
                stream.write(text)
