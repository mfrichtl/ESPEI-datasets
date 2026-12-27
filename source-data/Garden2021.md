# Garden & Guillou (2021): heat flow during structural relaxation

[Thermodynamics of Glasses](https://doi.org/10.1002/9781118801017.ch3.2),
Encyclopedia of Glass Science, Technology, History, and Culture I,
§3.2, pp. 261–271 (PDF 1–11), `GardenGuillou2021`.
Supplied SHA-256 `de6dde1801b6ee46d7a67acc9d61a3d7ab6efc380bcb105978b6eccd34b4276a`.
No optimization or Fe observations. The chapter resolves which derivative
to use in the [Benigni 2021 reconstruction](Benigni2021.md).

## Calorimetry and entropy are separate balances

The chapter uses an extensive reaction advancement in mol. Here x is a
dimensionless structural fraction and G, H and affinity A are per mole
of material. Use one normalization throughout, T in K, time in seconds,
and pressure in Pa. For one internally relaxing coordinate (Eqs. 3–4):

$$
dG=-S\,dT+V\,dP-A\,dx,\qquad A=-G_x,\qquad
S=-G_T|_{P,x},\qquad H=G+TS.
$$

$$
dH=T\,dS+V\,dP-A\,dx,\qquad
\dot S_i=\frac{A\dot x}{T}\ge0.
$$

With a uniform sample temperature, constant pressure and only pressure
work, Eqs. 12–14 (p. 267) give the heat absorbed and apparent scan Cp:

$$
\dot Q=\dot H=C_{P,x}\dot T+H_x\dot x,\qquad
C_{P,\mathrm{scan}}=C_{P,x}+H_x\frac{\dot x}{\dot T},
\quad C_{P,x}=-TG_{TT}|_{P,x}.
$$

Use heat flow at holds and reversals. Do not add the dissipated power
again. Eq. 15's intervening bounds describe ordinary cooling, not a
general constraint: Fig. 2 reheating overshoots the liquid baseline.
On reheating x can initially decrease. Negative recovery contributions
are allowed even while internal entropy production is positive.

$$
\Delta S=\int\frac{\dot Q}{T}\,dt+\int\frac{A\dot x}{T}\,dt.
$$

Eqs. 8 and 17–19 use a calorimetric entropy contribution relative to a
glass baseline. The exchange integral alone need not be a state entropy
change. Eq. 20 motivates checking the magnitude of A relative to Hₓ
where x changes; integrate both terms, especially near cancellations.
Zero production alone cannot distinguish a frozen glass from equilibrium:
the former can have nonzero affinity and zero flux. Table 1 describes
instantaneous states; a sequence of equilibrium solutions at different
T need not have the same x.

### Check against Benigni

For Benigni's affine gap a + bT and constant regular W (zero in the
2021 example), using the [Angell–Moynihan convention](Angell2000.md):

$$
A=-[a+bT+RT\ln(x/(1-x))+W(1-2x)],\qquad
H=H_0+ax+Wx(1-x),\quad H_x=a+W(1-2x).
$$

For a general gap g replace a in H by g − Tgₜ, and include −Txgₜₜ
in the frozen Cp. Thus frozen Cp need not equal the zero-excitation
reference. The total derivative of G along a scan would instead give
Benigni Eq. 25's path-dependent enthalpy:

$$
G-T\frac{dG}{dT}=H+TA\frac{dx}{dT}.
$$

The additional term vanishes on fully equilibrated or frozen branches.
Use the **state H** for recovery; this does not identify the code behind
Benigni's published graph.

Independent continuous integration of Benigni's B₂O₃ example: same
`*Benigni2021-table6.json` and `*Benigni2021-table5-AGL.json` in
`datasets/2-binary/B-O/evaluated/`, R = 8.314462618 J/(mol atoms K),
a = 15248.47522169 J/mol atoms, b = −0.75R. Start internally equilibrated
at 700 K, cool to 310 K and reheat to 700 K at 10 K/min each, no hold.
Integrate x, exchange and production with Radau in T (separate legs,
relative tolerances 1e−8 and 1e−10, absolute 0.01 times each tolerance):

$$
x_e=[1+\exp((a/T+b)/R)]^{-1},\quad
T_f=\frac{a}{R\ln[(1-x)/x]-b},\quad
\tau=7\,10^{-12}\exp\left[\frac{11600}{T\ln(T_f/286)}\right]\ \mathrm{s}.
$$

$$
x'=\frac{x_e-x}{\tau\dot T},\quad
S_{\rm ex}'=\frac{ax'}{T},\quad S_i'=\frac{Ax'}{T},\qquad
S_{\rm struct}=-bx-R[x\ln x+(1-x)\ln(1-x)].
$$

Primes mean derivatives in scan T, excluding the common thermal
background. Cumulative changes in J/(mol atoms K) relative to the start:

| Endpoint | x | Exchange | Production | State entropy change |
|---|---:|---:|---:|---:|
|310 K|0.072422|−1.495760|0.006992|−1.488768|
|700 K return|0.133547|−0.015775|0.015774|−0.0000012|

Balance error below 3 × 10⁻¹¹ at both tolerances. The return has a small
lag; it is not an exactly closed cycle. Over 490–620 K reheating at
0.001 K output spacing the configurational Cp minimum and maximum are
−0.496 and 16.680 J/(mol atoms K), peak at 582.805 K. This independently
confirms the fine-step state-H result. The oxide law is not an Fe law.
Eq. 16 guarantees dissipation for a convex G and positive τ; for multiple
wells, verify the sign locally rather than driving across barriers by fiat.

## Graph and table archive

[Raw selections](Garden2021.csv): 27 disabled `*Garden2021*.json`
records, 407 entries including 376 trace readings. Render pages 4–10
via `pdftoppm -scale-to-x 1174 -scale-to-y 1566 -png`. From upper left,
linearly interpolate pixel centers between calibration anchors
x0,y0,x1,y1,a0,b0,a1,b1. Allow several pixels, more on overlaps.
Graphical resolution is not experimental uncertainty. Do not infer
chronology from marker spacing. The Fig. 4 inset intersection is a
separate graphical summary with its calibration in the record.

* Fig. 1 schematic. Table 2 (p. 266) contains **six** materials despite
  the caption. Preserve silica's strict bound, the anorthite range and
  the two missing fields. No row-level sources, history or explicit molar
  normalization beyond the heading. TK and VFT T₀ differ by up to 19 K
  in paired entries; neither is a measured arrest criterion.
* Figs. 2–4 and 6: PVAc repeat unit C₄H₆O₂. Sample J/K and J, not
  molar units. The Fig. 2 glass and liquid fits, Fig. 3 subtraction and
  Fig. 4 integral share the same calorimetry. Trapezoidal integration
  of selected Fig. 3 cooling points gives −7.28 J versus about −7.3 J
  in Fig. 4. Inset M is near 309 K; Table 2 lists Tg = 301 K.
  At about 314.8 K Fig. 2 heating reaches 0.705 J/K versus the fitted
  liquid near 0.637 J/K. The ±1.2 K/min protocol belongs to Fig. 2.
* Fig. 6: 72 h at 297 K increases the sampled reheating peak from
  0.706 to 1.294 J/K. Linear interpolation and trapezoidal integration
  of aged minus unaged over 296–320 K give about **0.71 J net**,
  versus 1.34 J counting only positive differences. This is a partial
  area, not a reported total. The scan rate is not specified numerically.
  Unaged heating and cooling appear to overlap Fig. 2 evidence; do not
  count again. Verify the mass and histories before conversion.
* Figs. 5 and 7: o-terphenyl C₁₈H₁₄, lattice-hole **simulations** [19].
  The Fig. 5 inset has one cooling maximum near 243 K and two heating
  maxima near 241 and 245 K; one variable can produce two peaks.
  Fig. 7 at 229.5 K shows reduced affinity moving from about −0.30 to
  −0.07 during aging. No duration stated; 72 h is for PVAc only.
  The p. 269 arrow reference to Fig. 6 appears to mean Fig. 7.

[References](Garden2021-references.csv): 26 slots, 15 mapped keys.
Check [8,19] for kinetic pressure paths and model inputs, [20,21] for
entropy-cycle bounds and [22–24] for memory and multiple timescales.
See [Fe](future-sources/Fe.md), [PVAc](future-sources/C-H-O.md) and
[o-terphenyl](future-sources/C-H.md).

## How to improve the fit

1. Benchmark the heat-flow calculation against recovery areas, cooling,
   holds and reheating, not a bound between glass and liquid Cp. Resolve
   Fig. 6 history and input overlap before quantitative use.
2. For Fe require the same frozen and relaxed thermal reference and
   explicit preparation when comparing crystallization enthalpies. Keep
   a history-dependent residual entropy separate from the ideal reference.
3. Before adding another structural variable, match timescales and
   extrapolations for volumetric expansion, isothermal compressibility
   and Cp. The [single-coordinate identity](Benigni2023.md) applies to
   matched relaxed-minus-frozen responses. A Prigogine–Defay ratio above
   unity from mixed protocols alone does not establish extra coordinates.
