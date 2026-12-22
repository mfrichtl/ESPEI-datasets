# Beutl, Pottlacher & Jäger (1994): liquid Fe

[International Journal of Thermophysics 15(6), 1323–1331](https://doi.org/10.1007/BF01458840),
`Beutl1994Fe`. Crossref title and pagination checked. Inspected supplied
PDF pages 1–9, SHA-256
`999b64f751b6b721c9e47a3bd0c26813f70cdf0145ba65a83fd858a9cf5d1c82`.
The 15 `datasets/1-unary/Fe/evaluated/*-Beutl1994.json` records are
disabled archival comparisons. P=0 is an index placeholder, never vacuum;
ordinal T fields are marked. No new stock ESPEI targets.

## Measurement and overlap

Pages 1323–24 (PDF 1–2): Goodfellow 99.99+ wire, approximately 40 mm
long, diameters 0.5 and 0.25 mm, two discharge circuits, heating rates
10⁸ and 10⁹ K/s. Water, static pressures from atmospheric to 3800 bar
across experiments, nearly isobaric within an experiment. Only Eq. 3
explicitly specifies 2000 bar; Eq. 4 is its paired volume correction.
No pressure assignment per thermal row or complete pyrometer calibration
is supplied. The authors cite [6] for 1808 K. Their earlier work [2]
used a different circuit and could not resolve melting; they attribute
high apparent volumes to the 1-bar expansion measurements. Do not pool.

* [Table I](Beutl1994-table-I.csv), p. 1327 (PDF 5): retain the authors'
  Hs, Hl and fusion heat separately. 1.306 − 1.040 = 0.266 MJ/kg versus
  printed 0.265 ±5%; do not replace the latter. At 55.845 g/mol this
  gives 14.799 ±0.740 kJ/mol Fe. Their corrected resistivities repeat
  Table II. Other rows are quotes, not new measurements.
* [Table II](Beutl1994-table-II.csv), p. 1328 (PDF 6): map s (beginning
  of melting, δ) to BCC_A2 and l (end) to LIQUID at 1808 K. Preserve
  both, the rounded H levels and missing cells. No H zero specified.
  Ten hotter rows reproduce Eq. 1 to within 0.00042 MJ/kg. Treat
  as a correlated tabulation, not ten independent tests of curvature.
  Eq. 1 slope 825.16 J/(kg K) over 1808 < T < 5000 K is consistent with
  reported 825 ±7%, i.e. 46.072 ±3.225 J/(mol K). This is a single
  slope, not evidence of pointwise constancy or a one-bar determination.
* Eqs. 2–4 (pp. 1325, 1327; PDF 3,5) have open H limits 1.3–2.2 MJ/kg.
  Retain the printed 2.25 row without extending those limits. Density
  captures expansion; no standalone volume or expansivity series. Raw
  and corrected resistivity are linked. Section 4 (PDF 8–9) estimates
  ±3% H, density and raw resistivity, ±6% corrected resistivity,
  ±3% T near melting rising to ~±12% at the critical point. No invented
  intermediate uncertainties. Figs. 1–3 show regressions, [Hixson](Hixson1990.md)
  circles and Drotning triangles, including H converted with Beutl Cp.
  Do not count the overlays as additional measurements.

## Vapor and critical estimates

[Open-square centers](Beutl1994-onsets.csv), p. 1329 (PDF 7), rendered
with `pdftoppm -f 7 -l 7 -singlefile -scale-to-x 1920 -scale-to-y 2880 -png`.
Upper-left pixel origin, allow ~2 px. Fig. 5 linear x=664–1372 at
0–12000 K and y=2214–1509 at 0–20000 bar. Read four open squares
left to right, round to 10 K/bar for storage; retain two distinguishable
horizontal bars as pixels. Fig. 4 checks the same points at x=642–1347
for 0–10000 K and y=1125–422 for log10(p/bar) from −6 to 4. Do not
average or clip the approximately 3830 bar readout to the 3800 bar
apparatus description. The authors interpret pulse temperature maxima
as boiling, possibly through surface distortion at the spinodal. These
are not verified equilibrium pressures. No GAS–LIQUID ZPF assignment.

Eqs. 7–8 combine these indicators with Hultgren [3] (circles), using
constant gas-minus-liquid Cp difference, ideal vapor and negligible
liquid volume. Reported mean square error 0.056 and pressure error ±14%.
The log coefficient is not an independent calorimetric constraint.
Eq. 9 uses a Likalter estimate and 7.87 eV ionization input. [Table III](Beutl1994-table-III.csv)
(p. 1330, PDF 8) gives the graphical intersection, 9250 K ±12% and
8750 bar ±14%, not a measured critical point. The caption's [14]/[16]
symbols appear reversed relative to Table III coordinates. Use the table
for attribution, not the symbols. Secondary rows remain leads only.

## Citation audit

[1] `Hess1994LiquidCo` ([Co](future-sources/Co.md)); [2] earlier Graz
series; [3] `Hultgren1973`; [4] Seydel et al. **1979**, distinct from
the 1977 article; [5] `Hixson1990FeNi`; [6] `CezairliyanMcClure1975IronRadiance`;
[7] `Jaeger1992Ta` ([Ta](future-sources/Ta.md)); [8] CCD thesis;
[9] `Kaschnitz1993Au` ([Au](future-sources/Au.md)); [10] Drotning.
[11–13] method and theory references, [14–17] critical comparisons
including `Hornung1975Coexistence` and `YoungAlder1971Critical`.
See [Fe leads](future-sources/Fe.md). No original non-Fe series in this
paper. MP 2026.09.28 mp-13 static elasticity, absent BCC phonons and
failed FCC elasticity do not constrain these liquid measurements.
Printed July 1998 COST 507 and the separate 1999 TDB are not observations.
