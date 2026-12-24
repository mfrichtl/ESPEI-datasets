# Kohlhaas (1965) — high-temperature magnetic susceptibility

[Archiv für das Eisenhüttenwesen 36, 437–448](https://doi.org/10.1002/srin.196504100),
June 1965, `Kohlhaas1965Susceptibility`. Title and pages match Crossref.
Supplied PDF SHA-256 `83e96211b392243787a23eb9ebb35397899e4f266e52fae5c3d106350fad0541`.
Printed page = PDF page + 436. [Transcription](Kohlhaas1965.csv) joins on basename
and 1-based row to `datasets/*/*/evaluated/*-Kohlhaas1965-*.json` (96 files,
410 entries including 289 graphical samples). All disabled: magnetic and assay
outputs have no fitting path here; secondary results, kinetic features and
apparatus/transition markers are comparisons. No measured Cp or independent
coexistence endpoints. No optimization or correction of reported results.

## Fe: what the readings establish

Tafel 2, p. 442 (PDF 6), specimen 4. Small **lowered** 5s in the value column
are final decimal digits (e.g. 23,9₅ = 23.95); raised 1) and 2) in the
**temperature** column are notes. Original typography transcribed in `source.printed`.
900 and 920 °C are cooling γ; the other 15 regular rows have no branch note.
1390 °C is still γ per p. 445; 1420–1530 °C is δ. Units below are 10⁻⁶ cm³/g cgs.

Compare `FE-MASS_SUSCEPTIBILITY-LIQUID-Kohlhaas1965-table2-liquid.json` with
[Urbain](Urbain1967.md) `FE-{SUSCEPTIBILITY_MOMENT,PARAMAGNETIC_CURIE_TEMPERATURE}-LIQUID-Urbain1967-table2.json`.
The conventional approximate cgs Curie–Weiss reduction (Eqs. 7–7a, p. 444)
uses the numerical moment in μB, Fe mass 55.845 g/mol, temperature and intercept
on the same scale, no background. Percent differences relative to the fixed line:

$$
10^6\chi_{\rm mass}=\frac{10^6\mu_{\rm eff}^2}{8(55.845)(t-\theta_p)},\qquad
D=100\left(\frac{\chi_{\rm Kohlhaas}}{\chi_{\rm line}}-1\right).
$$

|t (°C)|Kohlhaas|Urbain (4.38, −127 °C)|D (%)|
|---:|---:|---:|---:|
|1600|24.70|24.865|−0.66|
|1700|23.95|23.504|+1.90|
|1800|23.30|22.284|+4.56|

1800 °C is beyond Urbain's plotted markers; one unplotted series reportedly
ran higher at 1750–1800 °C. Kohlhaas also rejects a sudden change near
1665 °C, citing Ferrier–Olette's enthalpies [27] against the heat effect
claimed by [14] around 1650 °C. Smoothness does not establish a common slope.
The ordinate changes by −1.40 vs −2.58 over 200 K. This comparison does not
determine local moments, magnetic entropy, state populations or magnetic Cp.

Bild 4 p. 442 explicitly traces slow cooling (2–3 °C/min) into undercooled
liquid. The last five sub-melting readouts in `FE-MASS_SUSCEPTIBILITY-LIQUID-Kohlhaas1965-fig4-cooling.json`
(about 1503 to 1329 °C) lie about 4–5% below the extrapolated line. Stroke
samples, not additional independent determinations. The **1325 °C, 38.25**
entry is the subsequent peak from heat release: the sample warms during
freezing, interpreted as liquid → δ → γ. Do not use it as a liquid point,
melting temperature, hypercooling limit or heat of fusion. The dashed δ path
and 60–80 K of δ undercooling on p. 443 describe a different event.

**Unit conflict:** p. 444 (PDF 8), left column bottom through right column top,
prints 850 ± 5 °C and 3.71 μB for δ. Using both as printed gives 54.05 at
1420 °C vs 36.9 measured; interpreting 850 as Kelvin gives 36.54, but at
1530 °C still gives 32.32 vs 31.5. Eq. 7 uses absolute T and the paper notes
curvature. Retain both printed parameters, not a corrected intercept or a
new fit. See `FE-{PARAMAGNETIC_CURIE_TEMPERATURE,SUSCEPTIBILITY_MOMENT}-BCC_A2-Kohlhaas1965-delta.json`
and `FE-MASS_SUSCEPTIBILITY-BCC_A2-Kohlhaas1965-table2-delta.json`. Arajs–Miller's
3.31 is a separate Fe–Si extrapolation. The paper does not report a liquid fit.

## Apparatus, assays and dependence

Figs. 1–3, pp. 437–441 (PDF 1–5): magnetic force balance, continuous relative
recording (Eq. 6, blank subtracted, force per mass relative to standard),
argon discussed, protective gas overpressure about 100 Torr recommended against
evaporation. No precise per-run absolute P; 101325 Pa is an index. The quoted
0.03 Torr at 1500 °C is Fe vapour pressure [13], not chamber P. Field maximum
2000–8000 Oe, higher possible for Mn; not the field of each scan. About 300 mg
Fe, blank 1–5% of γ signal, relative accuracy described as better than ±1% vs
standard. At 3 °C/min γ/δ onset reproducible within ±3 °C. Neither this nor
calibration accuracy supplies independent error bars on all points. Fe 1 at
1040 °C: 26.4 ±1.3% at 2920 Oe calibrates all Fe; 26.6 via Mohr's salt
(30.4 at 25 °C vs literature 31.0 at room T and 31.49 at 27 °C, same scale).

Tafel 1 p. 442 (PDF 6) is specimen metadata (`KH_SPECIMEN`, not a phase).
Percentages interpreted by mass. Dashes not zeros; 2 Mo strictly below 0.01%;
4 Cr traces; 5 two Al lines, no inferred average; 7 grouped Pb/Sn/Zn ambiguous.
Keep H as normal cm³/100 g. [Calorimetry crosswalk](BraunKohlhaas1965-calorimetry.md):

- Fe 4 (0.0027% C, 0.064% O) same heat as resistivity [17] and solid Cp [18],
  Braun specimen 2. Fe 2 resembles Braun 1; no corresponding identity claim.
- Co 6 (0.36% Ni), same heat as [22], matches 1964 sample 1. Ni 7, also
  measured calorimetrically [18], matches Hanau S-Ni. Neither numbering nor
  assays establish one-to-one reuse in the 1966 liquid runs.
- 8, 10, 11 shared with [35]; 9 vacuum melted, separate. Fe–Mn records index
  nominal binary Mn content with Fe balance; retain C, Si and other assays
  separately. X 40 MnCr 22 (12) uses all four reported additions, Fe balance.
  Secondary stainless steels nominal Fe balance. Bulk X = (w/M)/sum(w/M),
  masses C 12.011, Cr 51.9961, Fe 55.845, Mn 54.938044, Si 28.085, Ni 58.6934,
  Co 58.933194. No site fractions inferred. T in K = °C + 273.15. Missing
  measurement temperature indexed at 0 only; never evaluate there.

## Graphical archive

Manual center-line samples on `pdftoppm -r 144 -png` renders. Pixel origin
upper left of page unless offset below. Each `calibration` = [x₀, dx, a, y₀,
dy, b]. Abscissa a+(x−x₀)/dx in °C unless noted; ordinate b+(y₀−y)/dy.
Mass χ in 10⁻⁶ cm³/g, inverse in 10⁴ g/cm³. Allow several pixels for tilt,
stroke width and reading. Sparse coverage; skip mergers, unclear endpoints
and obscured comparisons. No interpolation through jumps. Do not pool repeated
plots, inverse scales, branches, text markers and parent tables.

|Bild|page/PDF|offset x,y|selection and limits|
|---|---|---|---|
|4|442/6|0,0|Fe α arrows, heating and cooling melt, transient, delayed δ; selected [14,19] secondary traces. Prefer Table 2.|
|5|443/7|0,0|Co 6000 Oe. 1 heating, 2 usual cooling (~3 °C/min, dip at 1312 °C), 3 exceptional (~10 °C/min). Ignore γ-Fe overlay. FCC nominal, retained HCP debated.|
|6|443/7|0,0|Ni a own inverse low portion, b direct heating/cooling and freezing dip; do not join across overlapping projections.|
|7|444/8|617,990|Inverse γ Fe by specimen, select only early portions of close 1/3 pair. 4 overlaps Table 2. Caption points to Tafel 7; text and labels support Tafel 1.|
|8|445/9|619,190|Mn heating α/β/γ/δ/liquid, 99.995%, dashed end provisional; Ni comparison repeats Fig. 6.|
|9|445/9|619,190|Abscissa atomic number; 20/1200/1600 °C from legend. Atomic χ in 10⁻⁶ cm³/g-atom; Fe 1200 °C explicitly extrapolated BCC. Ti/V/Cr provenance unresolved.|
|10|447/11|106,560|Cooling, steel and 4 Mn alloys. 8/9 γ+ε possible, not assigned fractions. Trace ferrite near 500–550 °C possible. 10/11 maxima 120/160 °C; 12 near room T. Short steel melt stroke not isolated.|
|12|448/12|110,185|Secondary paramagnetic intercepts vs wt.% addition, composition axis in JSON. Rich arms only; Fe-rich crossing and author-to-curve assignment require [40–42].|

Fig. 11 is a spin schematic. Page 446 (PDF 10) secondary records distinguish
[31] extrapolated Fe from [32,34] γ precipitates in Cu (filed by Fe observable,
host noted, unknown bulk X, anneals not measurement temperatures) and [29,34]
steels. [34] steel printed 38 ±2 °C despite comparison with 40 K; preserve
pending primary verification. Do not use confined precipitates as bulk anchors.

## Citation audit

[1–10,16] apparatus, calibration and methodological background; [11–15,17–27]
see [Fe](future-sources/Fe.md), [Co](future-sources/Co.md), [Ni](future-sources/Ni.md)
and [Mn](future-sources/Mn.md). Fallot [12] also misnumbered [13], actually
Landolt–Börnstein. [14] cites a separate Doklady paper and Samarin alone for
JISI. [18,22,27] see calorimetry crosswalk and `FerrierOlette1962Iron`.
[20] [J-STAGE](https://www.jstage.jst.go.jp/article/jpsj1946/11/8/11_8_855/_article)
confirms `Nakagawa1956Melting`, **855–863**, resolving likely 853 miscitation
in Waseda and Urbain. PDF endpoint returned HTML. Distinct from [41]
`Nakagawa1957FeNi`. [21] 254 vs Urbain's 255 needs original. [28–39] see
[Cu–Fe](future-sources/Cu-Fe.md), [Fe–Mn](future-sources/Fe-Mn.md),
[Cr–Fe–Ni](future-sources/Cr-Fe-Ni.md) and [steel](future-sources/C-Cr-Fe-Mn-Si.md).
[32] `Abrahams1962GammaFe` metadata verified via Crossref only. [40–42] see
[Co–Fe](future-sources/Co-Fe.md) and [Fe–Ni](future-sources/Fe-Ni.md).
