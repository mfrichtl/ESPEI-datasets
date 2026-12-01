# Binary C–Fe LIQUID: existing dataset audit

Reviewed the 30 existing records in
[`datasets/2-binary/C-Fe`](../datasets/2-binary/C-Fe/) declaring `LIQUID`
and the binary components (with or without `VA`). The load has **11 enabled
files**: six ZPF files with 50 states, three carbon-activity files with 12
values, and two thermochemistry files with six values. The other 19 files
are disabled. Counts are encodings, not independent observations. The
unary liquid references and higher-order alloys are separate scopes.

**Do not select all enabled files for a new liquid assessment.** The
enabled records include duplicate or misassigned boundaries, secondary
evaluations, and unverified reductions. This audit changes no JSON,
dataset flags, or existing fit selection.

## Carbon activity and thermochemistry

### Richardson–Dennis (1953)

[Richardson–Dennis, *Trans. Faraday Soc.* **49**, 171–180](https://doi.org/10.1039/TF9534900171)
is the source cited by the three files in
[`activity/LIQUID`](../datasets/2-binary/C-Fe/activity/LIQUID/) and by the
[`HM_MIX`](../datasets/2-binary/C-Fe/non-equilibrium-thermochemical/LIQUID/HM/C-FE-HM_MIX-LIQUID-Richardson1953.json)
and [`SM_MIX`](../datasets/2-binary/C-Fe/non-equilibrium-thermochemical/LIQUID/SM/C-FE-SM_MIX-LIQUID-Richardson1953.json)
files. The publisher metadata was accessible; the journal PDF (Fig. 4
and Table 2) was not. Dennis's [same-year thesis](https://hdl.handle.net/10044/1/12505)
has the underlying run inventory (Table 4) and reduction. Its accessible
[text layer](https://spiral.imperial.ac.uk/server/api/core/bitstreams/7ddf7df9-a06c-48f4-8098-6832da35ba8d/content)
(SHA-256 `fbd13a9b56b3a4a68fec4574d63c8dcd3e6a209d1d3271ba19b65d50ef16e0ee`)
supports the method and state assignments below; scan pages are still
needed for a numeric transcription. Thesis and article should be checked
for shared runs, not counted as two independent experiments.

- **Activity temperatures are offset by +25 K.** Dennis's binary Results
  section and [Chipman's revised review, §IV](https://escholarship.org/uc/item/1p155860)
  give **1560, 1660 and 1760 °C**, equivalent to **1833.15, 1933.15 and
  2033.15 K** by conversion alone. Chipman identifies the reported
  temperatures as on the 1948 scale. The three JSONs use **1858.15, 1958.15
  and 2058.15 K** both for the alloy conditions and graphite reference,
  without documenting any scale adjustment. Do not simply move the values
  to new temperatures: the graphite/CO/CO₂ equilibrium conversion itself
  is temperature-dependent.
- **The 12 activity values lack specimen provenance.** All three files
  sample the same `X_C = 0.010, 0.015, 0.020, 0.025` grid from Fig. 4,
  without run IDs, gas quotients, reduction equation or digitizer
  evidence. The thesis describes Fig. 4 as activities calculated from
  CO/CO₂ equilibrium, using graphite for carbon and pure liquid Fe for
  iron (Gibbs–Duhem integration for Fe). Treat the JSON as curve
  reductions pending comparison with the primary results, not as 12
  individually identified heats. Retain crucible and gas-analysis
  caveats and verify pressure and the graphite gas calibration before
  reconstructing activities.
- **The two mixing files encode nearly pure carbon.** For configuration
  `["C", "FE"]`, occupancies `[0.99, 0.01]`, `[0.98, 0.02]` and
  `[0.975, 0.025]` mean `X_C = 0.990, 0.980, 0.975`. If they were
  intended to represent 1, 2 and 2.5 at.% C, the occupancies are
  reversed. Verify the actual Table 2 compositions before repairing.
  `1933.16 K` is an undocumented average; the three reported isotherms
  average to `1933.15 K` before any scale correction.
- **The thermochemical observable and units are unresolved.** The files
  enter `487, 487, 487` as `HM_MIX` and `1.01, 0.893, 0.852` as
  `SM_MIX`; their comments claim conversion to SI but do not preserve
  the original column, units, uncertainty or reference phases. The
  thesis (pp. 54–57) derives partial-molar H/S from activity versus
  inverse temperature, and discusses integral formation from graphite
  and liquid Fe. Neither is automatically mixing of the two pure
  **liquid** endmembers. Verify both the numerator and denominator
  (per mole C versus per mole alloy atoms) before assigning an output.
  Even a corrected reduction would share evidence with the activities
  and would not be independent calorimetry.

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
Cp, no `ACR_FE` (Dennis's calculated Fe activities would share the C
evidence), and no measured liquid–cementite solubility series. Pure
endmember thermochemistry belongs to the unary inputs.

## Validation and next sources

All 30 JSON files passed ESPEI's `check_dataset`, and their explicit
`bibtex` keys each resolved once in `references.bib`. ESPEI loaded 11
without disabled records and 30 with them; `espei --check-datasets
datasets` passed. These are encoding checks, not scientific eligibility.

First recover [Richardson–Dennis and Dennis's Table 4](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for dilute activities, [Buckley–Hume-Rothery (1960) and Benz–Elliott Table IV](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for Fe-rich liquid/solid boundaries, and [Ruer–Biren Table 3 and Cahill et al.](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for primary graphite saturation. The checklist also tracks independent
liquid activity runs and comparators that reuse those sources.
