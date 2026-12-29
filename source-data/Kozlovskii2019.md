# Kozlovskii & Stankus (2019) — polycrystalline α-Fe expansion

[The linear thermal expansion coefficient of iron in the temperature range of
130–1180 K](https://doi.org/10.1088/1742-6596/1382/1/012181), J. Phys.:
Conf. Ser. 1382, 012181, `Kozlovskii2019Fe`, CC BY 3.0. Seven-page PDF
SHA-256 `ae27faf44032d17ac7fad0391fbe76f1afbbb9bcff643e0949f7fa5149087fbd`.
Printed pages 1–6 = PDF 2–7. Figure readings and converted records by
the archive. Citation checked against Crossref.

## Evidence for Fe

Sections 2–3: 99.95 wt.% carbonyl Fe, corundum melt crucible, two-hour
1200 K vacuum anneal, trimmed ends. Verify dimensions (printed ø6×25 cm).
NETZSCH DIL-402C horizontal dilatometer, 0.125 nm nominal LVDT resolution,
S/E thermocouples, 99.995 vol.% He, silica and corundum holders, 0.5 or
2 K/min. Pressure unspecified; 101325 Pa indexing only. Pooled heating
and cooling, no per-cycle strain, temperature grid or rate assignment.
The 3% statement and Al (99.99 wt.%) / Pt (99.93 wt.%) checks against
[16,17] are not pointwise standard deviations. No calibrant series given.

This extends experimental **coverage** to 130 K. Fig. 1 is the pooled
coefficient trace, not raw lengths; Table 3 is smoothed. The measured
length change is referred to 293.15 K. The paper averages adjacent secant
slopes of strain. For isotropic expansion, with ε = L/L₂₉₃ − 1:

$$
\alpha_{\rm paper}=\frac{d\varepsilon}{dT},\qquad
\alpha_L=\frac{\alpha_{\rm paper}}{1+\varepsilon},\qquad
\beta=3\alpha_L,\qquad \rho=\frac{\rho_{293}}{(1+\varepsilon)^3}.
$$

Compare model β directly to the volumetric column or convert the model
to the fixed-length derivative. Do not substitute 3αpaper for β. The
minimum at 1042.7 K is a scaling inference from expansion, not independent
magnetometry. Use the total anomaly to check dilation and magnetic volume
together; the background-subtracted exponent is not a Xiong parameter.

All 21 `FE-*-BCC_A2-Kozlovskii2019-*` records in [Fe/volume](../datasets/1-unary/Fe/volume/)
are disabled (664 scalar entries). Fe:VA 1:3. No supported direct fit to
these trace edges, transformed quantities or fixed-length derivatives.
Tables, scaling and replots are dependent; no independent absolute density
measurement or new VM series. Fig. 3's phase is a comparison index only.

## Numerical audit

* [Table 3](Kozlovskii2019-table3.csv), p. 5: 32 rows. Multiply α, β and
  strain by 10⁻⁶, 10⁻⁵ and 10⁻⁶ respectively. Using printed 7875 kg/m³
  at 293.15 K, the relations above reproduce densities within 0.75 kg/m³
  and β within 0.0051 in printed units. At 130 K α = 6.64 and β = 2.00;
  at 1042.70 K α = 13.58 and β = 4.03 in those units.
* [Table 2](Kozlovskii2019-table2.csv), p. 4: region r gives α in
  10⁻⁶/K as the polynomial with ascending coefficients plus the optional
  power term below. JSON values store the constant terms, conditions index
  lower endpoints; all coefficients and upper endpoints are in `source`.
  Use numerical kelvin T as printed here, not Eq. 1's t = T − 273.15.

$$
10^6\alpha_{\rm paper}=\sum_{i=0}^{3}c_{ri}T^i+
A_r\left|\frac{T-1042.7}{1042.7}\right|^{a_r}.
$$

* With no power term in regions 1–4 and 9 the tabulated α agrees within
  0.0051. In regions 5–8 calculated minus printed α is −0.103 to −0.095
  in micro/K (13.4791 vs 13.58 at Tc). Right minus left at 286, 580,
  776, 1004, 1042.44, 1042.7, 1043.36 and 1052 K is respectively
  −0.00053, +0.00061, −0.00540, −0.06335, −0.00471, 0, −0.02075 and
  +0.11293 micro/K. Keep both sides; do not force continuity.
* Piecewise integration from 293.15 K minus tabulated strain gives
  +0.38 ppm at 130 K, −1.76 at 1000 K, +44.42 at Tc and +49.46 at
  1180 K. Even trapezoidal integration of Table 3 α from 1000 to 1050 K
  gives 736.76 ppm versus the printed strain increment of 683 ppm.
  Request original reduction and coefficients; do not infer a correction.
* [Table 1](Kozlovskii2019-table1.csv), p. 3: Eq. 2 uses ln(Ymag) =
  ln(A) + a ln|τ|, after a 1060–1100 K linear paramagnetic background
  and subtraction at Tc. Printed “A” values 3.13, 10.36, 8.33, 0.78
  match **ln** of the Table 2 amplitudes, not the amplitudes themselves.
  Below Tc, Table 1 assigns exponent 0.70 nearer and 1.58 farther;
  Table 2 and the steeper near-Tc solid line in Fig. 2 imply the reverse.
  Above Tc, the Table 2 switch is at |τ| ≈ 0.000633, not Table 1's
  0.001. Equal-power crossings are ~0.000270 below and ~0.000610 above.
  Preserve the inequalities and both conventions; no exponent selection.

### Link to [Abdullaev (2020)](Abdullaev2020.md)

Abdullaev reports the same ingot but ≥99.98 mass% starting Fe and BeO
preparation versus 99.95 wt.% and corundum here. Intermediate remelting,
assay basis and specimen identity require confirmation. Treat as one
calibration group. All 19 common α temperatures in the two Table 3s
have identical printed β. Using 7871.7 kg/m³ from the 2020 room measurement
instead of 7875 reproduces the 2020 α densities within 0.58 kg/m³.
Extending 13351 ppm at 1180 K by 1.4 K at 15.64 ppm/K gives 7564.16
kg/m³ vs 7564.2 reported at 1181.4 K. This is a consistency check only:
the last 1.4 K and exact extrapolation method are unmeasured here.

## Figure recovery

Stack the six `pdfimages -png` strips for each PDF page 3–5 in extraction
order (908×677, 1276×948, 1278×948). Pixels from top left, axes linear.
Allow ~2–4 px for isolated symbols, more for overlaps and trace width.
Sample counts are not independent observation counts.

* [Fig. 1](Kozlovskii2019-fig1.csv): 153 columns x = 83:5:838 plus 840.
  First/last grayscale pixels <128 in 100 ≤ y < 590 (y < 400 above
  x = 500 to exclude Tc arrow). T = 200 + 800(x−130.5)/582.5;
  α in micro/K = 6 + 12(583−y)/487.5. Edges include line thickness.
  Readable span ~135–1174 K; retain nominal 130–1180 separately.
* [Fig. 2](Kozlovskii2019-fig2.csv): 102 selected open-circle centers or
  crowded trace readings. u = −12 + 8(x−75)/910; below Tc use left
  (392−y)/80.9, above use right (215−y)/72.7. Treat horizontal label
  as ln|τ| per Eq. 2. Implied T = 1042.7(1 ± exp(u)); extra digits
  distinguish log positions, not thermometry. Solid/dashed fits duplicate
  the scaling analysis. Log ordinate convention unresolved.
* [Fig. 3](Kozlovskii2019-fig3.csv): 110 approximate secondary readings.
  T = 1400(x−78.5)/1127; α in micro/K = 3 + 15(846−y)/683.
  Series 1–9: filled circle, open square, open up triangle, star, diamond,
  open circle, filled down triangle, filled left triangle, open down
  triangle. Overprinted identities tentative. Series 10 repeats this work.
  Do not assign points above α stability to FCC or treat the claimed
  10–15% disagreement with [8,10] as verified.

## Reference audit (p. 6)

DOI identities checked using Crossref/OpenAlex; primaries still required
for comparison. See [Fe leads](future-sources/Fe.md#kozlovskii-2019).

* [1–5] `Hixson1990FeNi`, `Akoshima2013Diffusivity`, `Saxena1994Fe`,
  `Saxena2000Fe`, `Nguyen2004Fe`: transport/high-pressure context.
* [6,7] Carr thesis and Laquer report unresolved. [8,9] resolve to
  `Hidnert1932Pb` and `White1962Pb` on **lead**; [10] `Andres1961Expansion`
  low-temperature methods, high-T attribution suspect. [11] Honda–Okubo
  unresolved. [12] `Andres1963Expansion` concerns rare earths and is 1963,
  not 1961. These bibliographic conflicts do not identify the plotted material.
* [13] `TouloukianEtAl1975Expansion` evaluation, verify Fe pages and
  overlap. [14] Novikova monograph, edition and source chain unresolved.
* [15] `Kozlovskii2015Dy` method. [16,17] `KroegerSwenson1977Expansion`
  and `Kirby1991Pt` calibrants. [18] `Dolejsi1981Gd` scaling precedent;
  [19] probable `Kozlovskii2015Gd` (English 823–828 vs cited 671).

[MP 2026.09.28](MaterialsProject.md) mp-13 static elasticity, absent BCC
phonons and failed FCC elasticity do not resolve thermal expansion.
[COST 507](COST507-1998.md) Fe appendix and separate frozen TDB are not
experimental traces.
