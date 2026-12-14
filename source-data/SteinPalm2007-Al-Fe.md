# Stein and Palm (2007) — Al–Fe transition temperatures by DTA

Frank Stein and Martin Palm, “Re-determination of transition temperatures
in the Fe–Al system by differential thermal analysis,” *International
Journal of Materials Research* **98**(7), 580–588 (2007),
[DOI 10.3139/146.101512](https://doi.org/10.3139/146.101512), BibTeX
`SteinPalm2007AlFe`. SHA-256 of the supplied publisher PDF:
`e0e7d1e5145eb54f25236ea84226f4f0a6204cbc7531b7f559c292d9cea11805`.
PDF p. 1 is printed p. 580.

| Record | Scope | Rows |
| --- | --- | ---: |
| [Solidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-SteinPalm2007-table-2-solidus.json) | Enabled; solid endpoint only | 46 |
| [Liquidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-SteinPalm2007-table-2-liquidus.json) | Enabled; liquid endpoint only | 32 |
| [B2 solvus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-SteinPalm2007-table-2-b2-solvus.json) | Enabled; two weak effects on the same alloy | 2 |
| [Curie temperatures](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CURIE_T-SteinPalm2007-table-2.json) | Disabled; 21 A2 and 5 D0₃ peaks | 26 |
| [Chemical ordering and adjacent boundaries](../datasets/2-binary/Al-Fe/evaluated/AL-FE-ORDERING_TRANSITION_T-SteinPalm2007-table-2.json) | Disabled; 37 Table 2 entries and one summary from §3.2 | 38 |
| [Invariant and unresolved DTA events](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DTA_EVENT_T-SteinPalm2007-held.json) | Disabled; 10 Table 2 entries and one unassigned peak from §3.1 | 11 |
| [Unary Fe controls](../datasets/1-unary/Fe/evaluated/FE-DTA_EVENT_T-SteinPalm2007-table-2.json) | Disabled; Fe Curie peak and melting onset | 2 |

## Specimens and conditions

[Table 1](SteinPalm2007-table-1.csv) (p. 581, PDF p. 2) lists all 64
specimens, nominal and assayed at.% Al, and the reported impurity checks.
EZ, IM and LM are electron-beam zoning, induction melting and levitation
melting. A star in the impurity column means N, O and S below 20 wt. ppm;
a blank is unreported. Assay footnote 1 marks EPMA. Most Table 2 values
have no unique run or specimen ID, and the paper selects one representative
result where several alloys exist at a composition. Use the [53 Table 2
rows](SteinPalm2007-table-2.csv) (p. 583, PDF p. 4) in printed order,
retaining, for example, both 38.0 and 38.4 at.% Al and the as-assayed
34.2 row of nominal 30 at.% Sm360. Do not replace other Table 2 compositions
with near matches from Table 1, link them to a particular specimen without
evidence, or treat the missing 25 at.% melting temperatures as zero.

The authors used alumina crucibles and argon, generally heated at 5 or
10 K/min (overall 0.1–40 K/min), and calibrated with Al, Au, Ni and,
for melting, Pd (stated temperature calibration accuracy ±1 K).
First-order temperatures are extrapolated heating peak onsets;
second-order ordering and Curie temperatures are peak temperatures.
The numeric pressure in JSON is nominal 101325 Pa, with no pressure
correction. Convert °C to K with +273.15 and at.% Al to bulk mole
fraction with /100. The calibration accuracy and the typical ±0.5 at.%
assay agreement are context, not imposed per-row uncertainties or fit
weights. Table 2 footnote 1 marks the 1 K/min solidus series.

## Melting and solvus boundaries

The low-rate series finds a shallow solidus maximum at **1540.3 °C at
10 at.% Al**, versus the pure-Fe onset of 1535.4 °C. The Al-free and
alloy measurements are kept separately so a comparison can distinguish
the relative rise from the pure-Fe reference offset. The Fe Curie peak
was 770 ± 1 °C. From 0 to 17 at.% Al the authors did not resolve an
alloy liquidus even at 0.1 K/min; their estimate that the melting interval
is below 2.5 K is a bound inferred from the peak width. There are no
liquidus observations in that interval. The bulk alloy composition marks
only the solid at solidus and the liquid at liquidus. Even where both
temperatures were measured on one alloy, they are distinct boundary
observations at different temperatures with unknown opposing endpoints.

Use `BCC_A2` up to 45 at.% Al on the solidus and up to 50 at.% Al on
the liquidus: the 45 at.% solidus and the 47.5–50 at.% liquidus temperatures
are above the 1318 °C ordering limit. Fig. 4 and §§3.1–3.2 locate the
intersection near 45 at.% Al. The 47.5–51 at.% solidus observations and
51–54 at.% liquidus observations are on the `BCC_B2` branches. At
60 at.% Al, the identified solid is ε (`CU5ZN8_D82`); at 71.4 at.% Al,
the authors assign the 1149 and 1157 °C boundaries to η (`AL5FE2_OC24`).
Keep the 66.5 at.% liquidus temperature available as a separate comparison:
the Al-rich branch continuation in Fig. 3 is tentative. Do not interpret
the solidus entries at 52–54 or 66.5 at.% Al as single solid endpoints.
At 53 at.% the two weak solvus effects at 1022 and 1167 °C are on the
B2 side, with ζ (`AL2FE_AP19`) and ε respectively. Their common specimen
and weakness matter when assigning weights; neither is a three-phase tie.
All these compositions are bulk fractions, with no site fractions or
endmember assignments. Keep `LIQUID` as the phase ID.

## Ordering, magnetism and held events

The A2/B2 and D0₃/B2 ordering lines need a branch-aware order-parameter
comparison. Five specimens at 45–50 at.% Al give the same 1318 °C
effect; they do not give five different compositions of the intersection
of the ordering and solidus lines. The three low-Al A2+D0₃ solvus
points constrain only the A2 side. At 24 at.% Al the 590 °C boundary
is A2+B2 to B2 and should be checked against the intended coherent or
incoherent scope. The 612 and 662 °C tricritical values discussed in
§3.2 are literature alternatives; the authors found better agreement
with the lower-temperature coherent interpretation for their few points.
The D0₃/B2 maximum is 545 ± 2 °C near 26 ± 1 at.% Al; §3.2 reports
541 ± 2 °C for A2+D0₃ to A2+B2. For magnetic comparisons, retain A2
and D0₃ as separate branches; the extrapolated A2 value near 600 °C
was not a peak. The Table 2 D0₃ peak at 24 at.% Al is 508 °C, quoted
as 508 ± 2 °C in §3.3.

Table 3 (p. 584, PDF p. 5) summarizes this campaign. These entries
are estimates or summaries of shared evidence, not additional fit rows:

| Event | Present study, °C |
| --- | --- |
| Fe-rich melting maximum | 1540 ± 1 |
| B2/D0₃ maximum | 545 ± 2 |
| A2/B2 intersection with solidus | 1318 ± 1 |
| L + B2 ⇌ ε | 1231 ± 1 |
| ε ⇌ B2 + ζ | 1095 ± 1 |
| ε + η ⇌ ζ | 1146 ± 2 |
| L ⇌ ε + η | 1155 ± 1 |
| L ⇌ η | >1157 |
| θ formation, type unresolved | 1149 ± 1 |

At the ε peritectic §3.1 estimates approximately 52 at.% Al in B2
and 59.5 at.% Al in the liquid. These are contextual estimates, not
measured paired compositions. The very weak 1130 °C effect on the
71.4 at.% alloy is unassigned. The single 1149 °C onset on the
74 at.% alloy does not distinguish θ (`AL13FE4_MC102`) peritectic
formation from near-congruent melting. Li et al. (2016) and Han et
al. (2016) provide separate evidence for that question. Table 3's other
rows cite Burkhardt et al. [10], Kattner–Burton [6] and Kubaschewski
[8]; Fig. 1's γ loop comes from [8]. Do not take those or the fitted
curves as new primary measurements. Figs. 2–6 locate and identify the
tabulated series; no graph-only markers were encoded on top of Table 2
because their specimen lineage relative to the selected values is unresolved.

Figs. 7–8 and §§3.4–3.5 are kept as source evidence outside the binary
equilibrium records. The near-800 °C B2 effect depends on heating/cooling
and prior temperature (cooling onsets of 780 and 760 °C at 10 and
20 K/min; none at 99 K/min). The 400–600 °C exotherm on heating
after casting or rapid cooling disappears after slow cooling or 10 h at
400 °C. Neither is an equilibrium order or melting boundary. The weak
250–400 °C effect at 10–35 at.% Al depends on heat treatment and
impurities and was attributed to possible Fe₃AlC precipitation or
dissolution. It does not establish a binary K-state boundary or supply
paired Al/C phase assays for ternary equilibria. Sm 3605 (0.2 at.% Zr)
has no uniquely identified Table 2 transition and supplies no ternary
equilibrium constraint.

## Validation and follow-up

All 155 temperatures printed in Table 2 are represented exactly once
across the enabled and disabled JSONs. The source-cell, temperature,
composition and rate-footnote checks passed, as did
`espei --check-datasets datasets`. ESPEI selected all 80 enabled ZPF rows
and produced 160 finite driving forces and a finite joint likelihood on
the unchanged [Zienert–Fabrichnaya TDB](Li2016-Al-Fe.md#validation-and-handoff).
The comparison used the standalone `BCC_A2` (the identically parameterized
`A2_BCC` partner is suppressed when `B2_BCC` is active), `B2_BCC` for
`BCC_B2`, and the [compound crosswalk](Li2016-Al-Fe.md) in memory.
Pycalphad warned about the ordered branch's partitioned magnetic term.
This checks the data path; repeat the residual and endpoint-sensitivity
checks on a detached LC-steels candidate with the required Al coverage.

The [Al–Fe checklist](future-sources/Al-Fe.md) files the remaining
melting, ordering, calorimetry and vacancy sources. In particular,
compare the authors' coherent reading with Swann et al./Köster and
Gödecke [31–32], Okamoto–Beck [34], Allen–Cahn [35–36] and Ikeda et
al. [37]. Trace the low-Al maximum to the independent measurements
of Lee [17]; Saunders–Rivlin [18] is a calculated comparison. The
Al-rich literature in [19–30] overlaps the assessed sources and the
later [Li et al. audit](Li2016-Al-Fe.md). Turchanin et al. and Li's
Fig. 1 reuse earlier diagram evidence and should not be counted
alongside its primary sources. For Fe₃AlC, recover paired phase assays
from [the Al–C–Fe leads](future-sources/Al-C-Fe.md). Unary melting and
Curie comparisons are tracked in [the Fe checklist](future-sources/Fe.md).
