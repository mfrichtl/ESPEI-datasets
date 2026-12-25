# Lorenz & Hafner (1995) — noncollinear magnetism in amorphous Fe, Co and Fe–Zr

[JMMM 139, 209–227](https://doi.org/10.1016/0304-8853(95)90049-7),
`Lorenz1995Glass30`, title and pagination checked against Crossref.
PDF page + 208 = print. SHA-256
`b2793bbb5237153c6247f5f6c0ad97a2d4a2c665406c0cbc2a487f431710bdf5`.
[CSV](Lorenz1995-Fe-Zr.csv) joins by filename and one-based row to
`evaluated` under `1-unary/Fe`, `1-unary/Co` and `2-binary/Fe-Zr`.
96 disabled datasets: 19 text and 587 graphical entries. `LIQUID`
indexes amorphous solids, `BCC_A2` the crystalline comparator. T=0 and
P=101325 Pa are placeholders; the two alloy comparisons without a unique
composition use X_FE=0 for indexing only. No temperature-dependent
simulation, equilibrium density determination or thermodynamic objective.

## Density and the meaning of a moment

Fig. 3 labels imposed Fe densities 7.04, 7.46, 7.92, 8.41, 8.95, 9.53
and 10.2 g/cm³. **7.39 is absent**, contrary to the attribution in
[Bhadeshia](Bhadeshia2024-Fe.md); [Liebs](Liebs1996-Fe.md) associates
that value with Krey. The conclusion only places the presumed equilibrium
density around or below BCC. No volume minimum, pressure calibration or
calculation at [Bellissent's inferred 6.03](Bellissent1995-Co-Fe.md).

Local magnitudes can persist when the vector average nearly vanishes.
For a diagnostic of the scale only, take bin centers m in μB and
digitized height h in pixels from Fig. 3 middle, independently per panel:

$$
\overline{|m|}_{\rm bins}=\frac{\sum_j h_j m_j}{\sum_j h_j},
\qquad
\left|\frac1N\sum_i\mathbf m_i\right|\leq\frac1N\sum_i|\mathbf m_i|.
$$

|Density (g/cm³)|Approximate bin mean (μB)|Net μB/atom, p. 216 or Fig. 5|
|---:|---:|---:|
|7.04|2.62|~2.29|
|7.46|2.36|~1.95|
|7.92|1.89|1.03 (text)|
|8.41|1.50|0.53 (text)|
|8.95|0.99|~0.07|
|9.53|0.54|~0.16|
|10.2|0.16|unmatched: last circle at ~10.02|

These are not exact site averages or additional observations. At 7.04 the
polar plot shows near alignment yet the graphical averages differ by ~0.33;
do not force quantitative agreement. Fig. 5 crosses use earlier [17], not
necessarily the same calculation as Fig. 3 left. At 7.92 and 8.41 circles
read ~1.01 and ~0.54. Prefer text. At 7.92 the magnitude scale is close
to Liebs's 32-site statistical 1.8±0.4 at 7.9, but their cells, sampling,
boundary conditions and allowed spin states differ. The proposed ~0.5
g/cm³ shift is not a verified universal mapping.

Short Fe–Fe pairs favor antiferromagnetic coupling in the authors'
interpretation. Compression produces canting, nearly isotropic directions
at 8.41, then near-planar spins at 8.95, **not** proof of a spin glass.
The abstract simplifies this sequence. Fig. 4 compares zero and 700 T:
the spin plane rotates, not locked to the corrugated atomic planes.
No critical temperature or magnetic entropy follows from the static trend.
The quoted 1.4 μB “net” value on p. 226 is [Bellissent 1993](Bellissent1993-Fe.md)
neutron evidence, not an independent bulk magnetization. The proof note
quotes 1.8 μB for deposited films without a numerical density or temperature.

## Model and dependencies

Pp. 211–215: MD quench, spin-polarized collinear LMTO-ASA potentials
from [17,21], transformed to a tight-binding Hubbard model. Eq. 8 relates
local splitting to moment with I=0.95±0.015 eV/μB. Real-space recursion
(typically 20 d, 9 s/p steps), central 64 sites iterated within 1728,
outer species-average parameters and interpolated spins. Local axes avoid
the global pinning field; authors report consistency across large/small
collinear and random starts. This is not exhaustive ground-state sampling.
P. 216 gives a typical lowering of order 10⁻³ eV **without a stated basis**,
unlike the per-atom Krey comparison on p. 211. No conversion to Tc.

Figs. 1–2 test collinear DOS and moment distributions. Averaging potentials
removes negative local moments at 8.41 despite small DOS changes. Do not
infer a bulk electronic coefficient. Figs. 6–8, 10 and 13 are perspective
views, not recoverable Cartesian data; the 1372-atom structural check and
64-site cutout in Fig. 8 are not a larger magnetic calculation. Fig. 9
shows Co aligned at 10.5 despite structural similarity to Fe.

Fe–Zr: nominal Fe at.% 50, 67, 75, 90, 95, Zr antiparallel to majority
Fe. Fig. 12a absolute Fe moments and 12b average projections differ
strongly near 95% Fe (~2.08 versus ~0.29 μB, different averaging bases).
Fig. 11 aligns hyperfine peaks using 10 T/μB, not the 14.5 from
magnetization [4]. No transfer to pure Fe. Retain experimental labels
70, 80, 91, 93 separately from simulated 67, 75, 90, 95. The 90 panel
also shows a dashed trace whose composition attribution is unclear;
omit that trace. Competing exchange can broaden distributions without
identifying two atomic environments. Agreement worsens at low Fe.
P. 209 prints >7.5 at.% **Fe** [7], inconsistent with the Fe-rich context;
do not silently change it to Zr. [Saito](Saito1986-Fe-Zr.md) tested
7.6–10.5 at.% **Zr** and only hypothesized a spin-glass region below
7.6 at.% Zr. No extrapolated unary transition used.

## Digitization

`pdftoppm -scale-to 1633 -f 7 -l 17 -png`, 1200×1633, top-left pixels.
JSON calibration `[x0,dx,a,y0,dy]`: axis a+(x−x0)/dx, ordinate (y0−y)/dy.
Allow several pixels for line width, skew and overlap. Retain graphical
coordinates separately from prose and nominal compositions.

- Figs. 1–2: selected solid and broken trace centers, E relative to Fermi
  level, lower DOS channel mirrored. Histograms use visible bin tops only.
  Solid/broken are recursion/LMTO in Fig. 1 and local/average in Fig. 2.
- Fig. 3: 24 equal bins per column, −3…3 signed and 0…4 absolute.
  For panel j from zero at top, centers at 319 or 542 plus 0.78j plus
  (k+0.5)151/24, k from zero. First row 95 to 3 px above baseline with
  ≥2 of 3 central pixels darker than 170/255. Baselines 422, 570, 718,
  866, 1014, 1163, 1311. Omit unresolved baseline bins. Figs. 4 and 9
  use manual tops on the same absolute grid. Fig. 4a repeats Fig. 3.
- Figs. 3, 4, 9, 11 polar diagrams: selected visible centers only.
  Overprints conceal multiplicity; do not infer weights or pair markers
  to histogram bins. Fig. 11 uses selected solid Fe and broken Zr steps
  and visible segments of [4,40,41] curves, not normalized probabilities.
- Figs. 5 and 12: marker centers, omit inseparable overlaps including
  the last Fig. 5 cross and crowded Fig. 12b near 90%. Fig. 12 uses
  graphical Fe percent divided by 100, not rounded to simulation labels.

## Reference audit (p. 227)

See [Fe](future-sources/Fe.md), [Fe–Zr](future-sources/Fe-Zr.md) and
[Co](future-sources/Co.md). Crossref reference keys follow print numbers
but split multipart citations. OpenAlex metadata for [2,9,16]; [16]
concerns Fe–B, check unary coverage. [1–11] background, alloy experiments
and reused neutron data. [12–17] competing theories and controls; first
[12] locator unresolved. [APS](https://journals.aps.org/prb/issues/46/1)
and Crossref give **247** for [17], not 246. [18–25] methods and local
environment studies; [19] Nowak, not printed Novak. [26–35] magnetic
calculations and mapping; [29] first year 1981, not 1982. [36–39]
recursion and structural background, [36] incomplete. [40] comprises
three publications; second locator and attribution of individual series
unverified. [41] check claimed environment assignments against original
spectra. [42] proceedings lead only. Metadata checks do not establish
independence or primary experimental conditions.
