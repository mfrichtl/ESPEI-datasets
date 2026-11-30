# Scheil, Schmidt and Wünning (1961): CO/CO₂ equilibria with FCC, cementite and graphite

*Archiv für das Eisenhüttenwesen* **32**(4), 251–260 (April 1961),
[DOI 10.1002/srin.196103213](https://doi.org/10.1002/srin.196103213),
`ScheilSchmidtWuenning1961`. The printed byline matches the DOI record.
Presented in December 1960; the title-page footnote also identifies
Wünning's 1960 TU Berlin dissertation. The supplied snapshot's SHA-256
is `d8c005696ef45fd7f2d69407b698d76233345bdd5811b7621e378d57874a366b`.

## What was measured

| Primary table | Observations | What is available for use |
| --- | --- | --- |
| [1](Scheil1961-table-1.csv), p. 254 (PDF p. 4) | 55 measured final bulk carbon assays in fixed-feed CO/CO₂ mixtures, with individual temperatures and barometric pressures | 48 eligible graphite-referenced FCC activities; seven held (three with visible cementite, four at or above graphite saturation on the adopted reference). |
| [2](Scheil1961-table-2.csv), p. 256 (PDF p. 6) | 54 gas trials on pre-carburized, cementite-bearing foils in 12 transition brackets | Whole-foil carbon changes and surface observations, disabled because they are not single-phase activities, phase compositions, or native ESPEI constraints. |
| [3](Scheil1961-table-3.csv), p. 256 (PDF p. 6) | 12 **derived** FCC/cementite solvus states | Temperatures and gas quotients from Table 2; saturated FCC compositions inferred using the Table 1 interpolation. Disabled comparison, not independently assayed tie lines. |
| [4](Scheil1961-table-4.csv), p. 257 (PDF p. 7) | 11 pure-CO carburizing trials, with post-run forms and microscopy | Disabled melting observations, not assayed liquid or direct eutectic tie lines. |
| [5](Scheil1961-table-5.csv), p. 257 (PDF p. 7) | Six Wagman-based and four own-calibration **derived** FCC/graphite solvus points | Two disabled comparison arms. The four own-calibration nodes also provide a separate C–O reference reduction of Table 6. |
| [6](Scheil1961-table-6.csv), p. 257 (PDF p. 7) | 29 signed graphite-rod mass-change measurements in six series at four feed compositions | C–O raw bracket observations, disabled custom output, not 29 equilibrium constants. |

Two 40 × 10 × 0.08 mm foils were used per Table 1 run; per-foil
measurements are not printed, so each line is one observation. The authors
carburized and decarburized different foils to approach the same curves;
retain the initial assays and both directions. Feedstock was refined
Orkla iron, reported with 0.003% C, 0.003% Si, 0.0005% Mn, 0.01% P,
0.005% S and 0.002% O. These were impurities in one batch, not variable
alloy series or separate phase analyses. Authors report no Si increase
on selected post-run checks, but no per-foil traces. Treat the specimens
as binary in the same approximation as the paper. Graphite rod
experiments are separate and are assigned to C–O, not to the Fe–C foils.

The pool of reference evidence is shared in part: Table 1 carbon
determination used NBS 16d (certified 1.01 ± 0.01 wt% C, adjusted to
the laboratory's reported 1.007 wt% C average from volumetric analyses);
Smith [3] also used 16d. The foil experiments themselves are independent
of Smith's. Do not harmonize the assays by a second scale correction.
The quoted ~1% scatter at 100–400 µg C belongs to the reported analytical
method; it is not a pointwise uncertainty. Temperature stability was
within ±0.5 °C during the runs (±0.3 °C in the described setup), not an
absolute thermometer-accuracy claim. Pump calibrations differed up to
0.7% from calculated ratios, with ±0.3% fluctuations around the
calibration mean; the estimated inlet-decomposition error was about 1%
at the most CO-rich mixture (~0.123 vol% CO₂; Table 1 label 0.124).
None of these quantities are used as statistical weights.

## Fe–C foil activity reduction (Table 1)

The authors' \(\lg K\) is the **common logarithm of a gas quotient**, not
a composition-independent equilibrium constant for all foils. For a
nominal binary ideal gas with \(y=y_{\rm CO_2}\) and standard pressure
\(P^\circ=1\) atm, the quotient for \(C+\mathrm{CO_2}\to2\mathrm{CO}\) is
\[
Q=\frac{(p_{\rm CO}/P^\circ)^2}{p_{\rm CO_2}/P^\circ}
  =\frac{P}{P^\circ}\frac{(1-y)^2}{y}.
\]
The replay uses the **printed** per-run \(\log_{10}Q\), which already
includes pressure. Reconstructing from Table 1's rounded gas headers
and barometer agrees within \(8\times10^{-5}\) in \(\log_{10} Q\).
Use the measured barometer \(P[\rm Pa]=P[\rm Torr]\,101325/760\) once
as the record pressure; do not multiply \(Q\) by \(P/P^\circ\) again.
This is a gas reference convention, not a conclusion about condensed
phase pressure dependence. Source temperatures convert as \(T=t+273.15\);
the measured final atom percent divided by 100 is \(X_C\), not wt%
or an interstitial occupancy. Table 1's 0.00 initial entries are
preserved as printed, not interpreted as analytically exact zero.

For Eq. [14], \(a_C=10^{\log_{10}Q-\log_{10}K_{\rm gr}(T)}\),
and \(\mu_C-\mu_C^{\rm gr}=RT\ln a_C\) in J/mol C with
\(R=8.3145\ {\rm J\,mol^{-1}K^{-1}}\). \(K_{\rm gr}\) is the
same-direction Boudouard quotient at graphite saturation. The new
records interpolate \(\log_{10} K_{\rm gr}\) in \(1/T\) between the
bracketing printed nodes of
[Wagman et al. (1945), Table 11](../datasets/1-unary/C/equilibrium-thermochemical/Wagman1945/C-LOG10_KP_CO_GRAPHITE-GRAPHITE-Wagman1945-1000-1500K.json).
The foil span is 1068.15–1442.95 K, inside those nodes; no extrapolation,
reference splice, or parameter fit was performed. The four own graphite
nodes do not cover the full foil span and are kept as a separate
calibration check, not another set of activities. The database review
must evaluate graphite in an explicit unary calculation; ESPEI schema
validation does not guarantee its alloy-component graphite lookup.

Hold printed rows **1, 12, 13**: footnote 2 identifies surface Fe₃C
and rules out the homogeneous region. Also hold **2, 3, 4, 52** because
\(a_C\geq1\) under Wagman and graphite-free FCC was not established;
row 4 is only at about 1.00039 and is calibration-sensitive, not a
measured graphite boundary. Conversely rows 14, 30, 40 and 53 are just
below unit activity on this reduction; the authors' simplified gas
reference places them just above it, so review their sensitivity before
using them near saturation. None is a measured two-phase state.

The shifted inverse temperatures served the authors' plotting and
interpolation; do not use as run temperatures. The printed ordinary
\(10^4/T\) at 1045.5 °C (row 34) is **7.523**, not the **7.584**
obtained from the stated temperature. The printed corrected value 7.590
agrees with the pressure-shift calculation from the recomputed \(10^4/T\).
Preserve both printed columns; the activity input is the measured °C.

## Cementite brackets and melting (Tables 2–4)

Each Table 2 specimen was pre-carburized to start in a heterogeneous
FCC + cementite state. Gain/loss of bulk carbon and the post-run
appearance/disappearance of surface cementite locate the boundary
at fixed gas feed. The authors report no visible graphite on these
foils and estimate about 1 °C accuracy for the bracket temperatures.
Blank microscopy entries are distinct from the printed `Fe3C` labels
and `±0` bulk changes. Neither zero bulk change nor surface Fe₃C
alone supplies the FCC equilibrium composition; e.g. the 1.07 wt% bulk
assay at 797.1 °C is not the 0.95 wt% FCC-side estimate in Table 3.
The 12 estimates retain the printed atom-percent column and the
reported bracket labels rather than using each bulk assay as a solvus
point. Use only in graphite-suppressed **comparison**, not in the
single-phase FCC activity fit or as independent cementite calorimetry.

Table 4 first records localized ledeburitic melting at **1149.9 °C**
(externally unchanged), with no melt recorded at 1149.5 °C. At
**1150.5 °C** the specimen was reported melted, with graphite lamellae
among the solidified constituents. The authors quote **1150 °C** from
the partial-to-bulk melting bracket. This is useful evidence for the
metastable eutectic, but not a measured equilibrium liquid composition
and not proof that graphite was absent at bulk melting. No barometer
or final carbon assay is printed for those runs. The quoted FCC-side
2.02 wt% (point E) and 1.98 wt% (E′) are evaluated limits, not new foil
assays. The 723 °C pearlite temperature is taken from Mehl–Wells; only
the 0.76 wt% FCC composition is estimated by the authors' extrapolation.
No directly measured liquid–cementite solubility series was found.

## Graphite rod reference

Table 6 reports mass gain/loss (mg and mg/h) of a spectrally pure
graphite rod with finely dispersed Fe added as a catalyst. The
reported mass changes index a reaction direction; `+0.0` and `±0`
are retained as printed, without treating either as exact equilibrium.
There are six tabulated subseries at the four nominal CO₂ feeds, with
the repeated 2.73 and 0.689 vol% arms retained separately. No
sample-specific Fe assay or ternary Fe–C–O equilibrium is reported.
Actual pressures, quotient and series are kept aligned; the P value
in the disabled raw record is an archive index, not a substituted
experimental pressure.

Table 5's `own` nodes are the authors' bracket reductions, not exact
zero-rate measurements: **803, 892, 995.5 and 1071 °C** at
\(\log_{10}K_{\rm gr}=0.9085,1.5353,2.1523,2.5514\), respectively, for
graphite + CO₂ → 2 CO, at the 1-atm gas standard. For example the
995.5 °C node does not simply copy the 995.9 °C tabular `+0.0` run
or the 996.8 °C `±0` run at a different quotient. Keep both underlying
arms. At 0.273 vol% the printed quotients are the same even across
742/743 Torr; retain the printed values. At 1071 °C the published
node is about 2.8% higher in \(K\) than the specified Wagman
interpolation; the first three nodes agree within about 0.27%.
These comparisons are not uncertainty estimates. They do not extend
either the primary rod measurements or the 1945 Table 11 archive to
Ban-ya's six runs above 1600 K.

The Wagman arm of Table 5 rounds the same six 1000–1500 K reference
logarithms already archived, with historical rounded °C labels
(727…1227). The compositions in *both* arms are combined reductions
using Table 1, not graphite-saturated Fe specimens. Keep the printed
parentheses on the first and last Wagman values (0.64 and 2.15 wt%),
and do not treat the authors' tentative near-1000 °C intersection
or their pressure conjecture as evidence of graphite–cementite
stability reversal.

## Published equations and derived cementite values

The historical shift and interpolation use the dimensionless plotting
coordinate \(x=(10^4\ \mathrm K)/T+1.57\log_{10}(Q/8.034)\) (Eq. [1b]).
Eq. [2a] gives \(c=0.0227+0.0295(x-8.8)+0.0125(x-8.8)^2\) for
\(8.8\le x\le9.2\), with \(c=X_C\).
Eq. [2b] **prints** \(x+9.2\) in both terms; as printed it returns
\(c>1\) even at \(x=9.2\). Subtracting 9.2 gives
\(c=0.0365+0.0419(x-9.2)+0.009(x-9.2)^2\) for \(9.2\le x\le10.2\).
This joins the first branch at 0.0365 and recovers the nonparenthesized
Table 3 and 5 values within 0.04 at.%. The parenthesized 727 °C row
differs by 0.053 at.% and the 1227 °C row is outside the stated range.
That inference documents the typographical error, not a refit or a
replacement for the printed values.

The authors' Eq. [15] gives \(a_C=u(c)/u(c_{\rm gr})\), where
\(u(c)=mc/[1-(m+1)c]\), \(m=5.8\) is an empirical site-exclusion
parameter selected from their reduced activities (Fig. 8), and
\(c_{\rm gr}\) is the calculated FCC saturation fraction at the same
temperature. It is not a CALPHAD sublattice ratio or a new set of
parameters for an assessment. The solid Fig. 8 curves use Eq. [15],
and the open points use Eq. [14] with the **interpolated** Eqs. [1]–[2],
not individual Table 1 observations. The authors specify no formal
weights for those comparisons. Eqs. [12]–[13] give
\(-29100+33.47T\) and \(11000-7.93T\) cal/mol of the **hypothetical**
\(\mathrm{Fe}_m\mathrm C\) (one mol C) relative to FCC Fe and the
standard gas reference or graphite, respectively. They are not
cementite formation energies. Neither the linearized Eq. [5] gas
discussion nor those coefficients replace the archived Wagman nodes.

Subtracting Eq. [16a] from [16b] gives the authors' Fe₃C formation
expression relative to pure FCC Fe and graphite:
\[
\begin{aligned}
\Delta_{\rm f}G_{\rm Fe_3C}^{\gamma,\rm gr}
&=4g_{\rm Fe_3C}(1/4)-3g_\gamma(0)-g_{\rm gr}(1)\\
&=RT\ln\frac{1-(m+1)c_{\rm gr}}{mc_{\rm gr}}
-\frac{RT}{m}\ln\frac{[1-(m+1)c_\theta]^{m-3}(1-c_\theta)^3}
                       {(mc_\theta)^m}.
\end{aligned}
\]
Here the \(g\)'s are per mol atoms, \(\Delta_{\rm f}G\) per mol
Fe₃C formula units, and \(c_\theta\) is the inferred FCC-side
cementite saturation fraction at the same \(T\). Printed Eq. [16]
has \((1-3)^3\), which makes the logarithm undefined as a real number;
the expression above follows the printed \((1-c)^3\) in Eq. [16a].
No revised curve was generated. Fig. 9 is solvus-derived
\(\Delta_{\rm f}G/T\), Fig. 10 is its derivative with respect to
\(1/T\), not calorimetry. The subsequent +5500 cal/mol formula units
(5753 J/mol atoms after one division by four) room-temperature
estimate uses Kelley's thermal functions; no exact temperature is
specified, and it remains relative to FCC Fe and graphite. It must
not be pooled with Browning, Hallstedt, or Meschel–Kleppa as a direct
measurement or transferred to the BCC Fe reference without an
explicit reference conversion.

## Citation and overlap audit

- **[1]–[5], [11], [13]**: `Mehl1937` supplies the α/γ curve and
  pearlite comparator; `Hansen1958` supplies the adopted liquid-side
  outline. `Gurry1942`, `Smith1946` (and shared NBS 16d),
  `Heumann1959`, `DunwaldWagner1931` and `Wells1938` are earlier
  sources. Figs. 4–6 replot or interpolate them; no new rows were
  attributed to them. Fig. 6 reuses the [primary Heumann XRD
  breakpoints](Heumann1959-stable-metastable-equilibria.md#comparison-and-overlap),
  with the largest differences on the graphite branch. The Wells
  graphite/eutectoid assignments are still unaudited. The independent Smith
  1946 foil runs are separate from Scheil's 1959 recalculation.
- **[6]–[10]**: Neumann–Schenck–Patterson is an alloy-activity review
  (*Gießerei, Techn.-Wiss. Beihefte*, 1959, nos. 23–24).
  `DarkenGurry1945` [7] supplies a reference gas-mixing method and an
  Fe–O temperature-gradient analogy, not additional measurements
  here. Fischer et al. [8] is iron preparation, Doehlemann [9] is
  surface kinetics, and Koch–Malissa [10] specifies analytical
  precision. The paper does not reproduce usable data for other
  systems from these citations.
- **[12], [14]–[19]**: `Wagman1945` is the evaluated gas reference,
  `DarkenGurry1951` the cementite comparator, and `Scheil1959` and
  `Scheil1951FeC` the earlier models; Schottky and Wagner are
  thermodynamic methods, Kelley (1949), Bulletin 476, is the
  room-temperature extrapolation source. Keep the three legacy
  `Scheil1959` activity files unchanged; they are labeled as Fig. 1
  of the earlier paper and have not been audited against it.
- **Later reuse**: [Ban-ya et al. (1970)](Banya1970-austenite.md)
  cites these data for the phase-diagram and cementite formation
  comparisons; do not add its re-reduction as independent evidence.
  Separate Poirier's reanalysis and the Schürmann–Schmidt–Wagener
  secondary route from the original runs. Compare the dissertation
  before using it as independent evidence.

Follow the [Fe–C](future-sources/C-Fe.md) and [C–O](future-sources/C-O.md)
checklists. Replay with `python3 source-data/generate_scheil1961.py --check datasets`
and validate with `espei --check-datasets datasets`. No assessment
selection, fitted model, installed database, or older dataset flag changed.
