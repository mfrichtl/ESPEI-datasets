"""Build or verify Saitō et al. (1969) unary liquid data from the transcriptions."""

import argparse
import csv
import json
from pathlib import Path


SOURCE = Path(__file__).parent
MASS_G_MOL = dict(Ti=47.867, V=50.9415, Cr=51.9961, Mn=54.938044,
                  Fe=55.845, Co=58.933194, Ni=58.6934)
# Equation number, intercept, magnitude of printed 10^-3 slope, Celsius limits.
LEV = {
    "Ti": (2, 4.58, 0.226, 1720, 2100),
    "V": (3, 6.06, 0.320, 1920, 2190),
    "Cr": (4, 7.83, 0.723, 1890, 2230),
    "Mn": (5, 7.17, 0.930, 1660, 1900),
    "Fe": (6, 8.57, 0.853, 1800, 2150),
    "Co": (7, 9.57, 1.017, 1780, 2200),
    "Ni": (8, 9.81, 1.080, 1890, 2150),
}
POOLED = {"Fe": (8.58, 0.853), "Co": (9.42, 0.950), "Ni": (9.60, 0.991)}


def rows(name):
    with (SOURCE / f"Saito1969-{name}.csv").open() as stream:
        return list(csv.DictReader(stream))


def digitize(element, x, y):
    """Read the linear grids in the two crops specified in Saito1969.md."""
    if element in POOLED:
        # Fig. 8: verticals lean left and horizontals descend to the right.
        celsius = 1450 + (x - 30 + 0.012 * y) * 750 / 958
        density = 8 - (y - 17 - 0.010 * x) * 1.6 / 1017
    else:
        celsius = 1600 + (x - 32) * 100 / 154
        reference, offset = {"Cr": (6.3, 56), "V": (5.5, 437),
                             "Mn": (5.5, 437), "Ti": (4.2, 893)}[element]
        density = reference - (y - offset) / 760
    return round(celsius), round(density, 3)


def record(element, output, tag, celsius, values, units, locator, comment, **metadata):
    symbol = element.upper()
    enabled = output == "VM"
    pressure = {
        "Mn-loss": "1 atm nitrogen; separate loss experiment.",
        "table7": "P=0 is an index. Vapor pressure is the output.",
    }.get(tag, "101325 Pa nominal ambient index; absolute pressure not specified.")
    data = dict(
        disabled=not enabled, components=[symbol], phases=["LIQUID"], output=output,
        conditions={"P": 0 if tag == "table7" else 101325,
                    "T": [round(t + 273.15, 2) for t in celsius]},
        values=[[[value] for value in values]],
        reference=f"Saitō, Shiraishi and Sakuma (1969), {locator}",
        bibtex="Saito1969Levitation", comments=comment,
        source=dict(doi="10.2355/isijinternational1966.9.118",
                    snapshot_sha256="f33bce575aa973b6f018987b2f594ace187625c79f05df018dc871628cce3d5e",
                    audit="source-data/Saito1969.md", units=units, pressure=pressure,
                    temperature="T_K = T_degC + 273.15", **metadata),
    )
    if enabled:
        data["solver"] = dict(mode="manual", sublattice_site_ratios=[1],
                              sublattice_configurations=[[symbol]])
    else:
        data["conditions"][f"X_{symbol}"] = [1.0]
    folder = "evaluated" if tag in ("Mn-loss", "table7") else "volume"
    filename = f"{symbol}-{output}-LIQUID-Saito1969-{tag}.json"
    return Path("1-unary") / element / folder / filename, data


def density_records(element, method, points):
    lev = method == "LEV"
    figure = points[0]["figure"]
    locator = "Fig. 3 p. 121 PDF 4" if figure == "3" else "Fig. 8 p. 125 PDF 8"
    locator += ", " + element + (" levitation" if lev else " maximum bubble pressure")
    t, rho = zip(*(digitize(element, int(p["x_px"]), int(p["y_px"])) for p in points))
    errors = next(row for row in rows("table8") if row["metal"] == element)
    common = dict(
        raw_file="source-data/Saito1969-centers.csv", method=method,
        specimen="Nominal unary; raw assay in source-data/Saito1969-table2.csv, not a final assay.",
        reading="Approximate centers only. See audit for crop, precision and overlap exclusions.",
        uncertainty_percent=({k: float(v) for k, v in errors.items() if k != "metal"}
                             if lev else "Estimated ±0.7%; authors report larger scatter."),
    )
    if lev:
        eq, a, b, low, high = LEV[element]
        common["dependent_regression"] = dict(
            equation=eq, page="121 PDF 4", expression="rho_g_cm3 = a - b*1e-3*T_K",
            a=a, b=b, range_degC=[low, high],
        )
        if element in POOLED:
            a, b = POOLED[element]
            common["dependent_pooled_regression"] = dict(
                equation=18, page="125 PDF 8", expression="rho_g_cm3 = a - b*1e-3*T_K",
                a=a, b=b, range_degC=["melting point", high], methods=["LEV", "MBP"],
            )
    tag = f"fig{figure}-{method}"
    yield record(element, "MASS_DENSITY", tag, t, rho, "g/cm^3", locator,
                 "Raw digitization; unsupported directly. Same evidence as VM.", **common)
    mass = MASS_G_MOL[element]
    yield record(element, "VM", tag, t, [mass * 1e-6 / r for r in rho],
                 "m^3/mol atoms", locator,
                 "Opt-in unary StepLogVA with supplied V0. Preserve method groups. "
                 "Do not pool with replots, published regressions or Assael.",
                 molar_mass_g_mol=mass, conversion="VM = M_g_mol * 1e-6 / rho_g_cm3", **common)


def records():
    centers = rows("centers")
    for element in MASS_G_MOL:
        for method in ("LEV", "MBP"):
            points = [r for r in centers if r["element"] == element and r["method"] == method]
            if points:
                yield from density_records(element, method, points)
    for row in rows("table7"):
        temps = [int(row[f"T_C_{p}Torr"]) for p in (1, 10, 100)]
        yield record(row["metal"], "VAPOR_PRESSURE", "table7", temps, [1, 10, 100],
                     "Torr", "Table 7 p. 123 PDF 6",
                     "Secondary Honig [26] inputs for evaporation estimates. No gas phase or equilibrium assignment.",
                     raw_file="source-data/Saito1969-table7.csv",
                     maximum_experimental_temperature_degC=int(row["max_experiment_C"]))
    loss = rows("tables4-5")
    for field, output, units in [
        ("loss_g", "MASS_LOSS", "g"),
        ("net_g", "NET_MASS_LOSS", "g"),
        ("rate_mg_s", "EVAPORATION_RATE", "mg/s"),
        ("flux_mg_s_cm2", "EVAPORATION_FLUX", "mg/(s cm^2)"),
    ]:
        yield record("Mn", output, "Mn-loss", [int(r["T_C"]) for r in loss],
                     [float(r[field]) for r in loss], units, "Tables 4–5 p. 123 PDF 6",
                     "Same four kinetic experiments. Net loss corrects for heating; flux assumes spheres. "
                     "Table 5 p is an input in Torr, not chamber pressure. Neither mechanism resolved.",
                     raw_file="source-data/Saito1969-tables4-5.csv", column=field,
                     runs=[{k: float(v) for k, v in r.items()} for r in loss],
                     table5_variation_percent=[15.7, 19.0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, data in records():
        dest = args.datasets / path
        text = json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
        if args.check:
            if dest.read_text() != text:
                raise ValueError(f"Transcription mismatch: {path}")
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("x") as stream:
                stream.write(text)
