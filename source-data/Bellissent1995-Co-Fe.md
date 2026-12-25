# Bellissent et al. (1995): sonochemical Fe, Co and Fe–Co

[Physica Scripta T57, 79–83](https://doi.org/10.1088/0031-8949/1995/T57/012),
`Bellissent1995FeCo`. Crossref and scan agree; PDF 2–6 = print 79–83.
SHA-256 `2816df9c24c824d21f4a1efcf5931f7aa1853bb1ae05dbafb0aab47914b0c0cc`.
[Transcription](Bellissent1995-Co-Fe.csv) joins by filename and one-based
row to 42 disabled JSON files in `evaluated` under `1-unary/Fe`,
`1-unary/Co` and `2-binary/Co-Fe` (70 table/text, 296 graphical values).
No direct thermodynamic likelihood; the reductions share diffraction data.

## What the density represents

On p. 80 the authors select **0.065 atoms/Å³** by balancing small-r
cutoff oscillations in g(r), normalized to approach 1. They say this
agrees with determinations after preparation but provide no separate
values, uncertainties, methods, porosity correction or specimen breakdown.
Store once with Fe to trace [Long's citation](Long1998-Fe.md), not as
five densities. With all counted atoms assumed to be Fe, 55.845 g/mol
and the exact Avogadro constant give, in g/cm³:

$$
\rho_m=\frac{0.065\times10^{24}\times55.845}{6.02214076\times10^{23}}
=6.02763\ldots
$$

This explains Long's 6.03 numerically, not its precision or applicability
to dense elemental Fe. Eq. 1 prints integration from minus to plus infinity
with prefactor 1/(2π²ρr); extending even S(Q) to negative Q would double
the positive-domain integral. The measured domain is finite. No independent
transform or density inference attempted. Do not use as VM or to select
between [Liebs's](Liebs1996-Fe.md) imposed densities or magnetic states.

## Specimens and reductions

P. 79: <30 nm amorphous particles, 500–1000 mg samples transferred from
Ar under He to closed cylindrical vanadium cells. Orphée 7C2, wavelength
0.7 Å, Q=0.3–16 Å⁻¹, ~300 K, typical Co run ~30 h. Nominal metal molar
ratios Fe:Co 5:1, 1:1 and 1:5 give X_CO=1/6, 1/2 and 5/6. Preserve C,H
in wt.% separately; no oxygen balance. `LIQUID` indexes amorphous solids
except the liquid comparison. P=101325 Pa nominal; T=0 indexes missing
temperature only. No quench history inferred from cavitation estimates.

Vanadium rod normalization, absorption [7], multiple scattering [8],
residual hydrogen [9] and magnetic form factors [6]. No magnetic
correlation assumed; alloy magnetic intensity taken as a concentration
average. The **1.4 μB** Fe result and Fig. 2 refer back to
[1993](Bellissent1993-Fe.md). No separate numerical Co moment. Fig. 1a
powder has 3.71 wt.% C and 0.60 wt.% H vs 3 and 2 in 1993. Neither
batch identity nor independence follows. No quantitative oxide subtraction
documented: p. 82 estimates ~20 at.% oxygen from the assumed metal–O
peak without specifying the bonding model or individual sample. The
1.86±0.06 Å Fe(III)–O comparison [10] is not a powder measurement.

Table I cites Eq. 1 but describes Eq. 2. With atomic fractions c and
scattering lengths b, the table denominator is the sum of cᵢbᵢ²;
Eq. 2 prints the sum of cᵢ²bᵢ². For the table convention the Fe–Fe
weight divided by Fe fraction plus Co–Co weight divided by Co fraction
must equal one. Readback gives 0.9996, 0.9948, **0.8268** in the above
alloy order. Keep printed coefficients without renormalizing or solving
for partials. Table II lists total g(r) maxima, not shell populations.
Preserve stars (possible cross terms) and dashes (missing). Distorted
tetrahedra or vacancies are hypotheses, not measured defect fractions.

## Graphical checks

`pdftoppm -scale-to 1893 -f 3 -l 5 -png`, 1360×1893, top-left pixels.
Hand-selected visible trace centers, extrema and shoulders, omitting
ambiguous overlaps; allow several pixels for width and skew. JSON
`[x0,dx,k,y0,dy,b]` maps x to (x−x0−k(y0−y))/dx and y to b+(y0−y)/dy.
The small shear follows the left frame. Samples are not individual counts.

- Figs. 1, 4 and 5: a–e = Fe, 5:1, 1:1, 1:5, Co. Fig. 1 plotted
  intensities span 2600–22500 with unspecified vertical shifts. Figs. 2–3:
  a data, b hydrogen, c magnetic **as drawn ×10**. Fig. 3 repeats Co.
- Fig. 4 uses each unity line and ~193 px/unit, 0–16 Å⁻¹. Fe maximum
  ~3.05 Å⁻¹ agrees with the 1993 table, while the Fig. 2 intensity
  replot peaks near 3.7. These are different processing stages.
  Fig. 5 uses separate unity lines, 0–10 Å and ~100/201 px per unit
  left/right. Fe peaks read ~2.10, 2.66, 4.54, 5.04 Å vs Table II
  2.06, 2.64, 4.47, 5.02. Retain 1993's distinct 1.93, 2.56, 4.34,
  4.96. No r² weighting or coordination integration.
- Fig. 6: liquid Fe–Fe circles, Co–Co stars and Fe–Co pluses overlap.
  Record only the visible combined trace, 0–12 Å⁻¹ and 0–2.6. No
  composition or temperature given; X_CO=0 is a loader index only.

## Reference audit

Crossref links [1–3] `Suslick1991Fe`, `Grinstaff1993Fe`,
`Lauriat1983DiffractionRef`; [4] `Chen1980DiffractionRef`; [5]
`Bellissent1993Fe`; [6–9] `Petrillo1990DiffractionRef`,
`Paalman1962DiffractionRef`, `BlechAverbach1965`, `Chieux1984DiffractionRef`.
[10] International Tables for X-ray Crystallography III, cited 1974,
edition and page unresolved. [11–12] Crossref confirms `Ichikawa1973Films`
(Fe and Ni) and `Ichikawa1975Glass12` (hard spheres). [4,13] cite
`Waseda1980Structure` ([author listing](https://researchmap.jp/wasedainformation/books_etc/24452064));
Appendix 9.7 and underlying liquid sources still needed. See
[Fe](future-sources/Fe.md), [Co](future-sources/Co.md) and
[Co–Fe](future-sources/Co-Fe.md) for leads.
