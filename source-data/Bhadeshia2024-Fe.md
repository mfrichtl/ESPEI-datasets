# Bhadeshia (2024) — Review: pure, amorphous iron

[J. Mater. Sci. 59, 11278–11287](https://doi.org/10.1007/s10853-024-09864-2),
`Bhadeshia2024Fe`. Crossref title, author, pages and DOI checked. Supplied
PDF SHA-256 `16a85599280d3d26a565ff7c3902a3ae295b946f4b4fc44adcc0430013a70fda`;
printed page = PDF page + 11277. [Transcription](Bhadeshia2024-Fe.csv)
joins by basename and one-based row to `datasets/*/*/evaluated/*-Bhadeshia2024-*.json`.
41 disabled secondary records: 65 text/table entries and 124 graphical
samples. No original calorimetry or independent thermodynamic anchors.
The review is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
subject to third-party credits; points below are selected numerical readouts.

## Table 1 (PDF 6), magnetism and sample dependence

- The **200 K** Curie temperature and **15 kJ/mol at 580 K** both cite
  [Chen & Sundman](ChenSundman2001-iron-continuation.md) [27]. Their
  pp. 633–634 attribute the heat to Suslick's 2000 private communication,
  not an integrated trace published in [25]. Store a release magnitude,
  not a signed phase difference. The assumed ordering temperature cannot
  validate itself. The review's description of ambient ferromagnetism
  (PDF 4) needs reconciliation with that temperature for a defined sample.
- The particle moment 1.7 μB/atom [26,27] shares the Grinstaff lineage.
  Original [26], Phys. Rev. B **48**, p. 271 Fig. 2 explicitly labels
  **300 and 5 K**, consistent with PDF 5 text (190 Oe at 5 K, near zero
  at 300 K), contrary to PDF 6 Fig. 7 caption **9 K**. Use 5 K, retain
  the discrepancy. The original warns of measurement-time dependence.
  Do not infer a bulk Curie point from hysteresis or align a suspension's
  response [41] with an atomic susceptibility. The [Bellissent neutron
  estimate](Bellissent1993-Fe.md) [32] is a different reduction.
- Film moment and resistivity intervals at 4.2 K [28] are not paired
  measurements. Compare the crystalline thin-film enhancement separately
  [44–47]. At 4.2 K on carbon [50], critical thicknesses 3.4 and 25 nm
  correspond respectively to disc radii 25 and 5 µm, not a temperature
  series. Deposition pressure is not a hydrostatic EOS constraint.
- PDF 5 contrasts noncollinear calculations at 7.39 g/cm³ [30] with a
  preferred density near 7.6 [31]. [Liebs & Fähnle](Liebs1996-Fe.md)
  call 7.6 an expectation, not a relaxed result. Their own discussion
  assigns 7.39 to Krey; [Lorenz & Hafner](Lorenz1995-Fe-Zr.md)
  Fig. 3 lists 7.04 and 7.46, not 7.39. Keep the review attribution held.
  Neither density replaces the 6.03 quotation in [Long](Long1998-Fe.md)
  or establishes bulk molar volume. The film and powder samples cannot
  supply an electronic heat-capacity coefficient from resistivity alone.

## Structure, kinetics and mechanics

Table 1 [7]: packing 0.66 and mean Voronoi counts describe a model.
Vertices − edges + faces gives 2 in both columns. Twice edges divided
by faces gives 5.145 (amorphous) and 5.143 (BCC), versus 5.12 and 5.14.
The [original Tables 1–2](Yamamoto1979-Fe.md) confirm the numbers;
the Fig. 2 face histogram supports 5.12, not necessarily a ratio of means.
Face counts are not radial shell integrals. Fig. 4 [14] lists motifs
with 14, 13 and 13 faces, no populations. Neither packing nor these
counts selects a magnetic structure factor.

Fig. 3 [14] shows a single broad second maximum at 2000 K and split
maxima around 0.425 and 0.486 nm after quenching to 300 K at zero
pressure. Compare qualitatively with Bellissent's 0.434 and 0.496 nm.
The 25 GPa curve has long-range order. These are MD paths, not evidence
for equilibrium populations or a phase boundary at 20 GPa. PDF 4 [20]
includes log10 cooling rate 12.3 in both mixed and fully glassy regimes;
the review questions finite-size effects. Laser cooling [22] and local
cavitation rates [25,26] are different processes. Heating events [33,34]
are kinetic, not equilibrium or heat measurements.

Fig. 5 pure Fe MD reaches about 5.8 GPa in the replot vs roughly 5 in
prose. Do not replace the quoted 90 GPa Young's modulus with a graphical
slope or interpret the high-rate post-yield response as static elasticity.
The experimental curve is **Fe64.5Mo14C15B6Er0.5** [23]; the 192–213 GPa
range is for glasses collectively, not assigned to this specimen.

## Graphical extraction

`pdftoppm -scale-to 1643 -f 3 -l 6 -png` on the supplied PDF, 1237×1643
pages. Manual visible line centers or square centers, pixels from page
upper left. JSON calibration `[x0,dx,y0,dy]`: axis = (x−x0)/dx, value =
(y0−y)/dy. Allow several pixels for line width, overlap and placement.
Samples retain displayed scales, not raw trajectories or independent runs.

|PDF / figure|calibration|selection|
|---|---|---|
|3 / 3|150.5, 441.5, 388, 1|r in nm; solid top liquid and bottom glass, dotted compressed. Height in pixels only, arbitrary offsets.|
|4 / 5|739, 682, 399, 38.3|Strain, GPa; dashed Fe, short solid alloy, omit annotation.|
|6 / 7a|403, 0.018, 283, 0.82|Oe, emu/g, selected 300 K squares.|
|6 / 7b|867, 0.008875, 277, 0.7125|Same units, 5 K, both visible negative-field branches; no inferred sweep order or repeated inset.|

Fig. 1 apparatus; Fig. 2 schematic Fe–B, no numerical scale; Fig. 6
overlapping particles and diffraction image, no size distribution;
Fig. 8 schematic. Do not reconstruct observations from these images.

## Indexing and citation audit (PDF 8–10)

`LIQUID` denotes solid amorphous Fe except for the liquid MD curve;
`BCC_A2` denotes α comparisons. `REVIEW_*` are archival labels only.
Nominal unary indexing does not assert purity. Absent T and P indexed
at 0 K and 101325 Pa; explicit zero MD pressure is real. X=−1 is only
a disabled loader sentinel where no individual mole fraction is known.
For nominal binary C–Fe mass fractions w, divide w and 1−w by 12.011
and 55.845 g/mol respectively and normalize. Neither endpoint describes
a separated glass phase. Sputtered film ranges [40] remain unpaired.

Crossref records checked against the printed list; citation metadata does
not verify primary data. Follow [Fe](future-sources/Fe.md) and linked lists:

- [1–6] Al–Ni, Al–Cu and reviews. Heat pipe is [3], not [1]; [2] private
  history. [7–14] structural models and [B–Fe](future-sources/B-Fe.md).
  [12] matches Bellissent [10]. [15–19] pressure analogies: the printed
  ice value ~10 atm requires original verification. [20–24] quenching,
  nucleation, compression and Au–Si.
- Reuse `Suslick1991Fe`, `Grinstaff1993Fe`, `ChenSundman2001`,
  `Liebs1996Fe`, `Bellissent1993Fe`, `Cao1995Fe` [25–27,31,32,34].
  [26] ends at 273, not 274. [28–30] films, terminology and noncollinear
  calculations. [33] resolves to [Crystals 10, 41](https://doi.org/10.3390/cryst10010041),
  not the printed drug-design journal.
- [35] [Al–Fe](future-sources/Al-Fe.md) amorphous magnetism and transport;
  verify composition before extrapolation. [36–40] [C–Fe](future-sources/C-Fe.md);
  [37] assay attribution uncertain, [39] article 61. [41–44] colloids,
  ferrites, Finemet and steel reference. [45,46] pages 142–145 and
  5433–5442 by DOI, correcting printed ranges. [47–52] substrate, Mn–Te
  and multilayer effects. Outstanding primary and bibliographic checks
  remain unchecked, including [5,11,19] metadata retrieval failures.
