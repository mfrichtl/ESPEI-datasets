# Yamamoto, Mihara, Haga & Doyama (1980) — Fe vibrations

[Solid State Communications 36, 377–379](https://doi.org/10.1016/0038-1098(80)90076-9),
`Yamamoto1980GlassFe`, print and Crossref checked. PDF page + 376 = print.
SHA-256 `5d9f78a027110e98c11db3b591e90569d384f9165ab6281a61e12876f6984dd9`.
[CSV](Yamamoto1980-Fe.csv) joins by basename and one-based row to
`datasets/1-unary/Fe/evaluated/*-Yamamoto1980-*`. All 22 records disabled:
17 printed inputs/results and 256 graphical samples. These are calculated
spectra, model inputs, transport estimates and dependent comparisons,
not independent calorimetry. No pressure specified. `LIQUID` includes the
solid glass. No optimization or change to assessment inputs.

## Which structures were used?

The solid is a nearly spherical **1450-atom relaxed Bernal cluster**.
The authors average several local densities of states near its center
using a continued fraction for the mass-weighted force matrix (Eqs. 2–4).
Site list, sample size for the average, termination, broadening, isotope
mass and temperature are unspecified. Its packing fraction 0.67 is not
the 0.66 for the 900-atom [1978](Yamamoto1978-Fe.md) and
[1979](Yamamoto1979-Fe.md) assembly. The counting radius and diameter
convention are not established here. No bulk glass volume follows.

The periodic liquid model contains 686 atoms at 1833 K. P. 377 prints
**0.756 atoms/Å³** from [7], ten times the 0.0756 of [6] (which credits
Waseda & Ohtani). Preserve both; check [5,7] before using either.
The authors describe a frozen configuration for structure but require
a trajectory for the velocity correlation. No duration or sampling
interval is reported. Both structures use the Pak–Doyama pair potential
calibrated to α-Fe lattice and elastic properties (Eq. 1; r in Å, energy
in eV per pair):

$$
\phi(r)=-0.188917(r-1.82709)^4+1.70192(r-2.50849)^2-0.198284,
\qquad 0\le r\le3.44.
$$

The split second radial maximum distinguishes the glass from the liquid.
The glass spectrum has two broad maxima near 5.2 and 8 THz, not evidence
for two separately populated thermodynamic states. The authors attribute
low-frequency enhancement to lower density and smearing to finite
lifetimes. Neither density dependence nor lifetimes are isolated here.

## Graphical extraction

Use `pdftoppm -scale-to 1350 -png` for full pages 1 and 2 (Figs. 1, 2,
3a). For Fig. 3b–d render page 2 with `-scale-to 4050 -x 1470 -y 849
-W 1005 -H 1785 -png`. Pixels measured from respective image top left.
JSON calibration `[x0,dx,y0,slope,dy]` accounts for tilted baselines:

$$
u=(x-x_0)/d_x,\qquad g=[y_0+s(x-x_0)-y]/d_y.
$$

Selected trace centers; allow several pixels, especially at steep edges.
Figs. 1–2: u in Å, solid model and visible broken replot segments only.
The Fig. 2 legend identifies the dashed liquid curve with Waseda–Tamaki;
do not transfer the line conventions of [6]. Near overlaps are uncertain.
Fig. 3: u is ordinary frequency in THz (10¹² cycles/s), not angular
frequency. Interpret faint decimal points as 0–10, consistent with
panel c. Panel a inherits that scale provisionally; heights in pixels
above baseline (arbitrary scale). Keep b–d ordinates as plotted.
Fig. 3b and c areas ≈3.02 and 2.99 by trapezoids, consistent with
three modes per atom. Fine structure near 8.5 THz in b and a small
break at the upper crest of c limit precision. No tails reconstructed.

## Solid spectral moments

Diagnostic only, using the validated Fig. 3a–c records. For positive
sampled frequencies ν in THz use trapezoids on the listed nodes for
both numerator and denominator, including the short span between the
visible sides of the second crest. No extrapolation to zero. With h
and k_B the Planck and Boltzmann constants:

$$
\langle F\rangle=\frac{\int g(\nu)F(\nu)\,d\nu}{\int g(\nu)\,d\nu},
\quad \theta=\frac{10^{12}h\nu}{k_B},
\quad \Theta_{\log}=(1\,{\rm K})\exp\langle\ln(\theta/1\,{\rm K})\rangle,
\quad \Theta_2=\sqrt{\langle\theta^2\rangle}.
$$

|Fig. 3|Logarithmic scale (K)|RMS scale (K)|
|---|---:|---:|
|a, 296 K Brockhouse replot|299|322|
|b, calculated α-Fe|267|290|
|c, calculated glass|250|280|

The logarithmic scale matches the high-temperature harmonic entropy
constant; the RMS scale matches the leading high-temperature heat
capacity correction. Neither is a Debye cutoff. Taking every second
glass node gives 250 and 279 K; shifting ordinates by ±0.005 (floor
zero) gives 249–251 and 279–280 K. These are digitization checks, not
uncertainties. The calculated BCC spectrum is already softer than the
296 K replot. Do not apply a BCC rescaling to the glass by default.

For a fixed harmonic spectrum with three modes per Fe atom, T in K,
R = 8.314462618 J/(mol K), and a fixed single-mode comparator:

$$
F(z)=\left[\frac{z}{2\sinh(z/2)}\right]^2,\qquad
C_{V,\mathrm{glass}}=3R\langle F(\theta/T)\rangle,\qquad
C_{V,E}=3R F(245\,{\rm K}/T).
$$

Illustrative evaluations in J/(mol Fe K), not measured Cp:

|T (K)|Fig. 3c|245 K Einstein|
|---:|---:|---:|
|50|5.08|4.53|
|100|14.38|15.48|
|200|21.35|22.04|
|300|23.24|23.60|
|580|24.47|24.58|

These exclude dilation, magnetism, electronic and configurational terms.
The low-frequency tail is too poorly resolved for a cryogenic limit.

## Liquid transport check

Fig. 3d peaks near 4.8 THz but has finite weight at zero. Eqs. 5–6
describe the cosine transform of the normalized velocity autocorrelation
in angular frequency. Do not read the printed g(0) from the plotted
f(ν) or integrate this curve as harmonic oscillators. Eq. 8 gives

$$
D=\frac{\pi}{6}\langle v^2(0)\rangle g(0).
$$

P. 379 prints 0.253 × 10¹³ s and 0.817 × 10¹⁰ cm²/s². Literal substitution
gives 1.08 × 10²² cm²/s. A hypothetical negative exponent (−13) gives
1.08 × 10⁻⁴ cm²/s, close to the reported estimate of about 10⁻⁴.
No silent correction. Morita's 0.4 × 10⁻⁴ is unpublished theory, not
an experimental benchmark. The prose calls the liquid upper edge large;
the plot alone does not define a sharp cutoff.

## How to improve the fit

1. Check [12] and independent BCC spectra first: the ~33 K discrepancy
   in logarithmic scale exceeds the calculated BCC–glass difference.
   Check units and force constants before using the absolute glass scale.
2. Compare independent glass dynamics (Gupta 1992) and low-temperature
   calorimetry if available. Test the ~1.1 J/(mol K) discrepancy at 100 K
   alongside entropy and crystallization constraints before replacing
   the single mode. Never count the liquid diffusion signal as extra modes.

## Reference audit

[Fe checklist](future-sources/Fe.md) tracks [1–4] competing glass models
([4] indexed with Esbjørn as fifth author), [5–6] quench and topology
papers, [7,9] diffraction replots, [8] potential, [10] recursion (printed
Haydoc; Haydock I is 1972, II 1975), [11] neutron text, [12] neutron
replot and [13] unpublished Morita. Replots are not additional
observations. Model overlap with [5–6] requires original configurations.
