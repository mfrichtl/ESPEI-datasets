# Kirshenbaum & Cahill (1962) — density of liquid iron

`Kirshenbaum1962Fe`, [OSTI 4802222](https://www.osti.gov/biblio/4802222),
[AIME listing](https://onetunnel.org/documents/iron-and-steel-division-the-density-of-liquid-iron-from-the-melting-point-to-2500-k).
August 1962, Trans. Metall. Soc. AIME 224, 816–819, supplied PDF 1–4,
SHA-256 `db2d549bd79c76bf268eccadb2950618a8838630ffff7c48f5b47d9634404813`.
The preceding diffusion article and the following Krysko article are
separate works. No DOI identified for the Fe paper.

## What was measured

Pages 816–818: seven immersed-sinker runs, 43 density determinations,
calibrated optical pyrometer, argon in a carbon-tube furnace. Pressure
unreported; 101325 Pa is only a nominal index. Alumina or zirconia crucible,
alumina or zirconia-coated Mo sinker. No run identifiers by point. The
abstract says 1800–2500 K, Results use 1805 K for melting. Temperatures
are on the authors' scale, without a shift to modern melting estimates.

Feed (wt%): Fe 99.90, C 0.030, Mn 0.05, P 0.0010, Si 0.003, S 0.011.
During runs oxide, Al and Zr each <0.05%, S <0.02%. Carbon pickup to
0.18 wt% led to a correction of up to +0.2% using [3]. Nominal unary Fe
is the authors' corrected result, not a claim of pure specimens or
an Fe–C series. No corrections reapplied. Air buoyancy correction
≤0.0005 g/cm³. Surface tension correction ≤0.5%, assumed 140° contact
angle, sulfur considered. The two dyn/cm inputs from [11] are archived;
the equation's prose unit g/cm³ for tension is dimensionally inconsistent.
The Mo and alumina cubical expansion inputs [9,10] are secondary records
under their own systems, with solid labels for indexing only. No alumina
number at 2500 K. No independent sinker calibration measured here.

## Figure 2 (818, PDF 3)

[Pixel centers](Kirshenbaum1962-fig2.csv), top-left origin in the crop:

```sh
pdftoppm -singlefile -f 3 -scale-to-x 5244 -scale-to-y 7028 -x 1300 -y 900 -W 1700 -H 480 -png "$PDF" kir
```

Read authors' circles left to right, upper first for equal x. Skip
indistinguishable overlaps (especially around 1975, 2008 and 2073 K),
other symbols and the fitted line. **40 readable centers**, not a
reconstruction of all 43 or their acquisition order. Use piecewise linear
interpolation at x = 41, 272, 500, 724, 949, 1184, 1413, 1640 for
1800 through 2500 K in steps of 100 K. The 7.0 and 6.5 g/cm³ grids
are y = 80 and 360. Round to 1 K and 0.001 g/cm³ for storage, retain
coincident temperatures. Four pixels correspond to roughly 2 K and
0.007 g/cm³, with greater ambiguity in clusters. No row-level uncertainties.

Only `FE-VM-LIQUID-Kirshenbaum1962-fig2.json` is enabled for the opt-in
unary volume step. Convert rounded density D in g/cm³ to m³/mol Fe:

$$
V_m=\frac{0.055845}{1000D}.
$$

Raw density has no direct fitting step. Use one source group; never add
the smoothed table, fitted line or [Assael](Assael2006.md) as independent
observations. Assael Table 2 calls this points, purity >99.9% and
uncertainty 0.05%; use the actual assay above and distinguish the
regression annotation below. The original provides no individual numeric
table. No assertion of native MQMQA volume support or pressure dependence.

## Published reduction and fusion (818, PDF 3)

The printed least-squares line (T in K, D in g/cm³) carries ±0.009 g/cm³
without a specified confidence convention:

$$
D=8.523-0.0008358T,\qquad \beta=\frac{0.0008358}{D}.
$$

[Table I](Kirshenbaum1962-table-I.csv) is calculated. Density agrees
within 0.00051 g/cm³, cubical expansion within 0.05 micro/K using
printed density. Products of volume and density are within 0.003 g/mol
of 55.85. Preserve printed volumes including **8.570** at 2400 K.
The four hottest readable circles (2371–2477 K) lie 0.059–0.074 g/cm³
below the printed equation. The discrepancy exceeds reading precision;
recheck against original run sheets before interpreting curvature. No
pointwise correction, replacement of the line or new optimization.

At 1805 K liquid D = 7.014 is smoothed; solid D = 7.270 is extrapolated
from [12–14]. The reported solid and liquid volumes are 7.682 and 7.963
cm³/mol. From the rounded densities the printed 3.52% uses **liquid**
volume in the denominator, whereas the displayed equation on the right
uses **solid** volume:

$$
\frac{V_l-V_s}{V_l}=1-\frac{7.014}{7.270}=0.03521,\qquad
\frac{V_l-V_s}{V_s}=\frac{7.270}{7.014}-1=0.03650.
$$

Hold the fractional change, solid extrapolation and dependent table.
The quotient 57 uses 2.0 cal/(mol K) from [16] divided by 0.0352;
neither is a new calorimetric observation.

## Traceability

[Fe leads](future-sources/Fe.md): [1–6] are prior liquid data, including
[3] `Benedicks1930Volumes` and [5] Lucas (called maximum bubble here,
Archimedean by Assael). [7–8] apparatus and method (`Kirshenbaum1960Fluorides`
for [8]); [9–10] [Mo](future-sources/Mo.md) and [Al–O](future-sources/Al-O.md)
inputs; [11] surface tension; [12–14] diffraction; [15]
`Kubaschewski1949Melting`; [16] NBS Circular 500. Crossref metadata
checked for [3,8,15], not their numerical results. [13] is a different
citation from `WestgrenPhragmen1922IronII`. Fig. 2's solid legend appears
to misnumber [13]. The Krysko fragment is tracked under [O–Pb](future-sources/O-Pb.md).
[MP 2026.09.28](MaterialsProject.md) mp-13 solid elasticity, absent BCC
phonons and failed FCC elasticity supply no liquid density. [COST 507](COST507-1998.md)
July 1998 Fe appendix and separate January 1999 TDB are not observations.

Validation: one active record, eleven including disabled. ESPEI selection
for LIQUID/FE with site ratio 1 and `StepLogVA.get_response_vector` in
an isolated unary model with fixed test V0 = 7e-6 m³/mol reproduced all
40 logarithmic VM/V0 responses. This is a workflow check only.
