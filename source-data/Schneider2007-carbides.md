# Schneider and Inden (2007): carbide volumes and carbon diffusion

[Calphad **31**, 141–147](https://doi.org/10.1016/j.calphad.2006.07.008).
Source PDF SHA-256: `cf8335e32ca9d5678ae9e108de407882345332e202a0a835d168081e45882ba9`.

## Molar volumes

Table 3, p. 146 (PDF p. 6), reports **cm³ per mole of atoms**.
The values were calculated from crystal data in Pearson [32]
(footnote a) and used as inputs to the diffusivity reduction.

| Compound | Table 3 (cm³/mol atoms) | Archived `VM` (m³/mol atoms) | Per mole of formula units (m³/mol) |
|---|---:|---:|---:|
| Cementite, Fe₃C | 5.847 | \(5.847\times10^{-6}\) | \(2.3388\times10^{-5}\) |
| Hägg carbide, Fe₅C₂ | 5.70 | \(5.70\times10^{-6}\) | \(3.990\times10^{-5}\) |

The paper does not report the lattice conditions or identify the Pearson
entries. In particular, 500 °C is the temperature of the kinetics
experiment; it is not a reported measurement temperature for these
volumes. `T=-1` and `P=-1` are unknown-condition indices. These two
records are disabled crystallographic comparisons. `M5C2` labels χ-Fe₅C₂
in the archive; it does not assert installation in LC-steels. Neither
entry supplies temperature or pressure dependence.

## Kinetic data and disposition

- [Table 1](Schneider2007-table-1.csv), p. 142: three as-received iron
  assays in mass percent. The dashes and `<` limits are retained.
  The assays identify the substrates, not the composition of the
  carbide layers or observations for an alloy-impurity assessment.
- [Table 2](Schneider2007-table-2.csv), p. 142: all 12 growth constants,
  graphite-referenced gas activities and printed logarithms, total run
  times, sulfur levels and XRD outcomes in sample order. The run time is
  not necessarily the fitted parabolic interval. Parentheses around
  graphite are retained and the first four runs have no XRD. Fig. 9
  replots these values; do not add them twice. Its separate α/θ
  equilibrium diamond at \(a_C=3.4\) is a comparison of unspecified
  experimental lineage in this paper. The χ onset near \(a_C=150\)
  is an approximate growth threshold used as a local-equilibrium
  interface assumption, without an independently measured two-phase
  composition pair.
- [Table 3](Schneider2007-table-3.csv), p. 146: both stoichiometries,
  regression slopes and derived diffusivities at 773.15 K. Fe₅C₂'s
  printed 0.2857 is preserved alongside the exact 2/7 composition.
  The archived exact table values are \(6.05\times10^{-18}\) and
  \(8.50\times10^{-18}\ \mathrm{m^2/s}\), respectively; the conclusion
  rounds the cementite result. The author's reduction is
  \(D_C^*=\tfrac12[V_m/(m_C x_C)]^2\,d k_p/d\ln a_C\) (Eqs. 5–6).
  Here \(V_m\) is per mole of atoms, \(x_C\) is a mole fraction,
  \(m_C\) is the C molar mass and \(k_p\) is the slope of squared
  mass gain per area versus time. In SI, \(k_p\) and its derivative
  with respect to \(\ln a_C\) are in \(\mathrm{kg^2/(m^4\,s)}\).
  The reduction assumes local equilibrium, diffusion control, negligible
  Fe diffusion, and a dense uncracked layer. Using \(m_C=12.011\)
  g/mol gives diffusivities within 0.4% of the printed results from
  the rounded columns; the archived numbers are the printed ones.
- The introduction and Fig. 11 reuse Hillert–Sharp [7] and the
  Simkovich group [8–10]. They are secondary literature points;
  the α/γ lines in Fig. 11 are literature curves without quantitative
  source assignments in the caption. Eq. (8) is the authors' related
  fit \(D_C^*=(1.8\times10^{-6}\ \mathrm{m^2/s})\exp[-172800/(RT)]\)
  for cementite, where \(T\) is in K and \(R\) is in J/(mol·K). It
  averages the three cited temperature levels (450, 500 and 865 °C);
  it need not pass through the Table 3 value. The two-point
  \(146.6\ \mathrm{kJ/mol}\) slope is a sensitivity; no prefactor
  is reported for it. No fit was performed in this ingestion.

No kinetic record was enabled, and no activity, growth constant, or
phase occurrence was encoded as equilibrium phase-boundary (ZPF) data.

## Figure transcriptions

The [pixel transcription](Schneider2007-traces.csv) samples the 15
displayed curves in Figs. 1, 3, 5 and 7 (PDF pp. 3–4) from the original
embedded JPEGs extracted with `pdfimages -j`. The generator records the
image indices, two linear reference ticks per axis and scale factors.
Pixel origin is the upper-left corner of each image. Samples approximate
the plotted line centers; they do not recover the original acquisition
grid, uncertainties or any clipped continuation. At high growth rates
in Fig. 3, the short time intervals near the axis are particularly
resolution-limited. For squared gain, the thin straight extensions and
arrows marking the authors' fitting intervals are not measurements.

Figs. 1 and 3 replot [21]. Figs. 5 and 7 plot squared mass gain and
overlap the Table 2 evidence. Suggested row matches are based on
reported gas conditions; runs at \(a_C=12\) without H₂S have
ambiguous matches. Curve samples should not be treated as independent
replicates or pooled with the fitted slopes. Figs. 2, 4, 6 and 8 are
representative micrographs, and Fig. 10 is a schematic. The paper does
not supply a measured layer-thickness series in those figures.

Conversion: hours × 3600 → seconds; mg/cm² × 0.01 → kg/m²;
mg²/cm⁴ × \(10^{-4}\) → kg²/m⁴; g²/(cm⁴·s) × 100 →
kg²/(m⁴·s); cm²/s × \(10^{-4}\) → m²/s.

## Source and overlap follow-up

- [7–10] Hillert–Sharp and the Simkovich group are potential primary
  kinetic sources. Check activity references and what each reported
  coefficient represents. [27] is a later reanalysis of those results.
- [11] is the authors' earlier report of part of the study. [21] is the
  source of the Fig. 1 and 3 traces; [25] is the source of the Fig. 4(b)
  micrograph and the χ onset discussion. [23] is a related earlier
  iron-carburization study. Check shared specimens/settings before pooling.
- [5] and [6] describe carbides from different preparation routes;
  [26] is the original Hägg diffraction citation, not the source cited
  by Table 3. [32] is given as *Pearson's Handbook of Lattice Spacings*
  (2004); the exact records, cell contents, and lattice temperatures
  still need recovery.
- [17–20], [24], and [28–30] concern sulfur adsorption, graphitization
  and gas/buffer calibration. They contextualize the carburizing runs;
  the paper does not provide sulfur phase-equilibrium data for an
  Fe–C–S or Fe–S assessment. [31] is an activation-energy comparison
  for other carbides, not additional Fe–C evidence.

Replay with `python source-data/generate_schneider2007.py datasets --check`.
