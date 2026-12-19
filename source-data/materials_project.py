"""Read-only MP discovery and reviewed, disabled ESPEI snapshots. See MaterialsProject.md."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
from urllib.parse import unquote

import requests


API = "https://api.materialsproject.org/"
BUCKET = "materialsproject-parsed"
SUMMARY = ("material_id,formula_pretty,chemsys,composition,nsites,symmetry,volume,"
           "has_props,phonon_IDs,theoretical,builder_meta,deprecated")
COMMON = "material_id,origins,warnings,last_updated,builder_meta"
FIELDS = {
    "summary": SUMMARY + ",structure,origins,warnings,task_ids,dos,band_gap,is_metal,efermi,density",
    "thermo": COMMON + ",thermo_type,energy_type,entries,energy_per_atom,uncorrected_energy_per_atom,"
              "formation_energy_per_atom,energy_above_hull,is_stable,decomposes_to,nsites,composition",
    "magnetism": COMMON + ",ordering,is_magnetic,magmoms,total_magnetization,"
                 "total_magnetization_normalized_formula_units,num_magnetic_sites,nsites,composition",
    "elasticity": COMMON + ",state,structure,elastic_tensor,compliance_tensor,bulk_modulus,"
                  "shear_modulus,young_modulus,universal_anisotropy,homogeneous_poisson,"
                  "sound_velocity,thermal_conductivity,debye_temperature,fitting_method",
    "provenance": COMMON + ",database_IDs,theoretical,references",
}
TASK_FIELDS = ("task_id,batch_id,run_type,task_type,calc_type,nsites,formula_pretty,composition,"
               "input,output,completed_at,vasp_version")
UNITS = {
    "thermo": "eV/atom; energy_per_atom includes corrections; entries energy and correction in eV/cell",
    "structure": "lattice and xyz Å; abc fractional; cell volume Å³; density g/cm³",
    "magnetism": "μB per source cell; normalized_formula_units per reduced formula; magmoms as supplied",
    "elasticity": "C, K, G in GPa; compliance in TPa^-1; Young in Pa; Debye in K; "
                  "longitudinal/transverse m/s; Clarke/Cahill W/(m K); Snyder fields as supplied",
    "eos": "source energies eV, volumes Å³; normalization and B0 units require review, see MaterialsProject.md",
    "electronic_dos": "energies and efermi in eV; spin channels in states/eV per DOS cell",
    "phonons": "frequency THz; density per THz as supplied, no renormalization or truncation",
    "tasks": "VASP inputs as supplied; output energy eV/cell, energy_per_atom eV/atom, moment μB",
}


def encode(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False, allow_nan=False)


def digest(data):
    return hashlib.sha256(encode(data).encode()).hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False)
    # Keep long numeric spectra compact without changing precision.
    text = re.sub(r"\[\s*([-+0-9.eE,\s]+)\]", lambda m: "[" + " ".join(m[1].split()) + "]", text)
    if json.loads(text) != data:
        raise ValueError("Formatting changed source data")
    with path.open("x", encoding="utf-8") as stream:
        stream.write(text + "\n")


def mp_number(identifier):
    """MP's documented base-26 alias; retain the API ID as well."""
    token = identifier.removeprefix("mp-")
    if token.isdigit():
        return int(token)
    if not re.fullmatch("[a-z]+", token):
        raise ValueError("Unsupported MP identifier")
    result = 0
    for letter in token:
        result = 26 * result + ord(letter) - ord("a")
    return result


def fetch(url, params, key=None):
    headers = {"X-API-KEY": key} if key else {}
    if key and not url.startswith(API):
        raise ValueError("Unexpected API host")
    response = requests.get(url, params=params, headers=headers, timeout=90, allow_redirects=False)
    if response.status_code != 200:
        raise RuntimeError(f"{url}: HTTP {response.status_code}")
    if key and key.encode() in response.content:
        raise ValueError("Unexpected credential in response")
    return response.json()


def query(key, name, fields, **params):
    # Small explicit scopes. Never treat a truncated response as a complete search.
    result = fetch(API + "materials/" + name + "/", dict(params, _fields=fields, _limit=1000), key)
    rows = result["data"]
    if len(rows) >= 1000 or result["meta"].get("total_doc", len(rows)) != len(rows):
        raise ValueError(f"Split this {name} search into smaller requests")
    return rows


def inventory(key, systems):
    release = fetch(API + "heartbeat", {})["db_version"]
    records = {}
    for system in systems:
        if not re.fullmatch(r"[A-Z][a-z]?(?:-[A-Z][a-z]?)*", system):
            raise ValueError("Use element symbols separated by hyphens")
        for row in query(key, "summary", SUMMARY, chemsys=system, deprecated="false"):
            if row["chemsys"] != system or row["deprecated"]:
                raise ValueError("Unexpected chemical system or deprecated record")
            mid = row["material_id"]
            if mid in records:
                raise ValueError("Duplicate system or material")
            records[mid] = {
                "mp_number": mp_number(mid), "system": system, "formula": row["formula_pretty"],
                "space_group": row["symmetry"]["number"], "symbol": row["symmetry"]["symbol"],
                "nsites": row["nsites"], "theoretical": row["theoretical"],
                "license": row["builder_meta"]["license"],
                "available": sorted(k for k, v in row["has_props"].items() if v),
            }
    references = {}
    for element in sorted({e for system in systems for e in system.split("-")}):
        for item in query(key, "thermo", "material_id,thermo_type,formation_energy_per_atom",
                          chemsys=element, is_stable="true"):
            if item["formation_energy_per_atom"] == 0:
                references.setdefault(item["thermo_type"], {})[element] = item["material_id"]
    return {"release": release, "systems": systems, "inventory": dict(sorted(records.items())),
            "elemental_references": references}


def subset(obj, keys):
    return {k: obj[k] for k in keys.split() if k in obj}


def task_evidence(task):
    if task["batch_id"] == "gnome_r2scan_statics":
        raise ValueError("Restricted task; review terms separately")
    # Avoid run directories and other infrastructure metadata.
    inp, out = task.pop("input"), task.pop("output")
    task["input"] = subset(inp, "incar kpoints nkpoints potcar_spec is_hubbard hubbards")
    task["input"]["incar"].pop("SYSTEM", None)
    task["output"] = subset(out, "energy energy_per_atom efermi bandgap is_metal structure")
    task["outcar"] = subset(out.get("outcar") or {}, "is_stopped total_magnetization magnetization")
    return task


def check_energy(row, tasks):
    entry = row["entries"][row["energy_type"]]
    task = tasks[entry["data"]["task_id"]]
    atoms = sum(entry["composition"].values())
    if entry["data"]["license"] != "BY-C" or task["composition"] != entry["composition"]:
        raise ValueError("Check license and energy task composition")
    if (atoms != row["nsites"] or task["outcar"].get("is_stopped")
            or task["run_type"].casefold() != entry["data"]["run_type"].casefold()
            or entry["data"]["material_id"] != row["material_id"]):
        raise ValueError(f"Check task state, method, cell and material for {row['material_id']}")
    for actual, expected in [
        (entry["energy"], task["output"]["energy"]),
        (entry["energy"] / atoms, row["uncorrected_energy_per_atom"]),
        ((entry["energy"] + entry["correction"]) / atoms, row["energy_per_atom"]),
    ]:
        if not math.isclose(actual, expected, abs_tol=1e-7):
            raise ValueError(f"Energy mismatch for {row['material_id']} {row['thermo_type']}")


def collect(key, plan, scan):
    chosen = plan["materials"]
    docs = {}
    for mid, (formula, sg, sites, phase) in chosen.items():
        item = scan["inventory"][mid]
        if [item["formula"], item["space_group"], item["nsites"]] != [formula, sg, sites]:
            raise ValueError(f"Review changed structure {mid}")
        if item["license"] != "BY-C" or not re.fullmatch("[A-Z][A-Z0-9_]+", phase):
            raise ValueError(f"Review license or phase label {mid}")
        docs[mid] = {"phase": phase, "thermo": {}, "phonons": []}
    for start in range(0, len(chosen), 30):
        batch = list(chosen)[start:start + 30]
        for name, fields in FIELDS.items():
            for row in query(key, name, fields, material_ids=",".join(batch)):
                mid = row["material_id"]
                info = row["builder_meta"]
                if mid not in batch or info["database_version"] != plan["release"]:
                    raise ValueError(f"Unexpected release or material in {name}")
                if info["license"] not in ("BY-C", None):
                    raise ValueError("Review restricted data before use")
                if name == "thermo":
                    target, field = docs[mid]["thermo"], row["thermo_type"]
                else:
                    target, field = docs[mid], name
                if field in target:
                    raise ValueError(f"Duplicate {mid} {field}")
                target[field] = row
    wanted = set()
    eos_ids = {}
    phonon_ids = {}
    for mid, doc in docs.items():
        summary = doc["summary"]
        if not doc["thermo"] or summary["deprecated"] or "provenance" not in doc:
            raise ValueError(f"Missing required source for {mid}")
        for prop in ["magnetism", "elasticity"]:
            if summary["has_props"].get(prop) and prop not in doc:
                raise ValueError(f"Missing advertised {prop} for {mid}")
        ids = {e["data"]["task_id"] for t in doc["thermo"].values() for e in t["entries"].values()}
        ids.update(o["task_id"] for o in summary["origins"] if o["name"] == "structure")
        ids.update(o["task_id"] for o in doc.get("magnetism", {}).get("origins", []))
        if summary["has_props"].get("dos") and not summary["dos"]:
            raise ValueError(f"No task for advertised DOS {mid}")
        if summary["dos"]:
            ids.add(summary["dos"]["task_id"])
        if summary["has_props"].get("eos"):
            eos_ids[mid.removeprefix("mp-")] = mid
            ids.add(mid.removeprefix("mp-"))
        if summary["has_props"].get("phonon") and not summary["phonon_IDs"]:
            raise ValueError(f"No identifiers for advertised phonons {mid}")
        for method, identifiers in (summary["phonon_IDs"] or {}).items():
            for identifier in identifiers:
                phonon_ids[method, identifier] = mid
        if not ids.issubset(summary["task_ids"]):
            raise ValueError(f"Unlinked task for {mid}: {ids.difference(summary['task_ids'])}")
        doc["task_ids"] = sorted(ids)
        wanted.update(ids)
    tasks = {}
    for start in range(0, len(wanted), 15):
        ids = sorted(wanted)[start:start + 15]
        for task in query(key, "tasks", TASK_FIELDS, task_ids=",".join(ids)):
            tasks[task["task_id"]] = task_evidence(task)
    for doc in docs.values():
        doc["tasks"] = {i: tasks[i] for i in doc.pop("task_ids")}
        for row in doc["thermo"].values():
            check_energy(row, tasks)
    if eos_ids:
        for row in query(key, "eos", "task_id,energies,volumes,eos", task_ids=",".join(eos_ids)):
            docs[eos_ids.pop(row["task_id"])]["eos"] = row
        if eos_ids:
            raise ValueError("EOS flag without matching original task; review separately")
    if phonon_ids:
        fields = ("identifier,phonon_method,structure,code,formula_units,volume_per_formula_unit,"
                  "total_dft_energy,supercell_matrix,primitive_matrix,sum_rules_breaking,last_updated")
        for row in query(key, "phonon", fields, identifiers=",".join(sorted({i for _, i in phonon_ids}))):
            docs[phonon_ids.pop((row["phonon_method"], row["identifier"]))]["phonons"].append(row)
        if phonon_ids:
            raise ValueError("Unresolved phonon links")
    for doc in docs.values():
        check_references(doc, docs, scan["elemental_references"])
    return docs


def check_references(doc, docs, references):
    """Require the actual unary zeros for each MP scheme, not LC-steels SER."""
    doc["reference_ids"] = {}
    composition = doc["summary"]["composition"]
    for scheme, row in doc["thermo"].items():
        ids = {el: references[scheme][el] for el in composition}
        missing = set(ids.values()) - docs.keys()
        if missing:
            raise ValueError(f"Include {scheme} unary references in the plan: {sorted(missing)}")
        refs = {el: docs[mid]["thermo"][scheme] for el, mid in ids.items()}
        if any(set(r["composition"]) != {el} or r["formation_energy_per_atom"] != 0
               for el, r in refs.items()):
            raise ValueError("Invalid elemental reference")
        energy = sum(refs[el]["energy_per_atom"] * n for el, n in composition.items())
        formation = row["energy_per_atom"] - energy / sum(composition.values())
        if not math.isclose(formation, row["formation_energy_per_atom"], abs_tol=1e-7):
            raise ValueError(f"Cannot reproduce {scheme} formation energy for {row['material_id']}")
        doc["reference_ids"][scheme] = ids


def spectra(kind, version, targets):
    """Read only linked DOS rows from a complete public Delta checkpoint."""
    if not targets:
        return
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.fs as fs
    import pyarrow.parquet as pq

    store = fs.S3FileSystem(anonymous=True, region="us-east-1")
    prefix = {"electronic": "core/electronic-structure/total-dos",
              "phonon": "phonon/electronic-structure/dos"}[kind]
    root = f"{BUCKET}/{prefix}/"
    path = root + f"_delta_log/{version:020}.checkpoint.parquet"
    files = pq.ParquetFile(path, filesystem=store).read(columns=["add"]).to_pylist()
    found = set()
    for change in files:
        add = change["add"]
        if not add:
            continue
        if add.get("deletionVector"):
            raise ValueError("Unsupported Delta deletion vector")
        partition = add["partitionValues"][0][1]
        ids = {i for p, i in targets if p == partition}
        if not ids:
            continue
        obj = root + unquote(add["path"])
        parquet = pq.ParquetFile(obj, filesystem=store, pre_buffer=True)
        for group in range(parquet.num_row_groups):
            stats = parquet.metadata.row_group(group).column(0).statistics
            if stats and stats.has_min_max and not any(stats.min <= i <= stats.max for i in ids):
                continue
            table = parquet.read_row_group(group)
            selected = table.filter(pc.is_in(table["identifier"], value_set=pa.array(sorted(ids))))
            for row in selected.to_pylist(maps_as_pydicts="strict"):
                key = partition, row["identifier"]
                if key in found:
                    raise ValueError(f"Duplicate DOS {key}")
                found.add(key)
                data = row["dos"] if kind == "phonon" else row
                axis, values = (("frequencies", "densities") if kind == "phonon"
                                else ("energies", "spin_up_densities"))
                if not data[axis] or len(data[axis]) != len(data[values]):
                    raise ValueError(f"Invalid DOS shape for {key}")
                targets[key][kind + "_dos"] = {
                    "source": "s3://" + obj, "checkpoint": version, "row_group": group,
                    "identifier": key[1], "partition": partition, "row_sha256": digest(row),
                    "data": data,
                }
    if found != set(targets):
        raise ValueError(f"Unresolved {kind} DOS: {set(targets) - found}")


def add_spectra(docs, checkpoints):
    electronic, phonons = {}, {}
    for doc in docs.values():
        dos = doc["summary"]["dos"]
        if dos:
            task = dos["task_id"]
            electronic[doc["tasks"][task]["run_type"], task] = doc
        for ph in doc["phonons"]:
            phonons[ph["phonon_method"], ph["identifier"]] = ph
    spectra("electronic", checkpoints["electronic"], electronic)
    spectra("phonon", checkpoints["phonon"], phonons)


def check_structure(structure, composition):
    amounts = {}
    for site in structure["sites"]:
        for sp in site["species"]:
            amounts[sp["element"]] = amounts.get(sp["element"], 0) + sp["occu"]
    if amounts.keys() != composition.keys() or any(
        not math.isclose(n / sum(amounts.values()), composition[el] / sum(composition.values()))
        for el, n in amounts.items()
    ):
        raise ValueError("Inconsistent structure composition")


def record(doc, release):
    summary = doc["summary"]
    mid = summary["material_id"]
    elements = summary["chemsys"].split("-")
    comp = summary["composition"]
    for obj in [summary, doc.get("elasticity", {}), *doc["phonons"],
                *(task["output"] for task in doc["tasks"].values()),
                *(entry for t in doc["thermo"].values() for entry in t["entries"].values())]:
        if obj.get("structure"):
            check_structure(obj["structure"], comp)
    if "electronic_dos" in doc:
        dos = doc["electronic_dos"]["data"]
        check_structure(dos["structure"], comp)
        if dos["spin_down_densities"] and len(dos["spin_down_densities"]) != len(dos["energies"]):
            raise ValueError("Unaligned spin channels")
        if not math.isclose(dos["efermi"], doc["tasks"][dos["identifier"]]["output"]["efermi"],
                            abs_tol=1e-5):
            raise ValueError(f"DOS task Fermi energy mismatch: {mid}")
    for ph in doc["phonons"]:
        dos = ph["phonon_dos"]["data"]
        check_structure(dos["structure"], comp)
        if any(len(p) != len(dos["frequencies"]) for p in dos["projected_densities"] or []):
            raise ValueError("Unaligned phonon projections")
    if "eos" in doc and len(doc["eos"]["energies"]) != len(doc["eos"]["volumes"]):
        raise ValueError("Unaligned EOS samples")
    schemes = sorted(doc["thermo"])
    values = [doc["thermo"][s]["formation_energy_per_atom"] for s in schemes]
    cond = {"T": 0, "P": -1}
    for el in elements[1:] or elements:
        cond["X_" + el.upper()] = [comp[el] / sum(comp.values())] * len(schemes)
    return {
        "disabled": True, "components": [e.upper() for e in elements], "phases": [doc["phase"]],
        "output": "MP_FORMATION_ENERGY_DFT", "conditions": cond, "values": [[values]],
        "reference": f"Materials Project {release}, {mid}", "bibtex": "JainEtAl2013MaterialsProject",
        "author": "Materials Project (API transcription)",
        "comments": "Comparison only, unsupported custom output. T=0 static limit; P=-1 unreported. "
                    "Repeated compositions index dependent schemes, not replicates. No ZPE, thermal "
                    "or LC-steels reference correction added. See source for linked property data.",
        "source": {
            "release": release, "url": f"https://materialsproject.org/materials/mp-{mp_number(mid)}",
            "audit": "source-data/MaterialsProject.md", "units": "eV/atom", "scheme_order": schemes,
            "property_units": UNITS, "snapshot_sha256": digest(doc), "snapshot": doc,
        },
    }


def export(output, plan, scan, docs):
    systems = ["1-unary", "2-binary", "3-ternary", "4-quaternary", "5-quinary", "6-senary"]
    release = scan["release"]
    files = {}
    output.mkdir()
    for mid, doc in docs.items():
        data = record(doc, release)
        system = doc["summary"]["chemsys"]
        folder = Path("datasets") / systems[len(data["components"]) - 1] / system / "evaluated"
        filename = f"{system.upper()}-MP_FORMATION_ENERGY_DFT-mp-{mp_number(mid)}-{release}-held.json"
        path = folder / filename
        write(output / path, data)
        files[str(path)] = hashlib.sha256((output / path).read_bytes()).hexdigest()
    scan.update(plan_sha256=digest(plan), retrieved=datetime.now(timezone.utc).isoformat(),
                api=API, files=files)
    write(output / "source-data" / f"MaterialsProject-{release}-inventory.json", scan)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key-file", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--systems", nargs="+")
    mode.add_argument("--plan", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Use a new staging destination")
    key = args.key_file.read_text().strip().split("=", 1)[-1].strip(" \"'")
    if not re.fullmatch("[A-Za-z0-9_-]+", key):
        raise ValueError("Expected one MP key or a single key assignment")
    plan = json.loads(args.plan.read_text()) if args.plan else None
    scan = inventory(key, plan["systems"] if plan else args.systems)
    if not plan:
        write(args.output, scan)
        return
    if scan["release"] != plan["release"]:
        raise ValueError("Review the new database release")
    docs = collect(key, plan, scan)
    add_spectra(docs, plan["checkpoints"])
    if fetch(API + "heartbeat", {})["db_version"] != scan["release"]:
        raise ValueError("Database changed during retrieval")
    export(args.output, plan, scan, docs)
    print(len(docs), "verified materials")


if __name__ == "__main__":
    main()
