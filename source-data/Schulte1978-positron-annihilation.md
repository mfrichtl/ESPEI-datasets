# Schulte–Campbell–Jackman (1978): positron Doppler signals in Fe and V

C. W. Schulte, J. L. Campbell and J. A. Jackman, “Temperature dependence
of positron annihilation in iron and vanadium,” *Applied Physics* **16**,
29–34 (May 1978), [DOI](https://doi.org/10.1007/BF00931417),
`Schulte1978Positron`. The six-page supplied PDF has SHA-256
`79272162d0806048deaf4189846971865cec8c5761a6d69c47f8551087c421ab`.
Printed p. 29 is PDF p. 1. The two specimens are separate elemental
experiments; the paper has no Fe–V alloy data.

## Measured signals

The polished, etched hollow cylinders were nominal Fe (VP grade,
Materials Research Corporation, 99.95%) and V (Ames Laboratory, 99.99%);
the paper does not give individual impurity assays or the percentage basis.
They were annealed in neon for 12 h at 1270 K (Fe) and 1500 K (V).
The authors used Pt–Rh thermocouples and
Ge(Li) spectroscopy with a circulating high-purity neon carrier gas, and
checked electronic stability on a 497 keV line. No absolute specimen
pressure, thermocouple scale conversion, point temperatures, or excursion
direction per plotted point is given. `P: -1` only indexes disabled records.
The V sequence includes both heating and cooling excursions; the dots
cannot be mapped individually to those excursions.

With total annihilation peak area normalized to unity, \(S\) is the
central area and \(W\) the combined symmetric wing area. Fig. 2 plots
dimensionless \(S\) for Fe, whereas Fig. 3 plots \(D=S-W\) for V.
Run 1 Fe used 1.25 keV detector resolution at 497 keV. That detector
became unstable during the FCC measurements. The second detector
(1.5 keV) supplied the Fe run-2 and V plots. The Fe offsets cannot be
removed by merging the two baselines, nor can V's \(D\) be construed
as an \(S\) measurement or compared directly with a different instrument.
The [1976 apparatus crosswalk](Schulte1976-positron-apparatus.md#what-carries-over-to-the-fe-and-v-experiment)
documents the common rate stabilization and the changed thermometry.
It does not supply the later numerical windows or a δ-Fe calibration.
The [Campbell lineshape audit](Campbell1977-positron-lineshapes.md#what-transfers-to-fe-and-v)
gives the conditional counting variance of \(D\), including the
covariance of \(S\) and \(W\). The original regional and peak counts
needed to apply it by observation are unreported.
The [low-temperature Fe/V/Ni letter](Jackman1978-low-temperature-positron.md#baseline-and-limits-of-transfer)
uses a separate \(^{68}\mathrm{Ge}\) source and specimen geometry;
its 497 keV monitor correction and absolute \(S\) values do not
calibrate the high-temperature runs.

| Series | Archived points | Assignment |
| --- | ---: | --- |
| Fe run 1 | 25 | α-BCC, Fig. 2 upper |
| Fe run 2 | 9 | α-BCC, Fig. 2 lower; retains three high points |
| Fe run 2 | 1 | Adjacent to lower BCC/FCC arrow; phase unassigned |
| Fe run 2 | 21 | γ-FCC, Fig. 2 lower |
| Fe run 2 | 5 | δ-BCC, Fig. 2 lower |
| V | 33 | BCC, Fig. 3 |

### Digitization and phase assignments

[Raw marker coordinates](Schulte1978-figures-2-3-pixels.csv) use
zero-based pixel coordinates, \(x\) right and \(y\) down. Extract the
2475×3300 embedded bilevel image of PDF p. 2 (`pdfimages -f 2 -l 2 -png`).
The coordinates are local to the respective crops below; bounds are
left, top, right, bottom (right and bottom exclusive). Calibration
uses the printed major ticks on the corresponding axes:

| Panel | Crop | Temperature tick pairs \(x,T\,[\mathrm K]\) | Ordinate tick pairs \(y,u\) |
| --- | --- | --- | --- |
| Fe run 1 | (230, 295, 1225, 755) | (357, 400), (736, 800) | (331, 0.440), (91, 0.450) |
| Fe run 2 | (230, 795, 1225, 1500) | (167, 1000), (734, 1600) | (596, 0.360), (22, 0.390) |
| V | (1270, 301, 2235, 1285) | (160, 300), (872, 1800) | (898, 0.340), (124, 0.380) |

Apply independent affine scales, \(T=T_1+(x-x_1)(T_2-T_1)/(x_2-x_1)\)
and \(u=u_1+(y-y_1)(u_2-u_1)/(y_2-y_1)\); round to the nearest kelvin
and 0.0001 respectively, with exact ties rounded to even. Nearby
intermediate ticks were used to check the calibration. Coordinates are
visually selected centers of marked dots,
listed left to right within each branch, with no recovery from the
fitted or dashed lines. The overlapping mark(s) near crop
\((685,237)\) in Fe run 2 were omitted because separate centers are
not reliable. In V the freestanding ±1σ symbol near \((814,510)\)
is a legend (half-height about \(6.5\times10^{-4}\) in \(D\)), not a
datum or a separate uncertainty specified for each observation. A
few pixels of marking or axis uncertainty are several kelvin and
roughly \(10^{-4}\)–\(2\times10^{-4}\) in ordinate; this is not the
experimental error. Do not infer temperature precision or point weights
from the archived rounding.

**Conflicting temperatures.** Fig. 2 explicitly labels its horizontal
axes in kelvin. The lower-panel arrows are near 1180 and 1680 K, and
the three high points are near 1090–1100 K. Section 3.1, however, prints
910 K for α/γ, 1400 K for γ/δ and 825 K for the three high points.
Those numbers are closer to the graphic if read as degrees Celsius, but
no independent correction is established. Keep the graphic's native
Kelvin calibration and phase annotations; neither the printed prose
values nor the arrows are equilibrium transition targets. One point at
about 1184 K is close enough to the first arrow to leave unassigned.
Preserve the author's prose ranges and slopes as reported: Fe run 1
293–1033 K and \((36.5\pm1.2)\,10^{-6}\,\mathrm{K^{-1}}\); Fe run 2
980–1270 K and \((34.4\pm2.3)\,10^{-6}\,\mathrm{K^{-1}}\); V
pre-trapping \(S\) slope \(21\,10^{-6}\,\mathrm{K^{-1}}\).
These slopes are compared with volumetric expansion in the paper and
are not measurements of expansion or slopes of Fig. 3's \(D\);
the Fe run-1 slope is on the scale of a *relative* slope
(raw \(S\) changes by about 0.012 over 740 K).
The run-1 markers themselves read approximately 288–1036 K at figure
resolution; the endpoints were not forced to the prose values.

## Thresholds and energy comparisons

Section 3 reports \(T_t=1280\pm25\) K for γ-FCC Fe and
\(1370\pm30\) K for BCC V. These are onsets of a change in the
positron signal, not phase boundaries or temperatures at which a
known vacancy fraction was reached. The authors do not establish a
quantitative α-Fe onset, give no δ-Fe threshold, and cannot establish
saturation in V. The source does not specify a confidence convention
for the printed threshold or energy uncertainties.

[Table 1](Schulte1978-table-1.csv), p. 32 (PDF p. 4), is preserved with
its blank cells and separate thermal-expansion and positron columns.
Only its γ-Fe threshold is a new experimental reduction from this paper;
the other elemental entries and γ-Fe self-diffusion energy are inherited.
[Table 2](Schulte1978-table-2.csv), p. 33 (PDF p. 5), joins the two
original thresholds (§3) to the authors' four correlated energy estimates
per element:

\[
\begin{aligned}
T_t &=(-25\pm23)+(432\pm12)Q_{\rm SD} &&\text{Eq. (2)},\\
H_f^{(4)} &=(0.006\pm0.035)+(12.1\pm0.6)\,10^{-4}T_t,\\
H_f^{(5)} &=(-0.06\pm0.07)+(14.8\pm0.9)\,10^{-4}T_t,\\
H_m &= Q_{\rm SD}-H_f &&\text{Eq. (3)}.
\end{aligned}
\]

\(T_t\) is in K, \(Q_{\rm SD}\) in eV per activated diffusion event, and
\(H_f,H_m\) in eV per monovacancy formation or migration event,
respectively. The formation reference is a vacancy in the indicated
elemental parent phase; there is no resolved temperature dependence or
separately specified atomic reservoir in the empirical reductions.
Equation (4) is a least-squares correlation using the seven Table 1
thermal-expansion estimates; Eq. (5) uses seven positron-derived estimates
with a linear free-positron baseline. γ-Fe and V extrapolate beyond the
calibration ranges (368–880 K and 323–1205 K respectively), and V also
extrapolates from close-packed metals to BCC. The authors selected
\(Q_{\rm SD}=2.95\pm0.06\) eV for γ-Fe from Heumann–Imm [17] and
\(3.21\pm0.013\) eV for V from Pelleg [18], distinct from their threshold
comparison based on Eq. (2). The output energies and reported uncertainties
use \(1\ \mathrm{eV/event}=96485.33212331002\ \mathrm{J/mol\ events}\).
The archive's energy `T: -1` only indexes estimates that are not presented
as thermodynamic values at a specified temperature; \(T_t\) is retained
as a reduction input. The alternatives each reuse the same threshold,
and the migration estimates also reuse the same tracer activation energy.

All numerical records from this paper are disabled: the lineshapes,
thresholds and vacancy energies lack a stock ESPEI likelihood. The
secondary Table 1 calibrants remain in the raw transcription pending
their primary assignment and calibration; the table is not a second
set of observations for those systems. Figs. 1, 4 and 5 add no new
measurement rows (schematic and correlation plots).

## Delta-iron evidence and citation overlap

Fig. 2's five δ-Fe dots span about 1686–1772 K with \(S\) around
0.387–0.389. The small span and visible slope do not establish a
fully trapped spectrum or an absolute vacancy fraction. The 1770 K
heater limit in §1 is consistent with the graphic within digitization
precision. [De Schepper et al.](DeSchepper1983-iron-vacancies.md#citation-and-overlap-audit)
used this same graph in Appendix A for an approximate \(S_v/S_{f,0}\)
of 1.18 **conditional on saturation**, to choose between reductions
of their α-Fe experiment. It is shared evidence, and it does not
independently calibrate the detector's free and trapped lineshapes or
its capture rate. Fig. 2 supplies no δ formation enthalpy, entropy
or concentration. A stronger δ check needs the original spectra,
detector windows and calibration or a separately characterized high-T
experiment.

## Primary and secondary leads

- [Fe](future-sources/Fe.md#thermal-vacancies) and [V](future-sources/V.md):
  [apparatus paper audit, ref. 9](Schulte1976-positron-apparatus.md),
  [lineshape analysis audit, ref. 10](Campbell1977-positron-lineshapes.md),
  [West's trapping review [5]](https://doi.org/10.1080/00018737300101299)
  and [MacKenzie–Lichtenberger [6]](https://doi.org/10.1007/BF00900459)
  clarify detector response, free-positron baseline and the calibration
  history. [Seeger [13]](https://doi.org/10.1007/BF00884216) models
  self-trapping and is an alternative to the dilation interpretation;
  neither baseline has been independently identified for the Fe/V runs.
- [Ag](future-sources/Ag.md) and [Ni](future-sources/Ni.md#thermal-vacancies):
  Campbell–Jackman–Schulte [2] is both a source of primary Doppler
  measurements and the predecessor compilation of thresholds. The
  Ni energy in Table 1 reuses this experiment under baseline assumptions.
  Check also [4] for deformed Ni, which is a different specimen state.
- [Au](future-sources/Au.md), [Cu](future-sources/Cu.md#thermal-vacancies),
  [Ag](future-sources/Ag.md), [Pb](future-sources/Pb.md), [Al](future-sources/Al.md)
  and [In](future-sources/In.md): [7–8] are original angular-correlation
  evidence used by Eq. (5); check overlap between papers before treating
  any tabulated estimates as independent. [3] examines alternate trapping
  and detrapping models for Cu and Au. Although §4.4 names Cu and Au
  for recent quench support, [20] is the Cu paper; the intended
  additional Au citation needs verification.
- [Cd](future-sources/Cd.md) and [Au](future-sources/Au.md):
  [Herlach et al. [1]](Herlach1977-positron-lifetimes-lineshape.md) and Lichtenberger et al. [12] locate primary signals
  used in the debate over expansion versus self-trapping. Seeger's
  evaluations [14,19] supply the other enthalpy reduction, including
  [Zn](future-sources/Zn.md); trace original thermal-expansion and
  diffusion references independently. [15] and Askill [16] are diffusion
  source guides; [21] is stage-3 recovery interpretation, not an
  independent equilibrium fraction.
- [Ti](future-sources/Ti.md), [Zr](future-sources/Zr.md), and
  [Ti–Zr](future-sources/Ti-Zr.md): Hood–Schultz–Carpenter [11]
  supplies separate primary positron experiments. Check allotrope,
  specimen and thermal ranges before using the reported weak or absent
  trapping as a comparator; it is not a measurement of zero vacancies.
