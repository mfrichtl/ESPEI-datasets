# Zienert & Fabrichnaya (2018) — high-temperature Al–Fe

T. Zienert and O. Fabrichnaya, “Experimental investigation and thermodynamic
assessment of the Al-Fe system,” *Journal of Alloys and Compounds* **743**,
795–811, [DOI 10.1016/j.jallcom.2018.01.316](https://doi.org/10.1016/j.jallcom.2018.01.316).
`ZienertFabrichnaya2018AlFe` identifies the publisher version of record
(17 pages; SHA-256 `697f6641baf35a2529fb6a9d0cc010441e6ef8fa3ef1674b1194b12b2d723233`).
Page numbers below are printed/PDF.

## Epsilon heat capacity

[Table 3](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/CU5ZN8_D82/AL-FE-CPM-CU5ZN8_D82-ZienertFabrichnaya2018-table-3.json)
has 13 mean DSC values at 1395–1455 K, from 40.9 to 43.4 J/(mol atoms K).
Read the five temperature/Cp column pairs in order of increasing
temperature (805/11). This is one arc-melted specimen, nominally
60.9 at.% Al. Sections 2.1 and 2.3 report Al/Fe starting purity of
99.9999/99.995%, and a NETZSCH Pegasus 404C with Pt crucible, alumina
inlay, Pt lid and flowing Ar (20 mL/min). Absolute pressure was not
reported; 101325 Pa is nominal throughout this ingestion.

The ε assignment follows this specimen's DTA trace (Fig. 6, 802/8):
single-phase ε entry at 1378.19 K and first melting at 1462.80 K on the
2 K/min scan bracket the Cp range. ε cannot be retained intact after
quenching. The dataset retains the reported nominal bulk Al fraction
0.609, not the ideal `FE:AL` endmember (8/13 Al), and has no solver
configuration because no site fractions were measured. Treat the direct
Cp series as specimen-specific; the fitter prepares scalar T/Cp rows
and does not use the bulk-composition metadata to calculate site fractions.

Fig. 10's ±3% lines surround the mean; the paper gives no per-row
uncertainties or individual scan table. The raw scan traces contribute
to the Table 3 mean. Fig. 11 repeats the experimental values; its
endmember curves and Neumann–Kopp comparison are model results. No
measured Cp exists here outside the 60 K window, and the authors report
no discernible nonlinear increase within it. The data cannot by
themselves resolve separate contributions from defects or constrain a
low-temperature continuation.

## DTA boundaries and held events

[Table 1 transcription](ZienertFabrichnaya2018-table-1-DTA.csv) preserves
37 entries (800/6), including five starred invariant summaries. The
Setaram SetSys instrument was calibrated with Al, Ag, Cu and Au.
Specimens in alumina under flowing Ar were equilibrated for at least
30 min below the solidus. Onsets use a baseline/tangent intersection.
The authors extrapolated the 10, 5 and 2 K/min onsets linearly to zero
rate and rounded Table 1 to whole kelvin. Section 3.1.1 gives
0.46–0.9 K typical invariant scatter and 2.16 K for ε + η → ζ, plus
an estimated minimum accuracy of ±1 K. These are not per-row errors
or separate fit weights.

- [Melting limits](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-ZienertFabrichnaya2018-table-1-melting.json):
  seven liquidus and four solidus rows. The specimen's nominal bulk
  fraction is the endpoint on the single-phase side; the other
  endpoint is `null`. Preserve 65.9 at.% Al 1-IV and 2-IV separately
  even though both round to 1457 K.
- [Solvus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-ZienertFabrichnaya2018-table-1-solvus.json):
  63.0 at.% Al becomes single-phase ε at 1412 K. The ζ endpoint
  is unassayed.
- [Held Table 1 events](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DTA_EVENT_T-ZienertFabrichnaya2018-table-1-held.json):
  19 invariant-related specimen onsets, five dependent summaries
  and the 66.5 at.% Al ζ solvus. The ζ solvus and next invariant
  onset share the rounded 1421 K zero-rate result; Fig. 7 separates
  their 2 K/min onsets by 0.52 K. Hold this ambiguous separation
  pending the original rate series.
- [Figs. 6–7 annotations](ZienertFabrichnaya2018-figs-6-7-onsets.csv)
  and [archival record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DTA_EVENT_T-ZienertFabrichnaya2018-figs-6-7.json):
  33 as-printed finite-rate temperatures, including the 60.9 at.% Al
  trace and the separate 0.2 K/min 72.7 at.% Al trace with an η liquidus
  at 1430.54 K. These finite-rate temperatures are dependent evidence
  where Table 1 uses the same scans. The full rate series and its
  extrapolation inputs are not tabulated.

Fig. 8 (804/10) shows small primary η grains in coarse θ after DTA
of the 73.7 at.% Al sample. The authors found no mixed η + θ eutectic
microstructure. Together with the assigned heating events and the
1425.24 K Table 5 DTA summary, this supports `L + η → θ` independently
of the earlier Han study. It does not supply a liquid assay.

## Annealed phase assays

[Table 2 transcription](ZienertFabrichnaya2018-table-2-assays.csv)
preserves 21 anneal conditions (804/10), including blank cells, phase
labels and one nominal ~72.5 at.% Al entry. The alloys were annealed
under Ar and water-quenched. Section 2.1 reports at least 42 h at
the lowest temperature, 7–21 h at higher temperatures, and furnace
calibration within ±5 K. It describes anneals through 1426 K even
though Table 2 prints one 1435 K row. WDS used pure Al and Fe standards
and at least 50 points per phase along lines at 0.5 µm pitch. Means
and standard deviations were taken from distinct plateaus; typical
scatter was below 0.2 at.% Al, with no row uncertainties in Table 2.
Fig. 2 illustrates the same 1073 K, nominal 67.0 at.% Al result
(66.9 and 70.5 at.% Al); its sorted probe readings are not additional
tie-line endpoints.

The [enabled annealed boundaries](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-ZienertFabrichnaya2018-table-2-annealed.json)
record bulk elemental Al fractions, not site fractions. The phases map
as follows: B2 → `BCC_B2`, ε → `CU5ZN8_D82`, ζ → `AL2FE_AP19`,
η → `AL5FE2_OC24`, θ → `AL13FE4_MC102`, L → `LIQUID`. These
identifiers preserve B2 as an observed branch label. At 1426 K use
the unbracketed B2 EDS assay with the ε endpoint unknown; at 1393 K
for nominal 63.0 at.% Al use the unbracketed ζ WDS assay with ε
unknown. The nine ζ/η and seven η/θ rows are interpretable as printed,
including two unmeasured η endpoints.

The [held assays](../datasets/2-binary/Al-Fe/evaluated/AL-FE-ANNEALED_PHASE_X_AL-ZienertFabrichnaya2018-table-2-held.json)
preserve all three bracketed `[B2 + ζ]` measurements as former-ε
regions, without assuming quench conservation or that the probe averages
recover the ε tie compositions. Fig. 14(a) labels all composition
markers “WDS”; the explicit EDS flags in Table 2 take precedence.
The 1435 K ζ endpoint is held because it is above the paper's assigned
ζ peritectoid and beyond the methods' stated annealing range. The
1273 and 1173 K ζ assays in that grouped field are held because
the partner is blank and the group contains former ε although both
temperatures are below its reported 1369 K eutectoid. Do not infer a
different tie partner. Fig. 9 combines these results with adopted Han
compositions and tentative graphical limits; those overlays supply
no new observations.

## Model and comparison evidence

[Table 5](../datasets/2-binary/Al-Fe/evaluated/AL-FE-EVALUATED_PHASE_DIAGRAM_T-ZienertFabrichnaya2018-table-5.json)
archives five higher-precision DTA summaries and seven calculated
temperatures from the paper's “this work” rows (808/14). The literature
rows, including the calculated comparisons, point back to other
sources. The plotted diagrams and endmember heat capacities derive
from Table 4 and the assessment; the plotted Cp points for ζ, η and θ
reuse [Zienert et al. (2017)](Zienert2017-Al-Fe.md). Figure 13 reuses
[Woolley–Elliott](WoolleyElliott1967-liquid-mixing.md) and the
Petrushevsky series, also [replotted by Zheng](Petrushevsky1972-via-Zheng2017-Al-Fe.md).
Figures 4 and 15 replot Stein–Palm and Okamoto–Beck. Figure 15's
tricritical temperature is calculated by the two-metal-sublattice
A2/B2 model; the missing D0₃ branch limits the Fe-rich comparison.

The unchanged [published comparator](https://orchid-project.org/data/databases/sgte-binary/AlFe-18Zie.tdb)
uses `B2_BCC`, `AL8FE5_D82`, `AL2FE`, `AL5FE2`, `AL13FE4` and
`LIQUID`. Its ε model fixes two eight-site groups and combines the
12e and 24g sites into one 36-site mixed group (Eq. 28), based on
uncertain Al-rich occupancy evidence. The paper connects its assigned
low-temperature Cp to the narrow high-temperature calorimetry window
using a linear endmember Cp for both ε endmembers. The ζ, η and θ
models use composition-dependent endmember Cp to represent the
observed solubility shifts; the authors do not establish thermal
vacancy concentrations from those curves. Their η model does not
include the low-temperature ordered variants. These simplifications
are comparator assumptions; the LC-steels phase models are unchanged.
The study supplies no new elastic, volume or thermal-expansion measurements.

## Source leads and validation

See the [Al–Fe checklist](future-sources/Al-Fe.md). Priority primary
sources include Lee [48] for invariant arrests, Okamoto–Beck [46] and
Swann–Fisher [45] for Fe-rich ordering, and Stein et al. [39] and
Vogel et al. [40] for ε neutron occupancies. The η and θ structural
citations [9–11, 33–38] and the other calorimetry references are
cross-linked there. Ref. [5] is Chi et al. (2010), with `Fe2A5` and
the article number misplaced in the bibliography; use
[DOI 10.1103/PhysRevB.82.174419](https://doi.org/10.1103/PhysRevB.82.174419).
Ref. [37]'s DOI corresponds to Black's *Part II*, pp. 175–182,
rather than *Part I*. Ref. [2]'s “A365” title is the
[A356 alloy study](future-sources/Al-Fe-Mg-Si.md).
Refs. [41–42] provide structure leads for [Cu–Zn](future-sources/Cu-Zn.md)
and, for [41], [Al–Cu](future-sources/Al-Cu.md) and [Cd–Cu](future-sources/Cd-Cu.md).
The corresponding BibTeX keys are `vonHeidenstamJohanssonWestman1968GammaBrass`
and `GourdonEtAl2007CuZnGammaBrass`. They are analogues for site preferences,
not Al–Fe site occupancies.

All 13 Cp averages reached libreCalphad's direct-fit inputs at their
original temperatures and values. Four records load by default and
eight with disabled evidence included; `espei --check-datasets datasets`
passed. On the hash-pinned comparator
(`7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`),
all 30 enabled ZPF rows produced finite ESPEI hyperplanes and two
finite driving forces each after mapping phase IDs in memory. pycalphad
warns about the partitioned magnetic contribution in `B2_BCC`.
This preflight verifies loading and evaluation; endpoint sensitivity,
coupled `BCC_ORD` branch mapping and independent assessment validation
remain downstream. No fit or selection change to existing records was made.
