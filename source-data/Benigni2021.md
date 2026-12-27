# Benigni (2021): internal equilibrium, arrest and calorimetry

[P. Benigni, Calphad 72, 102238](https://doi.org/10.1016/j.calphad.2020.102238),
online 23 December 2020. `Benigni2021Glass`, supplied 17-page PDF
SHA-256 `8d1b2fe4a76b2fef8b222b3f9c2ecc1d93d5b56dd47b5485bfd9e135ecf15e21`.
Printed and PDF pages coincide. The model material is B₂O₃. Iron appears
as prior work [25]; there are no Fe relaxation data. Appendix A only
links to the DOI; publisher supplement requests returned 403 and the
[HAL record](https://hal.science/hal-03117313) exposed the article PDF.
The calculations below are independent checks, not a reproduction of
unseen code. No optimization performed here.

## What is frozen?

Benigni extends [Ågren](Agren1988.md) and the [1995](Ringberg1995.md)
and [2013](Becker2014.md) Ringberg treatments. On p. 4 he favors
interpreting “sol” as the metastable liquid's zero-temperature limit.
It is a third-law reference, not a prepared glass or proof of a unique
ideal glass. Internal equilibrium does not imply stability against
crystallization. An equilibrium heat-capacity hump cannot produce a
rate-dependent glass transition.

At constant pressure let \(x=\xi\) be the excited fraction, \(g\) the
excitation Gibbs energy, \(G_0\) the solid-like reference and \(T>0\) in K.
For mol atoms, energies are J/mol at and R = 8.314462618 J/(mol at K).
Eqs. 3–7, 13–23 give

$$
G=G_0+xg+RT[x\ln x+(1-x)\ln(1-x)],\quad
F=G_x=g+RT\ln\frac{x}{1-x},\quad
x_e=\frac{1}{1+\exp(g/RT)}.
$$

$$
G_e=G_0-RT\ln(1+e^{-g/RT}),\quad
h=g-Tg',\quad c=-Tg'',\quad
\frac{dx_e}{dT}=\frac{x_e(1-x_e)h}{RT^2}.
$$

Primes denote T derivatives. Positive h ensures monotonicity, not a
limit of one: Table 6 gives a high-T limit of 0.67918. The fictive
temperature is defined only on the invertible population range.

### A consequential derivative check (pp. 5, 13–14)

With x as an internal coordinate the state entropy uses a **partial**
derivative. For a constant-pressure scan with only pressure work,

$$
S=-G_T|_x=S_0-xg'-R[x\ln x+(1-x)\ln(1-x)],\qquad H=H_0+xh.
$$

$$
\dot H=(C_{p,0}+xc)\dot T+h\dot x,\qquad
C_{p,\mathrm{scan}}=C_{p,0}+xc+h\frac{dx}{dT}.
$$

At a hold use heat flow, not division by zero scan rate. Eq. 41
relaxes x toward equilibrium; convexity implies nonnegative internal
entropy production, \(T\dot S_i=-F\dot x\geq0\). In contrast, Eqs. 24–26
differentiate G along the scan:

$$
S_{24}=S-Fx',\quad H_{25}=H-TFx',\quad
C_{26}=C_{p,\mathrm{scan}}-\frac{d}{dT}(TFx').
$$

These agree on fully equilibrated and fully frozen branches. During
relaxation the additional terms depend on the path even at the same
T and x. The distinction is measurable in the published example.

## Replaying B₂O₃ cooling and recovery

Use the `table6` and `table5-AGL` records, with \(g=A+BT\),
A = 15248.47522169 J/mol at, B = −0.75 R. The paper imposed zero
excitation Cp because it identified frozen Cp with the reference below
400 K (Eqs. 34–36). This is stronger than merely requiring Cp to vanish
at zero. For Eqs. 41, 48, 50–52:

$$
T_f=\frac{A}{R\ln[(1-x)/x]-B},\quad
\tau_{\rm AGL}=7\,10^{-12}\exp\left(\frac{11600}{T\ln(T_f/286)}\right)
\,\mathrm{s},\qquad \dot x=\frac{x_e(T)-x}{\tau}.
$$

$$
x_i=x_{i-1}+\frac{\Delta t}{\tau_{i-1}+\Delta t}
[x_e(T_i)-x_{i-1}],\qquad \Delta t=\frac{60|\Delta T|}{|q|}.
$$

Here q is in K/min, time in s, temperatures in K. Table 5's 11.6 × R
kJ/mol is interpreted as Q/R = 11600 K. Use the mean time directly
as a single effective time; no distribution integrated. Despite “explicit
forward” in the text, Eq. 50 uses **current** x and equilibrium target,
previous relaxation time. Start in equilibrium at 700 K, cool to the
reported stop at 310 K, reverse without holding, reheat at 10 K/min.
Start and grid are reconstruction choices. No integration through the
AGL singularity at fictive temperature 286 K.

| Cooling magnitude (K/min) | Published Tf (K) | 0.3 K step | 0.002 K step | Frozen S (J/mol formula K), fine grid |
|---:|---:|---:|---:|---:|
|0.025|520.06|520.26|520.37|11.12|
|1|540.77|540.78|540.90|12.25|
|10|555.6|555.62|555.74|13.06|
|80|not tabulated|570.66|570.78|13.88|

Use the frozen mixing entropy plus −Bx, times five. Table 2's
11.1 and 12.2 are consistent at the quoted precision. At 1 K/min
the frozen excitation enthalpy is 5.076 kJ/mol formula, close to 5.1.
The rate for Johnson and Hubbard's sample was **assumed**, not recorded.

For Fig. 11 compare configurational Cp in J/(mol at K), centered
differences on the reheating leg. At 0.3 K steps the state-enthalpy
derivative gives AGL peaks 16.30 and 12.58 for prior cooling at 10 and
80 K/min, matching the plotted model peaks near 16.3 and 12.5.
The corresponding DSC-derived points peak near 11.5 and 10. At 0.002 K
steps the predicted peaks rise to 16.68 and 12.81. After 10 K/min cooling,
differentiating Eq. 25 instead gives a minimum of −15.58 and maximum
of 22.27 on the fine grid (−15.54 and 22.26 at 0.01 K), versus −0.50
and 16.68 from state H. The deep dip is absent from Fig. 11b. This
discriminates between formulas, not the author's actual implementation.

The Table 5 VFT control, independent of structure, gives peaks 8.71
and 7.71 on the 0.3 K grid:

$$
\tau_{\rm VFT}=10^{-13.5}\exp[35(277)/(T-277)]\,\mathrm{s}.
$$

The alternative TNM model (Eq. 45) reduces to Arrhenius in equilibrium;
the high-T discrepancy in Fig. 10 was one reason for rejecting it.
AGL better represents the fast-quench sub-transition response but
overpredicts the main peak. Neither law is calibrated for Fe.

## Thermal reference and closure

For each Table 3 or 4 weight and scale let \(u_i=\theta_i/T\),
\(n_i=1/(\exp u_i-1)\). Eqs. 27–30, per mol atoms:

$$
H-H(0)=3R\sum_i\alpha_i\theta_i n_i,\quad
S-S(0)=3R\sum_i\alpha_i[u_i n_i-\ln(1-e^{-u_i})],\quad
C_p=3R\sum_i\alpha_i u_i^2 n_i(1+n_i).
$$

Keep the weights unnormalized. The high-T limits are 25.823 and
25.870 J/(mol at K); they depend on the weight **sum**, not mode count
alone. The glass fit reused 24 crystal points at 526–706 K to enforce
merging, in addition to 108 glass points. The similarity in Fig. 7 is
not independent evidence. Four terms improved statistics but gave an
undesirable high-T limit; three sacrificed some cryogenic agreement.

Multiply by five for Tables 1–2 and Eqs. 37–39. Table 1 labels 298 K,
but **298.15 K** reproduces the modeled crystal/glass increments
9.3084/10.1849 kJ/mol and entropies 53.6164/66.1407 J/(mol K).
The latter glass value excludes residual entropy. At 723 K the selected
model gives crystal, solid-like and configurational entropies 129.058,
141.457 and 21.570 J/(mol K). The rejected Fig. 8 Cp-only parameters
give 47.773 configurationally, explaining the failure of that fit.

With distinct thermal functions the Table 6 offset is a **0 K**
enthalpy difference, not a constant difference between complete Gibbs
energies as in the equal-Cp simplification of Eq. 31. For mol formula:

$$
\Delta G=5[A'+G_{0,\mathrm{thermal}}-G_{\mathrm{cryst,thermal}}
-RT\ln(1+\exp(-g/RT))].
$$

Taking A′ = 2520 J/mol at literally gives fusion H = 24.364 kJ/mol
and ΔG = −0.196 kJ/mol at 723 K, with a crossing near 717.21 K.
The entropy constraint closes, **not** both melting constraints. This
check depends on the rounded, preparation-dependent offset. At 910 K
the same model gives 28.49 J/(mol at K) versus about 26.5 direct and
25.611 ± 0.064 from drops. A glass of variable final enthalpy can bias
the drop reference. Do not treat the fit to recovery as validation of
the equilibrium branch.

## Archive and dependencies

[Transcription](Benigni2021.csv): 79 disabled `*Benigni2021*.json`
records in `datasets/2-binary/B-O/evaluated/`, 583 entries including
478 graphical selections. All are secondary, calculated or dependent.
Preserve formula vs atom bases; tags are archival, not phase definitions.
[Fig. 1](Benigni2021-illustration.json) is a generic sweep, not a material.
For pixel checks use `pdftoppm -scale-to-x 1263 -scale-to-y 1705 -png`,
convert to grayscale, resize to 1324 × 1758 with Pillow bicubic, crop
`(0,58,1263,1763)` to match the supplied page views. Pixel origin upper
left; `calibration` gives x0,y0,x1,y1,a0,b0,a1,b1, linearly interpolate
each axis. Read marker centres and selected line positions, allowing
roughly 2–5 pixels, more in dense overlaps. No implied experimental
precision or completeness; verify original points before selection.

* Figs. 2–3: Kelley/Kerr/Shmidt adiabatic crystal, premelting triangles
  separate. Glass inset uses the 0–100 K, 0–5 Cp window. Thomas/Parks
  radiation scans (fast/slow prior cooling, cooling branch) discarded by
  Benigni for scale and history issues. Overlap with Becker Fig. 1
  [43–45] = [64,60,63] here; Becker's formula Cp is five times atom Cp.
* Figs. 4/6: increments from the plotted 298 K glass or crystal,
  respectively. Liquid/glass drops [61,66,67]; transposed Klein [68]
  excluded for possible evaporation. Southard crystal excluded. Fig. 6
  symbols look square despite the caption. Fig. 5 pools [60,65] and
  compares evaluations including Becker [46] = [54] here. Fig. 8
  subtracts the Table 4 baseline; residuals and Fig. 12c are dependent.
* Fig. 9: abscissa 1000/T, ordinate log10 mean seconds. [84] ultrasonic,
  [85] scattering and pressure-jump volume (converted via Eq. 43),
  [86–88] light scattering digitized already by Benigni. Fig. 10 repeats
  these; use the Table 5 laws. Fig. 11 squares are Benigni's reduction
  of [65], sampled once per history, also underlying Fig. 3. Fig. 12
  cooling and heating at 10 K/min. Fig. 13 JANAF symbols are tabulations,
  not measurements at that scan rate. Configurational and excess entropy
  have different references.
* pp. 14–15: Raman ring fractions do not identify x. The cited 4.7
  Prigogine–Defay ratio motivates checking additional structural variables
  under pressure. Volume [15], moduli [102], expansion/compressibility
  [103], pressure diagram [104] and coordination [105] require the parents.

[Reference audit](Benigni2021-references.csv): 109 slots, 65 mapped
keys; other DOI and printed leads remain provisional. [11] use Ågren's
1988 DOI, [13] volume 251 not 52, [25] reuse Chen–Sundman, [37] DOI
from metadata, [47] check book edition, [51] conflicting years,
[65] volume 59 not 8, [82] check 1984 vs 2006, [103] volume 60 not
5128. See [B–O](future-sources/B-O.md) and [Fe](future-sources/Fe.md).

## How to improve the fit

1. Resolve the scan derivative and step size against supplementary code
   and original [65] traces. Check integrated recovery and the negative
   excursion as well as the peak, holding out entire thermal histories.
2. Require simultaneous melting G/H closure and verify [72] preparation
   before moving the offset. Test against independent glass histories,
   liquid drops and [60] high-T Cp; the Cp-only fit fails entropy.
3. For Fe first compare equilibrium, fixed and relaxing populations on
   one independently justified reference. Retain an affine gap as a
   control; any nonlinear gap must give integrable frozen Cp/T at zero.
   Check kinetics against rate-resolved pure-Fe data before attributing
   crystallization heat to the reference. Neither the oxide parameters
   nor a single caloric variable establish a magnetic or volume model.
