# Zhang et al. (2010): how much of the viscosity crossover is observed?

[J. Chem. Phys. 133, 014508](https://doi.org/10.1063/1.3457670),
`Zhang2010Fragile`, 7 July 2010. PDF 1 is a cover; printed 014508-1
through -7 are PDF 2–8. SHA-256
`ed0b942daa386f23c1184d4a5cc81f138b46ab582f2b9f1cae0d2b3f9c32ecb2`.
Follow-up to [Benigni](Benigni2023.md) [55]. No Fe specimen or
optimization here. The authors infer a change in viscosity scaling
between two measurement windows. Their discussion explicitly calls for
heat-capacity measurements to test the thermodynamic interpretation.

## Evidence and dependencies

[Transcription](Zhang2010.csv): 40 disabled `*Zhang2010*.json` files,
270 entries in 13 systems. Nominal alloy subscripts interpreted as
atomic percentages. Table I (PDF 3) has eleven alloys and water; II
(PDF 6) has the same alloys. These are regressions on the figure evidence,
not independent measurements. Retain printed rounding, including Al87Co8Ce5
f = 3.3 versus 114/34 = 3.353. For Gd55Al25Ni10Co10 the reversed order
of Ni and Co in the prose does not change composition.

* Arc melting under Ar, remelting and single-roller melt spinning.
  High-temperature oscillating vessel: evacuated to about 10⁻³ Torr,
  250 K superheat for 30 min, cool and hold 30 min, three readings per
  temperature. Vacuum preparation is not a calibrated liquid pressure.
* Near Tg: Pr alloy by three-point bending [24]; others derived
  calorimetrically, not direct viscometry. DSC 20 ± 0.5 mg, flowing
  nitrogen 30 cm³/min, stated temperature error ±2 K. Second upscan
  following matched cooling, 1–50 K/min. Onset defines fictive
  temperature; 20 K/min gives the paper's Tg. Equilibrium interpretation
  is the authors'. No individual rate–onset table or absolute calibration
  here. The Ce55Al45 inset uses a Maxwell conversion with an unreported
  infinite-frequency shear modulus, not a second kinetic measurement.
* 152 graphical readings. Extract native PNGs from `pdftocairo -svg -f 3 -l 4`
  in figure order. Upper-left pixel origin, x right, y down. JSON
  calibration `[x0,x1,y0,y1,r0,r1,l0,l1]` maps each pixel axis linearly
  to reduced temperature r and log ordinate l. Sample marker centers or
  bands (several pixels uncertainty; dense bands do not resolve replicates).
  Omit obscured regions, including near-Tg Gd ternary and Sm ternary.
  Use Fig. 4 for its two La alloys, not repeated Fig. 2b/3 readings.
  Fig. 1 water squares only; dashed sketch excluded. Silica and
  o-terphenyl are model lines without assigned absolute Tg. Text estimates
  for water and silica are secondary comparisons. No numerical alloy Cp,
  elastic modulus, density, expansion or structural population supplied.

## Recalculation

Let L be log10 of viscosity in Pa s, T in K and r = Tg/T. Eqs. 1–5
use separate low- and high-temperature fits. With B and C in K:

$$
L=L_\infty+\frac{B}{T}\exp(C/T),\quad
m=\left.\frac{dL}{dr}\right|_{1}
=\frac{B}{T_g}(1+C/T_g)\exp(C/T_g),\qquad f=m'/m .
$$

$$
\log_{10}\phi=\log_{10}\phi_\infty-\frac{B}{T_f}\exp(C/T_f),
\qquad \tau=\eta/G_\infty .
$$

Here φ is the scan rate in K/min, τ in s and modulus in Pa. The
high-temperature fit includes L(Tg) = 12 by construction. Thus **m′ is
the high-temperature model's derivative extrapolated to Tg**, not the
slope measured above the liquidus. Using Table I for that anchored branch:

$$
L_{\rm high}=L_\infty+(12-L_\infty)r
\exp\left[\left(\frac{m'}{12-L_\infty}-1\right)(r-1)\right].
$$

For Table II, Eqs. 6–7, W in inverse K and C in K, define an operational
crossing where the two denominator contributions are equal:

$$
D_j=W_j\exp(-C_j/T),\qquad
L=L_\infty+\frac{1}{T(D_1+D_2)},\qquad
T_\times=\frac{C_1-C_2}{\ln(W_1/W_2)} .
$$

| Alloy | T× (K) | Tg/T× | L(T×) |
|---|---:|---:|---:|
|Gd55Al25Co20|737.5|0.799|2.48|
|Gd55Al25Ni10Co10|729.5|0.794|2.47|
|Pr55Ni25Al20|738.7|0.655|0.66|
|Sm55Al25Co10Ni10|713.9|0.772|2.18|
|Sm50Al30Co20|839.3|0.698|1.50|
|Sm55Al25Co10Cu10|837.7|0.637|0.72|
|La55Al25Ni20|646.5|0.759|1.33|
|La55Al25Ni15Cu5|777.7|0.610|−0.28|
|La55Al25Ni5Cu15|680.9|0.674|0.17|
|Al87Co8Ce5|705.9|0.792|2.14|
|Ce55Al45|670.0|0.808|2.01|

All crossings are in the graphical gap: selected hot markers end by
r = 0.566; near-Tg markers begin above 0.90. These are neither measured
transition temperatures nor necessarily inflections. Eq. 7 at Tg gives
11.79–12.09 from rounded tables. At r = 0.75 the two Fig. 4 alloys give
L = 0.819 and 5.032 against the red traces at about 0.82 and 5.01
(native x = 550, y ≈ 333.5 and 703.5). The anchored high-T extrapolations
give −1.279 and −1.494. The models disagree by orders of magnitude
where no markers select between them. Reproduction of the curves checks
transcription, not predictive accuracy. The paper does not give objective
weights or parameter covariance; it flags W1 sensitivity to sampling.

## Consequences for Fe

With positive coefficients this viscosity is smooth for all positive T.
The larger prefactor compensates a higher activation scale at high T.
Even though the normalized contributions have a logistic ratio, they
weight transport channels, not equilibrium fractions. Equal C values
reduce to one MYEGA term. Neither an excitation-site count nor a Gibbs
interaction follows. The relative low-T strength is not an exact
Arrhenius limit for nonzero C2. The observed f range 3.2–8.2 is not a
universal inequality on arbitrary separate regressions.

Keep equilibrium and undercooled Fe on the same thermodynamic branch,
and compare prepared glasses at explicit frozen structure. Neither a
thermodynamic two-well instability nor a second relaxing coordinate is
required by these curves. The simulated Cv maximum [16], proposed
excess Cp peak and kinetic crossover are distinct. For relaxing scans
use the [state-enthalpy and entropy balances](Garden2021.md); viscosity
alone supplies neither the structural rate nor its history dependence.

## How to improve the fit

1. Recover independent intermediate viscosity or relaxation data before
   choosing a crossover width. Compare one and two channels on identical
   histories; hold out whole sources, varying the imposed Tg anchor and
   DSC conversion separately. Crystallization obstructs direct cooling.
2. Check thermal anomalies against independent calorimetry and structural
   evidence at matched pressure. Do not impose a peak on Fe from the
   alloy extrapolations or identify pressure-induced Ce changes with
   ambient thermal rearrangement.
3. Prioritize pure Fe energetics and spectra before kinetic fitting.
   Test any later viscosity-to-time conversion with independent modulus,
   cooling, aging and reheating evidence.

[Bibliography](Zhang2010-references.csv): 41 printed numbers, 42 publisher
rows including both [8] items, 18 mapped keys. [27] is Guo's 2008 Shandong
thesis on glass-forming ability and fragility. Resolve [26–28] overlap
for Fig. 1, [6,27] and [21,28] for Fig. 2; [18] concerns a potential,
so verify the silica temperature against simulations. See the
[Fe queue](future-sources/Fe.md) and [system index](future-sources/README.md).
