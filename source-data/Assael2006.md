# Assael et al. (2006): liquid Al and Fe at saturation

[J. Phys. Chem. Ref. Data 35, 285–300](https://doi.org/10.1063/1.2149380)
(`Assael2006AlFe`, Crossref title and pages checked). Supplied 16-page PDF
SHA-256 `1adbfd4ef789c6a459d9e503cec783b54a5e481a1dd0b6687843897b52f9a978`.
The conclusion (299, PDF 15) specifies **saturation**, not fixed atmospheric
pressure. No numerical pressures or pressure correction; P=0 is an index.
These are separate unary liquids. All six `evaluated/*-Assael2006.json`
records are disabled comparisons, including converted VM. No direct fit or
likelihood is intended. Do not combine the recommendations with their inputs.

## Reproduction

[Al](Assael2006-Al.csv) and [Fe](Assael2006-Fe.csv) pair the two printed
tables by temperature. Table 3 (291, PDF 7) is mass density; Table 6
(299, PDF 15) is dynamic viscosity. Eqs. 1–2 (289, PDF 5) and 19–20
(295, PDF 11) use T in K, density in kg/m³ and viscosity in mPa s:

$$
\rho=\rho_r-b(T-T_r),\qquad \log_{10}(\eta/(1\,\mathrm{mPa\,s}))=-a+c/T.
$$

|Element|ρr|b|Tr (K)|Density range (K)|a|c (K)|Viscosity range (K)|
|---|---:|---:|---:|---|---:|---:|---|
|Al|2377.23|0.311|933.47|933–1190|0.7324|803.49|933–1270|
|Fe|7034.96|0.926|1811|1809–2480|0.7209|2694.95|1809–2480|

Preserve the Al density at 1200 K and both Fe values at 2500 K as
out-of-range tabulations. Maximum differences from printed coefficients
are below 0.5 kg/m³ and 0.00052 mPa s; retain Fe 2150 K, 3.408 mPa s
even though Eq. 20 gives 3.40851. Convert **printed** densities by
`VM = M/rho` in m³/mol atoms, using 0.0269815385 and 0.055845 kg/mol
respectively. VM is the same evidence. Along saturation the logarithmic
volume slope is `b/rho`; it is not strictly the isobaric expansivity.

Reported 95% standard deviations (Al, Fe) are 0.65%, 0.77% for density
and 13.7%, 5.7% for viscosity. Absolute uncertainty estimates are ±0.7%,
±0.8% and ±14%, ±6%, respectively (abstract, PDF 1). These are not
independent row errors. Al viscosity assumes controlled gas; residual
oxide, exposure time and container effects remain possible (PDF 12–13).

## Source and overlap audit

Tables 1–2 (288, PDF 4) and Figs. 1–4 use five Al and seven Fe primary
series. The plots and deviations re-use the same data. Follow the
[Al](future-sources/Al.md) and [Fe](future-sources/Fe.md) checklists
before using original measurements. Fe references Dinsdale1991 for Tr,
Al Preston-Thomas (1990). Sato's Fe pycnometer equation is a private
communication; do not infer points from the replot. The Lucas series
may overlap. Jimbo–Cramb, Hixson, Beutl and Drotning are absent from
Table 2; matching their pressures and calibrations is still necessary.

Tables 4–5 (296–297, PDF 12–13) distinguish kinematic inputs (footnote d)
and density sources. Figs. 11–14 replot eight Al and four Fe series.
Mills 2001 in the Al captions vs 2002 in Table 4, Sato 2003 in the Fe
captions vs 2002 in Table 5, and Gebhardt–Becker vs the three-author
1955 entry need resolution. Table 5 repeats “Primary data” before Vatolin
through Salceanu, absent from Figs. 13–14 and including a Knappwost
reduction excluded by §4.2. Membership uncertain; do not reconstruct a
fit from that heading. Two 1971 Adachi citations at p. 395 may duplicate.
Tables are source guides, not additional numerical transport observations.
Apparatus examples (PDF 10–11) do not assign Fig. 10 to a verified
composition. See [Au](future-sources/Au.md), [Cu–Pd–Si](future-sources/Cu-Pd-Si.md)
and [Ni](future-sources/Ni.md) for method leads.

The [MP 2026.09.28 snapshot](MaterialsProject.md) covers crystals,
not liquid transport or saturation volumes (Fe BCC phonons missing,
FCC elasticity failed). [COST 507](COST507-1998.md) Al/Fe unary
appendices and the separate 1999 TDB are not experimental liquid series.
