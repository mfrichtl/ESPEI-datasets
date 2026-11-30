"""Replay Ruer's finite-rate, microstructural and comparison archives."""

import argparse
import csv
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
KEY = "Ruer1921FeC"
AUDIT = "source-data/Ruer1921-iron-carbon.md"
SHA = "1f1f251d964f9f122fdda585e889098d2561ace2168dd36c277087589d7a375a"
C, FERRITE, AUSTENITE, CEMENTITE, LIQUID = (
    "GRAPHITE", "BCC_A2", "FCC_A1", "CEMENTITE_D011", "LIQUID"
)
BINARY = "2-binary/C-Fe"
TERNARY = "3-ternary/C-Fe-P"
PIG_IRON = "5-quinary/C-Fe-P-S-Si"
WEIGHTS = {"C": 12.011, "FE": 55.845, "P": 30.973762, "S": 32.06, "SI": 28.085}


def raw(table):
    with (HERE / f"Ruer1921-{table}.csv").open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def kelvin(t_c):
    return round(float(t_c) + 273.15, 2)


def coordinates(wt_pct):
    moles = {el: value / WEIGHTS[el] for el, value in wt_pct.items()}
    total = sum(moles.values()) + (100 - sum(wt_pct.values())) / WEIGHTS["FE"]
    return {f"X_{el}": [round(value / total, 12)] for el, value in moles.items()}


def archive(system, locator, phases, output, temperatures, values, comments, *,
            wt_pct=None, index=None, **source):
    return {
        "disabled": True,
        "components": system.split("/")[1].upper().split("-") + ["VA"],
        "phases": phases,
        "output": output,
        "conditions": {"P": 101325, "T": temperatures, **(index or coordinates(wt_pct))},
        "values": [[[value] for value in values]],
        "reference": f"Ruer (1921), {locator}",
        "bibtex": KEY,
        "comments": comments,
        "source": {
            "doi": "10.1002/zaac.19211170117",
            "article_snapshot_sha256": SHA,
            "locator": locator,
            "audit": AUDIT,
            "pressure_convention": "101325 Pa is an archive index, not a measured pressure.",
            "reported_uncertainty": None,
            **source,
        },
    }


def datasets():
    arrests = raw("fig-4")
    arrest_t = [kelvin(row["T_C"]) for row in arrests]
    stable = [FERRITE, AUSTENITE, C]
    yield BINARY, "non-equilibrium-thermochemical", "fig-4-arrests", archive(
        BINARY, "pp. 258–261 (PDF pp. 10–13), Fig. 4 on p. 259", stable + [CEMENTITE],
        "THERMAL_ARREST_T_K", arrest_t, arrest_t,
        "Labelled finite-rate arrests on one cyclically heated specimen; not independent "
        "equilibria. Phase labels indicate reaction context, not joint presence. X_C is a nominal "
        "binary projection of the reported bulk assay, not a phase endpoint.",
        wt_pct={"C": 3.85}, precursor_P_wt_pct=0.025, post_melt_P_wt_pct=None,
        raw_rows="source-data/Ruer1921-fig-4.csv",
    )
    yield BINARY, "evaluated", "inferred-graphite-eutectoid-temperature", archive(
        BINARY, "p. 261 (PDF p. 13)", stable, "STABLE_EUTECTOID_T_K", [kelvin(733)], [kelvin(733)],
        "Author estimate: borrowed 721 °C pearlite equilibrium plus the 746−734 °C heating "
        "arrest difference. Not a measured equilibrium or independent of Fig. 4 and Ruer–Goerens.",
        wt_pct={"C": 3.85}, borrowed_pearlite_T_C=721, heating_arrests_T_C=[734, 746],
        phase_endpoint_X_C=dict.fromkeys(stable),
    )
    yield BINARY, "evaluated", "inferred-graphite-eutectoid-FCC", archive(
        BINARY, "pp. 257, 261 (PDF pp. 9, 13)", stable, "INFERRED_EUTECTOID_FCC_X_C",
        [kelvin(733)], coordinates({"C": 0.7})["X_C"],
        "Inferred FCC carbon at the estimated 733 °C eutectoid, not a phase assay. On p. 257 "
        "the preceding diagram extrapolation already used about 740 °C and 0.7 wt% C. "
        "The associated 733 °C temperature is archived separately.",
        wt_pct={"C": 3.85}, inferred_FCC_C_wt_pct=0.7,
    )
    magnetic_t = [kelvin(t) for t in (180, 220)]
    yield BINARY, "non-equilibrium-thermochemical", "cementite-magnetizability-window", archive(
        BINARY, "p. 253 (PDF p. 5)", [CEMENTITE], "MAGNETIZABILITY_WINDOW_BOUND_K",
        magnetic_t, magnetic_t,
        "Reported bounds for loss of magnetic attraction of extracted cementite on heating; "
        "return on cooling was approximately in the same interval. Not two Curie points, "
        "a fitted Tc, or magnetic heat capacity. X_C is nominal Fe3C.",
        index={"X_C": [0.25]}, heating_window_T_C=[180, 220],
    )
    treatments = raw("treatments")
    scopes = "source-data/Ruer1921-treatments.csv"
    powder = [row for row in treatments if row["series"] == "powder"]
    for label, output, rows, column, notes in (
        ("holds", "HEAT_TREATMENT_HOLD_MIN", powder, "hold_min",
         "Finite-time powder treatment schedule, not equilibrium. Melting of decomposed powder "
         "at 1164 °C is not a pure cementite melting point."),
        ("released-carbon", "RELEASED_C_WT_PCT",
         [row for row in powder if row["released_C_wt_pct"]], "released_C_wt_pct",
         "Carbon recovered after the heat treatment, on the specimen mass basis. Ruer's "
         "percent decomposition is a derived quantity, not a separate phase-fraction measurement."),
    ):
        yield BINARY, "non-equilibrium-thermochemical", "cementite-" + label, archive(
            BINARY, "pp. 253–255 (PDF pp. 5–7), table on p. 254", [CEMENTITE, C, AUSTENITE, LIQUID],
            output, [kelvin(row["T_C"]) for row in rows], [float(row[column]) for row in rows],
            notes + " Evacuated sealed quartz; X_C is nominal Fe3C. Phase labels are context only.",
            index={"X_C": [0.25]}, raw_rows=scopes,
        )
    quenches = [row for row in treatments if row["series"] == "quench"]
    yield BINARY, "non-equilibrium-thermochemical", "quenched-melt-microstructures", archive(
        BINARY, "pp. 251–252 (PDF pp. 3–4), Figs. 2–3", [CEMENTITE, C, LIQUID],
        "QUENCHED_MELT_BULK_C_WT_PCT", [298.15] * len(quenches),
        [float(row["bulk_C_wt_pct"]) for row in quenches],
        "Bulk carbon reported for quenched melts made from impurity-bearing pig iron. "
        "One casting supplies both figures. The exact quench temperature and phase assays "
        "were not reported; T and X_C are archive indices, not thermodynamic conditions.",
        index={"X_C": [0.0]}, raw_rows=scopes,
    )
    swedish, feed, regulus = raw("bulk-assays")
    pig_iron_wt = {el: float(swedish[f"{el.title()}_wt_pct"]) for el in ("C", "P", "S", "SI")}
    for system, row, index, comment in (
        (PIG_IRON, swedish, coordinates(pig_iron_wt),
         "Stock chemistry, previously used by Ruer–Biren, not an independent phase assay."),
        (TERNARY, feed, coordinates({"C": 0.0012, "P": 0.025}),
         "Stock chemistry before carburization; not transferred to the final material."),
        (TERNARY, regulus, {**coordinates({"C": 3.85}), "X_P": [0.0]},
         "Only bulk carbon was reported after remelting. X_P=0 is a schema index for "
         "unknown post-treatment P, not an assay; X_C is a nominal binary projection."),
    ):
        yield system, "assays", row["id"], archive(
            system, row["locator"], [], "BULK_C_ASSAY_WT_PCT", [298.15], [float(row["C_wt_pct"])],
            comment + " T is an archive index, not the unreported assay temperature.",
            index=index, raw_assay=row, raw_rows="source-data/Ruer1921-bulk-assays.csv",
        )
    prisms = [row for row in treatments if row["series"] == "prism"]
    prism_t = [kelvin(row["T_C"]) for row in prisms]
    yield PIG_IRON, "non-equilibrium-thermochemical", "prism-treatments", archive(
        PIG_IRON, "p. 256 (PDF p. 8)", [CEMENTITE, C, LIQUID], "HEAT_TREATMENT_T_K",
        prism_t, prism_t,
        "Evacuated sealed quartz; qualitative outcomes after finite treatments. "
        "X coordinates describe the initial stock, not the transformed layers. "
        "Only the approximately 1140 °C treatment has an explicit 10-minute hold.",
        wt_pct=pig_iron_wt, raw_rows=scopes,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datasets_dir", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    for system, folder, label, data in datasets():
        chemical = system.split("/")[-1].upper()
        path = args.datasets_dir / system / folder / f"{chemical}-{data['output']}-{KEY}-{label}.json"
        text = json.dumps(data, ensure_ascii=False, allow_nan=False, indent=4) + "\n"
        if args.check or path.exists():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Missing or different Ruer record: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
