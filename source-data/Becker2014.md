# Becker et al. — 2013 Ringberg Liquids group

[Becker et al., Physica Status Solidi B 251 (2014), 33–52](https://doi.org/10.1002/pssb.201350149),
online 20 December 2013, `Becker2014RingbergLiquids`. The authors identify
the group on p. 34. PDF page = printed page − 32. Inspected Wiley snapshot
SHA-256 `45ad917553848582de058125c730640112619ea61c9e4ad60cad29f38541f06a`;
[NIST copy](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=914602)
`10dadccb464defbb00ec712f355428a0ade347a47e0799c4e1c3225230648b3e`.
Both have 20 pages, the same Table 1 numbers and the Appendix B step-count
conflict. The files differ; page and pixel locators use the supplied copy.

## Inventory and use

[Transcription](Becker2014.csv) indexes 103 disabled `*Becker2014*.json`
files in the respective unary and B–O `evaluated/` directories, 586 entries,
including 484 selected graphical readings. These are model inputs, dependent
results, secondary comparisons and simulation paths, not direct fit rows.
`source.axis` identifies entries, including heterogeneous columns with
individual units. Nominal pressure is an index, not measured pressure.
Missing temperatures use a placeholder only; `source.T_K` is authoritative.
Archive labels do not define database phases. B₂O₃ uses mol formula, not
mol atoms. [Non-elemental examples](Becker2014-examples.json) include
42 figure vertices; no fictitious chemical components in the loader.

Render PDF pages with `pdftoppm -scale-to-x 1322 -scale-to-y 1758 -png`.
Read selected marker centres, line vertices or horizontal spans in pixels
from upper left. For calibration `[x0,y0,x1,y1,a0,b0,a1,b1]` use linear
interpolation independently on both axes. Figs. 10–12 MD temperatures
use the stated grid (pixel residual at most 1 px); Fig. 14 abscissa is
normalized centrosymmetry, not temperature. Allow roughly 2–5 px or
more at crossings; digits preserve conversion, not precision. Do not
interpolate through steps or infer separate observations from coincident
curves, level endpoints, heating/cooling overlap or connecting lines.

## What the two states mean (pp. 39–42)

In Eqs. 2–5, the solid-like state is a hypothetical **ideal amorphous**
reference, not necessarily the crystal. At fixed pressure let its molar
Gibbs energy be \(G_0\), the liquid-like minus solid-like gap \(g\)
(J/mol), \(T>0\) in K and \(x=\chi\) the liquid-like fraction.

$$
G(T,x)=G_0+xg+RT[x\ln x+(1-x)\ln(1-x)].
$$

$$
x_e=(1+\exp(g/RT))^{-1},\qquad G_e=G_0-RT\ln(1+\exp(-g/RT)).
$$

The second line requires internal equilibrium. With primes denoting
temperature derivatives, Eqs. 6–10 give the following separation (entropy
and heat capacity in J/(mol K)):

$$
h=g-Tg',\quad c=-Tg'',\quad H=H_0+xh,\quad
S=S_0-xg'-R[x\ln x+(1-x)\ln(1-x)].
$$

$$
C_{p,x}=C_{p,0}+xc,\qquad
\frac{dH}{dT}=C_{p,x}+h\frac{dx}{dT},\qquad
C_{p,e}=C_{p,0}+x_ec+\frac{x_e(1-x_e)h^2}{RT^2}.
$$

Thus instantaneous arrest at the equilibrium population preserves G, H
and S at the join but removes redistribution Cp. It need not remove
intrinsic excitation Cp or configurational entropy. This frozen thermal
branch is a deduction; the paper explicitly freezes the fraction for
**transport**. Liquid minus crystal Cp also contains the unknown reference
difference and uncertainties of both curves (p. 41). Neither that
subtraction nor the cross-alloy average step [24] identifies Fe populations.

### Table 1, p. 40

Only here set \(G_0=G_{\rm crystal}+A\) and \(g=B-RT\). Evaluate
the printed Eq. 11 prefactor at melting. With \(z=B/(RT_M)\):

$$
A=RT_M\ln(1+\exp(1-z)),\quad
\Delta H_M=A+x_M B,\quad x_M=(1+\exp(z-1))^{-1}.
$$

$$
\frac{\Delta S_M}{R}=\ln(1+\exp(1-z))+zx_M,\quad
\frac{d(\Delta S_M/R)}{dz}=-zx_M(1-x_M).
$$

The maximum is at zero gap **enthalpy**, giving
\(R\ln(1+e)=10.9191\) J/(mol K), about 1.3133 R, not exactly
the text's approximate 1.25 R. Al, Si, W, Se, Sn and Re exceed it.
This rejects the restricted initialization only. Retain printed entropy
separately: H/T differs by up to 0.00396 J/(mol K) (Sn).

Using R = 8.314462618 J/(mol K), Fe, Ni, Cu, Zr, Au, Pb and Ag give
fractions 0.30327, 0.52447, 0.48214, 0.49378, 0.44237, 0.32523,
0.41994. All except Au close both melting equations within 0.06 J/mol.
Au gives −89.97 J/mol in G and −90.00 J/mol in H; solving on the
positive-B branch would give A ≈ 6494.27 rather than 6404.26 J/mol.
Do not silently repair it. Cu gives 2.38 J/(mol K) excess Cp at melting;
the text compares roughly 2 with half that for SGTE and 1.6 from [15].

**Fe:** 1811 K, 13806 J/mol, A = 5441.2 and B = 27581.7 J/mol
give residuals −0.0043 and −0.0092 J/mol in G and H, with
5.895 J/(mol K) redistribution Cp. This is neither a measured fraction
nor [Chen–Sundman's full description](ChenSundman2001-iron-continuation.md).
The crystallization claim on p. 41 refers back to [60], not another
measurement. Its nonlinear gap cannot simply be frozen to 0 K: a
nonzero frozen population multiplying a T log T term leaves constant
Cp and logarithmically divergent entropy. Keep the equilibrium model as
control and test an independent amorphous thermal reference with an
explicit population before selecting a glass model.

### Au and Ga, pp. 41–42

The separate Einstein examples use \(G_0=G_h+A+dT^2,\ g=B+bT\).
With \(u=\theta_E/T\), the thermal oscillator convention gives

$$
G_h=3RT\ln(1-e^{-u}),\qquad
C_{p,e}=3R\frac{u^2 e^u}{(e^u-1)^2}-2dT+
\frac{x_e(1-x_e)B^2}{RT^2}.
$$

An affine oscillator reference does not affect this Cp check. Au fixes
b = −R; calculated 34.99 at 660 K and 32.87 at 1337.33 K agree with
Fig. 7. Distinguish the two Wilde series, Tester, Pottlacher, SGTE and
model traces. Ga fixes b at minus fusion entropy in Fig. 8 (B must be
J/mol despite the printed inverse K); Cp at 600 K is 28.07. Fig. 9
releases b and adds high-T Cp information; the Takahashi points repeat
Fig. 8. At 782 K the printed positive d gives 23.75 versus about 26.5
plotted; reversing its sign gives 26.53 and changes Cp at 302.91 K from
27.16 to 28.24. This suggests a sign problem, not a verified correction.
No optimization performed.

## Arrest, solutions and transport

* Figs. 1–3 (pp. 36–37): B₂O₃, [43–46] and JANAF. Nearly flat
  liquid Cp from 550 to 900 K, viscosity criterion near 520 K, entropy
  crossing roughly 200 K lower under continued liquid Cp. The overshoot
  on heating recovers enthalpy; it is not an equilibrium peak. Fig. 3
  entropy requires an inverse K despite the label. The oxide ratios,
  Turnbull's pure-metal estimate [56] and the earlier Ringberg discussion
  [48] are not Fe arrest constraints.
* Figs. 4–6 (pp. 37–39): hypothetical A and B resemble Zr and V only.
  For an ideal liquid over immiscible solids, Eq. 1 averages the two unary
  heat capacities. Inheriting their arrest steps instead of using the
  equimolar solution's own drop changes H by 6.7 kJ/mol at 1100 K and the
  eutectic by 65 K. For Al–Fe compare separate versus shared equilibrium
  populations and test composition-dependent arrest separately. Check
  short-range order in the quasichemical liquid (p. 47); a shared fraction
  is not established by this example.
* Eqs. 12–14 (p. 42) replace the free-volume exponent by a population
  term. With activation energy Q (J/mol), dimensionless material parameter
  \(f_\chi\), diffusivity prefactor \(D_0\) and viscosity prefactor C:

$$
L=\frac{Q(1-x)}{RT}+\frac{f_\chi}{x},\qquad
D=D_0 e^{-L},\quad\eta=C e^L .
$$

For common parameters their product is constant. Holding x fixed gives
Arrhenius activation Q(1−x). Crossing the viscosity threshold can define
an operational temperature once calibrated; it supplies neither a cooling
rate nor an evolution equation for aging or reheating. No fitted Fe
transport parameters here. See [Ågren](Agren1988.md).

## Simulation and measurement limits

Figs. 10–14, pp. 43–47 and Appendix B (p. 50): classical nonmagnetic
periodic FCC starts, 4000 atoms, 1 fs, 1 to 2500 K then cooling to 100 K
in nominal 100 K steps. Listed equilibration stages 50k NPT, 50k NVE
with Langevin thermostat, 25k and 25k NPT sum to 150k, not the stated
200k. Production 300k; 2 million extra steps for selected checks.
Do not infer exact experimental rates. Au G05 and Ni M12 included liquid
information in potential development, unlike A87 and M09 respectively.

Fig. 10 uses FCC 300 K offsets, no electronic term. M12 crystallizes
during the 1100 K run (large error bar). Figs. 11–12 differentiate
liquid enthalpies and add constant electronic Cp estimates [90,73].
The prose levels near 36 for A87 and 33–34 for M12 are consistent with
removing 3.2 and 11.2 respectively from the plotted levels. Keep
horizontal comparisons unassigned pending primary checks, especially
Fig. 12 [17,65,92–96]; do not copy Fe results to Ni by author name.
The Ni M09 10× slower path differs mainly at low T. It crystallizes
during the 1000 K extension but not at 1100 K. Diffusivities use production
endpoints, not the later two-slab structure. Fig. 14 distributions
overlap and clip; FCC near 0–0.2, stacking faults near 0.4 and liquid
near 0.5–0.6 are indicators, not fractions in Eq. 3. The potential
may itself favor arrest. Neither a snapshot nor the simulation proves
a bulk elemental glass. No independent Fe density, modulus or expansion
series. Appendix A (pp. 47–50) is a measurement guide, including
radiation losses, pressure, shock, DSC and nucleation control, not sample
data. High-T Cp need not follow Cv when expansion is important (pp. 34–35).

## Reference audit

[Printed locators and DOI/key map](Becker2014-references.csv), pp. 50–52:
118 slots, 89 mapped to bibliography keys. Extracted locator text retains
spacing and line-break artifacts. DOI links follow publisher metadata,
except [73] matched by journal, volume and article. They identify leads,
not independent verification of the cited data. Check editions/authors
for [3,26,99]; DOI metadata unresolved for [13,19,74]. [10] truncates
the author list and differs on Defrain; metadata reverses Bosio's name.
[16] journal abbreviation and [18] volume need checking. [39] is a
memorial note; [48] author list follows the printed reference; [63]
unpublished, [100] starts on 52 rather than cited 53, [113] private.
See [Fe](future-sources/Fe.md), [Au](future-sources/Au.md),
[Ni](future-sources/Ni.md) and [B–O](future-sources/B-O.md) queues
and linked systems. Prioritize actual relaxation data and [67] over
assigning a pure-Fe fictive temperature from an alloy average.
