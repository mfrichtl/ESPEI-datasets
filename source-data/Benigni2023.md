# Benigni (2023): regular two-state liquids

[Calphad 83, 102627](https://doi.org/10.1016/j.calphad.2023.102627),
`Benigni2023Regular`. Supplied [HAL v1](https://hal.science/hal-04418890v1)
SHA-256 `3ec42082310372d76159744a4b686d2719c33747c6d5d8bc222f6e656914d8a7`.
The cover offsets author pages by one. The author used Python/NumPy;
there is no TDB (p. 30). No optimization here. This is a methods and
source audit, not a new assessment of the example materials.

## What changes for Fe?

Table 1 (p. 11, PDF 12) compares **ideal** descriptions, not fitted
regular interactions. Figs. 3–4 reuse them. With T in K, R = 8.314462618
J/(mol K), gap g in J/mol and x the excited fraction:

$$
g=A+BT+CT\ln(T/\mathrm K),\quad x_e=(1+\exp(g/RT))^{-1},
\quad C_{p,e}-C_{p,A}=-Cx_e+\frac{x_e(1-x_e)(A-CT)^2}{RT^2}.
$$

At the common SGTE comparison temperature 1811 K:

| Table 1 source | x at equilibrium | Cp above its own background, J/(mol Fe K) |
|---|---:|---:|
| [7] Tolochko–Ågren | 0.521 | 1.74 |
| [10] Chen–Sundman | 0.280 | 15.07 |
| [11] He et al. | 0.305 | 15.35 |

These are model decompositions, not absolute heat capacities or measured
populations. [10,11] repeat the gaps in the Fe `ASSESSED_MODEL_COEFFICIENTS`
records; use those primary inventories for complete comparisons. [7] is
an Fe–B study; verify the unary limit. The SGTE 13806 J/mol is a common
denominator, not three fusion experiments. Using printed ratios, the
mean and sample SD of −B/ΔSfus are **0.580 and 1.430** for all 21,
**0.994 and 0.378** for the 18 excluding starred Al, C and Zn. Only the
latter reproduce p. 11's “1 ... 0.4”. Some B values are imposed. Also,
when C is nonzero, −B alone is not the excitation entropy.

## Stability and heat flow

Eqs. 45–58 and 74–87 use an internal fraction, not a conserved alloy
composition. For constant molar interaction w in J/mol:

$$
G=G_A+xg+RT[x\ln x+(1-x)\ln(1-x)]+wx(1-x).
$$

$$
F=G_x=g+RT\ln\frac{x}{1-x}+w(1-2x),\qquad
D=G_{xx}=\frac{RT}{x(1-x)}-2w.
$$

Compare G at **all** local minima. A stationary root with negative D is
unstable. At g = 0, x = 1/2 is stable for w below 2RT, critical at
equality, and separates two equal minima above it. Positive w alone
does not imply a transition. For the Figs. 5–6 example, g = 5000 − RT
gives 601.36 K and critical w = 10000 J/mol; w = 11000 splits the minima.
The earlier Fe pair control instead sums four independent pair states
with mismatch W:

$$
G_{\rm pair}-G_A=-\frac{RT}{2}\ln[1+2e^{-(g+W)/RT}+e^{-2g/RT}].
$$

For finite smooth g and W this is analytic at positive T. The two
interactions have the same first-order free-energy correction at zero
coupling (coefficient xₑ(1−xₑ)), but the pair has no collective
instability. Its poor holdout performance cautions against weak positive
coupling without ruling out the regular model.

For an evolving fraction at constant pressure with only pressure work,
differentiate state enthalpy, as in the [2021 audit](Benigni2021.md):

$$
h=g-Tg_T,\quad H=H_A+xh+wx(1-x),\qquad
\dot H=(C_{p,A}-Txg_{TT})\dot T+[h+w(1-2x)]\dot x.
$$

Freezing removes redistribution but leaves −Cx in the Table 1 model.
Constant w cannot repair its low-T entropy divergence at fixed nonzero x.
This paper supplies no Fe arrest law. With multiple wells, relaxation
toward a distant global minimum can initially **increase** G; check
nonnegative dissipation and specify barrier crossing separately.
The speculative low-entropy liquid on p. 29 does not establish a
separate equilibrium glass phase in Fe.

## Independent pressure checks

Table 2 (p. 24, PDF 25) uses absolute p in Pa, constant ΔE (J/mol),
ΔV (m³/mol), ΔS (J/mol K) and w. With L in J/(mol K), on a stable
or metastable stationary branch:

$$
g=\Delta E+p\Delta V-T\Delta S,\quad L=\Delta S-R\ln\frac{x}{1-x},
\quad x_T=L/D,\quad x_p=-\Delta V/D,\quad V=V_A+x\Delta V.
$$

$$
\delta C_p=\frac{TL^2}{D},\quad V\delta\alpha=\frac{\Delta V L}{D},
\quad V\delta\kappa_T=\frac{(\Delta V)^2}{D},\quad
\delta C_p\,\delta\kappa_T=TV(\delta\alpha)^2.
$$

Here δ is relaxed minus frozen at the same state, α volumetric and
κ isothermal. The identity is a test for a single relaxing coordinate,
not an identity for total properties. Even w = 0 gives pressure response
when ΔV differs from zero. A pressure-dependent w also contributes
its pressure derivative times x(1−x) to volume (Eq. 78).

$$
p(x,T)=\frac{TL-\Delta E-w(1-2x)}{\Delta V},\quad
T_c=\frac{w}{2R},\quad p_c=\frac{T_c\Delta S-\Delta E}{\Delta V},
\quad x_{\rm sp}=\frac{1\pm\sqrt{1-T/T_c}}{2}.
$$

* **Te [57]**: ΔE = 41 × 4.184, ΔV = −1.5 × 10⁻⁶, ΔS =
  −0.154 × 4.184, w = 2.01 R × 737.15. At 510 °C the x = 0.5
  and 0.8 contours reach 4.508 and 15.409 kbar, matching Fig. 10.
  The formal critical point is 740.84 K, 4.326 kbar. This is a
  consequence of the parameters, not the higher-pressure result [80].
  The metallic Te(III) assignment relies on transport assumptions.
  The black melting line is a cubic fit to [78], not a calculated
  solid–liquid equilibrium. Verify branch selection near the critical
  point before interpreting the fan of straight contours.
* **H₂O [61]**, per mole molecules: ΔE = 1940, ΔV = −4.5 × 10⁻⁶,
  ΔS = 0.98 R, w = 3610. Critical point 217.09 K, 38.02 MPa.
  At 135 K spinodals are 322.38 and 50.95 MPa, versus the approximate
  320 and 50 MPa jumps in Figs. 12–13. Equal minima occur at **186.67
  MPa**. Do not equate a pressure-cycle jump with coexistence. [90]
  informed [61]; this is not predictive validation. Eq. 95 uses
  a specific-volume background in cm³/g with pressure in MPa:

$$
v_A=1.09\exp[-8\,10^{-5}(p_{\rm MPa}-p_{0,\rm MPa})].
$$

Convert molar ΔV to that mass basis before addition. Fig. 11a at
101325 Pa with 75.25 J/(mol K) background gives 114.35 J/(mol K)
at the maximum (230.83 K), below the displayed Cp measurements.
Re-solving F = 0 at 235, 250, 270 and 300 K with centered differences
(±0.001 K, ±100 Pa) verifies both population derivatives within 1e−7
relative. Figs. 11b–c add 0.0003 K⁻¹ and 0.00008 MPa⁻¹. Exact
reproduction of their denominators requires the unavailable sixth-degree
density polynomial fitted to 495 points [83,84]. Do not transfer the
135 K ice background to atmospheric liquid water.

## Archive and limitations

[Transcription](Benigni2023.csv): 29 disabled `*Benigni2023*.json`
records, 306 entries including 141 selected graphical readings.
Tables and analytic models take precedence over duplicate curves.
The 14 elemental Table 1 records preserve the printed ratios and
group the descriptions by element. Figs. 1–2 and 5–9 are generic
illustrations, not observations. For graphical points render PDF
25–28 via `pdftoppm -scale-to-x 1117 -scale-to-y 1698 -png`; use
upper-left pixel origin and interpolate linearly between the two
pixel anchors and corresponding two data anchors in `calibration`
(x0,y0,x1,y1,a0,b0,a1,b1). Allow several pixels, more for overlapping
symbols. Decimal precision records the transformation only.

* Fig. 10: [78] triangles and [79] circles, kbar × 10⁸ to Pa;
  output °C, not K. The near-axis circle is approximate.
* Fig. 11: [85] circles, [86] triangles, [87] crosses, [88] diamonds;
  dense Cp overlap limits assignments. [83] expansion and [89]
  compressibility are separate reductions. Nominal atmospheric pressure.
* Fig. 12: [90] circles at 135 ± 5 K, GPa × 10⁹ to Pa.
  Geometric limbs follow the arrows; the repeated compression cannot
  be separated reliably. Fig. 13 repeats the jumps. No marker is a
  new independent observation, and no archival phase tag defines a model.

[Reference inventory](Benigni2023-references.csv): 102 entries,
51 mapped keys. Printed locator extractions can contain page footers.
Use the matched DOI for [1,10], volume 251 for [3]; [40] has an
incongruous chapter DOI and [74] a 2004 vs 2003 edition/date discrepancy.
Unmatched leads require parent verification. See [Fe](future-sources/Fe.md),
[Te](future-sources/Te.md) and [H–O](future-sources/H-O.md).

## How to improve the fit

1. For Fe compare the ideal reference with a single constant interaction
   only after checking the frozen low-T gap. Require gains on withheld
   drop increments and direct Cp without degrading fusion or hot-pulse
   enthalpy. Screen for spurious extra minima across the full range.
2. Test a volume contrast separately from w. Check matched density,
   expansion and sound using a common background, accounting for
   adiabatic conversion and whether the probe permits relaxation.
   An already fitted total liquid EOS can double count these effects.
3. Require rate-dependent evidence before adding arrest kinetics and
   test alloy transfer before adoption. Neither the water hysteresis
   nor the Te transport calibration constrains Fe kinetics.
