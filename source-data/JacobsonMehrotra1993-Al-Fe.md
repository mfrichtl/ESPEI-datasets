# Jacobson & Mehrotra (1993): Al–Fe activities at 1573 K

[Thermodynamics of iron-aluminum alloys at 1573 K](https://doi.org/10.1007/BF02666431),
*Metallurgical Transactions B* **24**, 481–486. BibTeX:
`JacobsonMehrotra1993AlFe`. Supplied six-page version of record, SHA-256
`d493fab09d4ac183d0288772a7bfd285c9ee3c4f96e7b42b8505d48c07620864`.

## Specimens, activity standards and selection

Table II (p. 483/PDF p. 3) gives ten arc-melted specimens and one
Al-rich mixture made from elemental powders in the cell. Preserve the
[before/after assays](JacobsonMehrotra1993-table-II.csv): Fig. 2 uses the
before-run metal fractions for alloys 1–10 and the after-run `0.809` for
alloy 11. Three paired assays show Al losses of 0.002–0.004 in mole
fraction; no time-resolved corrections are reported. Al and Fe were
assayed by atomic emission. No measurable metallic pickup was reported
from grinding with the carbide tool.

The authors fitted each specimen's measured log current ratio against
inverse temperature, evaluated the lines at **1573 K**, then performed
Gibbs–Duhem integrations: Fe from the current-ratio curve in Fig. 3 and
Al from the Fe coefficients in Fig. 4 (with an α-function graphical
check). The tabulated activities are the rounded results of the
reduction at selected bulk mole fractions. They are linked across both
elements and both composition ranges. The pointwise reported limits
include ratio scatter and about ±4 K in the pyrometer calibration;
they are integration limits, with no reported joint covariance or
confidence level. Blank error entries remain blank. Use the printed
activity column rather than multiplying by rounded tabulated coefficients.

[Table III](JacobsonMehrotra1993-table-III.csv) uses **pure liquid Al**
and **pure solid BCC Fe** at 1573 K as the dimensionless activity
standards. It supplies 14 eligible activities at seven bulk
compositions:

| Bulk \(x_{\rm Al}\) | Source field | Dataset phases | Disposition |
| --- | --- | --- | --- |
| 0.1, 0.2, 0.3, 0.4 | Solid Fe (α field) | `BCC_A2`, `BCC_B2` | 8 `ACR` values; source does not resolve ordering |
| 0.48, 0.52 | Liquid + solid plateau | `BCC_A2`/`BCC_B2` + `LIQUID` | Hold both ends and the one plateau per element; no independent phase assays |
| 0.6, 0.7, 0.8 | Liquid | `LIQUID` | 6 `ACR` values; Fe remains referenced to solid Fe |
| 0.9 | Liquid terminal extension | `LIQUID` | Hold both activities beyond the last alloy at 0.809 |
| 0, 1 | Pure limits | `BCC_A2`, `LIQUID` | Hold reference limits, including zeros unsuitable for the log likelihood |

In Fig. 3, the 0.459 specimen plots just below the marked solid + liquid
segment and the 0.516 specimen near its liquid-side edge. Neither
assay measures the composition of a separated phase. The reported
plateau, about 0.48–0.52, has \(a_{\rm Al}=0.197\) and
\(a_{\rm Fe}=0.184\); Table V repeats the Al value at 0.50. There is
one dependent plateau per element and no independent `ZPF` record.
Fig. 1 reproduces Massalski's older diagram to assign fields; it
supplies no new boundary measurements. Figs. 3–5 are reductions of the
same ratios. No new thermochemical, volume, elastic or expansion
measurements appear in the paper.

### Digitized ion-current ratios

The 63 recoverable symbols in Fig. 2 (p. 483/PDF p. 3) are archived as
disabled ratio observations with [pixel coordinates](JacobsonMehrotra1993-fig2-pixels.csv).
Render PDF page 3 with `pdftoppm -f 3 -l 3 -scale-to-x 1341 -scale-to-y 1741
-png -singlefile`. Pixel origin is the upper left of the uncropped
page, with \(y\) increasing downward. Read marker centers in alloy
number order and from left to right (increasing inverse temperature).
Axis calibrations are:

| Panel | Horizontal \(x\) pixels → \(10^4/T\) (T in K) | Vertical \(y\) pixels → \(\ln(I_{\rm Al^+}/I_{\rm Fe^+})\) |
| --- | --- | --- |
| a | 188 → 5.8; 600 → 6.8 | 858 → 4; 1118 → −2 |
| b | 188 → 6.1; 602 → 6.7 | 1225 → 9; 1484 → 4 |

Interpolate linearly between tick positions, then take \(T=10^4/z\)
for calibrated horizontal coordinate \(z\). Round the decoded values
to 0.1 K and 0.001 in the log ratio; this is storage precision, with
marker placement, print skew and graph resolution limiting accuracy.
The outer digitized marks are about 1483–1687 K; the text describes
the span approximately as 1500–1670 K. Exclude the partly covered open
diamond near \(x=343\) px (alloy 6) and the merged filled squares around
\(x=333\)–360 px (alloy 10). No regression-line samples or inferred
current intensities are included.

### Alumina cell and oxygen

The 0.75 mm nominal orifice, 3.6 mm channel, ~0.4 g charge, 70 eV
ionization and 1 mA emission characterize the Knudsen experiment.
Total pressure is unreported; 101325 Pa is used only for the bulk
condensed equilibrium calculation and its standards. Table II
separately reports bulk oxygen by inert gas fusion in alloys 1, 5
and 10 (archived under Al–Fe–O); it does not identify dissolved oxygen
or oxides. Do not renormalize the printed metal fractions using those
assays or use them as oxygen solubilities.

The cell reaction is

$$
4\,\mathrm{Al}(\text{alloy})+\mathrm{Al_2O_3}(s)
  \rightleftharpoons 3\,\mathrm{Al_2O}(g).
$$

The reported maximum \(p_{\rm Al_2O}=6.19\times10^{-5}\) atm at 1600 K
and \(a_{\rm Al}=1\) is a calculation, archived separately under
Al–O. The observed Al₂O⁺ signal, calibrated using the already reduced
Fe activity, implied pressures 1–2 orders of magnitude below expected.
The paper offers no run-resolved oxide pressure or fragmentation
correction. It argues against significant Al₂O fragmentation into
Al⁺, but the oxide measurement did not independently check the Al
activity.

## Terminal regressions and Gross

The disabled Eq. [9]–[12] record stores the published coefficients and
errors. At 1573 K their central expressions, using bulk mole fractions
and the same activity standards as Table III, are:

$$
\begin{aligned}
0<x_{\rm Al}<0.4:\quad
&\ln\gamma_{\rm Fe}=-4.511 x_{\rm Al}^2, \qquad
\ln\gamma_{\rm Al}=-4.462 x_{\rm Fe}^2+0.325;\\
0.6<x_{\rm Al}<1:\quad
&\ln\gamma_{\rm Fe}=-4.065 x_{\rm Al}^2+0.099, \qquad
\ln\gamma_{\rm Al}=-4.092 x_{\rm Fe}^2+0.002;\\
&a_i=x_i\gamma_i .
\end{aligned}
$$

No extrapolation across the omitted 0.4–0.6 interval or independent
replicate from the regressions is warranted. At the two **matched
liquid compositions**, Eq. [12] gives \(a_{\rm Al}=0.3773\) and 0.5819
for \(x_{\rm Al}=0.64\) and 0.75, versus [Gross Table I](Gross1961-Al-Fe.md)
0.38 and 0.63. Both use pure liquid Al; temperatures are 1573 and
1573.15 K, respectively, with no shift applied. These are comparisons
to a published regression evaluated at the Gross compositions; there
are no exact composition matches between the original tables. Gross's
0.42 solid point is outside the stated solid regression interval.

At \(x_{\rm Al}=0.21\), Table V quotes Gross as **0.016** (at 0.42
it quotes 0.14). The former agrees in scale with Gross's printed
coefficient 0.08 and this paper's solid branch, corroborating a
decimal-place error in Gross's printed \(0.16_6\). Table V gives
no erratum or explanation; keep the original value and its hold
flag until the intended number and precision are verified.

## Literature comparisons

- [Table IV](JacobsonMehrotra1993-table-IV.csv) archives the printed
  \(-\Delta\bar H_i\) in kJ/mol. Woolley–Elliott [13] at 1873 K is
  independent calorimetry already represented by primary Al–Fe
  records. Table IV's starred heading is ambiguous about the Fe
  reference for that column; see the [primary-source audit](WoolleyElliott1967-liquid-mixing.md).
  Radcliffe [6] at 1173 K is a tangent reduction from integral heats;
  Jacobson and Mehrotra subtract 10.711 kJ/mol from the signed partial
  enthalpy to move solid-Al reference values to liquid Al (Eq. [6]).
  Eldridge–Komarek [7] at 1173 K already use liquid Al. Preserve the
  printed sign, including the −0.347 entry in the Radcliffe *negative*
  partial Fe enthalpy column.
- [Table V](JacobsonMehrotra1993-table-V.csv) archives the as-printed
  1573 K comparison. Gross [1] and the present results are reused.
  Radcliffe [6] and Eldridge–Komarek [7] are extrapolated with their
  respective partial Al enthalpies; Belton–Fruehan [10] from 1873 K
  and Ichise [12] from 1673 K both use Woolley–Elliott [13] partial
  enthalpies. In Eq. [5], \(R\) is the gas constant, \(T\) is in K and
  the reference-corrected, signed \(\Delta\bar H_{\rm Al}\) is treated
  as constant over the extrapolation:

$$
\ln\frac{a_{\rm Al}(T_2)}{a_{\rm Al}(T_1)}
  =\frac{\Delta\bar H_{\rm Al}}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right).
$$

- Table VI repeats this study's Table III limiting coefficients
  (0.016 for Al in Fe, 0.019 for Fe in Al) and quotes separate
  temperatures for Ichise/Belton. The −54.08 kJ/mol Al estimate at
  1573 K assumes zero partial excess entropy in the limit and uses
  \(RT\ln\gamma_{\rm Al}^\infty\); it is not a separate heat
  measurement. The paper compares it to calorimetry and to three
  other limits derived from activities, including Chipman–Floridis
  [3]. Those estimates are comparison-only.
- The JANAF [20] fusion number is archived under Al as a quoted
  correction, alongside the independently audited McDonald
  evaluation at the same rounded value. The JANAF edition is cited
  as 1986 in the paper; the third-edition journal supplement is
  `ChaseEtAl1985JANAF`. No JANAF thermochemical series was recovered
  from this paper.

## Activity likelihood preflight

ESPEI 0.9.1 fits chemical potentials from the supplied equilibrium
phase scope; the dataset's `phases` names record the source assignment.
The sample chemical potential \(\mu_i\) and pure reference
\(\mu_i^\circ\) are both in J/mol of element at the stated temperature
and nominal pressure. The checked residual and default scale are

$$
r_i=\mu_i-\mu_i^\circ-RT\ln a_i,\qquad
\sigma_{\rm ESPEI}=500\ \mathrm{J\,mol^{-1}} .
$$

The scale is a software default, independent of the source's reported
limits. No optimization or change to an assessment's selection was
performed.

All 14 values evaluated on the unmodified
[Zienert–Fabrichnaya and Rank–Franke–Seifert comparators](Gross1961-Al-Fe.md#likelihood-preflight)
with their full Al–Fe phase sets. For the solid rows Rank gives
`BCC_A2` at 0.1 and `B2_BCC` at 0.2–0.4; Zienert gives `B2_BCC`
at all four. The `B2_BCC` sites have equal Al fractions for all of
these states (disordered limit). Both give a single liquid at the
three liquid states. Explicit unary references and separate
pycalphad `0.12.0+twostate.981af50` sample equilibria reproduced the
stock residuals within \(2\times10^{-6}\) J/mol. Pycalphad warns
about partitioned magnetic energy in both comparators.

The installed `LC-steels-thermo.xml` covers the three liquid states
but lacks a covering solid model. Stock ESPEI returns finite Al
residuals and \(a_{\rm Al}=x_{\rm Al}\) with the missing Al–Fe
exchange. For Fe, its binary-component `Workspace` at pure Fe in
`BCC_A2` returns `NaN`, with either `X_AL=0` or `X_FE=1`. A separate
unary `FE,VA` `BCC_A2` calculation and explicit subtraction gives
finite liquid activities (0.4560, 0.3420, 0.2280). Thus the three
liquid Fe records are usable on a covering comparator. Native joint
fitting needs a verified unary-reference residual path before using
them; substituting liquid Fe would change the observable.

### How to improve the fit

1. Check the Fe-rich activity slope with independent EMF or
   isopiestic sources. Both comparators give \(a_{\rm Al}\approx0.0021\)
   at \(x_{\rm Al}=0.10\) against the rounded 0.004. Compare with
   Radcliffe and Eldridge–Komarek at their original temperatures and
   with Fe activities and the A2/B2 boundary before changing the
   Fe-rich parameters. This series cannot resolve Gross's separate
   920 °C dilute discrepancy on its own.
2. Resolve reference-state coverage before testing the native liquid
   parameters. Check Al and Fe together against an activity-ratio
   and Gibbs–Duhem-consistent reference calculation; reserve Gross or
   another independent liquid series and the 1873 K integral heats to
   test temperature transfer. Treat Jacobson's Al/Fe rows as correlated
   summaries from one experiment in any later selection.
3. Check the solid–liquid boundaries with independent phase
   equilibrium evidence such as Stein–Palm and Han. Use the activity
   plateau as a linked check on the two chemical potentials; do not
   release both reported edges as independent composition observations.

## Citation audit

| References | Identification and reuse |
| --- | --- |
| 1, 3, 6–8, 10, 13 | Existing `GrossEtAl1961AlFe`, `ChipmanFloridis1955AlActivity`, `RadcliffeAverbachCohen1961FeAl`, `EldridgeKomarek1964AlFe`, `CoskunElliott1968AlFe`, `BeltonFruehan1969`, `WoolleyElliott1967`. Gross's cited 403–416 range includes the separate Campbell appendix. |
| 2, 4, 5 | `Misra1990IronAluminideCeramics` is a compatibility model citing Radcliffe and Eldridge, `Pehlke1958AlFe` derives activities from phase-diagram information, and `GulbransenAndrew1961VaporPressure` is a primary thermogravimetry lead covering binary and Cr-bearing alloys. |
| 9 | `MitaniNagai1968AlFe`, pp. **752–755**, is an AlCl₃ bubbling study, not EMF. The journal abstract lists 1100 and 1200 °C; Table I cites 1473 K. Page 742 is unrelated. Check actual liquid coverage in the full paper. |
| 11, 12, 14 | `BatalinEtAl1971AlFe` and `IchiseYamauchiMori1977AlFe` are primary activity leads; `Desai1987BinaryAlAlloys` is the binary-alloy evaluation, distinct from the pure-Al evaluation. |
| 15–18 | Method citations: [15] Raychaudhuri–Stafford as printed, *Materials Science Research* **30**, 361–374 (1975), unresolved locator; [16] `ChatillonEtAl1976MultipleEffusionCells`, volume **47** (the paper prints 6); [17] `BeltonFruehan1967MassSpectrometry`; [18] `NeckelWagner1969AuCu` includes primary Au–Cu data. No new Al–Fe run is assigned from these references. |
| 19–21 | `MassalskiEtAl1986BinaryAlloyPhaseDiagrams`, p. 112, is the reproduced diagram; `ChaseEtAl1985JANAF` is the evaluated reaction/fusion source; `Darken1967BinaryMetallicSolutions` is the terminal approximation. |
