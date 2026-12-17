"""Extract disabled Cp archives from the Rank and Joubert publisher workbooks."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


RANK_SHA256 = "047ddf18d3f4b55c7189f4cb75dc22cc1c2026c28420b867bbddded49b365344"
JOUBERT_SHA256 = "455752b82a51e4e62870d3d434fd5167fd14e9495b5c94582944cc9f709465b2"
RANK_SUPPLEMENT = "https://ars.els-cdn.com/content/image/1-s2.0-S0966979517308774-mmc1.xlsx"
JOUBERT_SUPPLEMENT = "https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000342-mmc1.xlsx"
RELATIONSHIP_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def read_sheets(path, expected_hash, sheet_names):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected_hash:
        raise ValueError(f"Workbook does not match the inspected snapshot: {path.name}")
    with ZipFile(path) as workbook:
        sheets = ET.fromstring(workbook.read("xl/workbook.xml")).findall(".//{*}sheet")
        relationships = {
            entry.get("Id"): entry.get("Target")
            for entry in ET.fromstring(workbook.read("xl/_rels/workbook.xml.rels"))
        }
        strings = [
            "".join(text.text for text in entry.iterfind(".//{*}t"))
            for entry in ET.fromstring(workbook.read("xl/sharedStrings.xml"))
        ]
        result = {}
        for sheet in sheets:
            name = sheet.get("name")
            if name not in sheet_names:
                continue
            target = relationships[sheet.get(RELATIONSHIP_ID)]
            xml = ET.fromstring(workbook.read(f"xl/{target}"))
            cells = {}
            for cell in xml.iterfind(".//{*}c"):
                value = cell.findtext("{*}v")
                if value is not None:
                    cells[cell.get("r")] = strings[int(value)] if cell.get("t") == "s" else value
            result[name] = cells
    return result


def write_csv(root, name, header, rows):
    path = root / "source-data" / name
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def write_archive(root, system, filename, *, phase, x_al, rows, output, bibtex, reference, source):
    destination = root / "datasets" / "2-binary" / system / "evaluated" / filename
    destination.parent.mkdir(parents=True, exist_ok=True)
    header = {
        "disabled": True,
        "components": [component.upper() for component in system.split("-")],
        "phases": [] if phase is None else [phase],
        "output": output,
    }
    metadata = {
        "bibtex": bibtex,
        "reference": reference,
        "source": source,
    }
    # Keep aligned arrays of source values compact and the metadata readable.
    values = [[float(row[-1])] for row in rows]
    value_lines = [
        json.dumps(values[i:i + 8], allow_nan=False)[1:-1]
        for i in range(0, len(values), 8)
    ]
    conditions = {"T": [float(row[-2]) for row in rows], "P": -1, "X_AL": x_al}
    middle = ',\n  "conditions": ' + json.dumps(conditions, allow_nan=False)
    middle += ',\n  "values": [[\n    ' + ",\n    ".join(value_lines) + "\n  ]],\n"
    text = json.dumps(header, indent=2)[:-2] + middle + json.dumps(metadata, indent=2)[2:]
    destination.write_text(text + "\n", encoding="utf-8")


def archive_rank(root, path):
    phases = {"Al2Fe": "AL2FE_AP19", "Al5Fe2": "AL5FE2_OC24", "Al13Fe4": "AL13FE4_MC102"}
    csv_name = "Rank2018-appendix-a-cp.csv"
    all_rows = []
    for sheet, cells in read_sheets(path, RANK_SHA256, phases).items():
        phase = phases[sheet]
        rows = []
        runs = []
        for address, label in cells.items():
            column = re.fullmatch(r"([B-S])1", address)
            if not column:
                continue
            column = column[1]
            # Keep the columns in worksheet order and preserve absent observations via their cell addresses.
            raw_run = [
                (sheet, label, f"A{i}", f"{column}{i}", cells[f"A{i}"], cells[f"{column}{i}"])
                for i in range(2, 118) if f"{column}{i}" in cells
            ]
            run = [row for row in raw_run if row[-1] != "--"]
            runs.append({"label": label, "column": column, "count": len(run)})
            rows.extend(run)
            all_rows.extend(raw_run)
        write_archive(
            root, "Al-Fe", f"AL-FE-CPM_INTERPOLATED_RUN-{phase}-Rank2018-appendix-a-held.json",
            phase=phase, x_al=[-1], rows=rows, output="CPM_INTERPOLATED_RUN", bibtex="RankEtAl2018AlFe",
            reference="Rank et al. (2018), Appendix A interpolated specimen/device Cp",
            source={
                "doi": "10.1016/j.intermet.2017.12.015",
                "url": RANK_SUPPLEMENT, "snapshot_sha256": RANK_SHA256, "worksheet": sheet,
                "audit": "source-data/Rank2018-Al-Fe.md#appendix-a-individual-run-values",
                "raw_csv": f"source-data/{csv_name}", "assays": "source-data/Rank2018-table-3.csv",
                "units": "J/(mol atoms K)", "classification": "interpolated calorimetry",
                "conditions_note": "P and X_AL index the archive only; see Table 3 for bulk assays.",
                "eligibility": "Shares the Table 6 measurements. Retain for run-level review only.",
                "runs_in_row_order": runs,
            },
        )
    write_csv(root, csv_name, ("sheet", "run", "T_cell", "Cp_cell", "T_K", "Cp_cell_as_printed"), all_rows)


def archive_joubert(root, path):
    series = {
        "Fe": ("Al-Fe", "Al3Fe", "Al75Fe25 [Illekova 02]", "AO", "AP", 85, "Fig. 4 (p. 8 / PDF p. 9)"),
        "Nb": ("Al-Nb", "Al3Nb", "[Illekova 2002]", "I", "J", 82, "Fig. 16 (p. 21 / PDF p. 22)"),
    }
    csv_name = "Joubert2023-Illekova2002-cp.csv"
    all_rows = []
    for sheet, cells in read_sheets(path, JOUBERT_SHA256, series).items():
        system, label, plot_label, t_col, cp_col, last, figure = series[sheet]
        rows = [
            (sheet, label, f"{t_col}{i}", f"{cp_col}{i}", cells[f"{t_col}{i}"], cells[f"{cp_col}{i}"])
            for i in range(11, last + 1)
        ]
        all_rows.extend(rows)
        filename = f"{system.upper()}-CPM_SECONDARY_DIGITIZATION-{label.upper()}-Illekova2002-via-Joubert2023-held.json"
        write_archive(
            root, system, filename,
            phase=None, x_al=[0.75], rows=rows, output="CPM_SECONDARY_DIGITIZATION",
            bibtex="JoubertKaplanSelleby2023Cp",
            reference="Joubert et al. (2023), workbook digitization attributed to Illeková et al. (2002)",
            source={
                "doi": "10.1016/j.calphad.2023.102562",
                "url": JOUBERT_SUPPLEMENT, "snapshot_sha256": JOUBERT_SHA256,
                "worksheet": sheet, "cells": f"{t_col}11:{cp_col}{last}", "figure": figure,
                "series_label": label, "figure_citation_label": plot_label, "primary_bibtex": "IllekovaGachonKuntz2002Cp",
                "audit": "source-data/Joubert2023-Illekova2002-cp.md",
                "raw_csv": f"source-data/{csv_name}", "units": "J/(mol K), as plotted",
                "conditions_note": "X_AL is the nominal source label, not a measured composition; P is an archive placeholder.",
                "eligibility": "Secondary readout; series identity, assay, and primary normalization unverified.",
            },
        )
    write_csv(root, csv_name, ("sheet", "series", "T_cell", "Cp_cell", "T_K", "Cp_J_per_mol_K_as_plotted"), all_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", type=Path, help="Rank Appendix A workbook (mmc1.xlsx)")
    parser.add_argument("--joubert", type=Path, help="Joubert Cp workbook (mmc1.xlsx)")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    if not (args.rank or args.joubert):
        parser.error("supply --rank, --joubert, or both")
    if args.rank:
        archive_rank(args.root, args.rank)
    if args.joubert:
        archive_joubert(args.root, args.joubert)
