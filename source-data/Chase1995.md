# Chase et al. (1995) — Ringberg Group 1: crystalline heat capacity

[Calphad 19(4), 437–447](https://doi.org/10.1016/0364-5916(96)00002-8),
`Hallstedt2007RingbergRef1`. Crossref workshop title, PII, pages and
printed group membership checked. Issue year 1995, copyright 1996.
PDF page + 436 = print. SHA-256
`302fcc5bfe3fce4974a77c42d5f149ab65692568240b99926e388112a40382b5`.
[Hallstedt §2.4](Hallstedt2007.md) cites this report for the lattice
baseline. [Group 2](Ringberg1995.md) treats internally equilibrated
liquids. A combined crystal/liquid table (p. 440) is not a single
phase model or a kinetic glass prescription.

## Reconstructing the recommendation

Eqs. 1–4, 9–10: T and constant characteristic temperatures in K,
Cp and R in J/(mol atoms K), a and b in J/(mol atoms K²) and
J/(mol atoms K³). Choose one harmonic term. Do not transfer a or b
between lattice models. No fitted coefficients, explicit loss, numeric
weights or correction formula are supplied. No optimization here.

$$
C_{\rm fit}=C_{\rm lat}+aT+bT^2,\qquad C_{\rm cor}=C_{\rm exp}-C_{\rm fit}.
$$

$$
C_D=9R(T/\theta_D)^3\int_0^{\theta_D/T}
\frac{x^4e^x}{(e^x-1)^2}\,dx,\qquad
C_E=3R\frac{z^2e^z}{(e^z-1)^2},\quad z=\theta_E/T.
$$

Eqs. 5–8 fix θ implicitly for each a,b using the assessed entropy at
the reference temperature. The simple model has only two free parameters.
The Debye series is a high-temperature approximation, not the low-T law.

$$
S_{\rm lat}(T_r;\theta)=S_{\rm exp}(T_r)-aT_r-\tfrac12 bT_r^2,
\qquad T_r=298.15\ {\rm K}.
$$

$$
S_D\simeq3R[4/3+\ln(T/\theta_D)+(\theta_D/T)^2/40
-(\theta_D/T)^4/2240+\cdots].
$$

$$
S_E=3R[(z/2)\coth(z/2)-\ln(2\sinh(z/2))].
$$

Sections 3.2–3.3: a includes dilational and intrinsic anharmonic
contributions as well as electronic γ when the DOS is locally flat
(Eq. 11). Higher anharmonic orders and varying DOS can both enter b.
The signs are not universal; BCC Ti and Zr are cited exceptions.
Changing θ with T while retaining the same anharmonic contribution
in a double counts it. Entropy, heat capacity and displacement probe
different spectrum averages. Compare with independent spectra, expansion,
elasticity and electronic structure. An entropy fit alone cannot validate
the acoustic limit. No preference between Debye and Einstein was adopted.

The stated usual fit above 250 K and suggested tabulation starting near
200 K are not data filters. P. 439 calls for sub-298.15 K curvature and
dense sampling. The title's 0–6000 K is a goal; p. 444 explicitly leaves
magnetic, solid–solid, lambda and premelting anomalies for further tests.
For gases p. 438 favors spectroscopic statistical mechanics over polynomial
surrogates. No new Fe or Al observations.

## Graphical archive

[CSV](Chase1995.csv) joins by JSON basename and one-based row to
`datasets/1-unary/*/evaluated/*-Chase1995-*.json`. 11 disabled records:
214 graphical samples and two Sn landmarks. The Cp axis appears as
J.mol⁻¹; interpret as J/(mol K) from the quantity and Einstein limit.
Pressure unspecified. Curves labeled experimental are secondary traces,
not individually located measurements. No reported uncertainties,
sample histories or trace-to-primary mappings. Never fit the digitizer grid.

Render PDF 9 with `pdftoppm -scale-to-x 1120 -scale-to-y 1600 -png`
and 10–11 with `pdftoppm -scale-to 1600 -png`. Rotate each raster 90°
clockwise, crop `(285,200,1100,850)` (Pillow box). Select stroke centers
by legend, top-left origin. Calibration contains bottom left, bottom
right and top left pixel pairs, then Tmax, Cmin, Cmax. Solve the affine
mapping for u,v with r the sampled pixel and r₀,r₁,r₂ those three corners:

$$
r=r_0+u(r_1-r_0)+v(r_2-r_0),\qquad
T=uT_{\max},\quad C=C_{\min}+v(C_{\max}-C_{\min}).
$$

Allow several pixels for line width and skew. Decimals reflect conversion
only. Omit merged intervals; do not infer small residuals or interpolate
across gaps.

- Fig. 1: [Ag](future-sources/Ag.md) FCC solid experimental, dotted
  calculation; [Cu](future-sources/Cu.md) FCC dotted experimental,
  dashed calculation. Do not assign a lattice type to either fit.
- Fig. 2: [Ti](future-sources/Ti.md) HCP solid experimental, dashed
  calculation; separable stretches only. Unkeyed squares including one
  outside the frame excluded. BCC results not shown.
- Fig. 3: [Sn](future-sources/Sn.md) BCT_A5 solid SGTE comparison,
  dotted uncontinued Eq. 2 extension, Einstein baseline and liquid.
  No separately keyed experimental points. Around 800 K, local linear
  readouts are approximately 38.7 (uncontinued), 31.8 (SGTE), 28.1
  (liquid) and 24.9 (Einstein) J/(mol K). Preserve the 505.078 K label
  separately from Group 2's rounded target. **2000 K** is the stated
  merge for this example only. Do not infer a separate corrected curve
  or assume that SGTE is the authors' fitted continuation. Treat liquid
  overlap with Group 2 as unresolved.
- Section 4 says five examples but lists five elements and one salt.
  [Mo](future-sources/Mo.md) and [CaCl₂](future-sources/Ca-Cl.md) have
  no recoverable curves, coefficients or observations.

## Reference audit

[1] Lewis and Randall, revised by Pitzer and Brewer, *Thermodynamics*,
2nd ed. (1961), pp. 419–448, gas methods. [2] `ChaseEtAl1985JANAF`,
third edition; [3] Gurvich, Veyts and Alcock, 4th edition (1989),
called “Thermophysical” in text and “Thermodynamic” in references.
Confirm volume and edition. Both are example compilations, not explicit
attributions for the figures. [4] Grimvall, *Thermophysical Properties
of Materials* (1986), Eq. 7 source, distinct from later editions.
Unverified editions tracked in [Fe](future-sources/Fe.md).

## How to improve the fit

1. Recover the original tabulations and baselines before estimating
   correction terms. Check independently measured low-T Cp and the
   complete entropy budget, especially for magnetic materials.
2. Test crystal extrapolation against withheld enthalpies and liquid
   evidence. Require Cp and slope continuity **within the crystal**
   at melting and check for spurious high-T restabilization. The Sn
   slope divergence does not determine a unique correction.
