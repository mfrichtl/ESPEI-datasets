# Binary C–Fe LIQUID: existing dataset audit

The initial inventory reviewed 30 records in
[`datasets/2-binary/C-Fe`](../datasets/2-binary/C-Fe/) declaring `LIQUID`
and the binary components (with or without `VA`). That load had **11 enabled
files**: six ZPF files with 50 states, three carbon-activity files with 12
values, and two thermochemistry files with six values. The other 19 files
were disabled. Counts are encodings, not independent observations. The
unary liquid references and higher-order alloys are separate scopes. After
the Richardson–Dennis correction below, the binary inventory contains
**37 records (9 enabled, 28 disabled)**.

**Do not select all enabled files for a new liquid assessment.** The
enabled records include duplicate or misassigned boundaries, secondary
evaluations, and unverified reductions. The original inventory audit did
not change any datasets; the Richardson–Dennis follow-up corrects that
source only.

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
| [Buckley163](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Buckley163.json) and [buckley1963](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-buckley1963.json), enabled | Identical JSON data: five points counted twice. The earlier [Ban-ya Fig. 4 audit](Banya1970-austenite.md#table-iii-and-fig-4-evaluated-limits-not-new-tie-lines) places the Buckley replot on the Fe-rich liquidus, not graphite saturation. The stored `X_C=0.029965–0.095043` at ~1369–1483 °C implies only 0.66–2.21 wt% C, and the figure uses \(y_C=n_C/n_{Fe}\); treating that axis as `X_C` would overstate composition. The cited 1963 pages are indexed as [*The Liquid+Solid and δ+γ Equilibria in Iron-Rich Alloys*](https://doi.org/10.1007/BF02881963) (citation in the Fe–Zr review); Chipman cites the direct Fe–C liquidus to the 1960 paper and 1962 discussion. Recover the original points and branch assignments before recoding either file. |
| [Ban-ya 1970 legacy Table III](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-LIQUID-banya1970.json), enabled | Confirmed atom ratio substituted for atomic mole fraction, two rows for the 1153 °C eutectic, and 1766.16 instead of 1766.15 K at 1493 °C. The [disabled source-checked transcription](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-GRAPHITE-LIQUID-Banya1970-table-III-evaluated.json) fixes encoding and retains unknown liquid compositions. Table III is an FCC-field evaluation that reuses Benz–Elliott; it supplies no independent liquid assays. |
| [Benz–Elliott FCC/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961.json) and [liquid/graphite](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Benz1961.json), enabled | The [reproduced diagram](https://www.ceesvandevelde.eu/ironcarbondiagrams/BenzElliott1961a.htm) (figure SHA-256 `be01c253bcafeb05498c0bec69d350b1a1fbb767e35d8132120dea1f13bfb98a`) confirms the shared 1153 °C, 4.26 wt% C stable eutectic liquid in both files. The 1147 °C, 4.30 wt% C liquid row is the metastable cementite eutectic, not another ordinary binary tie line. The stored liquid carbon reverses between 1300 and 1200 °C (3.93 to 3.85 wt%), unlike the reproduced liquidus. Do not guess a replacement. [Tanaka §4.1.3](https://doi.org/10.2355/tetsutohagane1955.53.14_1586) corroborates that the authors' diffusion-couple assay principally measured the **FCC solidus**. The primary Table IV, needed to separate measured solid endpoints from drawing coordinates and evaluated liquid values, remains unavailable through the [AIME index](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol221.html). |
| [Benz–Elliott δ/liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-LIQUID-Benz1961.json) and [peritectic](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-peritectic.json), disabled | Already held as diagram values. Both contain the 1499 °C δ/liquid endpoints, so use one invariant for a comparator, not two constraints. The 1536 °C row in the δ/liquid file is a pure-Fe anchor, not binary interaction evidence. See the [earlier source cross-check](Lobo1976-ferrite.md). |
| [Chipman graphite saturation](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Chipman1972.json), enabled | The 19 states trace to an **evaluated** graphite-solubility curve. [Chipman, revised preprint §IV/Table III](https://escholarship.org/uc/item/1p155860) describes averaged and interpolated values, with selected probable-accuracy estimates omitted by the JSON. For example 1154 °C/4.26 wt% C is a selected invariant; 1600 °C/5.40 wt% C carries ±0.03 wt%. The legacy 2800 °C value back-converts to 11.12 wt%, matching the revised preprint text; the earlier preprint text reads 11.2 wt%. Check rendered final Table III before adjudicating a difference. This series shares Ruer–Biren, Chipman et al., Kitchener et al., Cahill et al., and Vertman et al.; do not use as independent measurements alongside them. |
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
See the [Richardson–Dennis validation](Richardson1953-liquid-activities.md#validation)
for the updated inventory.

Next recover the [historical graphite gas reference](future-sources/C-O.md#open)
for the Table 1 reduction, [Buckley–Hume-Rothery (1960) and Benz–Elliott Table IV](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for Fe-rich liquid/solid boundaries, and [Ruer–Biren Table 3 and Cahill et al.](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for primary graphite saturation. The checklist also tracks independent
liquid activity runs and comparators that reuse those sources.
