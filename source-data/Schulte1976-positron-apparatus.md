# Schulte–Campbell–Gingerich (1976): positron apparatus and copper tests

C. W. Schulte, J. L. Campbell and R. R. Gingerich, “Metal defect
studies by positron annihilation spectroscopy using an electron
linac,” *Nuclear Instruments and Methods* **138**(4), 647–653
(November 1976), [DOI](https://doi.org/10.1016/0029-554X%2876%2990012-4),
`Schulte1976PositronApparatus`. The seven-page supplied PDF has SHA-256
`2d609e7770fd3fd9d6c341298e248d594fa4149fb88d7a9e33d9e23628a463a3`.
Printed p. 647 is PDF p. 1. The primary metal measurements in this
paper are on Cu; the references to other specimens are a source guide.

## What carries over to the Fe and V experiment

This is ref. 9 in [Schulte–Campbell–Jackman (1978)](Schulte1978-positron-annihilation.md).
Both papers describe circulating high-purity neon, a Ge(Li) spectrometer
viewing the central specimen through a tungsten collimator, and a
servo-positioned \(^{103}\mathrm{Ru}\) source to stabilize the total
counting rate. The 497 keV line tests electronic stability. In the
later paper it also detected the first Fe detector becoming unstable.
Details of the 1976 apparatus are in §§3.3–3.5, pp. 650–652 (PDF
pp. 4–6); the later settings are in 1978 §§1–2, pp. 30–31 (PDF pp. 2–3).

| Detail | 1976 apparatus and tests | 1978 Fe/V runs |
| --- | --- | --- |
| Thermometry | Chromel–alumel; multiple thermocouples verified uniformity within measurement error in the region viewed. No numerical error or calibration scale printed. | Three Pt–Rh thermocouples, at specimen centre and end and outside the alumina tube. No calibration curve, numerical uncertainty or thermocouple composition printed. |
| Specimen and heater | General hollow cylinder: 12.5 cm long, 2.5 cm diameter, 3.1 mm wall; heater rated to 1800 K. | Hollow cylinders: 12.5 cm long, 1.27 cm diameter, 3 mm wall; Fe and V heaters capable of 1770 and 1900 K, respectively. |
| Ge(Li) electronics | Tennelec TC205A / Nuclear Data 2200, about 1.45 keV resolution at 497 keV and 5000 counts/s; about 90 eV/channel. Zero and gain stabilized on the 165 keV \(^{139}\mathrm{Ce}\) line and 511 keV annihilation peak, respectively. | 1.25 keV at 497 keV for the first Fe detector and 1.5 keV for the second; the latter supplied the δ-Fe and V data. Dual stabilization reported; no run-specific dispersion or rate given. |
| Lineshape | \(Q=C/A\): central area \(C\) divided by whole peak area \(A\), both after background subtraction (Fig. 5). Central window chosen to give a ratio on the order of 0.5; numerical window bounds absent. | \(S\) is central area, \(W\) is combined symmetric wing area (total peak area normalized to unity). Fe plots \(S\), V plots \(D=S-W\). Window bounds and any run-specific changes are unreported. |
| Gas/specimen background | The point \(^{22}\mathrm{Na}\) geometry check found less than 1% of observed gamma intensity reaching the detector from outside the specimen. No specimen pressure printed; the pump differential is an apparatus specification. | Additional purification as described in §1; no run-specific background fraction or specimen pressure printed. |

Figure 6 shows rate dependence of both gamma-line shapes; it motivates
stabilizing rate, rather than providing a correction to apply to a
different detector or count-rate history. The 497 keV shape checks
electronics, not vacancy saturation. The 1976 temperature-uniformity
test also does not calibrate the changed 1978 thermometry. Neither paper
gives absolute free and trapped δ-Fe lineshapes, an absolute capture
rate, or the numerical windows needed to reproduce the spectra
reduction. Even a matched instrument would not make the Cu trapped
spectrum a δ-Fe calibration.
The [Campbell (1977) audit](Campbell1977-positron-lineshapes.md#what-transfers-to-fe-and-v)
explains the general window-selection method and the counting errors;
its worked spectra are from Ag.

## Copper temperature series

Figure 7 and §4.2, pp. 652–653 (PDF pp. 6–7), report \(Q(T)\) for
99.999% nominal Cu (purity basis not stated; FCC assignment for elemental
solid Cu) with the \(^{19}\mathrm{Ne}\) source. The sample was annealed
for 5 h at 950 K, etched, cycled between 290 and 1320 K, then etched
again and remeasured. The source reports no hysteresis within its
statistical errors. The figure does not identify the cycle or direction
of each marker. The 28 readable dots span about 290–1318 K and
\(Q=0.4124\)–0.4430. A plotted bar near 1121 K has a half-height of
about 0.0010 in \(Q\); the paper gives neither its confidence convention
nor uncertainties for every mark. No calibrated vacancy fraction is
reported.

The reported change in slope is \(T_t=883\pm10\) K. This is an onset in
the line shape, derived from the same series, not an equilibrium phase
boundary. The companion [Campbell–Schulte short paper](https://doi.org/10.1016/0375-9601%2876%2990257-7)
reports the identical threshold with the same technique; treat it as
shared evidence pending full figure/specimen comparison.
The comparison value of 875 K is attributed to internal-source Cu in
[MacKenzie–Lichtenberger, ref. 10](https://doi.org/10.1007/BF00900459).
The [1978 Fe/V paper's Table 1](Schulte1978-table-1.csv) instead lists
\(880\pm10\) K in its secondary compilation. Preserve the three
as-printed values and resolve the 1978 citation lineage before counting
any threshold as independent.

### Digitization

[Raw coordinates](Schulte1976-figures-6-7-pixels.csv) are zero based,
with \(x\) right and \(y\) down. Extract the 2250×3060 embedded bilevel
images using `pdfimages -f 5 -l 6 -png`. Crop bounds below are left,
top, right, bottom, with right and bottom exclusive.

| Series | Printed/PDF page | Crop bounds | Abscissa anchors | Ordinate anchors |
| --- | --- | --- | --- | --- |
| Fig. 6, 497 keV \(^{103}\mathrm{Ru}\) | 651 / 5 | (1271, 1882, 1991, 2632) | (124, 3500), (579, 5500) in counts/s | Left axis: (62, 0.510), (740, 0.450) |
| Fig. 6, 511 keV annihilation from \(^{68}\mathrm{Ge}\) source | 651 / 5 | Same | Same | Right axis: (287, 0.460), (738, 0.450) |
| Fig. 7, Cu | 652 / 6 | (1226, 2081, 2018, 2723) | (189, 473), (736, 1273) in K | (38, 0.450), (445, 0.420) |

For either axis with anchors \((p_1,u_1),(p_2,u_2)\), calculate
\(u=u_1+(p-p_1)(u_2-u_1)/(p_2-p_1)\); round to the nearest K or
count/s and 0.0001 in \(Q\), using exact ties-to-even. Intermediate ticks
check the scales. A few pixels of scatter or line overlap can move a
Cu point by several kelvin or a few \(10^{-4}\) in \(Q\); the rounding
is not measurement precision. Preserve identifiable dot centres left
to right. No points were sampled from the drawn solid or dashed curves,
nor inferred for a missing 497 keV mark near 5000 counts/s. The nine
Fig. 6 dots are kept at the raw-transcription level: the figure shows
an instrument response and does not specify a chemical specimen or a
material state for its 511 keV marks.

## Copper source comparison

[Table 1](Schulte1976-table-1.csv), §4.1, p. 652 (PDF p. 6), compares
the second moment \(M\) (variance in keV²) of the Doppler contribution
to the 511 keV peak. Instrument variance was subtracted using the
concurrent 477 keV \(^{7}\mathrm{Be}\) line. The 99.98% nominal Cu
hollow specimen and same-material disc were annealed for 10 h at
870 K; the measurement temperature is unreported. This is a
different experiment from Fig. 7. The internal \(^{64}\mathrm{Cu}\)
and \(^{19}\mathrm{Ne}\) values (2.615 and 2.62 keV²) differ by
0.005 keV², within the approximate ±0.01 keV² repeat-measurement
uncertainty quoted for the table. The \(^{22}\mathrm{Na}\) on Kapton
value (2.40 keV²) is appreciably lower, consistent with the authors'
source/surface interpretation; the \(^{68}\mathrm{Ge}\) on nickel foil
value is 2.64 keV². These comparisons cannot supply a Cu annihilation
window or an absolute vacancy concentration.

All three Cu records are disabled: lineshape, onset, and detector/source
comparisons are unsupported by stock ESPEI. `P: -1` marks unreported
pressure, and `T: -1` indexes the threshold output or Table 1 source
variants; neither is an evaluation condition.

## Citation and overlap audit

- [Cu](future-sources/Cu.md#thermal-vacancies): [10] is the earlier
  internal-source baseline/threshold comparison. [13](https://doi.org/10.1016/0029-554X%2874%2990625-9)
  and [14](https://doi.org/10.1007/BF00883650) explain source/backing
  effects and the high-temperature Ge–Ni source respectively. Section 2
  credits [10–11] for earlier work on In, Sn, Cd, Pb, Cu, Al, Ag, Au
  and Fe without mapping each series to its primary table/figure.
  Ref. [11] is a verified [Cd paper](https://doi.org/10.1007/BF00883646).
  Those earlier experiments remain leads; the 1976 paper provides no
  numerical series for them beyond the Cu tests.
- [Cd](future-sources/Cd.md): [Kim–Buyers, ref. 12](https://doi.org/10.1088/0305-4608/6/3/002)
  is an angular-correlation study of the pre-vacancy signal. It addresses
  the mechanism proposed in [11]; it is separate from their 1978 Fe paper.
- [Ag](future-sources/Ag.md) and [Ni](future-sources/Ni.md#thermal-vacancies):
  the submitted Ag paper [18] is consistent with the later
  [Ag/Ni article](https://doi.org/10.1088/0305-4608/7/10/002), but the
  submitted manuscript is unavailable for a one-to-one comparison.
  [Ref. 8] is a Ni meeting abstract (*Bull. Am. Phys. Soc.* **21**, 233,
  1976); the later [Lynn–Snead–Hurst lifetime series](https://doi.org/10.1088/0305-4608/10/8/012)
  is a useful separate published lead, with overlap with [8] unresolved.
  The [1978 Cu/Ag/Ni conference article](https://doi.org/10.1016/0022-3115%2878%2990290-8)
  may reuse the same Doppler series; compare figures and specimens.
- [Ti](future-sources/Ti.md), [Zr](future-sources/Zr.md) and
  [Ti–Zr](future-sources/Ti-Zr.md): the in-press [9] resolves to
  [Hood–Schultz–Carpenter](https://doi.org/10.1103/PhysRevB.14.1503);
  the printed “Schulz” differs from the published “Schultz.”
- [Mo](future-sources/Mo.md): the “Jülich 1948” citation [6] matches
  Chekhovskoy–Petrov's contribution in the [September 1968 preprint](https://juser.fz-juelich.de/record/877565/files/J%C3%BCl_Conf_0002_Vol%20I.pdf)
  (title verified in the contents). Recover its reduction and crosswalk
  the [1971 enthalpy paper](https://www.osti.gov/biblio/4093929).
  Ref. [7] is the [Suezawa–Kimura conference quench study](https://www.osti.gov/biblio/4577911),
  in the 1972 proceedings [4]. Compare its estimate with the
  [1973 surface-loss correction](https://doi.org/10.1080/14786437308220991);
  do not count the corrected estimate as a second quench series.
  The quoted spread in §1 is a secondary summary with no common
  analysis or state that would justify a new numerical target.
- [West, ref. 1](https://doi.org/10.1080/00018737300101299),
  [Seeger, ref. 2](https://doi.org/10.1088/0305-4608/3/2/003),
  and [Seeger, ref. 5] (*Crystal Lattice Defects* **4**, 221, 1973)
  are reviews/secondary guides, covering trapping or methods for
  separating equilibrium vacancies from other contributions. Ref. [2]
  is distinct from [5] and also covers the Al comparison in §1.
  [Goland, ref. 3](https://doi.org/10.2172/4668152) reviews dislocation
  as well as vacancy responses; useful for separating specimen history
  from equilibrium trapping. Refs. [15–17] identify suppliers, not data.
  V, Nb, Ti, and Mo plans and the other mentions of prospective studies
  do not report additional measurements.
