# Angell & Moynihan (2000): what does an excitation count?

[Metallurgical and Materials Transactions B 31, 587–596](https://doi.org/10.1007/s11663-000-0095-y).
Supplied PDF SHA-256 `fb67a10b5b9f865a1b87355ad2e5c56cfce1d04fd603f969e9ed71a7f4a4356a`;
printed page = PDF page + 586. Reuse `Becker2014Ref32` ([Becker](Becker2014.md)
[32], [Benigni](Benigni2023.md) [37]); title page confirms Moynihan,
not the truncated metadata surname. No Fe measurements or optimization here.

## Independent checks of Figs. 2 and 5

Eqs. 2–6 use **moles of excitable bonds**, not necessarily moles of atoms.
Let x be the excited fraction, H and S the constant enthalpy and entropy
per mole of excitations, W the interaction, R = 8.314462618 J/(mol K),
and T in K. The reference is the internally equilibrated amorphous ground
state. The disrupted endpoint need not be attainable. Relative to that
reference at fixed pressure:

$$
G=x(H-TS)+RT[x\ln x+(1-x)\ln(1-x)]+Wx(1-x).
$$

$$
G_x=H-TS+RT\ln[x/(1-x)]+W(1-2x)=0,\qquad
D=G_{xx}=\frac{RT}{x(1-x)}-2W.
$$

$$
H_{\rm exc}=xH+Wx(1-x),\quad
\frac{dx_e}{dT}=\frac{H+W(1-2x_e)}{TD},\qquad
C_{p,\rm exc}=\frac{[H+W(1-2x_e)]^2}{TD}.
$$

Use the last two expressions only on a smooth minimum with D positive.
For W = 0 the exact solution and Eq. 3 are

$$
x_e=[1+\exp((H-TS)/RT)]^{-1},\qquad
C_{p,\rm exc}=R[H/(RT)]^2 x_e(1-x_e).
$$

Fig. 5 (p. 594) rounds 2 kcal/mol and 5 cal/(mol K) to 8400 J/mol
and 21 J/(mol K). With those SI labels, the ideal excess Cp maximum
is 20.53 J/(mol bonds K) at 271.20 K. Using 4.184 J/cal gives 20.43
at 270.66 K. At 200 K the rounded model still has x = 0.0741:
the apparent Kauzmann intercept is an extrapolation, not a cutoff.
At infinite T all finite constant W give the same limiting x = 0.926.

| W (J/mol bonds) | x at 300 K | x at 500 K | x at 1000 K |
|---:|---:|---:|---:|
|−3000|0.371|0.592|0.787|
|0|0.301|0.624|0.820|
|3000|0.160|0.684|0.855|
|6650|0.035|0.823|0.895|

The midpoint T = H/S = 400 K is stationary at x = 1/2 for all W.
The critical interaction is 2RT = 6651.57 J/mol; the 6650 curve
is near-critical. At W = 8000 the midpoint is **unstable**. Equal
minima occur at 0.16914 and 0.83086. Solving Gₓ = D = 0 gives
370.63 K (x = 0.7396) and 413.71 K (x = 0.3129), consistent with the
two marked spinodals. The vertical segment is a jump, not a continuum of
stable populations. The 217 K, 380 atm water estimate [10,55] shares
Moynihan's calibration with Benigni; 380 atm is 38.50 MPa, not exactly
the 38.02 MPa from Benigni's rounded parameters.

## Entropy and preparation history

The same steep slope can reflect S or W. For the stable midpoint:

$$
\left.\frac{dx_e}{dT}\right|_{H/S}=\frac{S}{4RT-2W}.
$$

Section III suggests extra local packings or softer vibrations. In
the one-mode classical limit (Eq. 4), the two alternative interpretations
of the same entropy are

$$
S=R\ln p_{\rm pack}\quad\text{or}\quad S=R\ln(\nu_1/\nu_2).
$$

With 21 J/(mol K), this implies about 12.5 alternative packings or
a shift from 140 to 11.2 cm⁻¹ (paper: about 10). Neither is measured.
For a vibrational interpretation use a thermal oscillator difference
instead of extrapolating classical entropy to zero. With the zero-point
difference in the energy offset, one mode per excitation and positive
characteristic temperatures θ₂ < θ₁:

$$
\Delta g_{\rm vib}=RT\ln\frac{1-e^{-\theta_2/T}}{1-e^{-\theta_1/T}}.
$$

This candidate contribution has zero entropy at zero T and approaches
the classical entropy contrast at high T. At fixed x the population
does not redistribute, but the modes still contribute to Cp. Assign
only the remaining degeneracy to a constant entropy term. Do not add
the same contrast to an already excitation-averaged spectrum. The
paper does not establish how many modes change per Fe atom.

Eq. 1 gives a timescale, not an evolution equation:

$$
\tau=\tau_0\exp[C/(T S_c)].
$$

Here τ₀ is a time and C has units of T times configurational entropy.
The often-used liquid minus crystal entropy includes vibrational and
potentially magnetic and electronic differences. It is not automatically
the entropy available for structural rearrangement. A rapidly measured
spectrum can still depend on a slowly prepared frozen population.
The ideal reference, equilibrium liquid, arrested glass and a distinct
low-excitation equilibrium liquid are different constructs.

## Source inventory

[Transcription](Angell2000.csv): 247 entries including 220 graphical
readings. Sixteen disabled `*Angell2000*.json` records contain 143 entries;
the [separate archive](Angell2000-comparisons.json) holds illustrations,
reduced simulations and unresolved m-TCP (104 entries). No fit targets.
Render with `pdftoppm -scale-to-x 1160 -scale-to-y 1632 -png`. Upper-left
pixel origin; calibration x0,y0,x1,y1,a0,b0,a1,b1. Interpolate each
axis between anchors, then exponentiate base 10 for Fig. 3 only.
Selected markers and trace centers, typically ±2–4 pixels, more in
crowded regions. No error bars inferred; check parents before reuse.

* Fig. 1 is schematic. Fig. 2b [14] shows quenched potential minima
  versus starting T, not finite-T enthalpy or measured Ni₃P. Four
  cooling rates retained separately. Do not include the arrested
  plateaus or the imposed Tc/TK = 1.6 extrapolation as equilibrium
  data. The mode-coupling Tc here is not Fig. 5's critical point.
* Fig. 3 [39] plots reduced light scattering, not a normalized phonon
  DOS. F follows [39], not a viscosity slope. The caption says
  metatricresyl **phosphite**; the same group's [1994 abstract](https://doi.org/10.1103/PhysRevB.49.14967)
  says **phosphate**. Verify [39] before assigning stoichiometry.
  The CKN salt proportions yield Ca₂K₃N₇O₂₁. Crossover regions
  with merged lines are not assigned. Source Tg labels do not imply
  matched histories with [Benigni 2021](Benigni2021.md).
* Fig. 4 [43] is an annealing difference spectrum, not an absolute
  vibrational reference. Preserve positive as plotted for modes lost.
  The low lobe near 4 meV is consistent with roughly 30 cm⁻¹; the
  upper one near 34 meV corresponds to about 274 cm⁻¹, not the
  100 cm⁻¹ quotation on p. 591. Check alloy, temperature units
  (quoted Tg 370 K), neutron weighting and normalization against [43].
  Ni₂₆Zr₇₄ is separate from the NiZr₂ excitation estimate. Neither
  quoted frozen fraction is a universal minimum. Ge–Se connectivity
  is a network argument, not a metallic coordination constraint.
* [Reference audit](Angell2000-references.csv): 69 numbered slots,
  80 publisher records, 35 mapped rows including the [46] cross-reference
  to [2]. A DOI may cover only the first part of a grouped citation.
  [4] resolves to 1927, [17] Adam not Adams, [26] first paper 1980,
  [35] check 1979 vs 1983, [39] Sokolov not Sovkolov. [42] private,
  [24b,57] incomplete, [45] reversed pages, [67] in press as cited.

## How to improve the fit

1. For [Fe](future-sources/Fe.md), compare differently prepared pure
   amorphous samples at the same measurement temperature. A change in
   low-frequency weight accompanied by a change in frozen Cp would
   test a vibrational contrast. Check magnetic state, chemistry and
   crystalline fraction before assigning the difference to relaxation.
2. Start with independent excitations and a declared site count.
   Compare affine and thermally populated contrasts on matched fusion,
   drop and Cp evidence. Check frozen entropy and recovery against
   preparation-specific enthalpies. Do not infer the ideal reference
   energy directly from a quenched glass.
3. Profile W only if a discrepancy remains on independent sources.
   Check pressure response and all competing minima; an improved Cp
   slope alone cannot distinguish S from W. Require separate evidence
   for a first-order transition or a kinetic law.
