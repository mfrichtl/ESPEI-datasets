"""Recover the plotted Rank (2018) DSC series from the verified article PDF."""

import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET


PDF_HASH = "28ef21456fad7427a381f1919fc74eed78b8f62f7e5e81f25dfc285c95589875"
RASTER_HASH = "bbd5f5f4bfa6d2d975a01d77021a05f5b3b014e47d9d24b0f26b4b24c8b90d7c"
NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
NOMINAL_AL = {1: 65.50, 2: 66.00, 3: 71.50, 4: 71.75, 5: 76.00, 6: 75.50}
PHASES = {"5": "AL2FE_AP19", "6a": "AL5FE2_OC24", "7": "AL5FE2_OC24", "8": "AL13FE4_MC102"}

# Legend crosswalk: alloy, device, measurement, center geometry, first path,
# exclusive end, stride. Indices count path elements in page drawing order.
ZETA = (
    (1, "204F1", "M1", "bar", 3101, 3252, 3),
    (1, "204F1", "M2", "bar", 554, 720, 3),
    (1, "204F1", "M3", "bar", 3253, 3364, 2),
    (1, "204F1", "M4", "bar", 453, 552, 2),
    (1, "404F1", "M1", "up", 720, 886, 2),
    (1, "404F1", "M2", "down", 886, 1056, 2),
    (1, "404C", "M1", "up", 1056, 1342, 2),
    (1, "404C", "M2", "down", 1342, 1648, 2),
    (1, "404C", "M3", "circle", 3000, 3099, 3),
    (2, "204F1", "M1", "bar", 1650, 1783, 3),
    (2, "204F1", "M2", "bar", 1785, 1933, 3),
    (2, "204F1", "M3", "bar", 1934, 2033, 2),
    (2, "204F1", "M4", "bar", 3365, 3476, 2),
    (2, "404F1", "M1", "up", 2033, 2215, 2),
    (2, "404F1", "M2", "down", 2215, 2395, 2),
    (2, "404C", "M1", "up", 2395, 2681, 2),
    (2, "404C", "M2", "down", 2681, 2939, 2),
    (2, "404C", "M3", "circle", 3590, 3710, 3),
    (2, "404C", "M4", "circle", 3710, 3809, 3),
)
ETA = (
    (3, "204F1", "M1", "bar", 2043, 2209, 3),
    (3, "204F1", "M2", "bar", 2379, 2536, 3),
    (3, "404F1", "M1", "up", 64, 206, 2),
    (3, "404F1", "M2", "down", 206, 356, 2),
    (3, "404C", "M1", "down", 356, 672, 2),
    (3, "404C", "M2", "up", 672, 978, 2),
    (3, "404C", "M3", "circle", 2698, 2797, 3),
    (4, "204F1", "M1", "bar", 1878, 2041, 3),
    (4, "204F1", "M2", "bar", 2211, 2377, 3),
    (4, "404F1", "M1", "up", 978, 1126, 2),
    (4, "404F1", "M2", "down", 1126, 1266, 2),
    (4, "404C", "M1", "up", 1266, 1552, 2),
    (4, "404C", "M2", "down", 1552, 1876, 2),
    (4, "404C", "M3", "circle", 2578, 2698, 3),
)

# Visually identified open circles, checked on the enlarged native JPEG.
# Pixel origin is the top-left pixel center. Leave merged/ambiguous marks out.
THETA = {
    5: [(719, 341), (729, 343), (738, 338), (748, 328), (757, 334),
        (767, 329), (776, 321), (786, 317), (796, 311), (806, 302),
        (815, 301), (825, 295), (834, 299), (844, 287), (853, 287),
        (862, 288), (920, 266)],
    6: [(722, 320), (732, 316), (743, 313), (753, 310), (764, 304),
        (775, 304), (785, 301), (796, 298), (806, 292), (817, 289),
        (827, 285), (838, 282), (848, 277), (859, 274), (869, 274),
        (921, 256), (964, 232), (975, 228), (985, 218), (995, 215),
        (1006, 206), (1016, 200), (1027, 191)],
}


def points(path):
    values = list(map(float, re.findall(NUMBER, path.attrib["d"])))
    vertices = list(zip(values[::2], values[1::2], strict=True))
    transform = path.get("transform")
    if transform:
        a, b, c, d, e, f = map(float, transform.removeprefix("matrix(").removesuffix(")").split(","))
        vertices = [(a*x+c*y+e, b*x+d*y+f) for x, y in vertices]
    return vertices


def bounds(path):
    xs, ys = zip(*points(path))
    return min(xs), max(xs), min(ys), max(ys)


def center(path):
    left, right, top, bottom = bounds(path)
    return (left+right)/2, (top+bottom)/2


def axis(first, last, low_value, high_value, index):
    return center(first)[index], center(last)[index], low_value, high_value


def calibrate(coordinate, scale):
    first, last, low, high = scale
    return low + (coordinate-first)*(high-low)/(last-first)


def make_row(figure, alloy, device, trace, status, coordinate, index, t_axis, y_axis):
    x, y = coordinate
    return {
        "figure": figure, "alloy": alloy, "device": device, "trace": trace,
        "nominal_Al_at_pct": NOMINAL_AL[alloy], "source_status": status,
        "x": round(x, 5), "y": round(y, 5), "svg_path_index": index,
        "T_K": round(calibrate(x, t_axis), 1),
        "value": round(calibrate(y, y_axis), 2),
    }


def plot_marker(path, geometry):
    left, right, top, bottom = bounds(path)
    width, height = right-left, bottom-top
    if geometry == "bar" and 1.55 < width < 2.05 and height < 0.13:
        return center(path)
    if geometry == "circle" and 1.05 < width < 1.65 and 1.05 < height < 1.65:
        return center(path)
    if geometry in ("up", "down") and 1.3 < width < 1.9 and 1.15 < height < 1.6:
        apex = top if geometry == "up" else bottom
        vertices = points(path)[:3]
        apex_x, apex_y = min(vertices, key=lambda point: abs(point[1]-apex))
        base_y = bottom if geometry == "up" else top
        return apex_x, (apex_y+2*base_y)/3
    raise ValueError(f"Unexpected {geometry} marker: {path.attrib}")


def vector_cp(figure, paths, groups, t_axis, cp_axis):
    rows = []
    for alloy, device, trace, geometry, start, end, stride in groups:
        status = "shown" if (figure, alloy, device, trace) != ("5", 1, "204F1", "M4") else "excluded_by_authors"
        for index in range(start, end, stride):
            coordinate = plot_marker(paths[index], geometry)
            rows.append(make_row(figure, alloy, device, trace, status, coordinate, index, t_axis, cp_axis))
    return rows


def theta_cp():
    return [
        make_row("8", alloy, "404C", "M3", "shown_partial", coordinate, None,
                 (113, 990, 223, 1323), (744, 43, 18, 36))
        for alloy, coordinates in THETA.items() for coordinate in coordinates
    ]


def signal(paths):
    rows = []
    for alloy, path_ids, x_ticks, y_ticks in (
        (3, (42, 43), (55, 64), (78, 89)),
        (4, (237, 238), (179, 188), (202, 213)),
    ):
        t_axis = axis(*(paths[i] for i in x_ticks), 480, 660, 0)
        y_axis = axis(*(paths[i] for i in y_ticks), 215, 270, 1)
        for cycle, index in enumerate(path_ids, 1):
            vertices = points(paths[index])
            if len(vertices) < 1000:
                raise ValueError("Unexpected DSC signal polygon")
            segments = list(zip(vertices, vertices[1:]))
            for temperature in range(480, 671, 2):
                x = calibrate(temperature, (480, 660, *t_axis[:2]))
                # The stroked line is represented by a narrow closed polygon.
                intersections = [
                    y1+(x-x1)*(y2-y1)/(x2-x1)
                    for (x1, y1), (x2, y2) in segments
                    if min(x1, x2) <= x < max(x1, x2)
                ]
                if len(intersections) >= 2 and max(intersections)-min(intersections) < 0.8:
                    y = (min(intersections)+max(intersections))/2
                    if 215 <= calibrate(y, y_axis) <= 270:
                        rows.append(make_row("7", alloy, "404F1", f"Cycle {cycle}", "shown",
                                             (x, y), index, t_axis, y_axis))
    return rows


def save(root, rows, label, figures, *, signal=False):
    units = "µV" if signal else "J/(mol atoms K)"
    value_key = "signal_uV" if signal else "Cp_J_per_mol_atoms_K"
    raw = root / "source-data" / f"Rank2018-{label}.csv"
    with raw.open("w", encoding="utf-8", newline="") as stream:
        header = list(rows[0])
        header[-1] = value_key
        writer = csv.DictWriter(stream, header, lineterminator="\n")
        writer.writeheader()
        writer.writerows({value_key if key == "value" else key: value for key, value in row.items()} for row in rows)

    target = root / "datasets/2-binary/Al-Fe/evaluated"
    for figure, locator in figures.items():
        selected = [row for row in rows if row["figure"] == figure]
        traces = []
        for row in selected:
            keys = ("alloy", "device", "trace", "nominal_Al_at_pct", "source_status")
            trace = {key: row[key] for key in keys}
            if traces and all(traces[-1][key] == trace[key] for key in keys):
                traces[-1]["count"] += 1
            else:
                traces.append({**trace, "count": 1})
        output = "DSC_SIGNAL_TRACE" if signal else "CPM_PLOT_TRACE"
        record = {
            "disabled": True,
            "components": ["AL", "FE"],
            "phases": [PHASES[figure]],
            "output": output,
            "conditions": {"T": [row["T_K"] for row in selected], "P": -1, "X_AL": [-1]},
            "values": [[[row["value"]] for row in selected]],
            "bibtex": "RankEtAl2018AlFe",
            "reference": f"Rank et al. (2018), Figure {figure}, digitized DSC series",
            "comments": (
                "Instrument voltage under the published heating protocol; no calibrated heat flow or Cp."
                if signal else "Shares the Table 6 measurements, except the run the authors discarded. Archive only."
            ),
            "source": {
                "doi": "10.1016/j.intermet.2017.12.015",
                "snapshot_sha256": PDF_HASH,
                "locator": locator,
                "audit": "source-data/Rank2018-Al-Fe.md#individual-plotted-dsc-series",
                "raw_csv": f"source-data/{raw.name}",
                "units": units,
                "pressure_composition": "Pressure unreported. P and X_AL placeholders index the archive only; bulk alloy assays are in Table 3.",
                "trace_blocks_in_row_order": traces,
            },
        }
        destination = target / f"AL-FE-{output}-{PHASES[figure]}-Rank2018-fig-{figure}-held.json"
        # Keep long flat coordinate and value arrays together, as in other archival records.
        text = json.dumps(record, ensure_ascii=False, allow_nan=False, indent=2)
        for name in ("conditions", "values"):
            expanded = json.dumps(record[name], ensure_ascii=False, allow_nan=False, indent=2)
            nested = expanded.replace("\n", "\n  ")
            text = text.replace(nested, json.dumps(record[name], allow_nan=False), 1)
        destination.write_text(text + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Rank et al. (2018), version of record")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1],
                        help="Dataset root with source-data and the evaluated directory")
    args = parser.parse_args()
    if sha256(args.pdf.read_bytes()).hexdigest() != PDF_HASH:
        parser.error("PDF does not match the verified version of record")
    with TemporaryDirectory() as folder:
        svg = Path(folder) / "pages.svg"
        jpeg_prefix = Path(folder) / "figure"
        subprocess.run(["pdftocairo", "-f", "6", "-l", "8", "-svg", args.pdf, svg], check=True)
        subprocess.run(["pdfimages", "-f", "8", "-l", "8", "-j", args.pdf, jpeg_prefix], check=True)
        if not any(sha256(file.read_bytes()).hexdigest() == RASTER_HASH for file in Path(folder).glob("*.jpg")):
            raise ValueError("Missing verified Figure 8 raster")
        page_set = ET.parse(svg).find("{*}pageSet")
        zeta, eta, cycles = [list(page.iterfind(".//{*}path")) for page in page_set]
        if (len(zeta), len(eta), len(cycles)) != (3965, 3424, 260):
            raise ValueError("SVG path order does not match extraction verified with Poppler 26.12.0")
        cp = vector_cp("5", zeta, ZETA, axis(zeta[3823], zeta[3834], 223, 1323, 0),
                       axis(zeta[3847], zeta[3856], 18, 36, 1))
        cp += vector_cp("6a", eta, ETA, axis(eta[2810], eta[2821], 223, 1323, 0),
                        axis(eta[2834], eta[2843], 18, 36, 1))
        cp += theta_cp()
        save(args.root, cp, "plotted-cp", {"5": "Printed p. 78/PDF p. 6, Fig. 5.",
                                         "6a": "Printed p. 79/PDF p. 7, Fig. 6(a).",
                                         "8": "Printed p. 80/PDF p. 8, Fig. 8 (isolated 404C M3 marks)."})
        save(args.root, signal(cycles), "plotted-dsc", {"7": "Printed p. 80/PDF p. 8, Figs. 7(a) and (b)."},
             signal=True)


if __name__ == "__main__":
    main()
