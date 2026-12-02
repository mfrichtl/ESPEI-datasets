# Buckley–Hume-Rothery (1960): iron-rich Fe–C boundaries

R. A. Buckley and W. Hume-Rothery, “Liquidus and solidus relations in
iron-rich iron-carbon alloys,” *Journal of the Iron and Steel Institute*
**196**(4), 403–406 (December 1960), `BuckleyHumeRothery1960`.
[Journal scan](https://archive.org/details/sim_iron-and-steel-institute-journal_1960-12_196_4/page/403/mode/1up).
Supplied four-page PDF SHA-256:
`df7156a457bc1bedb8ee0412f00e674420599461144494faa251f2ec246990d5`.

## Earlier liquidus correction and legacy overlap

The [raw Table I subset](Buckley1960-table-I-liquidus-subset.csv) retains
the five primary cooling-curve liquidus arrests (type `L`, printed
p. 405 / PDF p. 3) needed to replace the duplicate legacy files
`C-FE-ZPF-LIQUID-GRAPHITE-Buckley163.json` and
`C-FE-ZPF-LIQUID-GRAPHITE-buckley1963.json`. Those five points retain their
existing record. The complete table and quench brackets are audited below.

Both retired files had the same five points digitized from the downward
triangles on the upper curve of [Ban-ya et al. Fig. 4](Banya1970-austenite.md#table-iii-and-fig-4-evaluated-limits-not-new-tie-lines),
citing `Buckley1963`. The table below is in legacy order; the [enabled
replacement](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Buckley1960-table-I.json)
uses the order of primary Table I.

| Legacy \(T\) (°C) | Legacy stored \(X_C\) | Table I alloy | Primary \(T\) (°C) | Primary \(X_C\) |
| ---: | ---: | ---: | ---: | ---: |
| 1482.82 | 0.029965 | 21 | 1482.5 | 0.030 |
| 1481.89 | 0.033219 | 1 | 1483.4 | 0.0335 |
| 1464.21 | 0.040150 | 10 | 1465.6 | 0.0427 |
| 1432.20 | 0.062336 | 6 | 1433.4 | 0.063 |
| 1369.23 | 0.095043 | 29 (nominal 10.0 at.% C) | 1370.5 | 0.095 |

Ban-ya's horizontal axis is \(y_C=n_C/n_{Fe}\). On PDF p. 3 rendered
1950 pixels high, the 0 and 0.11 ticks are at about 865 and 1366 px.
The five triangle centers are near 1006, 1021, 1056, 1168 and 1344 px.
These positions give \(y_C\) within 0.001 of the stored fractions
converted back by \(y_C=X_C/(1-X_C)\). The legacy values appear already
converted to mole fractions; the primary values come from the printed
at.% column. The final primary point is the 10.0 nominal / 9.5 analyzed
at.% C row: Table I also prints alloy number 29 for a separate 0.25
nominal at.% C alloy.

## Encoding and measurement caveats

- Results and Figs. 1–2 (p. 404 / PDF p. 2) assign primary austenite
  for liquid compositions above the reported 2.47 at.% C peritectic
  liquid endpoint. The corresponding `FCC_A1` composition at each
  measured liquidus is unknown and is encoded as `null`.
- Use analyzed ingot C where given (means of up to six determinations
  per ingot); alloy 21 only has a nominal C value. Divide at.% by 100
  for the liquid mole fraction. The table's separate heating-curve
  solidus arrests are at other temperatures and do not supply the
  corresponding FCC endpoints.
- The authors calibrated Pt/Pt–13% Rh thermocouples against nickel
  freezing at 1453 °C, consistent with their discussion of the 1948
  scale (pp. 403–404). Add 273.15 to the reported °C values with no
  correction to a later scale. Their approximate liquidus temperature
  accuracy is ±1–2 °C, and they report less than 1 °C supercooling.
  No numerical composition uncertainty is assigned to these rows.
- Ingots were melted in vacuum, reported as `<10^-4 cm` (p. 403);
  the arrest rows do not give a per-run pressure. Use the repository's
  nominal 101325 Pa with no pressure correction.
- None of these five rows measures graphite saturation. The distinct
  graphite eutectic heating arrest is discussed below.

## Complete Table I

The [full transcription](Buckley1960-table-I.csv) contains 54 arrests
from the 23 printed alloy blocks on p. 405 (article p. 3). It repeats
the alloy columns for each arrest and keeps the printed order, blank
assays, both occurrences of alloy 29, and the printed phase prefixes
and heating/cooling suffixes. Decimal points replace the printed middle
dots. The `observation` column adds the phase/measurement reading from
the Results text and Figs. 1–2 (p. 404, article p. 2). The inspected
Internet Archive page JPEGs have these SHA-256 hashes:

| Printed page | SHA-256 |
| --- | --- |
| 403 | `e848a476522088f75b5c7eec1fb5d42040e4ffefddc465fdd1b198a73629de54` |
| 404 | `525a1709d7f6b79d2a2f7877bec1d09efcf183258381d6f934cd6752067a2bdc` |
| 405 | `e617f11fadb7ec35fc9aebd4061828ffe7f122b431f28f99c171b4369e0bcec0` |
| 406 | `925459d257aadb6f20b86d226c0685cb843f7c66b8c644accbfeceeea864f4ef` |

| Record | Count | Assignment |
| --- | ---: | --- |
| [δ liquidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-LIQUID-Buckley1960-table-I-liquidus.json) | 11 | Cooling liquidus on the δ side of the authors' 2.47 at.% liquid peritectic endpoint; liquid composition known, δ endpoint unknown. |
| [δ solidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-LIQUID-Buckley1960-table-I-solidus.json) | 4 | Heating solidus above the peritectic after at least 2 h annealing below the solidus in the δ field; δ composition known, liquid endpoint unknown. |
| [Additional γ liquidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Buckley1960-table-I-additional-liquidus.json) | 6 | Cooling liquidus with primary γ; the arrests are less sharp at high C. The authors adopted synthetic carbon for their unassayed 16.0 and 16.5 at.% ingots. |
| [γ solidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Buckley1960-table-I-solidus.json) | 6 | Weak heating solidus below the peritectic, including alloys 2 and 7 that enter the δ field on cooling from liquid; γ composition known, liquid endpoint unknown. |
| [Previously encoded γ liquidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Buckley1960-table-I.json) | 5 | Reused unchanged; full-table rows 1, 15, 24, 37 and 39. |

All five boundary records are enabled. For each incipient melting or
solidification observation, use the analyzed bulk C when available
(otherwise synthetic C), divided by 100 from at.% to mole fraction on
an atom basis. The bulk value supplies the one phase still present in
the limiting state. The separate liquidus and solidus arrests on an
alloy do not complete each other's tie lines. The sample temperature is
the printed Ni-calibrated value plus 273.15 K, without a scale
correction. The authors estimate liquidus accuracy at ±1–2 °C, δ solidus
at ±2 °C, and γ solidus no better than ±5 °C. No per-specimen carbon
uncertainty or arrest pressure is given. The 101325 Pa used for ZPF is
nominal; the vacuum value in the methods describes ingot preparation.

## Thermal arrests and invariants

- [Ten δ–γ arrests](../datasets/2-binary/C-Fe/evaluated/C-FE-THERMAL_ARREST_T_K-Buckley1960-table-I-delta-gamma.json)
  preserve heating and cooling via the printed `H` and `C` suffixes.
  The table key names `δ/γ_H` and `δ/γ_C`, while several rows have
  `γ/δ_H` or `γ/δ_C`. The prefixes are transcribed as printed. For
  example, alloy 13 (0.19 at.% C analyzed) gives 1416.8 °C with suffix
  `H` and 1459.5 °C with suffix `C`. The authors describe large
  hysteresis on the γ/γ+δ and δ/δ+γ boundaries. These are disabled
  temperature observations on bulk alloys, with no equilibrium
  compositions or averaged transformation temperature imputed.
- [Eleven peritectic arrests](../datasets/2-binary/C-Fe/evaluated/C-FE-THERMAL_ARREST_T_K-Buckley1960-table-I-peritectic.json)
  cover six alloys: six cooling arrests at 1489.3–1492.0 °C and five
  heating arrests at 1490.0–1493.3 °C. The authors report about 1 °C
  supercooling and ±2 °C reproducibility. Both series are disabled
  because the temperatures are thermal arrests of bulk alloys and no
  supported likelihood interprets them as such.
- The [authors' evaluated peritectic](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LIQUID-Buckley1960-peritectic.json)
  is **1494 °C**, with **0.50, 0.75 and 2.47 at.% C** in δ, γ and
  liquid, respectively (p. 404). The diagram estimate is disabled:
  the endpoints were not directly assayed, and the evaluation shares
  evidence with the arrests and boundaries. The introduction quotes
  Adcock's separate 1493 °C evaluation; the revised Elliott–Benz
  1496 ± 2 °C selection and later corrected-temperature comparisons
  are tracked separately. No historical scale offsets were applied.
- The [graphite eutectic heating arrest](../datasets/2-binary/C-Fe/evaluated/C-FE-HEATING_ARREST_T_K-Buckley1960-table-I-graphite-eutectic.json)
  is 1152.0 °C on the nominal 17.1 at.% C alloy 38. It is disabled as a
  bulk thermal arrest. The commonly accepted 1153 °C line and the
  liquidus-extrapolated 17.3 at.% C estimate are not assays. No
  hypereutectic alloys were studied.

## Quench brackets

The [four γ-solidus temperature brackets](Buckley1960-quench-brackets.csv)
use the paired chevrons without bases above and below the solidus. Closed
triangular markers are thermal-curve arrests and are already represented
by Table I. Use Fig. 1 for the two dilute brackets that also appear in
Fig. 2; use Fig. 2 for the two remaining brackets. Annealing was near
the γ solidus in about 5 cm of hydrogen pressure as reported, followed
by quenching and microscopic inspection for traces of liquid. The paper
reports specimen temperature within 2 °C, and notes that coarse
martensite complicates identifying the first traces of quenched liquid.
No individual bracket specimen IDs or separate carbon assays are tabulated.

The CSV records hand-read inward chevron tips, in pixels from the
top-left of each crop of the 3280×4080 page 404 JPEG. Fig. 1 starts at
page pixel (570, 255); Fig. 2 starts at (1700, 245). For each pair use
mean tip position for C and the two tip heights for the temperature
bounds. Fig. 1 uses the left axis ticks (412 px at 1500 °C, 1007 px
at 1400 °C) and the local 0/5 at.% frame edges around (255, 992) px
for the first pair and (256, 994) px for the second. Fig. 2 uses its
left axis (226 px at 1500 °C, 1163 px at 1100 °C), with 0/20 at.%
edges around (188, 1124) and (190, 1127) px at the two respective
brackets. Use linear interpolation, rounding to whole °C and to
0.05 at.% C. The readings are approximate to several °C and about
0.1 at.% C due to marker width, scan skew and line overlap; they
are not assay precision or formal uncertainties. The
[disabled archive](../datasets/2-binary/C-Fe/evaluated/C-FE-QUENCH_SOLIDUS_BRACKET_T_K-Buckley1960-figs-1-2.json)
retains lower and upper bounds, with no midpoint or assumed match
to a thermal-analysis specimen. ESPEI has no bracket likelihood.

## Later reprints

[Chicco–Thorpe (1982) Table II](Chicco1982-table-II.csv), footnote (a),
reprints selected values with adjusted temperatures. Likely matches by
branch and the small temperature shifts are:

| Chicco row | Buckley full-table row(s) | Temperature offset (°C) |
| --- | --- | --- |
| 3 | 15 (liquidus), 16 (solidus) | +2.1, +1.8 |
| 10–12 | 39, 49, 50 (liquidus) | +1.9, +1.8, +1.8 |
| 13–15 | 52, 48, 54 (liquidus) | +1.7, +1.7, +1.7 |
| 16 | 51 (graphite eutectic arrest) | +1.6 |

The first match also agrees in converted analyzed composition
(6.3 at.% C ≈ 1.425 wt% C versus the reprint's 1.42 wt%). For example,
the primary 9.5 at.% analyzed C at row 39 converts to about
2.208 wt%, not the reprint's 2.36 wt%. These are probable lineage
matches, not proof of identical composition readings or a basis for
scale conversion. Keep the primary rows; do not add the reprint
values independently.

## Citations and follow-up

| Source | Role |
| --- | --- |
| [1–4] `Hansen1958`, `Adcock1937`, `RuerGoerens1917FeC`, `DarkenGurry1953` | Hansen and Darken–Gurry are evaluations; Adcock's dilute thermal-analysis points and Ruer–Goerens's higher-carbon series are primary leads. The introduction's diagram values are inherited from these sources, not additional Buckley measurements. Buckley cites the Ruer–Goerens volume as 1916; the existing bibliography records 1917. |
| [5–8] Harris–Hume-Rothery (1953), `hellawell1957constitution`, Gibson–Hume-Rothery (1958), Boulanger (1955) | Earlier Oxford runs support the 1533 °C BISRA H-iron comparison; Boulanger is an independent fixed-point lead. Hellawell–Hume-Rothery gives the apparatus and Gibson–Hume-Rothery the temperature-lag discussion. The 1535 °C δ and 1528 °C γ melting values at p. 405 are extrapolated, with no new zero-carbon specimen in Table I. See the [Fe checklist](future-sources/Fe.md). |
| [10] J. R. Lee, *JISI* **194**, 222–224 (1960) | Cited for analogous behavior of Fe–Al alloys at low Al while discussing the dilute liquidus and possible oxygen contamination. No data were reproduced from Lee; see the [Fe–Al checklist](future-sources/Al-Fe.md). |
| [9,11–12] Honda–Endo, `Umino1935`, Turkdogan–Leake | Historical primary sources for solidus, liquidus and hypereutectic comparisons, respectively. The authors questioned the earlier solidus and liquidus results and cite Turkdogan–Leake, *JISI* **179**, 39–43, for the higher-carbon region they did not measure. |
| [Buckley–Hume-Rothery (1962)](https://archive.org/details/sim_iron-and-steel-institute-journal_1962-02_200_2/page/142/mode/1up), [Chipman (1972)](https://doi.org/10.1007/BF02680585) | Chipman's evaluated peritectic depends on the 1962 discussion and uses IPTS-68. The 1962 issue scan is access-restricted; verify the discussion before encoding a separate invariant. |
| [Buckley–Hume-Rothery (1962), AIME p. 625](Buckley1962-AIME-discussion.md) | The comment concerns converting Adcock's EMFs with the correct tables and directs readers to the separate *JISI* discussion. No numerical correction or new Buckley observation; Benz–Elliott's reply supplies a related evaluated interval. |
| [Buckley–Hume-Rothery (1963)](https://archive.org/details/sim_iron-and-steel-institute-journal_1963-03_201_3/page/227/mode/1up), [Ban-ya et al. (1970)](https://doi.org/10.1007/BF02900248) | Ban-ya credits the 1963 paper for the replot. That scan remains access-restricted, so any intervening changes to the plotted values are unverified. The observed points are sourced directly to Table I of the 1960 paper. |

No separate multicomponent measurement series is reported. The [Al
contamination control](future-sources/Al-C-Fe.md#open) lacks paired
specimen assays, and the [oxygen discussion](future-sources/C-Fe-O.md#reviewed-scoped)
is a hypothesis. See the [C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for the remaining boundaries and source leads.

## Validation

The full Table I inventory includes 32 eligible one-endpoint boundary
observations (27 new and five reused) and 22 disabled bulk arrests.
The four quench brackets and one evaluated peritectic are disabled.
All nine new records passed `check_dataset`; four load by default and
all nine with `include_disabled=True`. The full
`espei --check-datasets datasets` check passed. No assessment selection,
fit, or database was updated.
