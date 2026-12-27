# Turek & Hafner (1992) — magnetism under compression

[Physical Review B 46, 247–256](https://doi.org/10.1103/PhysRevB.46.247),
1 July 1992, `Turek1992Lorenz17`. Supplied ten-page APS scan, printed page
= PDF page + 246, SHA-256
`4ea02f640a45cea64b46b9c69cc90bd921ecd30bb4079f4c1bfe5ae37323cf24`.
Reuse the existing key; the later Lorenz reference starts one page early.

[Readings](Turek1992-Fe-Co.csv) index 79 disabled `*Turek1992*` records in
[Fe](../datasets/1-unary/Fe/evaluated) and [Co](../datasets/1-unary/Co/evaluated):
35 text entries and 770 graphical samples. Unsupported static calculations,
protocols and dependent comparisons. `LIQUID` indexes amorphous material;
neither that tag nor placeholder 0 K and 101325 Pa specifies the physical
state. No ESPEI objective, thermodynamic optimization or phase change.

## What changes under compression?

Sections II–IV (pp. 248–250): microcanonical MD with hybridized NFE–TBB
forces, liquid cooled at about 10¹⁵ K/s to 50 K then more slowly to 4 K.
The initial glass is compressed in steps with reequilibration. The 1458-site
ensemble checks pair structure; local self-consistency is on a **64-site**
periodic spin-polarized LMTO-ASA cell in the local spin density approximation.
These are collinear solutions, not a spin dynamics calculation. The slower
10¹² K/s preparation yields a distorted close-packed crystal in the cubic
cell, with ±1.73 μB and four parallel and eight antiparallel neighbors
(Fig. 7, p. 251). Neither rate defines a critical cooling rate.

|Fe density, g/cm³ (Fig. 2)|Signed mean, Fig. 3 dots|Signed histogram mean|Mean absolute moment|Negative area, approx. %|Later crosses|
|---:|---:|---:|---:|---:|---:|
|7.04|2.57|2.55|2.55|0|2.64|
|7.46|2.02|2.02|2.31|6|2.09|
|7.92|1.32|1.45|2.00|14|1.24|
|8.41|0.78|0.82|1.59|24|0.75|
|8.95|0.38|0.41|1.16|36|0.40|
|9.53|0.13|0.15|0.52|45|0.11|
|10.2|0.01|0.02|~0.13|unresolved|—|

Moments in μB per atom. For the histogram diagnostics, weight successive
bin midpoints by width times height and normalize by total area. Take the
absolute value before averaging for the fourth column. Bins are approximate,
not recovered integer occupancies; the central bin at 10.2 straddles zero.
The 7.92 discrepancy is substantial; do not substitute bin estimates for
Fig. 3. The prose on p. 250 quotes roughly 2.3 at low density versus ~2.57
from the plot. Four visible downward sites in Fig. 6b give 4/64 = 6.25%,
consistent with Fig. 2 at 7.46. Projected positions do not identify 3D
neighbors; circle size encodes depth. Remaining projections are dependent
and obscured, not reconstructed atom lists.

Fig. 3 uses atomic volume on its lower axis. Preserve the digitized volumes
and associate the seven dots by order with Fig. 2, not by rounding densities.
Using 55.845 g/mol divided by 0.602214076 times the volume in Å³/atom
(both factors in the denominator) recovers 7.02–10.12 g/cm³, within
0.09 g/cm³ of the labels. Straight interpolation **on the labeled densities**
between 7.46 and 7.92 gives ~1.80 and ~1.65 μB at 7.6 and 7.7 respectively.
These are illustrative, not calculated cells, measured densities or bounds.
The [1995 replot](Lorenz1995-Fe-Zr.md) `FE-NET_MOMENT-LIQUID-Lorenz1995-fig5-collinear.json`
differs by at most 0.078 μB for the first six positions. Count once. Its
noncollinear circles are a different calculation. The **crosses in the
original Fig. 3** instead denote Krauss & Krey [22], whose unimodal picture
can give similar averages without the pronounced separated negative lobe.
The FCC antiferromagnetic comparison is a moment magnitude, not a net moment.

At 7.46–7.92 the loss of net polarization includes reversals of substantial
local moments. Small moments appear around 8.4; near 9.5 cancellation and
shrinking magnitudes coexist. Figures 8–9 (p. 252) show why a global density
trend is not a local sign rule: at 7.92 both signs occur around 12 Å³ and
at overlapping atomic pressures. The pressure is one third the local stress
trace in Mbar (1 Mbar = 100 GPa), not applied pressure or a bulk EOS.
No unique sign predictor from coordination, bond angles or Madelung energy.
The authors interpret high compression as spin-glass behavior; there is no
finite-temperature freezing test, proof of a unique ground state or evidence
for atomic arrest at that density.

## Electronic evidence and controls

Figures 10–12 (pp. 253–255): broadening moves the Fermi level into the
majority band. Early reversed sites show a narrow down-spin band and an
up-spin peak above the Fermi level. The two signs become more nearly
spin-reflected at high density. The reported least-squares splitting of the
local 3d band centers per signed moment is **0.95 eV/μB**. This is an
on-site Stoner scale. It is neither an intersite exchange integral nor the
energy to excite a liquid environment. The quoted ~1 eV/μB comparisons on
p. 255 span other materials and methods. No matched amorphous–BCC total
energies, crystallization heat, electronic heat capacity or magnetic entropy.
Do not extract a Sommerfeld coefficient from these sparse spin traces.

Co (Figs. 4, 5 and 11) retains a narrow positive distribution over much of
the range. The six signed means are approximately 1.64, 1.57, 1.48, 1.08,
0.47 and 0 μB. At 12.8 g/cm³ the peak is unresolved about zero. The cited
1.46 times HCP density means ~31.5% volume reduction at fixed mass,
consistent with the stated ~30% compression. The last plotted Co DOS is
at 12.2, **not** the zero-moment endpoint. The Fig. 11 caption's dashed
and dotted assignments are not separable from the solid-looking scan;
retain only upper and lower traces. Do not transfer the Co collapse to Fe.

For Fe, 1.7 remains plausible as an effective sensitivity but is not identified
as a local magnitude or a magnetic entropy parameter. Keep the corrected
Xiong description provisional. Require independent finite-temperature and
calorimetric evidence for changes to its scale or entropy. Neither the two
signs nor the split DOS measures a structural excitation fraction.

## Reproduction and limitations

Render PDF pages 2–9 with `pdftoppm -scale-to-x 1350 -scale-to-y 1760 -png`.
Top-left pixel coordinates `(u,v)` and per-record linear calibration
`[u0,sx,v0,sy]` give `(u-u0)/sx` and `(v0-v)/sy`. Use the labeled ticks,
including separate moment scales in Fig. 12; negative `sy` reflects the
lower DOS into positive values. Graphical precision is typically several
pixels, worse at overlaps. CSV order follows JSON, not an atom identity.

- Fig. 1a: selected solid curve and histogram features; 1b: plus markers
  after [31], not another experiment. Verify the film normalization and
  the role of the smooth line with Ichikawa before quantitative use.
- Figs. 2/4: step left edges and heights above individual baselines in
  pixels; final edge closes each trace. Figs. 3/5: symbol centers and
  selected crystalline comparison segments, not exact equations.
- Figs. 8/9/12: selected open circles and crosses; omit crowded cores.
  No site pairing across series. Figs. 10/11: selected solid extrema and
  shoulders, not uniform integration grids. Only selected distinguishable
  dashed/dotted segments in 10b–d; amplitudes preserved as plotted. Do
  not assume per-group normalization, add to the total or infer weights.

## Bibliography and follow-up

[Crosswalk](Turek1992-references.csv) follows printed p. 256: 43 numbered
items, split [25] and [39], 36 keys mapped. Crossref omits the second [25],
[41] and unpublished [43]. Blank keys: [14] Mizoguchi proceedings, [22]
Krauss & Krey, [26,32] Andersen chapters, [29] Jank et al., [36] Moruzzi
book, [41] Hafner chapter, [42] Huang and [43] Turek–Becker–Hafner.
DOI leads alone are not verification. Do not equate [43] to the later
published alloy paper without checking. [4] prints Lin versus publisher Liu;
[11] resolves to **molybdenum**, not an Fe magnetic benchmark; [40] prints
1981 versus publisher 1980. Verify [3] for film splitting rather than
assuming its coverage of every p. 255 example.

Priority [Fe](future-sources/Fe.md) checks: Sabiryanov for intersite exchange,
[22,23] for competing distributions, [30] for liquid preparation, and Mo
and Xu (2017) for independent quench energetics. [Co](future-sources/Co.md)
tracks the shared model and crystalline controls. Further alloy interpretation
requires the relevant binaries.
