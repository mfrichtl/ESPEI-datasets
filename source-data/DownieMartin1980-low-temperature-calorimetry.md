# Downie and Martin (1980): low-temperature calorimetry

D. B. Downie and J. F. Martin, *J. Chem. Thermodynamics* **12**(8), 779–786,
[DOI 10.1016/0021-9614(80)90176-7](https://doi.org/10.1016/0021-9614(80)90176-7).
The supplied eight-page PDF has SHA-256
`a1673c852e3fe3f52e16665220767ac47fe14d7ca9091d9abc2402afec2ae038`.
Printed page = PDF page + 778. Both tables were transcribed from the rendered
page, in order down each column group from left to right.

## Specimen, method and conditions

The FCC Al specimen was about 100 g of soft, 5 mm diameter Johnson Matthey
“Specpure” rods, with reported metallic impurity mass fraction below
\(2.7\times10^{-5}\). The authors sealed the charged cell under about 4 kPa He
for thermal equilibration. The external cryostat vacuum was about
\(10^{-4}\) Pa; neither number is a rowwise specimen pressure. `P: 101325`
is a nominal pressure for the low-pressure solid records. No pressure
correction was applied. See pp. 780–782 (PDF pp. 2–4).

The calorimeter used a Rh–Fe resistance thermometer calibrated against
germanium and platinum thermometers on IPTS-68. The authors estimate
±0.015 K absolute temperature accuracy and ±0.0015 K accuracy in
temperature increments. Typical heating steps were about 5 K above 50 K
and 10% of the absolute temperature below 50 K. Pulse endpoints and
individual uncertainty estimates are absent. Table 1 reports the authors'
corrected experimental \(C_p\) from filled- and empty-container measurements;
the publication describes screening obviously incorrect points before
smoothing. The archive uses the printed temperatures and corrected point
values without inventing pulse intervals or converting to ITS-90.

## FCC Al records

- **[Table 1](DownieMartin1980-table-1.csv), p. 784 (PDF p. 6):** 68 enabled
  `CPM` observations, 7.152–294.155 K, in J/(mol Al·K) with no rescaling.
  The ordered `FCC_A1` configuration is `AL:VA` on 1:1 sites: the second
  sublattice is empty, so there is one mole of Al per mole of this
  endmember formula. Use the validated `CPM` file directly in libreCalphad
  at the printed temperatures. The ESPEI thermochemical filter excludes
  sub-298.15 K data, so ESPEI fit selection is not a Cp coverage check.
- **[Table 2](DownieMartin1980-table-2.csv), same page:** 36 rows from 5 to
  300 K, stored as three disabled series: smoothed \(C_p\), standard
  molar \(S^\circ(T)\), and \([H^\circ(T)-H^\circ(0)]/T\), all on the
  printed J/(mol Al·K) basis. The authors smoothed with polynomials and
  graphically, then integrated by Simpson's one-third rule. These
  functions share Table 1 and supply no independent calorimetry or
  affine reference constraint.
- **Low-temperature regression, p. 783 (PDF p. 5):** for the seven
  measurements below 15 K, \(C_p=\gamma T+\beta T^3\), with fitted
  \(\gamma=1.299\times10^{-3}\) J/(mol Al·K²) and
  \(\beta=2.208\times10^{-5}\) J/(mol Al·K⁴). \(T\) is in kelvin and
  \(C_p\) is in J/(mol Al·K). The paper reports an RMS residual of
  0.001 J/(mol Al·K). The coefficients are archived with the disabled
  smoothed \(C_p\) record. The source reports fourth- and sixth-order
  fits at 15–60 and 60–300 K, respectively, with RMS residual
  0.05 J/(mol Al·K); their coefficients are not printed. No regression
  was rerun, and the source does not state weights. The authors say
  their data do not extend low enough to determine the electronic
  coefficient accurately.
- **Entropy at 298.15 K:** Table 2 gives **28.24**, but the discussion
  on p. 786 (PDF p. 8) gives **28.4 ± 0.1** J/(mol Al·K); the table's
  300 K entry is 28.38. Keep both 298.15 K values as printed in disabled
  records. The reason for the discrepancy is unresolved. The Hultgren
  value cited alongside the prose result is an evaluation, not a new
  measurement.

## Calibration figures and overlap

Digitized only the assignable Downie–Martin markers in the
[pixel transcription](DownieMartin1980-figure-markers.csv). The Cu specimen
was about 100 g of 5 mm Johnson Matthey “Specpure” rods with metallic
impurity mass fraction below \(1.0\times10^{-5}\), cold-worked to the
equivalent of half-hard. The corundum was about 70 g of the NBS Calorimetry
Conference sample. Both used the same nominal He sealing procedure as Al.

| Figure | Retained markers | Printed deviation, in J/(mol·K) |
|---|---:|---|
| 1, p. 782 / PDF p. 4 | 24 filled circles | \(C_p(\mathrm{ref.\ 15})-C_p(\mathrm{this\ work,\ smoothed})\), per mol \(\alpha\)-Al₂O₃ formula. Ref. 15 supplies the IPTS-68 comparison based on the data of ref. 14. |
| 2, p. 783 / PDF p. 5 | 30 open circles | \(C_p(\mathrm{ref.\ 17})-C_p(\mathrm{this\ work,\ smoothed})\), per mol Cu. Caption specifies correction to IPTS-68 above 90 K. |
| 3, p. 785 / PDF p. 7 | 25 Cu open circles, 24 Al filled triangles | \(C_p(\mathrm{this\ work})-C_p(\mathrm{ref.\ 18})\), per mol Cu or Al, respectively. |

The authors' Cu markers in Figures 2 and 3 share the same Cu calorimetry;
Figure 3's Al comparison shares the Al work in Table 1. In Figure 3,
overlapping Cu and Al symbols near 30, 120, 130 and 280 K were omitted.
Dashed percent-deviation guides were excluded. Figure 2's crosses
(ref. 19), squares (ref. 20), and triangles (ref. 18) are literature replots;
the primary sources are listed below. The paper provides no separate Cu
or alumina table of absolute experimental \(C_p\). All four deviation
records are disabled, and the per-formula corundum residuals were neither
converted to a per-atom basis nor used to reconstruct \(C_p\).

The CSV coordinates are marker centers relative to the top-left of each
crop from `pdftoppm -f 3 -l 8 -r 175 -png`. Centers were checked against
symbol shapes in the rendered crops. Axes are linear; interpolate
independently along each direction between the following ticks. The
reported temperatures (nearest K) and deviations (nearest 0.001 in
printed units) are digitizer precision, not metrological uncertainty.

| Figure | Crop `(left, top, right, bottom)` in page pixels | `x` at 0 and 300 K | `y` at zero and at labeled deviation |
|---|---|---|---|
| 1 | `(365,1075,900,1422)` | 0, 516.5 | 174.5, 36 at +0.2 |
| 2 | `(344,393,914,830)` | 0, 518.5 | 175, 347.5 at −0.1 |
| 3 | `(361,743,898,1060)` | 0, 519 | 103.5, 243 at −0.2 |

No Downie–Martin record or duplicate of the new observations was found
in the Al, Cu or Al–O datasets. Cu's Eucken records are separate
experiments; the Wagman and alumina blank records are different scopes.
Gabriel's compilation cites Downie–Martin; any matching rows from that
workbook should cross-reference Table 1 rather than be added again.

## Citation audit

- **[8]** Reuse `IUPAC1974ReferenceMaterials` for the reference-material
  recommendations. **[14]** `FurukawaEtAl1956Alumina` is the primary NBS
  \(\alpha\)-Al₂O₃ source; **[15]** `DitmarsDouglas1971Alumina` reports
  additional drop measurements and the assessment used in Figure 1.
  Trace which values reuse ref. 14 before combining any of these.
- **[17]** `FurukawaSabaReilly1968CuAgAu` is the evaluation used in
  Figure 2 and a guide to primary Cu, Ag and Au calorimetry. **[18]**
  `GiauqueMeads1941AlCu`, **[19]** `Martin1960Cu`, and **[20]**
  `RobieEtAl1976Cu` are primary leads behind the Cu replots or Al/Cu
  comparisons. The current paper does not establish their absolute values.
- **[21]** `Berg1968Al` is an independent low-temperature primary
  lead. The title gives 2.7–20 K, whereas the Downie–Martin discussion
  says 1–22 K; check the original observed range. **[22]**
  `Leadbetter1968Calorimetry` starts at p. 1481, not the cited p. 1486.
  Recover the original Al, alumina and Pb observations separately from
  the smoothing and [Part II analysis](https://doi.org/10.1088/0022-3719/1/6/305).
  **[23]** is the 1970 Hultgren–Orr–Kelley supplement as cited; verify
  the edition before treating it as interchangeable with the older
  compilation or the 1973 revision.
- **[9]** `MartinDownie1980AlCu` identifies the companion paper printed
  as “12, 000” in the bibliography. References **[2,6]** are the Hair–
  Downie and Seshadri–Downie Al–Cu papers; the latter also appears in
  Lu's unary-volume lineage. Other introductory leads are
  Blair–Downie **[1]** (Ag–Zn, Cu–Zn), Arslan et al. **[3]** (Co–Fe),
  Connell–Downie **[4]** (Al–Zn), Alderdice et al. **[5]** (Au–Zn),
  and Crombie–Downie **[7]** (binary entropy reanalysis; verify full
  system coverage).

See the [Al](future-sources/Al.md#primary-calorimetry-and-melting),
[Cu](future-sources/Cu.md), [Al–O](future-sources/Al-O.md), and
[Al–Cu](future-sources/Al-Cu.md) checklists for remaining source work.
