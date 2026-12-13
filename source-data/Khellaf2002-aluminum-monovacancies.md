# Khellaf, Seeger and Emrick (2002): FCC Al monovacancy inputs

[Publisher PDF](https://www.jstage.jst.go.jp/article/matertrans/43/2/43_2_186/_pdf),
DOI `10.2320/matertrans.43.186`. SHA-256:
`fb36be92d6d9146768572b8697f54679b2456c5b65541d3b83a8c550034a70a8`.
Reviewed the rendered abstract, pp. 190–191 and 195 (PDF pp. 1, 5–6,
10), and Appendix B, p. 198 (PDF p. 13).

- Eq. (4) gives the dilute, constant-\(H_f,S_f\) monovacancy population.
  Eq. (7) gives \(0.65\pm0.01\) eV/defect from residual quench
  resistivity of high-purity Al. Sec. 4.1, after Eq. (9), gives
  \(S_f/k_B=0.76\pm0.04\), from matching the quench data to differential
  dilatometry around 800 K. Figure 5 compares Simmons–Balluffi [39],
  Bianchi et al. [40], von Guérard et al. [41] and Mosig [42]. This
  entropy is therefore not independent of those dilatometry data.
- The abstract repeats the Sec. 4.1 entropy and uncertainty. The
  conclusion prints \(0.76\pm0.4\), while the middle row of migration
  Table 1 prints 0.78 in a different, coupled reduction. Keep the
  Sec. 4.1 central value; do not use the alternative printing to make
  an uncertainty interval. \(0.65\) eV per defect converts to
  \(62715.46588015151\) J/mol defects. The stored \(S_f/k_B\) equals
  the molar ratio \(S_f/R\).
- Sec. 4.6 quotes \(V_f/V_A=0.62\pm0.015\) from Emrick–McArdle [55]
  and defines \(V_f\) via the isothermal pressure derivative in Eq. (25).
  This is a **secondary** ratio with a source quench near 700 K. The
  [primary abstract](https://doi.org/10.1103/PhysRev.188.1156) gives
  \(6.38\pm0.15\) cm³/mol for Al; the full paper and its normalization
  were not recovered here. Do not reinterpret the ratio as a measured
  temperature-dependent \(V_f\) or as a revision to Lu's \(V_0\).
- Appendix B Eq. (B·14) derives the heat-capacity contribution from
  equilibrium defect enthalpy, explicitly allowing mono- and
  divacancies. Its monovacancy-only limit is the proposed sensitivity
  model. Eq. (B·16) reuses Shukla/Ditmars calorimetry [67–68] and is
  neither an independent calorimetry result nor a formation input.

The two disabled JSONs in `datasets/1-unary/Al/evaluated/` archive the
author-reduced monovacancy parameters and the quoted dimensionless
volume ratio. No primary calorimetry or raw vacancy populations are
added. No measured reference temperature or pressure is assigned to
either parameter record. The monovacancy model does not explain all
of the curvature in the differential-dilatometry data (Sec. 4.2);
extending the constant parameters to melting is a model sensitivity.

## Follow-up sources

The [Al checklist](future-sources/Al.md#previously-identified-sources)
tracks the differential-dilatometry inputs, earlier vacancy quenching
and formation-volume comparisons, and the alternative non-Arrhenius
interpretation. Emrick–McArdle also studied [Au](future-sources/Au.md);
that source remains a lead for separate primary ingestion. No other
compositions were measured in the Khellaf study.
