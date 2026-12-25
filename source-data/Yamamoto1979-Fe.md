# Yamamoto & Doyama (1979) — structural models of amorphous and liquid Fe

[J. Phys. F 9, 617–627](https://doi.org/10.1088/0305-4608/9/4/008),
`Yamamoto1979Glass7`, checked against Crossref and IOP cover. Print
page = PDF page + 615. SHA-256
`8a2805dee012663f40e67b94061282ed5b3d1b4e7be5279967f3d024a26f7e93`.
[CSV](Yamamoto1979-Fe.csv) joins by basename and one-based row to
`datasets/1-unary/{Fe,Cu}/evaluated/*-Yamamoto1979-*`. 58 disabled
archives: 105 table/text entries and 234 graphical samples. These are
model results, geometric comparisons, inputs or secondary data, not
independent thermodynamic observations. No optimization. `LIQUID`
indexes amorphous and liquid Fe and associated packing controls; the
generic models are not elemental measurements. FCC/BCC are geometric
references. No numerical T or P supplied for these records.

## What constrains the density?

Pp. 618–620: the amorphous model is a nearly spherical 900-atom
Ichikawa packing relaxed with the Pak–Doyama α-Fe potential, not a
quench from the liquid. The liquid is a separate 686-atom periodic
canonical simulation at melting with that potential. The authors took
one snapshot near convergence of the pair distribution. The liquid
number density **0.0756 atoms/Å³ was imposed** from Waseda & Ohtani
(1974), equivalent to 7.01 g/cm³. No measured amorphous mass density,
pressure relaxation, phonon spectrum, thermal expansion or Cp is given.

Table 1 confirms [Bhadeshia's](Bhadeshia2024-Fe.md) 0.66 packing
fraction. For a diagnostic only, suppose that all models use spheres
of the starting diameter σ = 2.477 Å (p. 622). With packing fraction η,
atomic volume V in Å³, molar mass M = 55.845 g/mol and Avogadro
constant N_A in mol⁻¹, the implied density in g/cm³ would be

$$
V=\frac{\pi\sigma^3}{6\eta},\qquad
\rho=\frac{10^{24}M}{N_A V}.
$$

|Model|η|Conditional V (Å³/atom)|Conditional ρ (g/cm³)|
|---|---:|---:|---:|
|Starting packing|0.63|12.63|7.34|
|Relaxed|0.66|12.06|7.69|
|Liquid|0.46|17.30|5.36|

The imposed liquid density gives 13.23 Å³/atom and would require η
≈ 0.602 with that diameter. The [1978 parent](Yamamoto1978-Fe.md)
explicitly keeps σ fixed through relaxation, but selects the **maximum**
over centered spheres. Thus 7.69 describes the selected region, not
bulk density. The parent does not extend this convention to the liquid.

An independent check on the printed scale uses the central 320 cells
in Fig. 2. With plotted center x and percent height h, the approximate
histogram mean in the printed volume convention is

$$
\bar V_{\rm plot}=\frac{\pi\sigma^3}{120}
\frac{\sum_j h_jx_j}{\sum_j h_j}.
$$

The three mean abscissae ≈ 22.37, 21.75, 23.08 imply 8.90, 8.65,
9.18 Å³. Even the liquid disagrees markedly with the input volume.
The central subset need not reproduce the whole box or a maximum
packing statistic. Preserve the printed denominator and check the raw
cell volumes before assigning any VM.
The relative shift to smaller volumes with relaxation and broader liquid
distribution are more defensible than the absolute conversion.

## Local order and dependencies

- Table 1: relaxed peak ratios 1.66, 1.97, 2.48 versus 1.67, 1.96,
  2.51 from Ichikawa (1973). No independent radial distances inferred
  from ratios. Fig. 1d experimental curve is Waseda & Tamaki (1975),
  not the Waseda & Ohtani (1974) citation for Table 1 and imposed density.
- [Kakehashi](Kakehashi1990-Fe.md) Fig. 2 cites this simulation.
  The relaxed Fig. 1b peak reads ~2.61 Å versus ~2.56 Å in the replot.
  Linear interpolation at half peak height from zero gives widths
  ~0.46 and ~0.50 Å. One horizontal pixel here is ~0.041 Å. Neither
  graphic establishes a unique RMS neighbor-distance spread of 0.067:
  no underlying distance sample, width protocol or shell weighting.
- Table 2 means for relaxed Fe: 23.7 vertices, 13.8 faces, 35.5 edges.
  The last two give 5.145 via twice mean edges over mean faces; the
  reported 5.12 is consistent with weighting edge counts by the Fig. 2B
  face histogram (~5.12). The averaging order is not specified. Printed
  vertices minus edges plus faces are 2.2, 2.0, 2.3 for starting,
  relaxed and liquid. Retain those discrepancies. Voronoi face counts
  are not radial coordination numbers.
- Table 3's relaxed Ichikawa column sums to 1.01, consistent with
  rounding; the other four sum to one. No rescaling. The three listed noncrystalline
  types sum to 0.13 before and 0.49 after relaxation, 0.44 around
  the selected chain. The (0,0,12) fraction rises from 0.02 to 0.08.
  These are overlapping local environments, not phase fractions,
  thermodynamic populations or a measured configurational entropy.
  Preserve the table's abbreviated indices; Fig. 4b gives (0,4,4,6).
- Figs. 4–7 show geometry and sections, not complete coordinates.
  Pp. 624–627: cavities from the inner 92 polyhedra are not independent.
  All Bernal types were found. The selected chain, not a census, contains
  21 tetragonal dodecahedra (TD) and 6 capped trigonal prisms (TP).
  Fig. 8 concerns cavity volumes, not free volume per atom. Fig. 9 prose
  assigns solid/broken to edge/face contacts; caption reverses them.
  No unique connectivity reconstructed. The conditional line density
  is not a measured defect density. The Cu comparison is a separate
  theoretical upper-limit range, not Fe evidence.

## Graphical extraction

Render PDF pages 4–11 with `pdftoppm -scale-to-x 1021 -scale-to-y 1544
-png`. Crop coordinates (left, top, right, bottom; exclusive upper bounds):

|Figure|PDF|Crop|
|---|---:|---|
|1|4|100,440,940,1320|
|2|6|140,860,570,1415|
|3|7|135,150,620,470|
|8|11|145,210,510,470|

Pixels from crop top left. JSON `[x0,dx,y0,dy]` maps to `(x−x0)/dx`
and `(y0−y)/dy`. Use stated integer face counts and half-integer TD
bin centers over graphical x; ideal TD uses 11+(x−63)/44.6. Fig. 1
selected trace centers, skip inseparable overlays; solid model and
broken experiment in b, reversed in d. Fig. 1c uses labeled 1 and 2
ticks, not the truncated lower border. Allow several pixels for skew,
line thickness and ambiguity. Histograms use visible plateau centers;
no adjustment to close sums. Fig. 2 A/B/C are starting/relaxed/liquid;
Fig. 3 A/B/C are Bernal/relaxed Bernal/Lennard-Jones crystal. Fig. 3
A and C graphical sums exceed 100% by ~4 points; not probability inputs.

## References

All 36 entries on p. 627 tracked by printed order in the [Fe checklist](future-sources/Fe.md)
and linked systems, including [Cu](future-sources/Cu.md). Crossref
supplemented by OpenAlex for 1, 12, 29, 34. Entry 1 uses printed author
order (index differs); 2 indexed with Mason, 4 indexed “glasss”,
27 indexed Dixmier. Entries 8, 9, 19, 23, 24, 35 and 36 remain print
leads. Ninomiya (1978) lacks a distinct listing. Check whether the
unsuffixed Yamamoto (1978) cavity citation means 1978a; 1978b is the
parent model and 1978c/d are listed as in press. Metadata verification
does not establish data independence.
