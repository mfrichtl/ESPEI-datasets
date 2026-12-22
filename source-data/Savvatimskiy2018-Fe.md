# Liquid iron: pulse heating and evaluated plateau

Inspected [Russian original](https://www.mathnet.ru/eng/tvt11013), TVT
56(6), 953–955 (PDF 1–3), DOI 10.31857/S004036440003575-6, SHA-256
`8af3c6400b7194634db557b57f7ac5e46125d27f439af22f5b42c381c64bbc52`.
Crossref confirms [translation](https://doi.org/10.1134/S0018151X18060202),
933–935, same experiment. All records below are disabled comparisons
under `datasets/1-unary/Fe/evaluated/`; no new point Cp observations.

* `CP_INTERVAL` and `PULSE_EVENT_T`: conclusion p. 955. Goodfellow
  99.99% Fe foil, 1–5 μs heating, 856 nm pyrometry. Assumed liquid
  emissivity 0.4, calculated effective wedge emissivity 0.9 (p. 953),
  not measurements. Water, near 1 atm: 0.9 J/(g K) ±15% across
  1800–3150 K, or 50.2605 J/(mol K) using 55.845 g/mol. Relative errors
  are as printed, not standard deviations. Figs. 1–2 indicate boiling
  near 3100 K; authors question post-peak optical response. Do not
  treat these transient events as equilibrium endpoints.
* `SPECIFIC_ENERGY_INPUT`: Fig. 1 p. 953, `pdfimages -png`, first
  800×587 raster, pixels from upper left. Linear axes x=90,730 at
  1700,4200 K; y=506.5,26.5 at 0,4 kJ/g. Read centers of solid trace
  at x=141:20:421, excluding horizontal grid and square markers (Hixson
  [4] at 2 kbar in Ar), avoiding melting and boiling. Allow about
  two pixels reading precision. Not individual runs. Unknown energy
  zero; compare increments only, not an absolute H. Fig. 2 is a
  dependent reduction, not another series.
* Fig. 4 and pp. 954–955: **one** confined pulse, 1950–4000 K,
  0.9 ±20% in the same units. `RESISTANCE_DECREASE` near 4000 K
  supplied an indirect pressure ceiling via [12], not a measured
  isobar. Predicted pressure effect [13] unresolved. Fig. 3 is apparatus.
  No independent elastic, volume or thermal expansion series. Index-only
  T and P fields are labeled in each affected JSON.

## Earlier evaluations

[JANAF Fe-003](https://janaf.nist.gov/tables/Fe-003.txt), March 1978,
same verified bytes as [boiling audit](Fe-gas-spectroscopy-and-JANAF.md).
[Liquid transcription](JANAF-Fe-003-liquid.tsv) takes the second 1809 K
through first 3133.345 K rows inclusive. Preserve printed kJ/mol for
H minus Fe1(ref) H298 and J/(mol K) for the other three columns. Formation
zeros refer to the reference itself. The 1-bar table and legacy 1-atm
Hultgren1973 liquid JSON both give exactly 46.024 J/(mol K), or
11 thermochemical cal/(mol K). H and S follow by integration; neither
their agreement nor the shared boiling row supplies independent Cp.
Direct borrowing and the original selection rationale remain unverified.
Desai [review](https://doi.org/10.1063/1.555761) lists limited-range
liquid determinations, including previously archived drops. Do not
attribute this later review or the 2018 experiment to the earlier tables.

## Citation audit

[1–6,12,13] see [Fe checklist](future-sources/Fe.md); [4,5] are
`Hixson1990FeNi`, `Beutl1994Fe`. [2] Russian book vs English review
is an edition mismatch. [13] p. 430 conflicts with TVT 704–710.
[7–11] are method leads filed under Ta, C–Zr, Cr–Ni and C, not
measurements in this paper. No independent Ni observations in Fig. 1.
MP 2026.09.28 mp-13 static elasticity, absent BCC phonons and failed
FCC elasticity do not constrain liquid heat; printed COST 507 July
1998 unary models are comparisons, distinct from the 1999 TDB.
