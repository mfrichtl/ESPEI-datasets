# Kroeger–Swenson (1977): low-temperature Al and Cu expansion

[Kroeger and Swenson, *J. Appl. Phys.* **48**(3), 853–864](https://doi.org/10.1063/1.323746),
`KroegerSwenson1977Expansion`. The rendered publisher PDF used here has SHA-256
`70d46f3aa0adc64e5c4dc35c2ea081ede86cd2a8aca45a84f1b295bbf6e7a12f`.

| Evidence | FCC Al (`AL:VA`, 1:1) | FCC Cu (`CU`, 1) |
|---|---|---|
| [Table II](KroegerSwenson1977-table-II.csv), p. 858 / PDF p. 7 | [Four printed fits](../datasets/1-unary/Al/volume/AL-ALPHA_LINEAR_MODEL_A1-FCC_A1-KroegerSwenson1977-table-II.json) | [Four printed fits](../datasets/1-unary/Cu/volume/CU-ALPHA_LINEAR_MODEL_A1-FCC_A1-KroegerSwenson1977-table-II.json) |
| [Table III](KroegerSwenson1977-table-III.csv), p. 859 / PDF p. 8 | [34 smoothed expansivities](../datasets/1-unary/Al/volume/AL-ALPHA_LINEAR-FCC_A1-KroegerSwenson1977-table-III.json), [35 derived length ratios](../datasets/1-unary/Al/volume/AL-LINEAR_STRAIN-FCC_A1-KroegerSwenson1977-table-III.json) | [34 smoothed expansivities](../datasets/1-unary/Cu/volume/CU-ALPHA_LINEAR-FCC_A1-KroegerSwenson1977-table-III.json), [35 derived length ratios](../datasets/1-unary/Cu/volume/CU-LINEAR_STRAIN-FCC_A1-KroegerSwenson1977-table-III.json) |

All six records are disabled because these quantities are unsupported in
ESPEI. The coefficients, smoothed values, integrated values and Figs. 3–6
share the experiment for each metal. The curves are not raw runs. The title
summarizes the nominal 5–320 K interval; Tables II–III and the figures
include lower temperatures, where sample dependence and scatter matter.
Table III has no printed 0 K \(\alpha_L\); its 0 K length ratio is extrapolated.
The printed 293.15 K length zero is a definition.

## Specimens, measurement and lineage

- The absolute two-gap capacitance dilatometer varies the sample temperature
  while holding the copper cell temperature fixed. Sec. III applies length,
  capacitor-area and finite-temperature-interval corrections when needed.
  The pressure during these measurements was below \(10^{-5}\) Torr
  (about \(1.33\times10^{-3}\) Pa). The 0.05 Torr test in Sec. II E was an
  apparatus check. The JSON pressure of 101325 Pa is nominal indexing.
  The NBS Pt resistor used IPTS-68 and the ISU Ge resistor a magnetic scale;
  they differed by 10 mK in the 25–35 K overlap. The same thermometer was
  used at both ends of each measured interval. No scale conversion was applied.
- **Cu:** 99.999+% ASARCO starting stock, electron-beam melted in vacuum,
  vacuum-annealed at 300 °C for 1 h and lightly gold plated. Final
  room-temperature specimen length 10.159 cm. The three fitted cooldowns
  had different thermal linkages. McLean et al.'s Cu-3 specimen used the
  same starting lot, with separate measurements. The paper quotes ±0.1%
  absolute accuracy above 20 K and withholds a preferred Cu expansivity
  below about 10–15 K.
- **Al:** high-purity Cominco cylinder, initially vacuum-annealed at 200 °C,
  final room-temperature length 10.137 cm, resistivity ratio 2000. The
  original data used three runs in one cooldown. Handling and unloading
  gave a repeat about 2.5% lower at 5 K. An additional 300 °C vacuum anneal
  for 72 h restored agreement with the original data; those checks are
  the `+` symbols in Figs. 5–6. After 450 °C for 48 h the expansivity was
  about 4% higher at 5 K and 1.5% lower at 15 K. The \(10^{-8}\) Torr
  figure in Sec. III B refers to annealing. The paper quotes ±0.1%
  absolute accuracy above 30 K and reports specimen sensitivity below
  roughly 15 K. The high-anneal repeat is neither a separate metal
  dataset nor an additional set of Table III observations.
- [Kroeger's 1974 thesis](https://www.osti.gov/servlets/purl/4219483)
  (`Kroeger1974Expansion`, PDF SHA-256
  `a840be93f781a7c31e68e336f7c8f2619cae11363ca5043cb3b6a311791c2570`)
  is the precursor explicitly cited as the individual-data source in
  Sec. III [8] (cited there as the revised 1975 report). Thesis Appendix A,
  Tables A1 (Cu) and A2 (Al), identifies runs, interval widths, means and
  combined intervals. Thesis Table 4 (p. 74 / PDF p. 84) has the same
  higher three Al branches to journal precision, but its first fit is
  a fifth-order polynomial on 11–35 K, useful down to 10 K. Thesis Table 2
  (p. 65 / PDF p. 75) uses a different low Cu fit as well. Do not substitute
  these first branches for the journal coefficients or count those
  observations and the journal smoothed curves as independent. Exact
  run-by-run membership in the updated fits still needs review.
- The existing Al and Cu [Lu volume archive](Lu2005-volume.md) does not
  identify Kroeger–Swenson as a separate digitized series. Its AIP and
  TPRC points are compilation evidence with origin to trace; a match in
  temperature alone does not establish independence. This archive adds
  no absolute molar volume. The specimen lengths describe the apparatus
  geometry rather than an absolute crystallographic or molar reference.

## Reproducing Table III from Table II

Use the printed **useful** ranges for evaluation; overlapping **fit**
ranges describe the data entering each polynomial. The four useful ranges
are 2–32, 32–75, 75–130 and 130–330 K for Al, and 2–25, 25–50, 50–100
and 100–325 K for Cu. The first branch is
\(\alpha_L(T)=\sum_{i=1,3,5,7,9,11} A_iT^i\) (Eq. 7), the rest
\(\sum_{i=0}^5 A_iT^i\) (Eq. 9), with \(T\) in K, \(A_i\) in
\(\mathrm{K}^{-i-1}\) and \(\alpha_L\) in \(\mathrm{K^{-1}}\). We used
the upper branch at common endpoints and checked both limits. Carry
the most recent explicit exponent down **within each Table III column**
only; e.g. the two 4 K entries are \(2.73\times10^{-9}\) (Cu) and
\(6.62\times10^{-9}\,\mathrm{K}^{-1}\) (Al).

For the dependent length ratio, analytically integrate each polynomial
over its share of the path from 293.15 K to \(T\) and compute
\(10^6\{\exp[\int_{293.15\,\mathrm K}^T \alpha_L(u)\,du]-1\}\)
(Eq. 12 and Table III's heading). The first polynomial was continued
from 2 to 0 K solely to check the printed 0 K length. No mixing of
polynomials, fitting, or observed heat-capacity input was used.

- **Cu:** all 34 \(\alpha_L\) rows agree to within 0.065% of the printed
  values. Differences exceed half a printed last digit at 8, 20, 30,
  50, 70, 100, 160 and 240 K with the stated endpoint convention.
  Relative length agrees to within 0.70 parts per million (ppm); at 16,
  35, 50, 70 and 100 K the difference exceeds half a printed unit.
- **Al:** the supplied rendering shows \(A_5=+1.20423\times10^{-14}\)
  in the first branch. It gives \(1.421246\times10^{-6}\,\mathrm{K}^{-1}\)
  at 30 K versus \(0.8365\times10^{-6}\) in Table III and causes a
  \(0.8085\times10^{-6}\,\mathrm{K}^{-1}\) step at 32 K. As a **sign
  check only**, using \(-1.20423\times10^{-14}\) gives
  \(0.835990\times10^{-6}\) at 30 K and reduces that step to
  \(0.0003533\times10^{-6}\,\mathrm{K}^{-1}\). The negative-sign check
  agrees with all printed \(\alpha_L\) rows within 0.061%;
  30 and 140 K exceed half a printed last digit. Reconstructed lengths
  differ by less than 0.56 ppm except at 20 K: \(-4139.058\) ppm from
  integration versus \(-4138\) ppm printed. The 45 K row also exceeds
  half a printed unit. No erratum or matching version of the first
  polynomial has been verified. Both CSV and JSON retain the printed
  coefficient and lengths. Use the tabulated \(\alpha_L\) rather than
  the inconsistent first polynomial for a cold-end interpolation.

## Citation and overlap audit

- [Collins–White–Swenson (1973)](https://doi.org/10.1007/BF00655242)
  [9] is a separate set of Al measurements, including copper-referenced
  dilatometry. The 1977 paper says its smoothed Al values agree within
  ±1% at 13–35 K, with systematic deviation below 13 K. Its `White`
  comparison points at 57.5–85 K and 280 K were adjusted to the 1977 Cu
  reference; those adjusted points are not an independent absolute check.
  The Fig. 6 caption gives a correction communicated by White for the 65 K
  Al value, \(6.42\times10^{-6}\) instead of \(6.32\times10^{-6}\)
  \(\mathrm{K^{-1}}\). The publisher PDF endpoint served an HTML
  article page; the original data tables have not been inspected.
- Al Fig. 5–6 `Altman` [14] refers to Ohio State Cryogenic Lab report
  264-27, ASTIA AD-26970, also a primary source cited in
  [Corruccini–Gniewek](KammAlers1964-aluminum-elasticity.md#citation-leads).
  The latter dates the report 1954 whereas Kroeger–Swenson cites 1955.
  The published Rubin et al. [5] comparison is a different report for Cu.
- Cu Figs. 3–4 identify Rubin–Altman–Johnston [5],
  Kirby–Hahn's revised SRM 736 [6] (which supersedes Hahn [2]),
  Leksina–Novikova [10], Lifanov–Sherstyukov [11],
  White–Collins [12] and McLean–Swenson–Case [13].
  `Rubin*` is a finite-interval re-reduction of [5] and `White`
  crosses near 60 K use assumed reference values from White [4].
  Periera–Graham [7] compares multiple Cu specimens including
  McLean et al.'s Cu-3b. See the [Cu checklist](future-sources/Cu.md)
  for the original series and comparison guides.
- The [Lyon et al. companion paper](https://doi.org/10.1063/1.323747)
  [23] uses the absolute dilatometer on [Si](future-sources/Si.md);
  it does not add Al or Cu repeats. The [1976 conference record](https://www.osti.gov/biblio/7218880)
  is an earlier three-metal summary to crosswalk, not a separate run
  by default. Fig. 7 is derived from the same expansions and literature
  thermal/elastic properties. Its inputs include
  `FurukawaSabaReilly1968CuAgAu` [1], `OvertonGaffney1955CuElasticity` [24],
  `KammAlers1964AlElasticity` [25], Berg [26] and `GiauqueMeads1941AlCu`
  [27]; the derived Grüneisen factors are not additional measurements.
