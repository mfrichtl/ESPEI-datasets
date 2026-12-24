# Gambino et al. — local magnetic moments in Fe

[Supplied arXiv:2004.08276v1](https://arxiv.org/abs/2004.08276v1), stamped 17 April 2020,
title date 2 November 2021, SHA-256 `c58f1c693ecfff22379cb7304c78c915463f35b497934d0564bcb8bf34383f1d`.
The [journal record](https://doi.org/10.1103/PhysRevB.102.014402) is PRB 102, 014402 (2020).
Figure and reference numbers below use the preprint; printed and PDF pages coincide.
[Raw samples](Gambino2020-Fe.csv) join by filename and one-based row to
`datasets/1-unary/Fe/evaluated/*Gambino2020*.json`. All 19 records are disabled:
related constrained PAW calculations, not experimental Cp, equilibrium VM or native ESPEI outputs.
Repeated T indexes a single configuration. No uncertainty reported for these graphical samples.

## Liquid near melting (pp. 4–5, 9–10)

VASP, 125 Fe atoms at experimental density, 500 fs nonmagnetic preparation,
DLM-MD (1 fs, collinear randomization every 5 fs, about 6.5 ps), one snapshot.
Random noncollinear directions, nonmagnetic initial background, three iterations;
ten sites selected across Voronoi volumes. Ambient P indexed at 101325 Pa.
Both branches use electronic smearing at **1823 K**. Open points minimize each site’s
landscape; 0 K refers only to longitudinal fluctuations. Filled points use the radial
measure at 1823 K. The quoted 2.24 and 1.72 μB averages use unpublished volume
frequencies. Neither ten equal weights nor the 125-atom count recovers those weights.

Digitization check (Eqs. 2 and 5, pp. 3–4): for each color separately recover the
plotted quartic by unweighted least squares on visible samples. With m in μB,
F in eV/moment relative to that site at m=0 and kB in eV/K, check the open and
filled symbols using the full quartic continuation, not a cutoff at the plot edge:

$$
F(m)=a m^2+b m^4,\qquad m_0=\sqrt{\max(0,-a/(2b))},\qquad
\langle m\rangle=\frac{\int_0^\infty m^3 e^{-F(m)/(k_B T)}dm}{\int_0^\infty m^2 e^{-F(m)/(k_B T)}dm}.
$$

All ten b positive; largest absolute readback discrepancies below 0.005 and 0.002 μB,
respectively. This checks transcription of dependent curves and symbols, not physical accuracy.
The plotted electronic entropy is already included. No relative zero between environments,
structural degeneracies, bulk free energy difference, or temperature derivative follows.
Do not add an electronic entropy correction, assign doublet weights or infer magnetic Cp.
Neutron and susceptibility estimates are distinct secondary quotations [44–46], not new data.

## Raster audit

Native embedded RGB, origin top left, linear axes. CSV pixels are centers; blank for
text and binned counts. Axes below give pixel → physical endpoints; omitted portions
are not zeros. Sample visible color cores at 10–15 px steps, mean y of accepted stroke;
skip occlusion, ambiguous overlaps and legend regions. Preserve source line samples,
not independent point observations. Figs. 1–2 illustrate the method, not assigned state data.

- Fig. 11 (p. 9, object 298): upper x 340.5–1592.5 → 0–4 μB, y 550.5–178 → 0–0.4 eV/moment
  (932 px/eV used); x=365:10:1585, require ≥2 exact color pixels. RGB hex in ascending volume:
  41049d, 6d00a8, 900da3, a72197, bf3984, d35170, df6164, f1814d, fa9c3c, fada24.
  Black line separately unassigned (not another site). Lower x 340.5–1593 → 10–17 Å³,
  y 2448.5–1424 → 0–3.5 μB; centers from marker extents and exposed arcs, excluding legend.
- Figs. 3–7 (pp. 5–7): 54-atom BCC near Curie, nominal ambient regime, ASD-AIMD
  snapshot, not hydrostatic equilibrium. 1043 K nominal structure; 1100 K LSF comparison.
  Fig. 3 x 254.5–1379.5 → 10.5–14 Å³, y 830.5–62.5 → 0–2.5 μB. Red disk distance maxima
  and green/blue diamonds; 51 resolved sites, not all 54. Fig. 4 black average x 254.5–1167.5
  → 0–4 μB, y 489.5–830.5 → 0 to −0.4 eV. Fig. 5 mean diamonds x 297–1403 → iterations 0–3,
  zero y 1120.5/2215.5, 437.8 px/μB. Individual traces in 4–5 too crowded for unique site links.
  Fig. 6 blue/red/black/green in legend order, x 254.5–1379.5 → 0–3.5 μB, y 392–830.5 → 0 to −0.4 eV.
  Fig. 7 left edges from bar boundaries; x 299–1840.5 → −0.4 to 0.4 eV/Å or 0–30°;
  y 1108.5–84 → 0–20 or 0–35 atoms. Count overlap in both teal and purple series;
  each sums to 54. Pressure changes are relative to the direction-only cell, not absolute.
- Figs. 8–10 (pp. 8–9) BCC and 12 (p. 10) liquid: distinct 54-atom compressed snapshots,
  6000 K electronic temperature, 3s/3p valence. Nominal P indexes 300/200 GPa; actual
  calculated cell pressures recorded separately. Figs. 8/12 x 340.5–1840.5 → 0–3 μB or
  0–6000 K LSF only, y 1108.5–84 → 0–2 eV or 1178.5–553 → 0–1 μB. Teal averages;
  purple [31] replot; gray spread not uncertainty. Fig. 9 teal disks/purple rings by atom
  (x 254.5–1277.5 → 0–50; y 648.5–62.5 → 0–1 eV/Å), near-coincident centers approximate.
  Fig. 10 orange NM/teal LSF total cell DOS, x 223.5–1379.5 → −12 to 10 eV,
  y 882.5–62.5 → 0–70 states/eV. No per-atom renormalization or liquid assignment.

## Citation audit (printed/PDF 11–12)

0: `Gambino2020`; 1: `Mccallum2014`; 3: `Kuziak2008`; 4: `Chen2015`; 5: `Counts2009`; 6: `Edwards1968`; 7: `Moriya1985`; 8: `Melnikov2018`; 9: `Abrikosov2016`; 10: `Melnikov2016`; 11: `Pourovskii2007`; 12: `Delange2016`; 13: `Ruban2004`; 14: `Yin2012`; 15: `Lindmaa2013`; 16: `Ruban2018`; 17: `Pajda2001`; 18: `Gyorffy1985`; 19: `Alling2010`; 20: `Steneteg2012`; 21: `Stockem2018`; 22: `Murata1972`; 23: `Uhl1996`; 24: `Rosengaard1997`; 25: `Ruban2007`; 26: `Sandratskii2008`; 27: `Wysocki2008`; 28: `Dong2017`; 29: `Pan2017`; 30: `Khmelevskyi2018`; 31: `Ruban2013`; 32: `Ehteshami2017`; 33: `Belonoshko2017`; 34: `Ruban2017`; 35: `KresseHafner1993`; 35: `Kresse1994`; 35: `Kresse1996`; 35: `KresseFurthmuller1996`; 36: `Blochl1994PAW`; 37: `KresseJoubert1999PAW`; 38: `Ma2015`; 39: `Skubic2008`; 40: `Eriksson2017`; 41: `Monkhorst1976`; 42: `Alling2016`; 43: `Pourovskii2013`; 44: `Waseda1970`; 45: `Urbain1967`; 46: `Nathans1964`; 47: `Korell2019`.

0 denotes the source. Crossref metadata checked against author, journal and locator;
[35] combines four articles. [44] title via OpenAlex. [2] Claisse, Civil Engineering
Materials (2016), pp. 321–337, chapter title unresolved. [40] publisher appears among
printed authors; use the four catalogued authors. See [Fe follow-ups](future-sources/Fe.md).
