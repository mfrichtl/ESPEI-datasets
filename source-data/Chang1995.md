# Chang et al. (1995) — Ringberg Group 3: Estimation of Enthalpies for Stable and Metastable States

[Calphad 19(4), 481–498](https://doi.org/10.1016/0364-5916(96)00004-1),
`ChangEtAl1995RingbergGroup3`. PDF page + 480 = print. Inspected SHA-256
`3a188683b3edb1af7bee4ef90de9e8c22c0f641210435d0083654ac6cb70a740`.
Crossref gives the shared workshop title and pages; p. 481 supplies
the subtitle, eight members in order, leader Juan M. Sanchez, and PII
S0364-5916(96) 00004-1. This resolves the [preface index](SundmanAldinger1995.md)
and the conflicting DOI in He et al. (2022), ref. 22. Issue year 1995,
copyright 1996.

## What the energies mean

Sections 1–3 distinguish a symmetry-constrained static energy, a local
metastable minimum, and an extrapolated unary function used in an alloy.
At fixed volume, varying both equal transverse axes by the same amount
gives (Eqs. 1–3; the partial with respect to a is per transverse axis):

$$
a\,\delta c=-2c\,\delta a,\qquad
\delta E=2\,\delta a\left(\frac{\partial E}{\partial a}
-\frac ca\frac{\partial E}{\partial c}\right).
$$

The first variation vanishes for the cubic elemental BCC and FCC points
at axial ratios 1 and √2. The curvature can be negative. A minimum on
one path does not exclude instability in another mode. The decorated
structure matters: cubic CsCl retains the stationarity constraint, but
tetragonal L1₀ need not at the FCC metric. In Fig. 2 even the Fe curve
has a **maximum** near BCC. The report does not specify the magnetic
solution and volume needed to compare this with ferromagnetic α-Fe.
Do not infer instability of the experimental ground state or use this
curve to fix the FCC–BCC offset. There is no amorphous Fe enthalpy here.

The authors favor assessed lattice stabilities for equilibrium calculations
where a physical model of instability is lacking. Their example changes
metastable extensions dramatically without changing the stable diagram.
The liquid persisting to 0 K on p. 488 concerns the restricted FCC/liquid
comparison; it does not establish unrestricted equilibrium or glass arrest.

## Cr–Ni reconstruction (pp. 486–488)

The [Cr–Ni](future-sources/Cr-Ni.md) records preserve the text and figure
separately. At chromium mole fraction x above the approximate threshold
0.65, the assumed linear instability temperature is

$$
T_i(x)=1500\,\mathrm K\,\frac{x-0.65}{1-0.65}.
$$

The pure Cr endpoint is arbitrary. The reported 0 K FCC minus BCC estimates
are 37 (static) and about 7 (assessed) kJ/mol; 30 is their difference, not
a third observation. With T and θ in K, f = 1/3, hypothetical θ = 640 K,
softened θ = 340 K, the printed thermal term and Eqs. 4–5 give

$$
F_{\rm print}(\theta,T)=RT[1-\exp(-\theta/T)],\qquad
K(x)=F(640,T_i)-F(340,T_i).
$$

$$
\Delta G=
\begin{cases}
F(340,T)-F(640,T)+K(x)/(1-f), & T<T_i,\\
\dfrac{f}{1-f}K(x)(T_i/T)^q, & T>T_i .
\end{cases}
$$

The correction is zero below the critical composition. Eq. 5 prints
q = 1, but the adjacent text twice specifies 2 without physical justification.
Test both powers and, separately, the standard three-mode thermal Einstein
expression without zero-point energy:

$$
F_{\rm test}(\theta,T)=3RT\ln[1-\exp(-\theta/T)].
$$

In each case use the same F in both branches and K, with its zero-T
limit zero. R = 8.314462618 J/(mol K); results below in kJ/mol atoms.
All inputs fixed, no optimization or weighting. These are diagnostic
calculations, not corrections to the source.

| x | Printed zero-T limit | Test zero-T limit | First Fig. 11 sample (T in K) |
|---|---:|---:|---:|
| 0.70 | 0.41 | 1.42 | 1.29 (11) |
| 0.80 | 1.76 | 10.31 | 10.31 (37) |
| 0.90 | 2.38 | 20.17 | 20.30 (20) |
| 1.00 | 2.70 | 30.19 | 30.18 (17) |

Over the 43 selected Fig. 11 coordinates, maximum absolute discrepancies
are 27.47 for either printed-F variant, 2.46 for test F with q = 1 and
0.37 for test F with q = 2. At 4000 K for Cr the test predicts 3.77
versus 1.42 for powers 1 and 2; the last readout is 1.50 near 3997 K.
This identifies a plausible reconstruction, not the authors' code.

Both limits of ΔG equal fK/(1−f) at the join. With
D(T) = F(640,T) − F(340,T), the slopes at fixed composition are

$$
\Delta G'_-= -D'(T_i),\qquad
\Delta G'_+=-\frac{qfK}{(1-f)T_i}.
$$

For pure Cr and the squared test they are −15.64 and −13.42 J/(mol K).
Thus a visually smooth join need not conserve entropy or enthalpy.
Do not install this construction as a thermodynamically smooth continuation.

## Numerical archive

[CSV](Chang1995.csv) joins on basename and one-based row to
`datasets/*/*/evaluated/*-Chang1995-*.json`. 108 disabled records,
637 entries (618 graphical selections). Comparisons, model assumptions
and calculations only. No direct experimental objectives. P unspecified;
indexing conventions in JSON. Structure and path labels are archival.
For pp. 490–498, render PDF 10–18 using `pdftoppm -scale-to-x 1120
-scale-to-y 1600 -gray -png`. Pixels are full-page, origin top left.
Pick separable marker centers and sample drawn curves, allowing several
pixels for skew, width and symbol overlap. Decimal places reflect mapping
only. Calibration stores three pixel pairs followed by x₀,x₁,y₀,y₁:

$$
r=r_0+u(r_1-r_0)+v(r_2-r_0),\qquad
x=x_0+u(x_1-x_0),\quad y=y_0+v(y_1-y_0).
$$

- Fig. 1: categorical element, use only y. Preserve the **FCC → BCC**
  and **FCC → CPH** directions, not the reverse. Squares [2], triangles
  [3], dots [4] per caption (legend “This work”). Closely spaced or
  merged markers omitted, especially row ends. No common temperature or
  magnetic treatment assumed. The approximate HCP c/a ≈ 1.8 in §1
  is shared context, not four independent determinations. Optimization
  reverses the reported sign discrepancy for Nb, not Mo, Ta or W.
- Figs. 2–4: path-specific energy zeros; fixed-volume Bain c/a, Ti at
  four V/Vobs ratios and FCC volume inset, and equiatomic PtTi distortion
  Δ. Keep kJ/mol distinct from eV/atom. The Ti secondary minimum near
  0.9 is compared with Pa, Sn and U; no separate measurements of these
  elements. No pressure inferred from compression. PtTi Δ = 1 uses
  observed AuCd-type ratios, not a fitted equilibrium coordinate.
- Figs. 5 and 8 schematic only. Fig. 5 caption says FCC but curve and
  text say BCC. Figs. 6–7: SGTE Ti minus HCP at the same temperature,
  G in kJ/mol and H in J/mol. Curves begin near 300 K; the text's
  extrapolation to zero is not a plotted zero-K datum.
- Figs. 9–10: **C′ = C₁₁ − C₁₂**, no factor 1/2. Retain Mb as printed.
  Solid curves are random-alloy predictions; open squares and dots
  represent calculations and cluster estimates at nominal stoichiometry
  (use exact x, pixel y). Coincident symbols are dependent. No individual
  B2/B32 assignment for the two equiatomic BCC points. No clear FCC
  L1₀ point. Interpolating the selected random FCC samples gives a zero
  near 0.668 versus the approximate 0.65 used in the text.
- Fig. 11: abscissa converted from thousands of kelvin; x fixed by labels.
  Figs. 12–14: x is chromium mole fraction, Gibbs datum unspecified.
  Fig. 12 dashed identification is problematic: the small dotted-to-lower
  separation near pure Cr is inconsistent with the roughly 9 kJ/mol
  correction expected at 1580 K. Keep the three Cr-rich segments unassigned.
  Separate the modified FCC segment only where distinct in Figs. 13–14.
- Fig. 15: sample selected loci as T versus x, not measured tie lines.
  Skip unresolved line-style overlaps and arrows. Text references to
  Figs. 3–5 on pp. 487–488 appear to mean 13–15.

## Reference audit (p. 489)

[1] `Craievich1994Local`, [2] `Skriver1985`, [3] `KaufmanBernstein1970`
(printed book citation), [4] `Saunders1988Lattice`. [5] Watson and
[7] Craievich & Sanchez unpublished. [6] `Sanchez1984Clusters`;
`Sanchez1993Clusters` is the Crossref candidate at **14013**, not
the printed 13. [8] Pettifor private communication and an apparent
repeat of [4]. [9] Fisher & Dever, titanium proceedings p. 373, verify
edition and scope. [10] `Lee1992CrCarbides` resolves to *On the stability
of Cr carbides*; verify whether it contains the claimed Cr–Ni assessment.
See [Fe](future-sources/Fe.md), [Ti](future-sources/Ti.md),
[Pt–Ti](future-sources/Pt-Ti.md) and [Cr–Ni](future-sources/Cr-Ni.md).

## How to improve the fit

1. Recover [1] and check magnetic state, volume and independent distortion
   modes before testing Fe promotion energies against held phase equilibria.
2. Identify the actual Cr–Ni seed and resolve the elastic normalization
   and Fig. 12 assignments. Reproduce stable and suppressed equilibria
   independently before considering any correction.
3. Require independent soft-mode or elastic evidence for the assumed line.
   Test one-sided entropy and enthalpy and the undercooled liquid against
   separate calorimetry; the model curves cannot validate their own inputs.
