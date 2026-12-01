# Binary C–Fe LIQUID: existing dataset audit

The initial inventory reviewed 30 records in
[`datasets/2-binary/C-Fe`](../datasets/2-binary/C-Fe/) declaring `LIQUID`
and the binary components (with or without `VA`). That load had **11 enabled
files**: six ZPF files with 50 states, three carbon-activity files with 12
values, and two thermochemistry files with six values. The other 19 files
were disabled. Counts are encodings, not independent observations. The
unary liquid references and higher-order alloys are separate scopes. After
the Richardson–Dennis and Buckley–Hume-Rothery corrections and Ruer–Biren
ingestion below, the binary inventory contains **41 records (10 enabled,
31 disabled)**.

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
Table 1 runs, 37 group estimates, and held Fig. 3/4 and Table 2
comparisons. The original gas calibration is still needed for an
independent Table 1 activity reduction.

## Phase boundaries and invariants

| Existing records | Findings |
| --- | --- |
| [Buckley–Hume-Rothery Table I FCC/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Buckley1960-table-I.json), enabled | One source-verified record replaces both duplicate Ban-ya replots. [The audit](Buckley1960-liquidus.md) matches all five to primary austenite liquidus arrests, checks the composition basis, and documents why the FCC endpoints remain unknown. No graphite-saturation constraint remains from this source. |
| [Ban-ya 1970 legacy Table III](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-LIQUID-banya1970.json), enabled | Confirmed atom ratio substituted for atomic mole fraction, two rows for the 1153 °C eutectic, and 1766.16 instead of 1766.15 K at 1493 °C. The [disabled source-checked transcription](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-GRAPHITE-LIQUID-Banya1970-table-III-evaluated.json) fixes encoding and retains unknown liquid compositions. Table III is an FCC-field evaluation that reuses Benz–Elliott; it supplies no independent liquid assays. |
| [Benz–Elliott FCC/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961.json) and [liquid/graphite](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Benz1961.json), enabled | The [reproduced diagram](https://www.ceesvandevelde.eu/ironcarbondiagrams/BenzElliott1961a.htm) (figure SHA-256 `be01c253bcafeb05498c0bec69d350b1a1fbb767e35d8132120dea1f13bfb98a`) confirms the shared 1153 °C, 4.26 wt% C stable eutectic liquid in both files. The 1147 °C, 4.30 wt% C liquid row is the metastable cementite eutectic, not another ordinary binary tie line. The stored liquid carbon reverses between 1300 and 1200 °C (3.93 to 3.85 wt%), unlike the reproduced liquidus. Do not guess a replacement. [Tanaka §4.1.3](https://doi.org/10.2355/tetsutohagane1955.53.14_1586) corroborates that the authors' diffusion-couple assay principally measured the **FCC solidus**. The primary Table IV, needed to separate measured solid endpoints from drawing coordinates and evaluated liquid values, remains unavailable through the [AIME index](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol221.html). |
| [Benz–Elliott δ/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-LIQUID-Benz1961.json) and [peritectic](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-peritectic.json), disabled | Already held as diagram values. Both contain the 1499 °C δ/liquid endpoints, so use one invariant for a comparator, not two constraints. The 1536 °C row in the δ/liquid file is a pure-Fe anchor, not binary interaction evidence. See the [earlier source cross-check](Lobo1976-ferrite.md). |
| [Chipman graphite saturation](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Chipman1972.json), enabled | [Published Table III](Chipman1972-liquid.md#table-iii-graphite-solubility-in-liquid-iron) confirms all 19 **evaluated** values, including 11.12 wt% C at 2800 °C. The JSON now links the raw transcription and preserves all nine printed estimates of probable accuracy as metadata. The first row shares the selected 1154 °C stable eutectic. Treat the series as a historical comparison when the underlying primary graphite-saturation sources are used. |
| [Ruer–Biren (1920)](RuerBiren1920-liquid.md), two enabled and three disabled records | Table 1 and reverse approaches supply 14 nominal C–Fe total-carbon assays; Table 2 supplies ten printed means through 2400 °C. Its 2500–2650 °C means are held for smoke-affected pyrometry. Table 3 comes from the curve drawn through those same measurements, with 4.25 wt% C extrapolated to an inherited 1152 °C stable eutectic. The inferred 1145 °C/4.30 wt% C cementite eutectic is a separate historical comparison. |
| [Naraghi 2014](Naraghi2014-Fe-C.md) and [Ohtani 1984](Ohtani1984-C-Fe-Co-Ni.md), six disabled liquid ZPF files | Calculated/inferred invariant comparisons for the peritectic and stable/metastable eutectics, not six primary observations. Preserve the graphite-suppressed distinction and do not infer unreported liquid endpoints. |
| [Heumann 1959](Heumann1959-stable-metastable-equilibria.md), [Scheil 1961](Scheil1961-gas-equilibria.md) and [Ruer 1921](Ruer1921-iron-carbon.md), ten disabled non-ZPF files | The Heumann cooling arrests, extrapolated FCC values and heating markers, the Scheil melt-identification codes, and the Ruer quench/treatment records do not assay a coexisting liquid endpoint. The existing holds are appropriate. |

The liquid-containing dataset labels use `GRAPHITE` wherever graphite
appears. The installed LC-steels phase is `GRAPHITE_A9`; map that
explicitly in both ZPF endpoints and graphite activity references for an
LC-steels comparison. ESPEI accepting a JSON does not verify that mapping.
The scope contains no validated direct binary mixing calorimetry or liquid
Cp and no measured liquid–cementite solubility series. The disabled
`ACR_FE` record shares the carbon evidence. Pure
endmember thermochemistry belongs to the unary inputs.

## Validation and next sources

All 30 original JSON files passed ESPEI's `check_dataset`, and their explicit
`bibtex` keys each resolved once in `references.bib`. ESPEI loaded 11
without disabled records and 30 with them; `espei --check-datasets
datasets` passed. These are encoding checks, not scientific eligibility.
See the [Richardson–Dennis](Richardson1953-liquid-activities.md#validation),
[Buckley–Hume-Rothery](Buckley1960-liquidus.md#validation),
[Chipman](Chipman1972-liquid.md#validation), and
[Ruer–Biren](RuerBiren1920-liquid.md#validation) checks for the source updates.

Next recover the [historical graphite gas reference](future-sources/C-O.md#open)
for the Table 1 reduction, [Buckley–Hume-Rothery's 1962 discussion and Benz–Elliott Table IV](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for Fe-rich liquid/solid boundaries, and [Cahill et al. and Ruer–Goerens](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for primary high-temperature saturation and the inherited eutectic arrests.
The checklist also tracks independent
liquid activity runs and comparators that reuse those sources.
