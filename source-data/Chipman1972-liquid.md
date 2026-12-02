# Chipman (1972): published graphite saturation and liquid assessment

John Chipman, “Thermodynamics and Phase Diagram of the Fe-C System,”
*Metallurgical Transactions* **3**(1), 55–64 (January 1972),
[`Chipman1972`](https://doi.org/10.1007/BF02680585). Supplied journal PDF
SHA-256: `32887cbcd52347e9cf9767a950b67875620337ed8689368f32c45a57ba83592e`.

## Table III: graphite solubility in liquid iron

The [raw transcription](Chipman1972-table-III.csv) follows the rendered
published Table III, p. 58 (PDF p. 4), including **all 19 rows** and the
**nine** explicit ± estimates. At **2800 °C, the printed value is
11.12 wt% C**, with no printed ± estimate. This agrees with the
[revised preprint's text layer](https://escholarship.org/uc/item/1p155860);
the earlier preprint text-layer reading of 11.2 is not adopted or treated
as a second observation.

Section III, p. 57 (PDF p. 3), calls the Fig. 4 values averaged and the
Table III values interpolated. It calls the ± values estimates of
**probable accuracy**, without giving a confidence level, statistical
model, or inter-row covariance. They are absolute wt% C, not relative
percentages, fit weights, or standard deviations. A blank in the CSV
or `null` in the aligned JSON metadata means no estimate was printed.
The first row, 1154 °C and 4.26 ± 0.02 wt% C, is the selected stable
graphite eutectic liquid composition, repeated in Table II. It shares
that invariant and should not be counted twice when reviewing the
phase diagram. The separate 1148 °C cementite eutectic in Table II is
not a point on the graphite saturation branch.

The [existing JSON](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Chipman1972.json)
already matches every published temperature and composition:

- \(T_{\rm K}=T_{\rm °C}+273.15\), with no additional scale correction.
  Chipman distinguishes the 1948 and 1968 scales in the text, but gives
  no per-row scale tags or conversions in Table III.
- For printed carbon content \(w\) in wt%, \(X_C=(w/M_C)/
  [(w/M_C)+(100-w)/M_{\rm Fe}]\). The legacy masses,
  \(M_C=12.011\) and \(M_{\rm Fe}=55.847\) g/mol, reproduce the stored
  mole fractions to floating-point precision. This is not the
  \(y_C=n_C/n_{\rm Fe}\) axis used in the activity figures.
- The table reports concentrations in the liquid; the graphite endpoint
  remains `null` in the legacy `ZPF` record. Keep the atmospheric-pressure
  convention (101325 Pa), original values, weight and load status.

This evaluation is a historical curve comparison. It is not independent
validation of a fit using its underlying saturation measurements.

## Citations and shared evidence

| Reference in Chipman | Role in the liquid assessment |
| --- | --- |
| [1–2, 5] `Hansen1958`, `ElliottGleiser1960`, `DarkenGurry1953` | Earlier evaluated diagrams. The introduction credits Elliott, Gleiser and Ramakrishna for a diagram using the Benz–Elliott solidus and omitting Buckley's liquidus, but ref. [2] lists Elliott–Gleiser vol. 1. The [secondary-source checklist](future-sources/C-Fe.md#secondary-guides-and-comparator-assessments) tracks the separate vol. 2 (`ElliottGleiserRamakrishna1963`) and the unresolved diagram locator. |
| [3–4, 8, 25] `Benz1961`, `ElliottBenz1961Discussion`, `BuckleyHumeRothery1960`, the 1962 Buckley–Hume-Rothery *JISI* discussion, `Banya1970`, `Adcock1937` | Table II is interpolated from the γ solidus and liquidus, with the solidus adjusted near the eutectic. Chipman selected 1495 °C (IPTS-68) and 0.09/0.17/0.53 wt% C in δ/γ/liquid; the [August Elliott–Benz discussion](Benz1961-austenite-solidus.md#august-discussion) instead reports 1496 ± 2 °C and 0.10/0.18/0.51 wt% C. The [June 1962 AIME exchange](Buckley1962-AIME-discussion.md) gives no numerical scale shift; the separate [*JISI* discussion](future-sources/C-Fe.md#high-temperature-and-invariant-checks) cited by Chipman is still needed. |
| [26–28] `Richardson1953`, `Chipman1970LiquidFeC`, Syu–Polyakov–Samarin (1959) | Eq. [7] combines Richardson–Dennis gas equilibria, graphite saturation and liquidus activities inferred from the Table II solidus using Eq. [5]. In Fig. 2 the + symbols show gas-equilibrium results, squares show solidus-derived liquidus values, and triangles show graphite solubility. Eq. [8] follows by Gibbs–Duhem; the vapor-pressure curves in Fig. 4 are calculated. Ref. [28] is an Fe-activity comparison at 1560 °C, pending verification of the underlying measurements and reference. |
| [29–31] `RuerBiren1920`, Chipman–Alfred–Gott et al. (1952), `KitchenerBockrisSpratt1952` | Chipman cites agreement among these sources up to 1800 °C, with Ruer–Biren extending to 2500 °C. The [Ruer–Biren audit](RuerBiren1920-liquid.md) separates the primary assays from their smoothed curve and flags smoke-affected pyrometry starting at 2500 °C. Table III shares this evidence; verify the other original binary and alloyed series separately. This paper provides no separately identifiable sulfur-bearing or other multicomponent rows. |
| [32–34] `Cahill1964`, Vertman–Grigorovich–Nedumov–Samarin (1964), Ruth–Turpin (1967) | Cahill et al. and Vertman et al. inform the high-temperature graphite branch. Chipman cites Ruth–Turpin as a check of the eutectic, reporting their stable and metastable compositions separately; use their original paper before treating either as a primary value. |

The cementite–liquid line and the 1227 °C cementite melting point in
Fig. 4 are calculations (p. 60, PDF p. 6), not measurements. The
[cementite audit](C-Fe-cementite.md#chipman-1972-table-v) already covers
the Table V thermochemistry. The present audit does not encode other
binary tables or digitize derived curves.

## Pure-iron reference points

The [disabled unary comparison](../datasets/1-unary/Fe/zpf/FE-ZPF-BCC_A2-FCC_A1-LIQUID-GAS-Chipman1972-fixed-points.json)
records the explicitly reported pure-Fe values below, with 273.15 added
to convert °C to K and no scale or pressure correction. They are
secondary fixed points, not binary interaction evidence or new unary
measurements. The metastable γ melting condition requires suppressing
BCC_A2. Pure Fe is implicit (`X_FE=1`) for each endpoint.

| Source locator | Printed °C | Meaning and interpretation |
| --- | ---: | --- |
| Figs. 1 and 4, pp. 56, 58 | 911.5 | α/γ at the pure-Fe end. Section V ties the boundary to Mehl–Wells [36] with a 1 °C adjustment at pure Fe. |
| Table II, p. 57; §IV, p. 58 | 1527 | Metastable γ melting, calculated from Orr–Chipman [17], `Orr_1967_thermody_functio_iron`. |
| Table II, p. 57; §IV, p. 58 | 1538 | δ melting, attributed to Boulanger [35] and adjusted to IPTS-68. |
| §III, p. 57; Fig. 4, p. 58 | 2870 | Normal boiling at 1 atm, stated on IPTS-68 and attributed to Hultgren et al. The body cites [35], which actually lists Boulanger; Hultgren et al. is listed under [6]. Verify the compilation edition before attributing the original value. The [JANAF comparison](Fe-gas-spectroscopy-and-JANAF.md#evaluated-fe-vapor-and-boiling-references) uses 1 bar and a different evaluation. |
| §IV, p. 58; Figs. 1 and 4, pp. 56, 58 | 1394 / 1396 | γ/δ inversion. Section IV and Fig. 1 give 1394 °C; Fig. 4 labels 1396 °C. Keep both readings here and omit the transition from the comparison record until reconciled against [35]. |

The plotted 0.1 and 0.01 atm iron partial-pressure curves are calculated;
do not use their intercepts as additional vapor measurements. See the
[Fe checklist](future-sources/Fe.md) for the unary citation trail.

## Validation

Recomputed all 19 Table III compositions and temperatures from the
transcription, verified all nine aligned accuracy estimates, and checked
that the existing record's fitting fields were unchanged. Both JSON
records passed ESPEI validation and loaded with the expected flags.
`espei --check-datasets datasets` passed. No assessment was run.
