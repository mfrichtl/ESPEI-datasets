# Gupta, Jain, Pratap & Saxena (1992) — amorphous Fe acoustics

[Canadian Journal of Physics 70(8), 627–630](https://doi.org/10.1139/p92-100),
`Gupta1992GlassFe`. Supplied scan SHA-256
`b351de5c6d8c5b04b7dbf5fe482a881a189b8b226c86be2084f45866550a68ba`.
PDF 1–4 = printed 627–630. Bibliographic fields checked against
Crossref. No optimization. This is a model comparison, with no new
sound, calorimetry, density, magnetic or elastic measurements.

[Transcription](Gupta1992-Fe.csv) joins by basename and one-based row
to `datasets/1-unary/Fe/evaluated/*Gupta1992*.json`. All 22 records
disabled: 22 printed entries and 331 graphical readings. `LIQUID`
identifies the archival family only; these are solid amorphous models
without an assigned T, P, preparation, magnetic state or fictive temperature.
The [Materials Project snapshot](MaterialsProject.md) (2026.09.28)
has crystalline Fe references (BCC mp-13, FCC mp-150, HCP mp-136), no
matching amorphous state, no BCC Fe phonons and failed FCC elasticity.
The [COST 507 index](COST507-1998.md)
does not establish a matching glass reference either.

## Table 1 reconstruction

P. 630 imposes mass density 7.03 g/cm³ and number density 0.07584
atoms/Å³. They imply about 55.82 g/mol together. The number density
is close to [Yamamoto's imposed 0.0756](Yamamoto1979-Fe.md); a shared
origin is unverified. This is not independent evidence of bulk density.
Gupta uses slopes of calculated dispersions for WH and DM, and estimates
from [23] and [22] for BS and MD. The last two columns of the paper
also use Gupta's reductions, except for the separate starred 351 K.

For longitudinal and transverse speeds in m/s, mass density ρ in kg/m³
and atom density n in m⁻³, check Eq. 5.1 in Pa and the isotropic acoustic
Debye scale in K using SI Planck and Boltzmann constants:

$$
B_{\rm wave}=\rho\left(v_L^2-\frac43 v_T^2\right),\qquad
v_D=\left[\frac13\left(v_L^{-3}+2v_T^{-3}\right)\right]^{-1/3}.
$$

$$
\Theta_D=\frac{\hbar}{k_B}(6\pi^2 n)^{1/3}v_D
=\frac{h}{k_B}\left(\frac{9n}{4\pi}\right)^{1/3}
\left(v_L^{-3}+2v_T^{-3}\right)^{-1/3}.
$$

**Eq. 5.2 as printed lacks the cube root on the density bracket.**
The expression above is the dimensionally consistent reconstruction.
One dyne/cm² is 0.1 Pa. The paper labels its modulus isothermal;
elastic wave speeds alone do not establish an isothermal, relaxed EOS.
Check adiabatic versus isothermal response, structural relaxation and
frequency before comparing to a thermodynamic derivative.

| Potential or comparator | vL / vT (m/s) | Printed B (GPa) | Wave B (GPa) | Printed ΘD (K) | Recomputed (K) |
|---|---:|---:|---:|---:|---:|
| Wills–Harrison |4208 / 1790|93.97|94.45|254.97|254.99|
| de-Angelis–March |4210 / 2520|65.42|65.08|311.26|351.39|
| Bhatia–Singh |4310 / 2450|88.93|74.33|343.20|343.23|
| Yamamoto MD |4300 / 2500|86.04|71.40|349.52|349.55|

The DM temperature would require about 2208 m/s transverse at fixed
longitudinal speed and n. A transposition or misprint is possible but
unverified. Replacing 4/3 by 1 gives 88.39 and 86.05 GPa in the last
two rows, a diagnostic clue only. Do not silently correct or average
these columns. The transverse differences dominate the Debye spread.

## Acoustic versus thermal scales

To compare with the [Yamamoto spectrum](Yamamoto1980-Fe.md), suppose
only for sensitivity that all modes follow an ideal Debye distribution
on the interval from zero to ΘD. In temperature units u the normalized
weight and the equivalent Einstein scales are

$$
p(u)=3u^2/\Theta_D^3,\qquad
\Theta_{\log}=\Theta_D e^{-1/3},\qquad
\Theta_{\rm rms}=\Theta_D\sqrt{3/5}.
$$

These match high-T harmonic entropy and leading heat-capacity correction
respectively, not the low-T acoustic law. WH gives 183/198 K; DM gives
252/272 K; BS 246/266 K; MD 250/271 K. Thus the WH **255 K cutoff**
does not directly confirm a 245 K Einstein oscillator. The MD estimate
is compatible in scale with the earlier 250/280 K graphical moments,
but the assumed spectral shape and shared parent preclude independent
validation. Keep the 245 K baseline provisional. Neither these scales
nor the potential minima give the formation enthalpy of ideal glass.

## Figures and provenance

Render with `pdftoppm -f 2 -l 3 -scale-to-x 1316 -scale-to-y 1720 -png`.
Use upper-left pixel origin. JSON calibration is x0,x1,xmax,y0,y1,ymax;
interpolate independently from zero to each maximum. Trace selected
centers of line styles, skipping obscured sections. Allow several pixels
for scan skew, line width and interpolation, more near crossings. MD
strokes are approximate endpoints, tentatively grouped by branch, not
independent observations, uncertainties or assigned spectral widths.

* Fig. 1: the solid potential combines screened s electrons, attractive
  d bonding and repulsive d-band shift (2.10; 28.1 versus 28.06 in 2.8).
  Section 5 gives electron counts and d radius, not every input needed
  for exact regeneration (empty-core radius and coordination in particular).
  Dashed DM uses the liquid inversion of 3.1–2; no inversion temperature
  supplied. Dash-dot is [20]. First wells about −38, −22, −11 mRy
  respectively; dotted right-axis g(r) peaks near 5 bohr. This g(r)
  is calculated from Fig. 2's structure input, not a second experiment.
* Fig. 2: approximate first longitudinal minima at 1.50, 1.69 and
  1.56 bohr⁻¹ for WH, DM and BS respectively versus S(q) maximum
  near 1.57. Broad association, not exact equality. Gupta calls S(q)
  experimental but [21] is the **hard-sphere assembly** paper. Check
  which trace is used against the 1973 film study before classification.
  Keep the printed frequency axis unresolved: interpreting one unit as
  0.01 inverse atomic time with q in inverse bohr implies 21.88 km/s
  per unit slope, inconsistent with the plotted steep slopes and Table 1.
  Do not convert to a phonon DOS. In Eqs. 4.1–2 the longitudinal and
  transverse second kernels start at (qr)²/10 and (qr)²/30 respectively;
  both branches should vanish at zero wavevector.
* [22] combines two citations. The reviewed Solid State Communications
  paper reports a cluster recursion spectrum, not an identifiable table
  of these slopes. Verify the J. Phys. F locator and starred recursion
  estimate before treating any of these as separate evidence.

## How to improve the fit

1. Resolve the transverse branch and frequency units against [22,23]
   and independent glass sound or low-T heat capacity. Compare spectra
   on matched density and preparation before changing the thermal scale.
2. Verify [21] and the DM inversion temperature. Test both potentials
   against independent diffraction and vibrational spectra; do not
   score the input S(q) as a prediction.
3. Require independent volume and compressibility before fitting a
   glass EOS; compare acoustic and static moduli separately. Keep the
   imposed 7.03 g/cm³ specific to this reconstruction.

## Printed bibliography audit (p. 630)

Crossref returns no reference list. Numbering below follows the scan;
unmapped records remain leads. See [Fe](future-sources/Fe.md).

| No. | Locator or key | Role |
|---|---|---|
|1–4|Lannin, Phys. Today 41, 28 (1988); Zallen (1983); Elliot (1984); Mott & Davis (1971)|General guides; verify edition/year of [4]|
|5–7|`Klement1960Glass24`; Davies, Phys. Chem. Glasses 17, 159 (1976); Guntherodt (1977)|Preparation history; [5] [Au–Si](future-sources/Au-Si.md) is 1960, not printed 1970|
|8|Waseda & Chen, Tohoku 28, 143 (1980)|Diffraction guide|
|9|`Wills1983Gupta9`|Transition-metal potential|
|10|De Angelis & March, Phys. Lett. 56A, 287 (1976); Phys. Chem. Liq. 6, 225 (1977)|Inversion parents|
|11–13|Bretomet & Derouiche as printed, PRB 43, 8924 (1991); Shimoji (1977); Ashcroft, Phys. Lett. 23, 48 (1966)|Verify [11] spelling; potential and empty-core inputs|
|14–16|Hubbard A243, 336 (1957); Sham A283, 36 (1965); Swamy 15, 309 (1986); Chihara 17, 1633 (1984)|Screening and structure methods|
|17–18|Saxena et al. A134, 927 (1991); JPCM 2, 9475 (1990); p. 628 footnote submitted|Other glasses, system attribution unresolved|
|19–20|Takeno & Goda, Prog. Theor. Phys. 45, 331 (1971); Hausleitner & Hafner, JPCM 1, 5243 (1989)|Dispersion kernels; Fig. 1 comparison|
|21|`Ichikawa1975Glass12`|Trace against `Ichikawa1973Films`|
|22|`Yamamoto1980GlassFe`; J. Phys. F 10, 1389 (1980)|Combined attribution unresolved|
|23|`Bhatia1985Gupta23`|Independent model family, shared Gupta reduction|
|24–25|March, Liquid Metals (1991); Hafner, PRB 27, 678 (1983)|Liquid inversion and acoustic modulus conventions|
