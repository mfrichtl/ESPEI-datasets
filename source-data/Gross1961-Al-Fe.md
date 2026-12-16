# Gross–Levi–Dewing–Wilson (1961): Al activity in Al–Fe

P. Gross, D. L. Levi, E. W. Dewing and G. L. Wilson, “The Activities of
Aluminum in Binary Aluminum-Iron Alloys,” in G. R. St. Pierre (ed.),
[*Physical Chemistry of Process Metallurgy*, Part I](https://archive.org/details/physicalchemistr0000gpie/page/403/mode/2up),
Interscience, 1961, `GrossEtAl1961AlFe`. The supplied scan spans pp. 403–416
(PDF pp. 1–14), SHA-256
`7ffa89921a80e05bf77ca07be78cd8d92787a54c2e0fadda97a7dc0826ed1d60`.
Gross et al.'s paper and discussion occupy pp. 403–412, matching the shorter
Kattner–Burton citation. [Campbell's separately authored carbide appendix](Campbell1961-Al-C.md)
begins on p. 412 and ends on p. 416, accounting for Belton–Fruehan's longer range.

## Methods and reference

Alloys were vacuum melted, cast under argon, heated about 8 h at 1000 °C
and analyzed for composition. Table I uses bulk atomic fractions of Al.
The measuring apparatus was evacuated for both series; no total pressure
or run-level uncertainty is given. `101325` Pa is nominal for the enabled
condensed-phase calculations and their pure-liquid standard. No pressure
correction or extrapolation in temperature was applied.

- **920 °C (1193.15 K), capillary vessel.** The reaction is
  \(2\mathrm{Al}(\mathrm{alloy})+\mathrm{AlF_3}(s)\rightleftharpoons
  3\mathrm{AlF}(g)\). AlF was collected on Cu foil and Pb served as a vapor
  standard. The pressure ratio at equal temperature and unit solid
  \(\mathrm{AlF_3}\) activity gives

  $$
  a_{\rm Al} =
  \left(\frac{p_{\rm AlF,alloy}}{p_{\rm AlF,pure\,Al(l)}}\right)^{3/2}.
  $$

  For higher activities, Al₄C₃ pre-coating of graphite limits AlF loss to the
  cell wall. Some low-activity comparisons needed coated and uncoated
  vessels. Individual settings and pressure ratios are absent. The shared
  pure-Al calibration is an Al/Pb mass ratio of 1.92; the earlier 1.49
  ([5]) likely reflects reaction with the wall. The calibration's printed
  scatter is archived with the [Campbell appendix](Campbell1961-Al-C.md#measurement-and-references);
  it does not give the alloy-row uncertainties.
- **1300 °C (1573.15 K), direct effusion.** No fluoride addition is
  described. Alloy and pure-Al vapor were collected separately from a
  BeO crucible with a BeO lid, using Pt or Ni collectors with Mo outer
  parts. The authors compare apparent Al pressures, using

  $$
  a_{\rm Al}=\frac{p_{\rm Al,alloy}}{p_{\rm Al,pure\,Al(l)}}.
  $$

  Table I uses the 0.5 mm hole; 1 mm holes gave about 40% lower mean
  pressures and were excluded, although the tested activity ratios showed
  little change. Repeat runs on untouched pure Al dropped to about 90%
  of the initial signal; the authors renewed its surface between runs.
  They detected Be in condensate and metal and neglected its small
  concentration in the melt. The condensate analysis does not separately
  quantify Al₂O or other gases. BeO attack is observed; an Al₂O correction
  cannot be reconstructed or borrowed from a different cell. There are
  no absolute pressure rows or numerical Be assays.

In both methods the numerator and denominator are in the same pressure
units, activities are dimensionless, and the reported coefficient is
\(\gamma_{\rm Al}=a_{\rm Al}/x_{\rm Al}\). The standard is pure liquid Al at
the measurement temperature (p. 409). Use the printed activities as the
observations; the rounded coefficient is not a separate target.

## Table I and phase crosswalk

[Transcription](Gross1961-table-I.csv) (p. 408, PDF p. 6) retains all
10 rows in printed order, both small final digits of the 1300 °C solid
activities, and the source phase labels.

| Rows | T (°C) | \(x_{\rm Al}\) | \(a_{\rm Al}\) | Source → comparison mapping | Disposition |
|---|---:|---|---|---|---|
| 1–3 | 920 | 0.061, 0.276, 0.382 | 0.0007, 0.006, 0.013 | α → `BCC_A2`, `BCC_B2`, `BCC_B2` in row order | Enabled single-phase observations; the paper does not resolve order. |
| 4 | 920 | 0.60 | 0.15 | α + ζ → `BCC_B2` + `AL2FE_AP19` | Enabled as one equilibrium activity at the **bulk** assay; no measured phase endpoints. |
| 5 | 920 | 0.70 | 0.23 | ζ + η → `AL2FE_AP19` + `AL5FE2_OC24` | Held; Zienert–Fabrichnaya gives ζ + η, Rank gives η alone, and the paper supplies no specimen phase verification. |
| 6 | 920 | 0.75 | 0.24 | θ → `AL13FE4_MC102` | Held; both comparators give η + θ, while the specimen is labeled θ. |
| 7 | 1300 | 0.21 | 0.16₆ | α → `BCC_A2` | Held; the printed activity implies \(\gamma_{\rm Al}=0.7905\), whereas the table says 0.08. A missing zero is plausible but not verified. |
| 8 | 1300 | 0.42 | 0.14₅ | α → `BCC_A2` | Enabled; both comparators give A2. |
| 9–10 | 1300 | 0.64, 0.75 | 0.38, 0.63 | liq. → `LIQUID` | Enabled; both comparators give one liquid at each composition. |

The paper treats α as one solid-solution field and uses the Hansen–Anderko
diagram to place its Al-rich edge at about 51 at.% Al. The crosswalk
resolves model branches using both covering comparators (their ordered
branch is `B2_BCC`, their ζ/η/θ IDs are `AL2FE`, `AL5FE2`, `AL13FE4`).
It supplies no measured site fractions or phase-boundary observations.
The 920 °C activities share the capillary calibration; all four 1300 °C
activities share the effusion calibration.

[Jacobson–Mehrotra (1993), Table V](JacobsonMehrotra1993-Al-Fe.md#terminal-regressions-and-gross)
reuses the four 1300 °C rows and quotes 0.016 for row 7. This supports
a decimal-place error but gives no erratum or corrected precision.
Keep the original transcription and hold flag.

## Replots and dependent calculations

[Coskun–Elliott Fig. 2](CoskunElliott1968-Al-Fe.md#citation-and-overlap-audit),
p. 254, shows **four** open triangles marked Gross et al., 1300 °C. They
match the printed coefficient column:

| Gross Table I row | \((1-x_{\rm Al})^2\) | \(\log_{10}\gamma_{\rm Al}\) | Approximate triangle center in the 225 dpi PDF p. 2 render (x, y) |
|---|---:|---:|---|
| 10 | 0.0625 | −0.076 | (889, 1374) |
| 9 | 0.1296 | −0.229 | (924, 1415) |
| 8 | 0.3364 | −0.469 | (1033, 1477) |
| 7 | 0.6241 | −1.097 | (1182, 1639) |

The plot uses linear axes (approximately x pixels 857–1376 for 0–1 and y
pixels 1355–1770 for 0 to −1.6; image origin at upper left). These centers
are only a crosswalk. Row 7's activity column would place the last triangle
near −0.102 instead of −1.097. That identifies the coefficient convention
used for the replot, but neither supplies a correction nor adds an observation.
Coskun–Elliott's own 1315 °C transpiration measurements are independent of
these triangles.

Gross Fig. 1 replots the six 920 °C observations. Half-bar circles are
1300 °C observations reduced to 920 °C with assumed partial heats and, for
liquid samples, a change of composition between phase fields. The broken
curve reduces Chipman–Floridis's partition correlation using phase-diagram
and heat assumptions. The plotted curves, the 5.8 and 8.0 × 10⁻³ limiting
coefficients at 920 °C, and the assumed partial heats are dependent
reductions, not independent activity or calorimetry observations. Pehlke's
Discussion Table I compares a diagram-derived pair with the same two
liquid observations extrapolated to 1600 °C under a regular-solution
assumption. Its inferred 6.5 ± 0.2 kcal/mole fusion heat is archived in
the table record; the compound and molar normalization are unresolved.

## Likelihood preflight

Use an equilibrium phase scope that covers each observed state. In
ESPEI 0.9.1 the stock activity residual selects the calculation phases
from the supplied phase scope; dataset `phases` does not restrict it.
For the two-phase row, solve with B2 and ζ together at the measured bulk
composition. The residual is

$$
r = \mu_{\rm Al}^{\rm alloy}(T,P,x_{\rm Al}) -
    \mu_{\rm Al}^{\rm pure\,liquid}(T,P) - RT\ln a_{\rm Al}^{\rm obs}.
$$

Both chemical potentials and the residual are in J/mol of Al, \(R\) is
the molar gas constant, and \(T\) is in K. The default Gaussian scale
is 500 J/mol; it is not a source uncertainty or covariance estimate.
No optimization was performed.

All seven enabled rows returned finite residuals and the mapped phase
assemblages with the full Al–Fe phase sets of both unchanged comparators:

- [Zienert–Fabrichnaya `AlFe-18Zie.tdb`](https://orchid-project.org/data/databases/sgte-binary/AlFe-18Zie.tdb),
  SHA-256 `7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`.
- [Rank–Franke–Seifert `AlFe-19Ran.tdb`](https://orchid-project.org/data/databases/sgte-binary/AlFe-19Ran.tdb),
  SHA-256 `7b14112fd3ae4d9c28eeaf82bd014bac2dc7d01240864e033355e170ba74fb9e`.

The native `LC-steels-thermo.xml` (`SUBG`/`ModelMQMQA`, SHA-256
`339a7b0f801d7be3c9d4d4cb3ce1100fbc2e1d4bbef1fe2fa5d05d23dc76de5e`)
covers the two liquid states with either `LIQUID` alone or all available
Al–Fe phases. It gives \(a_{\rm Al}=x_{\rm Al}\) there because the
Al–Fe liquid exchange is missing. Its solid phase scope does not cover
the five enabled solid or multiphase rows. Separate pycalphad
`0.12.0+twostate.981af50` equilibrium calculations for the alloys and the
unary liquid standard reproduced the stock residuals within
\(2\times10^{-6}\) J/mol in all checks. Pycalphad warns about partitioned
magnetic energy in both comparators' `B2_BCC`; there is no independent
validation of the ordered Gibbs energies here.

Both conventional comparators underpredict the most dilute 920 °C
activity by about a factor of 12 (about −25 kJ/mol in the residual).
The source reports larger experimental errors at low Al activity; it
does not give a row-specific error bar. Retain this observation and
check dilute measurements by independent methods before attributing
the discrepancy to the A2 energy or to the capillary method.

`espei --check-datasets datasets` passed; the full loader check covered
the four enabled records and all eight disabled records from the paper
and appendix.

## Citation and overlap audit

- [1] Chipman (1934), *Trans. Am. Soc. Metals* **22**, 384 as cited
  (other citations start at 385), and [2] [`Chipman1948LiquidActivities`](https://doi.org/10.1039/DF9480400023)
  lead to earlier liquid-iron distributions. Check overlap with
  [3] `ChipmanFloridis1955AlActivity` and its [Ag–Al–Fe](future-sources/Ag-Al-Fe.md)
  calibration lineage before assigning independent evidence.
- [4] The three patents describe aluminum extraction; no assessed Al–Fe
  property is taken from them. [5] [`GrossEtAl1948AlMonohalides`](https://doi.org/10.1039/DF9480400206)
  is the [Al–F](future-sources/Al-F.md) apparatus and gas-equilibrium lead.
- [6] `Hansen1958` and [7] Phillips (1955), *Annotated Equilibrium Diagrams*
  No. 13, are diagram sources. [8] Oelsen–Middel (1937) and [9]
  `KubaschewskiDench1955` are the calorimetry underlying the temperature
  reductions. Recover the actual heat data and molar references before
  using them; their approximate values on pp. 409–410 are not new data.
- Pehlke cites his own 1958 diagram analysis and Wilder–Elliott's then
  forthcoming [`WilderElliott1960AlAg`](https://doi.org/10.1149/1.2427788)
  for [Ag–Al](future-sources/Ag-Al.md) EMF evidence. BeO attack is discussed
  in the [Al–O](future-sources/Al-O.md) checklist alongside independent
  vapor-speciation leads; this chapter offers no oxide vapor pressure.
- See the [Al–Fe checklist](future-sources/Al-Fe.md) for remaining sources,
  including Jacobson–Mehrotra at 1573 K and the primary formation and
  ordering studies.
