# Saitō, Shiraishi & Sakuma (1969) — liquid metal densities

`Saito1969Levitation`, [Trans. ISIJ 9(2), 118–126](https://doi.org/10.2355/isijinternational1966.9.118).
Crossref and [J-STAGE PDF](https://www.jstage.jst.go.jp/article/isijinternational1966/9/2/9_118/_pdf)
checked, nine pages, SHA-256
`f33bce575aa973b6f018987b2f594ace187625c79f05df018dc871628cce3d5e`.
The title's temperature range is approximate. **Axes and stated ranges
use °C; the density equations use K.** No extrapolation to room temperature.

## Measurements and selection

* Levitation (LEV, pp. 118–121, PDF 1–4): 1–4 g, electron-bombardment
  premelt under vacuum, Fe previously hydrogen-reduced for 48 h at
  1000 °C. Purified Ar during measurement, extra flow for Cr and Mn.
  Dual-color pyrometry, photographed plan and lateral profiles, ellipse
  correction and 60–70 sections (Eq. 1, method III). Mass after casting.
  [Table 2](Saito1969-table2.csv) records raw percentages, not final
  assays. Blank = dash; Ni 99.95* denotes Co + Ni. Retain nominal unary
  assignment without renormalizing the impurities. Photo 1 is a selection
  example, not an additional volume observation.
* Maximum bubble pressure (MBP, pp. 124–125, PDF 7–8): about 500 g,
  high-alumina crucible and lance, purified Ar, pressure differences at
  different immersion depths (Eq. 17), same sample materials. Gas pressure
  differences are not external pressures. Nominal 101325 Pa for both
  methods; no explicit absolute pressure given for density. No correction.
* [Table 8](Saito1969-table8.csv) reports **percent** levitation errors;
  retain signed asymmetric endpoints and expand ± into both limits.
  Length reading dominates for Fe; evaporation matters particularly for
  Mn and Cr. No point uncertainties. The estimated MBP probable error
  ±0.7% is smaller than the authors' observed scatter. These estimates
  are distinct from pixel precision. No inferred statistical weights.

### Reading [marker centers](Saito1969-centers.csv)

Render with `pdftoppm -singlefile -f N -scale-to-x 3060 -scale-to-y 4400 -png`
using N=4 and 8. Pixel coordinates relative to the upper left of the
following crops, positive down and right:

* Fig. 3 (121, PDF 4): `(left,top,width,height)=(340,320,1060,1140)`.
  Open circles; upper Cr, middle Mn left and V right of the V melting
  marker, lower Ti. Linear °C = 1600 + (x−32)100/154. Subtract
  (y−y₀)/760 from density at y₀: 6.3 at 56 for Cr, 5.5 at 437 for
  Mn/V, 4.2 at 893 for Ti, all g/cm³.
* Fig. 8 (125, PDF 8): `(336,280,1012,1068)`. Circles Fe, squares Co,
  triangles Ni; open LEV, filled MBP. Grid corners approximately (30,17),
  (988,27), (18,1034), (975,1044); left/right 1450/2200 °C, top/bottom
  8.0/6.4 g/cm³. Correct the slight scan rotation with linear grid
  coordinates `(x−30+0.012y)/958` and `(y−17−0.010x)/1017`.
  Figs. 4–6 (121) cross-check the same LEV clusters alongside literature
  data. Do not digitize again. Fig. 8 lines are pooled regressions.
* Read recognizable centers in plot groups; skip obscured symbols,
  especially interiors of filled Fe stacks and merged Ni/Co marks.
  These are partial readouts, not run counts. Around 3–5 px corresponds
  to roughly 2–4 °C and 0.004–0.008 g/cm³, worse at overlaps. Preserve
  coincident temperatures. Small offsets within a vertical stack can be
  graphical. Round °C to nearest integer, then add 273.15; round density
  to 0.001 before conversion. Do not snap to regression limits.

|Metal|LEV centers|MBP centers|M (g/mol)|LEV Eq.|a|b|Printed range °C|
|---|---:|---:|---:|---:|---:|---:|---|
|Ti|7|—|47.867|2|4.58|0.226|1720–2100|
|V|7|—|50.9415|3|6.06|0.320|1920–2190|
|Cr|8|—|51.9961|4|7.83|0.723|1890–2230|
|Mn|9|—|54.938044|5|7.17|0.930|1660–1900|
|Fe|19|13|55.845|6|8.57|0.853|1800–2150|
|Co|26|13|58.933194|7|9.57|1.017|1780–2200|
|Ni|16|33|58.6934|8|9.81|1.080|1890–2150|

Only VM in m³/mol atoms is enabled for the opt-in unary volume step.
Use digitized density D in g/cm³, not regression predictions:

$$
V_m=10^{-6}M/D.
$$

For the reported equations the lowered final digits are retained as
decimal digits. Eqs. 2–8 and 18 are stored as dependent metadata:

$$
D(T)=a-10^{-3}bT.
$$

Eq. 18 (125, PDF 8; also synopsis) weights both methods by estimated
accuracy, from melting to the same stated upper limits: Fe (8.58, 0.853),
Co (9.42, 0.950), Ni (9.60, 0.991). The leading zero of the Fe slope
in Eq. 6 is damaged; the line and marker slope corroborate 0.853.
As a digitization check the 19 Fe LEV centers give −0.85303 kg/(m³ K).
Neither the partial MBP sample nor digitization precision determines
the original regression weights. MBP selection favors visible edges in
dense clusters; check sensitivity to omitting the entire branch.

## Evaporation and apparatus

[Tables 4–5](Saito1969-tables4-5.csv), p. 123 PDF 6: separate Mn
**1 atm nitrogen** tests. Four runs, not eight. Net loss subtracts
heating loss using preliminary experiments. Flux assumes a sphere.
Retain the reported rates even where rounding the net mass gives a
different final digit. The pressure inputs in Torr and ratios use K;
the last column is 1000 times flux divided by pressure and square
root of T. Neither mechanism was distinguished. All four linked outputs
are disabled kinetic records. [Table 7](Saito1969-table7.csv) is Honig
[26], not newly measured vapor pressures. P=0 is an index only in those
disabled records. The last column is an experiment limit, not another
pressure point. Do not treat these as gas equilibrium or calorimetry.

Table 3 is a numerical integration error example for an ideal sphere.
Table 6 is a generic calculation for assumed density 6, not an assigned
metal: at 1/10/100 Torr the estimated rates (mg/s) for 0.5, 1, 2, 3
and 5 g are respectively (0.006,0.057,0.57), (0.01,0.13,1.27),
(0.02,0.21,2.08), (0.03,0.29,2.94), (0.04,0.37,3.72).
The p. 124 Langmuir example (~200 mg/s for 3 g Fe at 2100 °C in
vacuum) is hypothetical, not a loss measured in the density runs.

## Overlap and references

* [Fe](future-sources/Fe.md), [Co](future-sources/Co.md) and
  [Ni](future-sources/Ni.md): treat [21] `SaitoSakuma1967` as shared
  until proven otherwise. The [earlier PDF](https://doi.org/10.2320/jinstmet1952.31.10_1140)
  (SHA-256 `db8ccb9275e184ebbf65cbe995986e4f71ebaba404848caa6b76dc5131a34229`)
  p. 1141 Table 1 and Figs. 2–4 show matching feed assays and clusters.
  Its equations differ. Only overlap checked; its fusion/critical
  estimates need separate review. [9] is “to be published”; the 1971
  Watanabe papers are candidate matches, not established identities.
  [Assael](Assael2006.md) Table 2 includes Saitō levitation, so is
  not independent of these Fe rows.
* Table 1 (119) is a methods index, not alloy observations. [1,4–7,15,17]
  include Desch, `Kirshenbaum1962Fe`, both Lucas papers (classified
  as bubble pressure here), Frohberg, `Benedicks1930Volumes` and Stott.
  Follow [C–Fe](future-sources/C-Fe.md), [Co–Fe](future-sources/Co-Fe.md),
  [Fe–Si](future-sources/Fe-Si.md), [Fe–Mn](future-sources/Fe-Mn.md),
  [Fe–P](future-sources/Fe-P.md), [Fe–S](future-sources/Fe-S.md),
  [Fe–Ni](future-sources/Fe-Ni.md) and [Fe–V](future-sources/Fe-V.md)
  for the remaining alloy leads. [22] is a pyrometry reference, [23–25]
  density comparisons and sectioning. The reprinted years/pages and
  overlapping references [10–13] need primary confirmation.
* [COST 507](COST507-1998.md) July 1998 unary index: Cr 375, Fe 376,
  Mn 380, Ni 383, Ti 387, V 389, no Co appendix. The 1999 TDB is
  separate. [MP 2026.09.28](MaterialsProject.md) selected crystals
  (Fe mp-13, mp-150, mp-136; missing BCC phonons and failed FCC
  elasticity) do not supply liquid densities. The existing Al–Fe
  snapshot does not cover the other six metals; no crystal substitution.

## Checks

`python source-data/generate_saito1969.py datasets --check` reproduces
31 files. `espei --check-datasets datasets` passes. Loading normally
selects 10 VM files; including disabled selects 31. Checked grid readout,
mass conversion, equations and Mn loss/flux ratios. In seven isolated
one-site LIQUID models with test V0 = 7e-6 m³/mol, ESPEI configuration
selection and `StepLogVA.get_response_vector` returned all 151 expected
log(VM/V0) values. This does not establish a native MQMQA volume model.
