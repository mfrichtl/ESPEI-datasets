# Saito & Sakuma (1967): levitated Fe, Co and Ni

`SaitoSakuma1967`, [Densities of Pure Iron, Cobalt and Nickel in the
Molten State](https://doi.org/10.2320/jinstmet1952.31.10_1140), J. Japan
Inst. Metals 31(10), 1140–1144. Crossref and all five pages of the
[J-STAGE scan](https://www.jstage.jst.go.jp/article/jinstmet1952/31/10/31_10_1140/_pdf)
checked, SHA-256 `db8ccb9275e184ebbf65cbe995986e4f71ebaba404848caa6b76dc5131a34229`.
All 34 `evaluated/*-SaitoSakuma1967-*.json` files are disabled. P=0
is an index, not a pressure. Ordinal temperatures are explicitly marked.

## Levitation and shared evidence

Pages 1140–1141 (PDF 1–2): 1–4 g specimens, high-frequency levitation,
calibrated optical scale and two-color pyrometry [1]. The authors
selected a symmetric photograph from about ten, then integrated 50–70
sections of the lateral profile, weighing after casting. Electrolytic
iron was hydrogen-reduced at 1000 °C for 48 h. No per-point uncertainties
or absolute measurement pressure assigned. [Table 1](SaitoSakuma1967-table1.csv)
retains reported percentages; blank means dash and Ni `99.95*` is combined
Co + Ni, not Ni alone. Nominal elemental basis, no impurity correction.
The Co photo at 1980 °C illustrates the method, not an independent point.

Eqs. 1–3, p. 1142 (PDF 3), from each melting point to 2200 °C, with
T in **kelvin**, D in g/cm³. Lowered final digits are decimal digits.
The printed upper limit does not imply measurement coverage.

$$
D=a-b\,10^{-4}T,\qquad V_m=10^{-6}M/D.
$$

Here M is g/mol atoms, VM in m³/mol atoms. Convert digitized points,
not equation samples. The equations are metadata on the respective series.

|Metal|a|b|M|Fig.|Open markers|Matched to 1969 LEV|
|---|---:|---:|---:|---:|---:|---:|
|Fe|8.50|8.17|55.845|2|18|18|
|Co|9.51|9.88|58.933194|3|24|21|
|Ni|9.64|10.00|58.6934|4|16|16|

The raw assays agree with [Saitō et al. (1969)](Saito1969.md) where
both give numbers, including the Ni caveat. This paper additionally
lists Cu. Match open circles one-to-one to that paper's Fig. 8 LEV
centers by maximum cardinality within 15 K and 0.025 g/cm³, allowing
for marker widths and different grids. The 1967 Co stack near 2249 K
has three unmatched centers. Different reductions or missing symbols
cannot be distinguished from new runs. Seek specimen/run logs before
using any as independent observations. Do not pool editions or equations.
The 1967 Fe slope is −0.817 kg/(m³ K), versus −0.853 in 1969.

## Fusion and critical constructions

[Table 2](SaitoSakuma1967-table2.csv), p. 1142 (PDF 3): the solid
volumes are literature values [8–10], indexed as δ BCC Fe and high-T
FCC Co/Ni; liquid volumes are **extrapolated**. Preserve the printed
volumes (cm³/mol), L (cal/mol), entropy (cal/mol K), stated uncertainties,
fractional change and quotient together. The Fe thermochemistry traces
to [11], Co/Ni to [12]. No independent calorimetry or coexistence pairs.

$$
\Delta S_m=L_f/(T_m[{}^\circ\mathrm C]+273.15),\quad
f=(V_l-V_s)/V_s,\quad \delta_m=\Delta S_m/f.
$$

Entropy reproduces within 0.005 cal/(mol K). From the printed volumes
100f is 3.776, 3.973 and 4.857%, versus printed 3.71, 3.96 and 4.47%.
The Ni discrepancy exceeds displayed-volume rounding. Retain 4.47%,
not a silent correction. The quotient column says cal/mol, text cal/deg;
dimensionally the molar formula gives cal/(mol K). The Fe quotient 55.1
agrees using unrounded entropy. Compare [Kirshenbaum](Kirshenbaum1962.md)
only after resolving the volume denominator and temperature.

[Table 3](SaitoSakuma1967-table3.csv), p. 1143 (PDF 4): three competing
critical estimates. Eötvös Eq. 4 uses surface tension [15–16], an assumed
constant near 1.9 based on Hg [14] in the paper's convention, and molar
volume. Method two transfers the **Hg** ratio 0.636 in
[Table 4](SaitoSakuma1967-table4.csv), not the approximately 0.4
molecular group. Method three transfers the vaporization-entropy trend
of Na and Hg [17]. Densities come from a rectilinear diameter; missing
Co/Ni entropy-method densities stay null. No measured critical states.

$$
\sigma(M/\rho)^{2/3}=K(T_c-T),\qquad
q=(T_c-T_{bp})/T_c,\qquad \Delta S_v=\Delta H_v/T.
$$

Table 4 indexes fluid pairs only. No absolute temperature, pressure or
species convention is inferred from the ratios. Fig. 8 (1144, PDF 5)
rescales the same curves by the first method's constants; no independent
observations. Fig. 7 uses that method's Fe estimate, not a measured
vaporization or boiling constraint.

## Figure transcription

[Pixel pairs](SaitoSakuma1967-figures.csv) are x:y centers on full pages
rendered by `pdftoppm -scale-to 2000 -png` (1416 × 2000), top-left
origin. Linear axes throughout. Allow ~2–3 px or more at overlaps; storage
rounding is not precision. Skip obscured marks, intersections and other
authors' density replots in Figs. 2–4. Preserve repeated temperatures.

* PDF 2 Figs. 2–4: x at 1000/2200 °C is 785/1258, 782/1275 and
  784/1270. Corresponding y pairs are 460/578 at 7.0/6.4, 878/1081 at
  8.0/7.0 and 1407/1568 at 8.0/7.2 g/cm³. Round °C to 1 before adding
  273.15, density to 0.001. Three pixels are ~8 K and ~0.015 g/cm³.
* PDF 4 Fig. 5: x=216/636 at T/Tc=0.1/1.0. Open Na and filled Hg.
  y=1140/1569 at 52/16. The next tick below 16 reads 8, not 12;
  keep the last two Na centers as pixels only. Units unstated on the
  plot. Do not substitute an entropy scale or absolute temperatures.
* Fig. 6: x=779/1240 at 0/2000 K and y=1179/859 at 0/14 g/cm³.
  Slashed squares Bender, solid squares Bernhardt, circles calculated
  ideal vapor. Three baseline circles are unresolved, not zero densities.
  Treat the reprints as dependent on [18–19].
* Fig. 7: x=780/1283 at 1000/6500 K, y=1681/1363 at 0/7 g/cm³.
  Selected visible positions along the drawn BC, CG, ED and DF
  branches, avoiding merged stretches. Shared C and D endpoints are
  duplicated only for branch identity. Caption labels CG estimated
  liquid despite the lower branch; ED and DF are ideal gas. Retain as
  diagram-only. AB reuses the measured-range description.

## Citation and validation checks

[Fe](future-sources/Fe.md), [Co](future-sources/Co.md) and
[Ni](future-sources/Ni.md) checklists track the originals. [1] Tsu and
Saito; [2] Samarin/Bertman, check against 1969 [11]; [3]
`Kirshenbaum1962Fe` and the 1963 companion; [4] Lucas article/thesis,
called Archimedean here but bubble pressure in 1969; [5] Frohberg–Weber;
[6] Ward–Shiraishi; [7] Benedicks et al.; [8] Tammann–Bandel;
[9] Bibring–Sebilleau; [10] Esser et al.; [11] `ElliottGleiser1960`
p. 58; [12] `KubaschewskiEtAl1950Fusion`; [13] `Kubaschewski1949Melting`.
[14] printed 1952, Crossref identifies `Birch1932Mercury` (1932);
[15–16] Allen–Kingery and Kozakewitch–Urbain. [17] `Grosse1961LiquidMetals`
([Na](future-sources/Na.md), [Hg](future-sources/Hg.md)); [18] Bender
volume/year discrepancy, [19] Bernhardt. Metadata is not primary validation.

[COST 507](COST507-1998.md) Fe and Ni unary appendices pp. 376/383,
no Co appendix; separate 1999 release. [MP 2026.09.28](MaterialsProject.md)
Fe crystals mp-13/150/136 (no BCC phonons, failed FCC elasticity) do
not provide liquid or critical observations. No use of solid energies
or inferred non-Fe coverage for these data.

`python source-data/generate_saito_sakuma1967.py datasets --check` checks
the transcriptions. Default loading selects zero, including disabled
selects 34. `espei --check-datasets datasets` passes. No fit performed.
