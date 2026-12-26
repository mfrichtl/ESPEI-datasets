# Ringberg 1995 — joint report from Groups 5 and 6

[Burton et al., Calphad 19(4), 537–553](https://doi.org/10.1016/0364-5916(96)00006-5),
`BurtonEtAl1995RingbergGroup5`. PDF page + 536 = printed page. SHA-256
`5b81dfd30d362275c78f5745a8027af2311cb8d06789d1ae17e6a4a5bd620d79`.
Crossref has the workshop title and page range. P. 537 gives the PII,
six Group 5 members in citation order and Philip Spencer as leader. Read
“Hand Leo Lukas” as Hans Leo Lukas (H. L. Lukas on p. 538). P. 537 says
“Transition” and “on the Periodic Chart”; use the joint heading on
p. 538 (“Transformation”, “in the Periodic Chart”). That page separately
credits L. Kaufman, F. Aldinger, A. Fernández Guillermet, V. Iorish,
W. A. Oates, H. Ohtani, M. Rand and M. Schalin as Group 6 members.
The introduction explicitly says the groups combined their reports.
See the [workshop index](SundmanAldinger1995.md).

## Fusion checks for Fe

P. 548, Eqs. 19–20: empirical entropy of fusion in J/(mol K) for
elemental metals, with melting temperature in kelvin. Select by the
solid at melting. No optimization, weights or validity interval supplied
for this check. For equilibrium fusion at common pressure:

$$
\Delta S_{\rm fus} =
\begin{cases}
7.41+1.55\,10^{-3}T_{\rm fus} & \mathrm{FCC,\ HCP},\\
6.78+0.71\,10^{-3}T_{\rm fus} & \mathrm{BCC},
\end{cases}
\qquad
\Delta H_{\rm fus}=T_{\rm fus}\Delta S_{\rm fus}.
$$

Use the BCC line for δ-Fe. The [class coefficients](Burton1995.json)
give 8.0644 J/(mol K) and 14.588 kJ/mol at 1809 K, compared with
[Orr entropy](../datasets/1-unary/Fe/non-equilibrium-thermochemical/DS/FE-DS-BCC_A2-LIQUID-Orr1967.json)
7.6376 and [Orr enthalpy](../datasets/1-unary/Fe/non-equilibrium-thermochemical/DH/FE-DH-BCC_A2-LIQUID-Orr1967.json)
13.816 kJ/mol. At 1811 K the estimate is 14.607 kJ/mol versus
[Braun](../datasets/1-unary/Fe/non-equilibrium-thermochemical/DH/FE-DH-BCC_A2-LIQUID-Braun1965.json)
14.400. The [Fig. 6 Fe marker](../datasets/1-unary/Fe/evaluated/FE-FUSION_COMPARISON-Fe-Burton1995-fig6.json)
is about 3.55 kcal/mol (14.8 kJ/mol, 4184 J/kcal), crowded beside Cr.
None is independent validation of the trend. The authors mention the
use of such correlations by Saunders et al. for SGTE. Do not infer
an amorphous enthalpy, a liquid excitation gap or a glass transition.

Eqs. 9 and 23 suggest a consistency check linking volume and fusion:

$$
\gamma_G=\frac{\alpha V_m B_T}{C_V},\qquad
S_{\rm fus}=\nu R\ln Z+\gamma_G C_V\frac{\Delta V}{V}.
$$

Use volumetric expansivity, isothermal bulk modulus, constant-volume
heat capacity and molar volume for the same state and basis; ν counts
atoms per formula unit. No Fe-specific Z, volume denominator convention
or matched input set is supplied. Fig. 10 concerns halides. Neither a
halide intercept nor the BCC cryogenic Grüneisen parameter establishes
the Fe melting response. Check the parent before any numerical use.

## Evidence and limitations

[Raw archive](Burton1995.json): 148 selected plot coordinates. For the
30 assigned Fig. 6–7 points, one disabled `*-Burton1995-fig*.json`
per substance under `datasets/*/*/evaluated/` stores the fusion ordinate
or abscissa and companion solid enthalpy together. Other samples remain
in the archive only. No new experimental inputs. Question marks mean
uncertain identity; null means class-only readout. Neither repeated
compilations nor two axes of one point are independent measurements.

Render PDF pp. 13–15 at 2240 × 3200 px with `pdftoppm -scale-to-x 2240
-scale-to-y 3200 -png`; convert to grayscale. Crop with Pillow (left,
top, exclusive right and bottom) at (405,512,1900,1510), (505,655,1830,2010)
and (530,640,1280,1260), respectively. Apply `thumbnail((850,720))`
only to the second crop. Pixel origin top left of each resulting view.
Samples store label, pixel pair, then axis pair. Calibration arrays are
u₀,v₀,u₁,v₁,x₀,y₀,x₁,y₁; linear interpolation on each axis separately:

$$
x=x_0+(x_1-x_0)\frac{u-u_0}{u_1-u_0},\quad
y=y_0+(y_1-y_0)\frac{v-v_0}{v_1-v_0}.
$$

Allow several pixels for symbol width, skew and overlap. Decimal places
are arithmetic only. Skip merged labels and closely superposed symbols
where not separable. No regression lines sampled.

- Figs. 1–4: German ceramics industry survey of systems of interest,
  not phase or property observations. Table 1 and Fig. 5: model choices
  and schematic order parameters, not measured order curves. P. 546
  describes roughly ten-unit-cell regions with local 1:1 order in
  Pb₃(Mg,Nb₂)O₉. Its proposed glass-like Cp is conjectural.
- Fig. 6: solid enthalpy at melting (zero unspecified) vs fusion heat,
  both kcal/mol. Fig. 7 reverses the axes: fusion heat then solid
  enthalpy increment from 298 K, both J/g-atom. Do not silently convert
  to per mole of formula. Parent tables, temperatures and uncertainties
  absent. Eq. 21 is held pending verification of the mass basis and
  coefficient scaling against Kazragis; Eq. 22 is not a fitted Cp series.
- Figs. 8a,b: HCP to BCC/FCC; entropy in J/(mol K), enthalpy in kJ/mol.
  Figs. 9a,b: melting BCC and close-packed metals. Entropy in J/(mol K);
  the enthalpy axis prints an entropy-like unit (“J mol K⁻¹”). Retain
  scale numbers only. No element assignments or stable/metastable split
  by inference. Fig. 10: fractional volume change and entropy in
  cal/(mol K); keep anonymous pending the parent legend and basis.

## Implications for modeling

Pp. 541–545 separate 298 K compound formation from 0 K atomization to
monatomic gas. The FeTi example concerns error cancellation with matched
structures, not an observed formation energy. Keep cohesive energy,
isothermal modulus and derivatives, expansion, vibrational entropy,
low-temperature Cp and electronic contributions separate. P. 552
suggests exploring Rose-type estimates of Birch–Murnaghan parameters
for **solids**. Check Eqs. 14–18 against Rose and Vinet before use,
including compression sign and the zero-pressure derivative. This does
not select a new liquid Fe equation of state.

Pp. 546–547 distinguish bilinear coupling of same-symmetry order parameters
from biquadratic coupling permitting distinct transitions. A structural
population and a magnetic moment need not have the same symmetry. Neither
the example nor the phase-transition trends establish a kinetic arrest law.
The report recommends preserving objective weights, parameter counts and
fit sequence for reassessment when subsystem descriptions change.

## Reference audit (pp. 552–553)

Verified bibliographic matches use `Burton1995Ref` plus the tag:
82Tal, 84Ros (printed 84Rus), 85Fer, 86Vin, 87Vin, 88Fer, 89Daw,
89FerA, 89FerB, 89Tom, 91Fer, 92Fer, 93Tos, 94Cot, 94Kro, 95Pre.
88Sau reuses `Saunders1988Lattice`. For 93Tos use all three printed
authors and the DOI's volume/year, not the erroneous printed combination.
Metadata is not primary property verification.

Unresolved: 76Kaz (fusion), 81Nav (bonding chapter), 85Sal (Landau,
candidate 10.1007/BF01046833), 87Pet and 89Maj (electronic structure
chapters), 92Akd (halides; check spelling), 93Boy (SCAD, candidate
10.1080/00150199308008690), 93Kub (Materials Thermochemistry, sixth
edition, ch. 3), 94Car (ordering), 95Ced (in preparation alongside a
journal locator). Check [Fe](future-sources/Fe.md), [Al](future-sources/Al.md),
[C–Fe](future-sources/C-Fe.md) and [Ca–Cl](future-sources/Ca-Cl.md).

## How to improve the fit

1. Resolve the 0.58 kJ/mol difference between the two Fe fusion references
   with primary calorimetry and temperature conventions. Test against
   held drop increments rather than adding the class line as another datum.
2. Trace the Fe and Cr markers and the Saunders training set before using
   either compilation as a comparison. Keep both outside the objective.
3. Check matched solid and liquid volumes and local melting slope against
   independent density and pressure evidence before testing Eq. 23.
