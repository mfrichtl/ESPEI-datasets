# Pattison–Willows (1956): iron enthalpy

J. R. Pattison and P. W. Willows, “The Enthalpy of Pure Iron,” *J. Iron
Steel Inst.* **183**(4), 390–403 (August 1956), BISRA Physics Department
paper P/13/55, received 20 August 1955. [Issue facsimile](https://archive.org/details/sim_iron-and-steel-institute-journal_1956-08_183_4/page/390/mode/1up),
PDF pages 114–127 (one-based); issue SHA-256
`fadd90add85c732458364749e716bd244f829f657062101f2062cdddce3345c2`.
The bibliography already had `PattisonWillows1956Iron`.

## Primary Fe drops and arrests

Table III (p. 396, PDF p. 120) contains 10 γ, 9 solid δ and 15 liquid drops,
in temperature-sorted publication order; the experiments were interleaved in
random order. The original “δ-iron, liquid phase” header means liquid Fe.
There are no α drops. The values are enabled, split by phase, for explicit
comparison to \(H_{\rm phase}(T)-H_\alpha(273.15\,{\rm K})\). The acquisition is
one source, including all three phases; the historical assessment's selected
inputs are unchanged by this ingestion. [Raw Tables II and III](PattisonWillows1956-drops.csv)
retain the printed precision and phase labels.

The water calorimeter had electrical calibration with 16 interleaved
calibration runs (raw readings unavailable). Empty 99.7%-alumina blanks and
a Pt suspension correction were removed. Air-free water started at 32 °C;
the heat content remaining at final water temperature was added back using
the Appendix VII (p. 402) integral of Griffiths & Griffiths' Cp. Let \(u=t/100\)
with \(t\) in °C; the reference correction is
\(I_0^t=10.45u+0.7942u^2-0.2149u^3\) cal/g. The correction was under 2% of
Fe's measured heat. The stated readout corrections, uncertainty in heat
lost during transfer, and common blank subtraction do not define independent
point uncertainties. Regression scatters γ/δ/liquid are 0.54/0.78/0.57 cal/g.

Vacuum-melted, hydrogen-treated Swedish iron from NPL (Hopkins et al., ref.
15), 22 g below and 17 g above 1400 °C, was used once per drop. Table I (p.
393, PDF 117) reports %: C 0.0023, Si 0.002, Mn <0.005, S 0.003, P 0.001,
Ni <0.010, Cr 0.001, Cu 0.004, Al 0.001, O 0.0027, N 0.0014, H 0.000005;
reported total detected impurity 0.034%. Nitrogen was passed through the
furnace; no pressure is specified (nominal 101325 Pa in JSON). No post-run
composition change was reported. The Pt/Pt–13%Rh couple was calibrated at Au
1063 °C and Pd 1552 °C (ITS-48). K values are offset by 273.15 only;
temperature-scale conversion beyond that and EMF reconstruction are
unresolved. The source's 4.1833 absolute J/cal (p. 395), rather than 4.184,
and 55.845 g/mol were used; J/mol values are stored to 0.001 as conversions,
not precision claims.

The authors separately scanned at ±0.5 °C/min (p. 393). The primary heating /
cooling arrests in °C are A3 910.5 / 909.9, A4 1400.0 / 1399.8, and
melting/freezing 1532.8 / 1533.0. Store these disabled as technique- and
specimen-dependent arrests. The A4 temperature here is different from the
1401 °C literature selection in Appendix III and from modern adopted
temperatures. The discussion's conversion of some other authors' ITS
fixed points does not convert these six values to IPTS-68.

## Related reductions and overlap

The three Table III lines (p. 396) in cal/g are
\(-2.94+161.16(t/1000)\), \(3.97+158.88(t/1000)\) and
\(91.60+144.44(t/1000)\), \(t\) in °C. The reported heat differences are
3.72 cal/g at 1400 °C (σ=0.75) and 65.50 cal/g at 1533 °C (σ=0.57):
869.053 and 15301.873 J/mol Fe. These are extrapolated line differences
from the same drops. The authors do not report an α→γ latent heat.
The two heats are disabled: use as same-source checks without double scoring
the Table III rows. Haas–Chase Table 6 gives 865 and 15306 J/mol; the first
is close to the rounded Table IV 3.7 cal/g and the second to conversion by
4.184. Desai's comparison is secondary. No additional numerical observations
are created from rounded Table IV or the curve slopes.

Table IV also compares Pattison's earlier review [1], NPL data collated in
[17], and Oberhoffer–Grosse [16]; the NPL specimens share nominal composition
with these runs, and no matched specimen or duplicate acquisition is shown.
Appendix III Tables V–VIII are literature evaluations from different
techniques, temperature conventions and directions. They include Adcock
1931 [32] and 1937 [55] (separate publications), Bristow [56], and
Burgess–Waltenberg [58]; none supplies original EMF values for an Fe–C
calibration. The primary Fe drops are separate from the later
Morris, Ferrier–Olette, Schaefers and Braun/Vollmer acquisitions.

## Cross-system controls and citation audit

- **Al–O:** Table II reports 18 blank-crucible observations of
  \((A-F)_0^T\), including the uncorrected transfer loss \(F\); the
  authors estimate 0.1–0.3% systematic error and give 0.54 cal/g regression
  scatter. Archived as a disabled apparent enthalpy per mole of Al₂O₃
  formula. Table X author values are applications of
  \(30.610(t/100)-29.96\) cal/g, the same blank regression. Appendix V
  low-T correction reuses Parks–Kelley [67], with checks against
  Roth–Bertram [64], Tscherboff–Tschernjak [65], and
  Ginnings–Corruccini [66]. Appendix VI's Table X smoothed comparison
  columns are Esser et al. [71], Ginnings–Corruccini [66],
  von Gronow–Schwiete [72], Roth–Bertram [64], Shomate–Naylor [76],
  and Wilkes [78]. Recover the primary data before fitting intrinsic
  corundum enthalpy. Shomate–Naylor used crushed natural sapphire;
  the others are described as synthetic corundum.
- **Pt:** [Table IX raw transcription](PattisonWillows1956-platinum-table-IX.csv)
  preserves both evaluated columns, their mean and the fit. No Pt
  acquisition is reported. The fourth column used in the Fe reduction is
  archived disabled, \(P_0^t=0.0342(t/100)^2+3.134(t/100)\) cal/g.
  Wüst–Meuthen–Durrer [13] is uncorrected; Jaeger–Rosenbohm [62,63] is
  re-referenced to 0 °C and corrected to 1552 °C Pd. Do not treat the
  two publications as independently calibrated Pt acquisitions before
  checking the original tables.
- **Fe and C–Fe:** Pattison [1] is a source review and [2] is a separate
  methods paper; Pattison–Lonsdale's 0.12% carbon-steel paper in the July
  issue is a separate experiment. Hopkins–Jenkins–Stone [15] documents
  the preparation. NPL compilation [17] collates Awbery–Griffiths
  [18, `Awbery_1940`], Awbery–Challoner [19], and Pallister [20,21].
  Griffiths–Griffiths [79,80] are the critical reference-chain leads.
  Follow [Fe](future-sources/Fe.md), [C–Fe](future-sources/C-Fe.md),
  [Al–O](future-sources/Al-O.md) and [Pt](future-sources/Pt.md) for
  acquisition and calibration crosswalks.
