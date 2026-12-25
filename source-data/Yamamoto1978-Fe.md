# Yamamoto, Matsuoka & Doyama (1978) — glassy Fe packing

[Physics Letters A 64, 457–459](https://doi.org/10.1016/0375-9601(78)90683-7),
23 January 1978, `Yamamoto1978Yamamoto34`. Crossref and print checked.
PDF page + 456 = print; SHA-256
`fb583f56fa79d2732c12eaf267f415e26f2a27572f3846a6bb10b39380ab1091`.
[CSV](Yamamoto1978-Fe.csv) joins by basename and one-based row to
`datasets/1-unary/Fe/evaluated/*-Yamamoto1978-*`. All 25 records disabled:
structural models, geometric controls and dependent experimental comparisons.
`LIQUID` indexes the amorphous reference and packing controls, not a melt.
T and P unspecified; indexing placeholders only. No thermodynamic fitting.

## What the density estimate represents

P. 457: k limits the three pocket spacings to k times the sphere diameter.
Earlier k=1.05, 1.2, 1.4 trials [7] gave at most 0.59 packing. The authors
chose k=2 (Bennett equivalent) for its high starting packing. They relaxed
the same nearly spherical 900-atom assembly separately with two crystalline
α-Fe potentials. No liquid quench or equilibrium pressure is specified.
The oscillatory potential [10] concerns earlier trials only.

P. 458 explicitly holds the assumed Fe diameter σ at 2.477 Å during
relaxation. To reduce surface effects the authors count N atoms within
a sphere of radius r about the assembly center and take the maximum
packing fraction over the radii examined. In Å units this gives

$$
\eta_{\max}=\max_r\frac{N(r)\pi\sigma^3/6}{4\pi r^3/3},
\qquad n_*=\frac{6\eta_{\max}}{\pi\sigma^3},
\qquad \rho_*=\frac{10^{24}M_{\rm Fe}n_*}{N_A}.
$$

With M = 55.845 g/mol and Avogadro constant in mol⁻¹, conversions
from rounded Table 1 fractions are:

|Assembly|Maximum packing|n* (atoms/Å³)|1/n* (Å³/atom)|ρ* (g/cm³)|
|---|---:|---:|---:|---:|
|Starting|0.63|0.07917|12.63|7.34|
|Johnson|0.65|0.08168|12.24|7.57|
|Pak–Doyama|0.66|0.08294|12.06|7.69|

These are implied densities of the selected counting spheres. Neither
the sampled radii nor the enclosed counts are given. The maximizing
radius may change on relaxation. The difference is not a measured
volume contraction or an uncertainty interval for bulk Fe. Do not
transfer this convention to the periodic liquid or to the mean
Voronoi volumes in [Yamamoto & Doyama (1979)](Yamamoto1979-Fe.md).

## Extraction and overlap

33 text/table entries and 152 graphical samples. Table 1 counts the two
subpeaks of the second peak separately. Preserve the unrelaxed r2 blank.
Unrelaxed, Pak–Doyama, Ichikawa [11], FCC and BCC rows match the 1979
Table 1; count once. Johnson and Leung–Wright [12] are additional
comparisons. The ratios test relative spacings, not absolute volume.

Render PDF 2 with `pdftoppm -scale-to-x 1289 -scale-to-y 1598 -png`.
Crop Fig. 1 at (130,145,625,490) and Fig. 2 at (130,875,625,1340),
exclusive right/bottom. Pixel coordinates from crop top left. Calibration
`[x0,dx,y0,dy]`: axis `(x−x0)/dx`, ordinate `(y0−y)/dy`.
Selected visible trace centers; allow several pixels at sharp peaks and
near intersections. Fig. 1's narrow first peak has multiple heights at
one pixel column; no width inferred. Fig. 2a Johnson, 2b Pak–Doyama;
only distinguishable dashed experimental segments [11] retained, not
a reconstructed full curve. The 1979 Fig. 1a,b profiles are linked.
Preserve signed I(q) as printed, not assumed S(q). It and the pair
distribution describe the same assembly. Relaxation lowers the first
real-space peak and raises the first intensity peak; no vibrational
frequency can be read from these static curves.

## Reference audit

See [Fe](future-sources/Fe.md). [1–6] reviews and packing controls;
[7] 1977 letter and a forthcoming account, not two verified independent
calculations. Crossref splits these, shifting later indices. [8–10]
potential sources; [11–12] experimental comparisons, including the
multielement film study also filed under Cr, Mn and Ni. [13] printed
page 12, indexed 120; [14–15] relaxation and hole analogies. [9–10]
remain print leads. P. 459 calls phonons and resistivity work in
progress. Publisher abstracts and OpenAlex identify separate
[periodic quench](https://doi.org/10.1016/0375-9601(79)90321-9)
and [vibrational](https://doi.org/10.1016/0038-1098(80)90076-9)
papers. Verify their structures, potential and normalization from
full text before using spectra or assuming common samples.
