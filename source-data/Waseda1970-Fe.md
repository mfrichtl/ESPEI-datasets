# Waseda & Suzuki (1970) — neutron diffraction of liquid Fe

[Journal article](https://doi.org/10.1002/pssb.19700390235), phys. stat. sol. 39,
669–678, PDF 1–10. Title, authors and pages checked against Crossref. Supplied scan
SHA-256 `775a06084b339d37c6e9c86d4600b5e1aa9f3aba8f22e91fee240751d0fee92f`.
[Transcription](Waseda1970-Fe.csv) joins by filename and one-based row to
`datasets/1-unary/Fe/evaluated/*Waseda1970*.json`. 24 disabled records, 25 scalar
entries and 252 graphical samples. No independent neutron likelihood; the fitted
correction, transformations, summary statistics and comparisons must not be stacked.

## One pattern, several reductions

- pp. 669–670 (PDF 1–2): 99.8% electrochemical iron, electron-beam degassed
  at 2 × 10⁻⁶ Torr; 110 mm melt in alumina, tungsten furnace, chamber 10⁻⁵ Torr
  (multiply by 101325/760 for Pa, not a hydrostatic pressure measurement).
  Optical pyrometry and furnace thermocouple, 1620 ± 10 °C = 1893.15 ± 10 K for
  >50 h. Nominal unary. Cu(111), 1.01 Å neutrons, 2θ 8–90° in 1° steps.
- pp. 670–673 (PDF 2–5): use the authors' stated usable K interval about
  1.50–9.0 Å⁻¹, not every nominal angle. Low K extrapolated with Eq. 3 and
  sound-based χT from [23] (14.3 × 10⁻¹³ cm²/dyn = 1.43 × 10⁻¹¹ Pa⁻¹);
  extension to 12 Å⁻¹ by [24] is not observed. Empty cell, absorption,
  multiple and incoherent scattering corrections plus a magnetic background.
  Free-atom 3d⁶4s² and α-Fe form factors [21,22] substitute for liquid values.
- Figs. 1–3, 6 and Table 2: random local orientations assumed. α is the fraction
  of background attributed to paramagnetic scattering, not the fraction of
  magnetic atoms. α = 0.22 was chosen to minimize unphysical short-range
  ripples in g(r). Eq. 2 scales with S(S+1) and squared magnetic form factor.
  Reported S = 0.6 and 1.2 μB are consistent with 2S, not a Curie–Weiss
  effective moment. No uncertainty on the moment or unique liquid form factor.
  The paper does not give enough absolute intensity information to redetermine S.
  This is not a measurement of a state population, excitation gap or Cp.
- Table 1 p. 674 (PDF 6), pp. 675–677: structure peaks 2.97, 5.48, 7.95 Å⁻¹;
  radial peaks 2.58, 5.07 Å, no third given. Coordination A/B/C = 9.0/9.5/10.3
  by extrapolation, first minimum, smoothed first minimum. Table 2 repeats B;
  authors favor the range, not three specimens or statistical error bars.
  The radial function is 4πr²ρ₀g(r), not g(r): its first peak read from Fig. 5
  is about 2.58 Å vs 2.51 Å for g(r). Weighting the Fig. 4b samples by r²
  gives a first maximum near 2.57 Å. Use the table for peak positions.
- Eq. 11 p. 675 and Fig. 6 p. 676: initial slope of G(r) = 4πrρ₀[g(r)−1]
  gives 0.0740 atoms/Å³. VM = N_A × 10⁻³⁰/0.0740 = 8.138 × 10⁻⁶ m³/mol Fe.
  Held because Eq. 5 already uses density to normalize a(K); which input or
  iteration was used is unclear. Verify normalization independently before
  considering VM in a volume fit. Lucas [7] 0.0744 is a cited comparison only.
- Table 2 (PDF 8): separate α/δ under BCC_A2 and γ under FCC_A1. The δ neutron
  dash is missing, not zero. γ 0.5–0.8 is one interval from an alloy citation.
  Liquid susceptibility 4.4 μB is attributed to [6], not measured here. Band
  contributions are the authors' interpretation. Secondary rows use T=P=0
  only as missing-state indices. The [Ni](future-sources/Ni.md) null detection
  at 1500 °C from [15] has no numerical threshold; do not assign zero moment.

## Graphical extraction

Manual centers of resolved dots, crosses, and selected strokes/extrema in
1040 × 1520 page renders (160 dpi, upper left origin, x right, y down).
CSV contains raw pixels. Linear coordinates (x−x₀)/sx and (y₀−y)/sy:

| Figure | PDF | x₀ | sx | y₀ | sy | series |
|---|---:|---:|---:|---:|---:|---|
| 1 | 3 | 457 | 45 | 1353 | 1 | empty-cell corrected intensity; unnumbered y, pixels only |
| 2 | 4 | 188 | 75.5 | 667 | 189.5 | a(K) correction trials |
| 3 | 4 | 165 | 73.3 | 1262 | 184 | g(r) trials including negative ripples |
| 4a | 6 | 205 | 30.7 | 353.5 | 77 | dots and solid inverse transform separately |
| 4b | 6 | 205 | 30.7 | 583.5 | 76.5 | final g(r) |
| 5 | 6 | 603 | 27.1 | 642.5 | 6.88 | main liquid radial function |
| 6 | 8 | 173.5 | 127 | 283.5 | 126 | G(r), not slope guide |

K in Å⁻¹ for 1, 2, 4a; otherwise r in Å. In 2, 3, 6 solid/dash-dot/dashed/cross
correspond to 0/0.09/0.22/0.44. Fig. 1 also illustrates background alternatives
0.66 and 0.86. Skip unresolved overlaps, repeated inset, solid neighbor guides
and uncalibrated background curves. No interpolation across omissions. Allow for
scan skew and marker width; decimal precision records calibration, not accuracy.

## Bibliography (pp. 677–678)

Reuse `Waseda1970`. Citation metadata, not primary verification:

- [1–4] Regel/Mokrovsky year–volume uncertain; `Powell1953LiquidFe` R.W. vs
  printed P.W.; Nakagawa 11, 853 points to [855–863](Kohlhaas1965.md#citation-audit)
  (`Nakagawa1957FeNi` is a separate
  lead); Vertman & Samarin 200, 95 unresolved. [5–8] `Kohlhaas1965Susceptibility`,
  `Urbain1967`, Lucas 250, 1850 (method disputed), `Kirshenbaum1962Fe`.
- [9–15] Samarin/Vertman 155, 323 author discrepancy vs Saitō;
  `FrohbergWeber1964Density`, `ShiraishiWard1964` (reversed in print),
  `SaitoSakuma1967`, Lucas 256, 3760 year uncertain, `FrohbergWeber1964Viscosity`,
  `Waseda1970Ni` (four-author match to forthcoming citation).
- [16–20] Bond International Tables II and Enderby chapter p. 611 are method
  sources pending section verification; `BlechAverbach1965`, `ZernikePrins1927`;
  Debye–Menke journal/volume unresolved. [21–25] `FreemanWatson1961`, Nathans
  et al. supplement and Filippov et al. sound source pending originals,
  `Kaplow1965`, `Furukawa1963Sn`.
- [26–28] `Stoner1947` (printed 1948); `ShullWilkinson1955` matches printed
  p. 304 with reversed authors, not publisher reference link p. 889 on
  superconductivity; `Nathans1964`. See [Fe checklist](future-sources/Fe.md).
