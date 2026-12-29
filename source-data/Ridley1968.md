# Ridley & Stuart (1968): BCC Fe through the Curie region

[J. Phys. D 1, 1291–95](https://doi.org/10.1088/0022-3727/1/10/308),
`RidleyStuart1968`, Crossref checked. Printed 1291–95 = supplied PDF
2–6, SHA-256 `80796aa6078b68108537939bfd2f41c27796fab3e49fd921379c54cb6df3fe7e`.
`datasets/1-unary/Fe/evaluated/FE-*-BCC_A2-RidleyStuart1968-*.json`
are disabled: no direct spacing likelihood, unknown site vacancy fractions,
dependent derivatives and extrapolations. No separate Ni or Ag series.

## Specimens and axes

Sections 2–3, pp. 1291–92. Three Johnson-Matthey rod specimens (99.986 wt%
Fe; O₂ 0.012, Mn/Si/Mg/Al/Cu/Ag <0.002 total) and one Japanese electrolytic
plate (~99.9; O₂ 0.040, C 0.006, Si 0.016, Co 0.010; Mn/Pb/W/Nb/As/Ni/N
<0.005 each, Mo/Ti/Sn/Cu/Al/Cr/V <0.002 each, Sb/B <0.001 each).
200–300 BS mesh filings, evacuated 0.5 mm quartz capillaries, strain relief
800 °C for 1 h. Modified Unicam S70, Ag calibration, Co Kα 1.78891/1.79278 Å,
high-angle Nelson–Riley extrapolation, no refraction correction. Temperature
control ±2 K, reproducibility ±0.00015 Å at room temperature, ±0.0002 Å
hot; neither includes digitization or absolute calibration. Shared printed
2.8662 Å at 20 °C counted once. For comparison a³N_A/2 is volume per mole
of **sites**; divide by occupied fraction for volume per mole Fe.

Printed p. 1293 (PDF 4), supplied 1114 × 1574 page coordinates, upper
left origin. JSON `pixels` in row order; interpolate linearly, add 273.15
to °C. Dot = Johnson-Matthey (no individual IDs), cross = Japanese.

* Fig. 1: x 254→821 = 0→900 °C, y 443→193 = 2.86→2.90 Å, right
  y 569→319 = 10→18 ppm/K. Use 11 resolved outer markers only; prefer
  text at room temperature and Fig. 2 for detail. Sample the dash-dot
  true and dashed mean curves separately. Mean uses **0 °C**, not 20 °C;
  no printed a(0 °C). Do not close the clipped true minimum or treat
  the arrow as a value. These are reductions of the same spacings.
* Fig. 2: x 411→727 = 640→840 °C, y 1016→702 = 2.892→2.902 Å.
  Read 18 dots and eight crosses. Omit unresolved clusters, line and
  Basinski triangles (secondary replot, especially disputed 787 °C).
  Both plots: manual centers, allow approximately 1–2 px each axis
  plus scan distortion; digits are for reproduction. No raw runs.

## Interpretation and citation audit

Pages 1293–95: approximate plateau from 550 to 750 °C, depression
750–785 °C around 770 °C. Preserve printed `0.0012(5)` Å without
assigning a statistical uncertainty. The 0.13% volume deficit is an
extrapolated background difference, not the signed endpoint change.
Dividing by Potter's approximate 0.4 loss gives ~0.33%; extending the
hot line to room temperature gives 0.75%, explicitly an overestimate.
Neither measures pressure dependence. Leger [21] reuses this study in
an Ehrenfest argument; Lu atmospheric [116] is not a new experiment.

Lee's half-product of saturation intensity and field slope divided by
the intensity derivative gives 1.8e−5 with mixed temperatures or about
0.05 with Crangle's unpublished derivative. The 0.006 alternative assumes
a Weiss field. All three share Kornetzki's field slope, not hydrostatic
pressure data. Preserve the authors' rounded outputs.

Page 1295: Esser–Müller 1933 already archived; Esser et al. 1938
(~0.0020 Å offset) and Basinski 1955 need original calibration. Austin–
Pierce and Nix–MacNair (printed McNair) concern the earlier maximum.
Owen–Evans 1967 addresses vibrations, Potter and Lapp magnetic tails.
Pearson's 1958 handbook is a room reference. Stuart–Ridley 1966,
Hume-Rothery–Reynolds 1938 and Nelson–Riley 1945 concern the method.
Owen–Yates 1936 and Esser 1938 also inform Ni. See the [Fe](future-sources/Fe.md),
[Ag](future-sources/Ag.md) and [Ni](future-sources/Ni.md) queues.
Crossref links are leads, not verification of the cited numerical inputs.
