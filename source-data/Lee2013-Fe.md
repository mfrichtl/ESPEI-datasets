# Lee, Jeon & Kang (2013) — liquid Fe in electrostatic levitation

[Crystal Growth & Design 13, 1786–1792](https://doi.org/10.1021/cg4001889),
`Lee2013JeonRef17`, published 20 February 2013. Supplied seven-page PDF
SHA-256 `1c7d5ae4f6f96b282d9ad89aa335c258efc0b05e6ae727529eea83295e065c4e`.
[Transcription](Lee2013-Fe.csv); 52 `*Lee2013ESL*.json` files in
[Fe/evaluated](../datasets/1-unary/Fe/evaluated/). All disabled: kinetic
and radiative observables, dependent reductions, averages and comparisons.
No direct CPM, equilibrium endpoints or separable volume series for fitting.

## What was measured

§2 p. 1787 (PDF 2): 30–40 mg 99.95% Fe, arc melted on water-cooled Cu
in 99.9999% Ar. KRISS ESL, typically 10⁻⁷ Torr (101325/760 Pa per Torr),
CO₂ laser heating, radiative cooling. Pyrometry every 6 ms at 0.9, 1.55
and 1.6 µm. Normal spectral setting about 0.26 for InGaAs from melting
with viewport correction; distinct from hemispherical emissivity.
UV silhouette imaging above 100 frames/s, sixth-order Legendre volume.
Pressure in comparison records is an index, not the original conditions.
LIQUID Fe labels the specimen for cooling and liquid–δ interface records,
not a native two-phase property. BCC_A2 covers both α and δ, FCC_A1 γ.

- Figs. 2–3 p. 1788 (PDF 3): retain printed heating inflections and
  second-cycle cooling events rather than resampling the overview.
  Recalescence to δ even inside the γ field is the authors' interpretation.
  Above 180 K undercooling the δ→γ jump can disappear. Fig. 7 p. 1790
  (PDF 5) is cycle three: 1090–1045 °C slope change around 1060 °C;
  retain 833 °C label and approximate 830 °C prose separately.
- Fig. 4 p. 1789 (PDF 4): x is **absolute °C**, despite ΔT in the
  caption. Eight circles, including three touching near 1485 °C. Lowest
  reads ~1339 °C (~199 K below 1538 °C), inconsistent with the stated
  maximum 193 K and Table 1's 0.11 reduced undercooling. Do not shift
  the plot to force agreement. The zero-time intercept 1181 °C gives
  **357 K by extrapolation**, well beyond the observed arrests. Neither
  complete crystallization nor homogeneous nucleation was observed there.
- Fig. 5 same page: 18 open circles are the Eq. 7 radiative reduction
  Cp/εT in J/(mol Fe K), not Cp. Published undercooled line is
  143.8 − 0.1358(T−1811), T in K. Preserve 1811 K in regressions and
  1538 °C → 1811.15 K for thermal events. CRC [31] 16100 J/mol divided
  by 357 K gives 45.10 J/(mol K), an interval estimate assigned at melting
  (45.1 ± 3). Dividing by 143.8 gives ~0.314. The reference to Eq. 1
  in §4.3 is suspect: that equation describes nucleation.
  Published Cp lines have intercept 45.1 and slopes −0.0426 (constant
  0.314, solid) and −0.033 (varying to 0.304, dashed); the latter is a
  sensitivity with ~10 K temperature effect. Do not extrapolate these
  lines into the stable region. Caption assigns constant to open, varying
  to closed. At ~1376 °C, 169.2 × 0.314 ≈ 53.1 matches the **closed**
  ~53.2 rather than open ~51.6. Retain by fill, not inferred calibration.
  No independent evidence here for an excitation mechanism.
- Fig. 6 p. 1790: measured cooling and Eq. 8 constant-Cp, constant-εT
  calculation. Divergence constrains the ratio, not which factor changes.
  Fig. 7: dense overlapping red circles cannot be reliably enumerated;
  sample the authors' black averages separately within labeled fields,
  skipping transition regions. Do not weight by sampling density. At
  melting retain **7.02 ± 0.3** g/cm³ as printed. No uncertainty type
  assumed. Recover individual cycles before using as additional VM.
- [Jeon 2016](Jeon2016.md) cites Lee [17], same apparatus, purity and
  CRC heat, but different spectral setting (0.25), reported maximum
  for the illustrated Fe run (182 K), limit (350 K), ratio grid and
  density at melting (6.98 ± 0.02). No run identifiers establish
  independence or duplication. Keep together for source holdouts and
  never count ratio, inferred Cp, emissivity and cooling as independent.
  [Barth](Barth1993-undercooled-Fe-Ni.md) shares the CRC scale, not the
  ESL arrests. Lee's 42.58 quotation does not replace Barth's 47 ± 1
  drop regression or 44 ± 2 interval estimate.

## Tables 1–2 (p. 1790, PDF 5)

Classical homogeneous nucleation, Eqs. 1–6, liquid/δ BCC, not bulk Gibbs
data. Columns follow driving forces 3/4/5. Shared viscosity from [36],
log10(η in mPa s) = −0.7209 + 2694.95/T (K), CRC fusion and inferred Cp.
Superscripts 31 and 36 are citations. At 193 and 357 K undercooling,
printed σ triples average 0.15467 and 0.21933 J/m²; preserve reported
0.156 and 0.220 separately. Table r* is radius by §3; p. 1791 calls
1.15 nm a diameter. Keep table convention, flag conflict. Table 2
repeats 0.220; other entries follow printed citation order, 298.15 K
index only. No common T, crystal orientation or method inferred.

## Replay

`pdfimages -png` original objects 004–007 (Figs. 4–7). Manual centers
in pixels from upper left. Linear interpolation/extrapolation using
these tick pairs; x in °C except seconds for Fig. 6:

|Figure|x pixels → values|y pixels → values|Selection|
|---|---|---|---|
|4|124,849 → 1150,1500|567,12 → 0,3.2 s|8 arrests, not red line|
|5|129,850 → 1350,1650|551,12 → 0,200|18 ratio markers|
|5i|211,695 → 1350,1650|507,184 → 30,70|18 closed, 11 discernible open, Sugie plus/star; skip clipped/merged|
|6|174,714 → 0,3|417,22 → 1350,1550 °C|46 circle centers and 12 blue line samples|
|7|216,880 → 800,1800|510,58 → 6.8,7.6 g/cm³|black line at ~10–20 px spacing, readable lower comparison markers only|

Abscissae rounded to 0.1 °C or 0.001 s, ordinates to 0.01 s, 0.1
caloric units or °C, 0.001 g/cm³. Allow several pixels for thickness
and overlap; these digits are not uncertainty estimates. No pairing
across panels. Fig. 7 [38] is a Fe–Mn paper; only the apparent Fe
comparison is archived, not assigned a new alloy composition.

## Citation audit (pp. 1791–1792)

New Crossref entries use `FirstauthorYearLeeRefN`. [1–3,6–7] interface
theory; [4–5,12] Turnbull, Spaepen and Kelton chapters require edition
checks. [8–11] simulations (including non-Fe examples), [13] Vinet
compilation, [14] Klein Zr metadata retrieval incomplete. [15–16]
Jeon refs 19–20, [17–18] quasicrystal analogues. [19–22] levitation
methods, [23] Jeon ref 21. [24–26] driving forces (Eq. 5 prints Sigh
for Singh). [27] Smithells 8th ed. phase values, [28] Jeon ref 25.
[29] `Barth_1993_Measure-enthalp-specifi`, [30] [Wille](Wille2002-Fe.md)
(Lee's 306 K is a requotation of the heat-balance slope, not a second arrest series),
[31] `Weast1984CRC64` original basis unresolved. [32] Wilthan;
[33] `Sugie2011JeonRef40` (also indexed 10.1143/JJAP.50.11RD04).
[34–35] conceptual only; Bernal metadata starts p. 27 vs printed 37.
[36] `Assael2006AlFe`, [37] Drotning original unavailable, [38] Fe–Mn.
[39–42] dependent comparisons, [43] scattering, not calorimetry.
See [Fe checklist](future-sources/Fe.md). [MP 2026.09.28](MaterialsProject.md)
solid references do not cover these ESL cycles (BCC phonons missing,
FCC elasticity failed); [COST 507](COST507-1998.md) unary descriptions
are assessments, not observations.
