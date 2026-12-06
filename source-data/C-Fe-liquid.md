# Binary C–Fe LIQUID: existing dataset audit

The initial inventory reviewed 30 records in
[`datasets/2-binary/C-Fe`](../datasets/2-binary/C-Fe/) declaring `LIQUID`
and the binary components (with or without `VA`). That load had **11 enabled
files**: six ZPF files with 50 states, three carbon-activity files with 12
values, and two thermochemistry files with six values. The other 19 files
were disabled. Counts are encodings, not independent observations. The
unary liquid references and higher-order alloys are separate scopes. After
the Richardson–Dennis and Buckley–Hume-Rothery corrections and the
Ruer–Biren, Benz–Elliott, Okamoto et al., Ueda et al., Mori et al.,
Chicco–Thorpe, and Ruer–Goerens ingestions below, the binary inventory
had 69 records (22 enabled, 47 disabled). With subsequent additions,
including the Table 1 relative activities, the inventory contains
**93 records (32 enabled, 61 disabled)**.

**Do not select all enabled files for a new liquid assessment.** The
enabled records still include shared boundaries, secondary evaluations,
and unverified reductions.

## Carbon activity and thermochemistry

### Richardson–Dennis (1953)

The [primary-source audit](Richardson1953-liquid-activities.md) supersedes
the original flags for this article. The 12 Fig. 4 carbon activities were
re-digitized and the three enabled files now use **1833.15, 1933.15,
and 2033.15 K** for both alloy and graphite reference, correcting the
25 K offset. They are author reductions at fixed compositions; they
do not represent individual runs.

The two mixing files previously used \(X_C=0.975\)–0.990 and the
wrong quantities. Their disabled replacements archive Table 2's
partial dissolved-carbon H/S relative to graphite at 1.0, 2.0, and
2.5 at.% C, on a per-mole-C basis. The source audit links the 68
Table 1 runs, 37 group estimates, and held Fig. 3, Fig. 4 magnesia and
Table 2 comparisons. The [relative Table 1 reduction](Richardson1953-liquid-activities.md#direct-fit-relative-activities)
adds 17 `ACR_C` ratios in six boat/isotherm records. The shared graphite
calibration cancels against a liquid reference group from the same series. Select
these records or the overlapping Fig. 4 records for fitting. The
original gas calibration remains unresolved for an absolute Table 1
reduction.

### Ueda–Fujimura–Mori (1975)

The [source audit](Ueda1975-liquid-effusion.md#fe-activity-from-effusion)
extracts 15 and six identifiable Fe-activity markers at **1823.15 and
1903.15 K**, respectively, normalized to pure liquid Fe. The record
counts use the Fig. 5 and Fig. 6 representations once per selected point;
two identified small-orifice marks are disabled for possible CO interference.
Carbon activity and partial H/S in the paper were derived from the same
Fe effusion data and the adopted/measured saturation inputs. The disabled
Table 4 limits are comparison-only. The derived H/S are not calorimetry.

### Mori–Fujimura–Okajima–Yamauchi (1968)

The [source audit](Mori1968-liquid-carbon-activities.md) enables 20
numbered binary liquid heats at **1823.15 K**, reduced directly from the
printed gas quotients on the graphite standard. Heat 3 is held for
inconsistent printed values. The Kyoto article repeats the binary
runs and adds primary Cr, Cu and Sn tables for the plotted series.
Nine binary heats already appear in Mori–Fujimura–Noda (1967).
The 5.31 wt% saturation row borrows the [corrected 1963 value](Mori1963-graphite-saturation.md#binary-reference-and-feed),
distinct from the 1960 measurement adopted by Ueda.

## Phase boundaries and invariants

| Existing records | Findings |
| --- | --- |
| [Buckley–Hume-Rothery (1960), Table I and Figs. 1–2](Buckley1960-liquidus.md#complete-table-i) | 11 δ liquidus, four δ solidus, 11 FCC liquidus and six FCC solidus states on the authors' temperature scale; only one endpoint is known for each. Five FCC liquidus points retain the earlier record that replaced the duplicate Ban-ya replots. The δ–γ, peritectic and graphite eutectic arrests, four FCC solidus quench brackets and evaluated peritectic are disabled. No graphite-saturation data. |
| [Ban-ya 1970 legacy Table III](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-LIQUID-banya1970.json), enabled | Confirmed atom ratio substituted for atomic mole fraction, two rows for the 1153 °C eutectic, and 1766.16 instead of 1766.15 K at 1493 °C. The [disabled source-checked transcription](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-GRAPHITE-LIQUID-Banya1970-table-III-evaluated.json) fixes encoding and retains unknown liquid compositions. Table III is an FCC-field evaluation that reuses Benz–Elliott; it supplies no independent liquid assays. |
| [Benz–Elliott Table IV solidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961-table-IV.json), enabled | The [primary audit](Benz1961-austenite-solidus.md#table-iv-diffusion-couples) records 19 accepted FCC solidus assays with unknown liquid endpoints and archives two rejected cells separately. Cooled section assays are not liquid compositions. |
| [Chicco–Thorpe (1982, 1983)](Chicco1982-1983-austenite-boundaries.md), three enabled and four disabled records | 13 liquidus and ten solidus DTA states, with only the observed endpoint specified at each temperature. The 1983 study repeats three 1982 solidus points encoded only under 1982. Eight graphite and ten cementite heating arrests are archived as temperature observations on bulk alloys (means 1423.65 and 1420.15 K). The eutectic compositions and other curve-derived rows remain comparison-only. |
| [Ruer–Goerens (1917)](RuerGoerens1917-iron-carbon.md), one enabled and four disabled liquid records | 14 primary FCC liquidus points on a historical scale, 0.68–3.88 wt% C, with unknown FCC endpoints. Table 3's first 15 values are reprinted; its final 4.20 wt% C row is part of the disabled cementite eutectic comparison. Cooling and heating arrest records preserve the evidence for 1418.15 K (cementite) and 1425.15 K (graphite) midpoint estimates; diagram endpoints are inferred. Darken–Gurry's temperatures match the upper heating bounds, while Ruer–Biren inherits the stable midpoint and the difference in liquid C. |
| [Okamoto et al. Fig. 5 FCC/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Okamoto1983-fig-5.json), enabled | The [primary audit](Okamoto1983-carbon-partition.md) records five measured pairs, 1173–1399 °C, from EPMA on quenched specimens on a nominal binary basis. Bulk impurities and the horizontal bars are preserved separately. The 1982 Japanese original repeats these runs; the Buckley/Benz curves, calculated solidus and disabled hold-time test are not additional equilibrium constraints. |
| [Benz–Elliott legacy FCC/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961.json) and [liquid/graphite](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Benz1961.json), enabled legacy flags | The [Table V crosswalk](Benz1961-austenite-solidus.md#table-v-and-legacy-crosswalk) corrects the earlier inventory: the duplicate is the 1147 °C **metastable cementite** eutectic, mislabeled as graphite; the 1153 °C stable eutectic occurs only in the legacy FCC/liquid file. The 3.93 wt% C liquid at 1300 °C is printed but contradicts Fig. 7. The phase-resolved archive is disabled; do not select the legacy diagram rows as primary evidence. |
| [Benz–Elliott δ/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-LIQUID-Benz1961.json) and [April peritectic](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-peritectic.json), disabled | Both contain the superseded 1499 °C setting. The [August discussion](Benz1961-austenite-solidus.md#august-discussion) gives a revised 1496 ± 2 °C and 0.10/0.18/0.51 wt% C in δ/γ/liquid, archived separately as a disabled evaluation. The 1536 °C melt is a pure-Fe point. |
| [1962 AIME comment and reply](Buckley1962-AIME-discussion.md) | One disabled open peritectic interval, 1494–1498 °C, using the same diffusion-couple and Adcock evidence as the August comparison. The table objection does not provide a numerical calibration shift or new phase assays. |
| [Chipman graphite saturation](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Chipman1972.json), enabled | [Published Table III](Chipman1972-liquid.md#table-iii-graphite-solubility-in-liquid-iron) confirms all 19 **evaluated** values, including 11.12 wt% C at 2800 °C. The JSON now links the raw transcription and preserves all nine printed estimates of probable accuracy as metadata. The first row shares the selected 1154 °C stable eutectic. Treat the series as a historical comparison when the underlying primary graphite-saturation sources are used. |
| [Ruer–Biren (1920)](RuerBiren1920-liquid.md), two enabled and three disabled records | Table 1 and reverse approaches supply 14 nominal C–Fe total-carbon assays; Table 2 supplies ten printed means through 2400 °C. Its 2500–2650 °C means are held for smoke-affected pyrometry. Table 3 comes from the curve drawn through those same measurements, with 4.25 wt% C extrapolated to an inherited 1152 °C stable eutectic. The inferred 1145 °C/4.30 wt% C cementite eutectic is a separate historical comparison. |
| [Ueda et al. Table 3](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Ueda1975-table-3.json), enabled | The [primary assay](Ueda1975-liquid-effusion.md#graphite-saturation) is **5.51 wt% C at 1630 °C**, reproduced in two graphite-crucible runs. Four separate literature equation values are disabled; the 1550 °C anchor comes from Mori et al. (1960). |
| [Mori et al. (1960)](Mori1960-graphite-saturation.md#binary-reference-and-feed), enabled | At **1550 °C**, 5.28 wt% measured C was corrected to **5.31 wt%** for 0.11 wt% Si in the mother alloy. This is the nominal binary point Ueda adopted; the two papers do not provide independent saturation points at 1550 °C. |
| [Mori et al. (1963)](Mori1963-graphite-saturation.md#binary-reference-and-feed), enabled | Three Si/S-corrected nominal binary liquid assays at **1350, 1450 and 1550 °C**: 4.80, 5.03 and 5.31 wt% C. At 1550 °C this melt gave 5.29 wt% before correction and is independent of the 1960 melt. The 1968 gas paper reuses the corrected row. |
| [Naraghi 2014](Naraghi2014-Fe-C.md) and [Ohtani 1984](Ohtani1984-C-Fe-Co-Ni.md), six disabled liquid ZPF files | Calculated/inferred invariant comparisons for the peritectic and stable/metastable eutectics, not six primary observations. Preserve the graphite-suppressed distinction and do not infer unreported liquid endpoints. |
| [Okamoto (1992) Tables 1–2](Okamoto1992-C-Fe.md#assessed-and-calculated-points) | Disabled historical invariants and calculated comparisons. Fig. 4 reuses Buckley, Benz–Elliott, and Chicco–Thorpe; the off-eutectic liquid/cementite curve and 1252 °C congruent point are calculations. |
| [Heumann 1959](Heumann1959-stable-metastable-equilibria.md), [Scheil 1961](Scheil1961-gas-equilibria.md) and [Ruer 1921](Ruer1921-iron-carbon.md), ten disabled non-ZPF files | The Heumann cooling arrests, extrapolated FCC values and heating markers, the Scheil melt-identification codes, and the Ruer quench/treatment records do not assay a coexisting liquid endpoint. The existing holds are appropriate. |

The liquid-containing dataset labels use `GRAPHITE` wherever graphite
appears. The installed LC-steels phase is `GRAPHITE_A9`; map that
explicitly in both ZPF endpoints and graphite activity references for an
LC-steels comparison. ESPEI accepting a JSON does not verify that mapping.
The scope contains no validated direct binary mixing calorimetry or liquid
Cp and no measured liquid–cementite solubility series. The disabled
Richardson–Dennis `ACR_FE` comparison shares their carbon evidence. Pure
endmember thermochemistry belongs to the unary inputs.

## Validation and next sources

All 30 original JSON files passed ESPEI's `check_dataset`, and their explicit
`bibtex` keys each resolved once in `references.bib`. ESPEI loaded 11
without disabled records and 30 with them; `espei --check-datasets
datasets` passed. These are encoding checks, not scientific eligibility.
See the [Richardson–Dennis](Richardson1953-liquid-activities.md#validation),
[Buckley–Hume-Rothery](Buckley1960-liquidus.md#validation),
[Chipman](Chipman1972-liquid.md#validation),
[Ruer–Biren](RuerBiren1920-liquid.md#validation),
[Benz–Elliott](Benz1961-austenite-solidus.md#validation),
[Okamoto et al.](Okamoto1983-carbon-partition.md#validation),
[Ueda et al.](Ueda1975-liquid-effusion.md#validation),
[Mori et al. (1960)](Mori1960-graphite-saturation.md#validation),
[Mori et al. (1963)](Mori1963-graphite-saturation.md#validation),
[Mori et al. (1968)](Mori1968-liquid-carbon-activities.md#validation),
[Chicco–Thorpe](Chicco1982-1983-austenite-boundaries.md#validation), and
[Ruer–Goerens](RuerGoerens1917-iron-carbon.md#validation) checks for the source updates.

Next recover the [historical graphite gas reference](future-sources/C-O.md#open)
for an absolute Table 1 reduction; see the [C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for Ruth–Turpin's eutectic composition assays, the open Adcock and 1962
Buckley–Hume-Rothery δ-region sources, and Cahill et al.'s high-temperature saturation data.
The checklist also tracks the independent liquid activity leads from
Mori et al. (1967) and Shui–Polyakov–Samarin, and the sources for the
silicon correction to the 1550 °C saturation reference.
