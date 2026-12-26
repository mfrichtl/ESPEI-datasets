# de Fontaine et al. (1995) — Group 4, λ-transitions

[Calphad 19(4), 499–536](https://doi.org/10.1016/0364-5916(96)00005-3),
`Hallstedt2007RingbergRef3`. **4** on the title page, **3** in
[Hallstedt's bibliography](Hallstedt2007.md). Crossref workshop title,
PII, members and pagination checked. Issue 1995, copyright 1996.
PDF page + 498 = print. SHA-256
`2b159acb9463993d0f98d37ce5aa2ac2482e76f2b9c74313fd8b25e0cd060146`.

## Recommendation and checks

Sections 1–5 and 9: optimize **total** heat capacity. Eq. 7 is a
subtraction, not an independent magnetic measurement. Lattice stiffness,
dilation, electron–phonon coupling, spin waves, vacancies and the assumed
electronic term affect the residual. Eq. 12 extends [Group 1](Chase1995.md):

$$
C_P=f(\theta_D,T)+aT+bT^2+C_P^{\rm mag}+C^{\rm xs}.
$$

Here f denotes the vibrational baseline, not the enthalpy fraction below.
Start with zero extra term. In the salts the two Debye terms refer to
the two kinds of atoms with their formula counts, not competing spin
populations. Do not infer a universal temperature-dependent θ from the
authors' account of Group 1. T and characteristic temperatures in K,
Cp and R in J/(mol K), a and b in J/(mol K²) and J/(mol K³).
No optimization or choice of weights here.

For reduced temperature τ = T/Tcrit, use the ordering temperature
(Curie or Néel). Eq. 2 uses the infinite odd series, Eq. 3 prints three
terms. For m > 0, n > 1 (finite high-T enthalpy integral), and odd
j from 1 to 2N−1, the finite formulas are

$$
\frac{C_P^\mathrm{mag}}{R}=
\begin{cases}
2K^-\sum_j\tau^{jm}/j & 0<\tau<1,\\
2K^+\sum_j\tau^{-jn}/j & \tau>1.
\end{cases}
$$

The limiting values at one need not agree. The infinite series diverges
there. Integrating the two branches gives the positive increments
(Appendix A uses the fully paramagnetic reference):

$$
\frac{H^-}{RT_{\rm crit}}=2K^-\sum_j\frac1{j(jm+1)},\qquad
\frac{H^+}{RT_{\rm crit}}=2K^+\sum_j\frac1{j(jn-1)}.
$$

$$
f=\frac{H^+}{H^-+H^+},\qquad
\frac{\Delta S}{R}=2\left(\frac{K^-}{m}+\frac{K^+}{n}\right)
\sum_j\frac1{j^2}=\ln(1+\beta).
$$

K, exponents, f and β (number of Bohr magnetons) are dimensionless.
Table II, m=3 and n=5, using the printed amplitudes:

| Phase | f (3 terms) | ΔS/R (3 terms) | ln(1+β) | ΔS/R (4, same amplitudes) |
|---|---:|---:|---:|---:|
| BCC Fe | 0.40011 | 1.16895 | 1.16938 | 1.18967 |
| FCC Co | 0.28003 | 0.85442 | 0.85442 | 0.86956 |
| FCC Ni | 0.27998 | 0.41864 | 0.41871 | 0.42606 |

The recommendation on pp. 514–515 is **at least four terms**, measured
critical temperature fixed, m and n adjustable, with amplitudes subject
to entropy and enthalpy constraints. Recompute them when changing order.
Table II is a three-term historical control. Eq. 10 suggests a spin
and coordination estimate, not a measured fraction for disordered Fe:

$$
f=\frac{s+1}{s(z-1)}.
$$

Here s is spin and z coordination. Do not transplant historical BCC/FCC
fractions into Xiong. Eq. 9 for site fractions x and nonnegative moments
also distinguishes two estimates (inequality follows by concavity):

$$
\Delta S/R=\sum_i x_i\ln(1+\beta_i)
\leq\ln(1+\sum_i x_i\beta_i).
$$

Include nonmagnetic atoms. This local-spin counting hypothesis is not
an identity for itinerant materials. The mean-moment approximation
overestimates the sum for unequal moments; a net magnetization subject
to cancellation is not that mean. Cr and MnO have unusually narrow
anomalies, Gd a high-spin hump. Structure alone does not fix the shape.

[Model transcription](deFontaine1995-models.json) retains Table I and
the illustration inputs outside chemical systems. For Fig. 3 with the
caption K values and four terms, m=n=3 gives reduced H of 0.5411 and
0.3359 and reduced S of 0.6989 and 0.2330. Table I gives 0.538 and
0.333 for the corresponding H halves; p. 504 gives 0.541 and 0.334.
Differences unresolved. Eq. 4 instead uses the exponential form

$$
C_P^-/R=k^-\tau e^{-p(1-\tau)},\qquad
C_P^+/R=k^+\tau e^{q(1-\tau)}.
$$

Here p and q are decay constants, unrelated to Xiong p. Comparable
integrals do not guarantee the same low- or high-temperature curvature.

## Fe interpretation

Table IV BCC FM Fe: 2.22 (magnetic/SGTE), 2.32 (93Asa), 2.2
(Moruzzi group), 2.05 (85Chu) and 1.03 (64Lyt). These are not replicate
observations. 85Chu used assessed Hultgren data (§5.1). Keep FCC FM
and AF solutions separate; the compilation does not show that both
are thermally occupied in pure bulk Fe. In §6, low-moment γ₂ and
higher-moment γ₁ are related by a Schottky hypothesis (Eq. 11):

$$
\frac{v}{1-v}=\frac{g_1}{g_2}\exp[-\Delta E/(RT)].
$$

v is the excited fraction, g the degeneracies, ΔE the molar excitation
energy in J/mol. Ordering can modify the gap. A separate module is a
suggested approximation; the population by itself has no λ singularity.
The mention of glass in §6.6 supplies neither a structural arrest law
nor pure amorphous Fe parameters. Keep [Group 2](Ringberg1995.md)
structural equilibrium distinct. Section 7 warns that appending a
paramagnetic-reference term to an already assessed high-T function can
violate low-T entropy closure. Account for disordering entropy once in
the complete assessment. Section 8 favors structure-specific theory
over copying stable moments or assuming zero in metastable phases.

## Archive and extraction

[CSV](deFontaine1995.csv) joins by basename and one-based row to
`datasets/*/*/evaluated/*-deFontaine1995-*.json`. 64 disabled records:
452 entries including 294 graphical selections. Pressure not specified.
T=0 for unassigned temperatures is an index only. [Table IV matrix](deFontaine1995-IV.txt)
preserves blank versus dash, Cr `0.0+` and Mn `(1)` (not entered as
ordinary numbers); slash alternatives retained individually. CPH maps
to HCP_A3. The grouped 88Mor/90Mor attribution cannot be disaggregated.
Tables II–III contain comparison inputs, not new measurements.

Render using `pdftoppm -gray -scale-to 1040 -png`, crop Pillow box
`(110,110,620,935)`. For Figs. 4–13 JSON calibration lists PDF page,
left, right, bottom, top, xmin, xmax, ymin, ymax. Linearly map x left
to right and y bottom to top; for Figs. 9–12 both mapped coordinates
are base-10 logs, exponentiate before multiplying the abscissa by the
printed ordering temperature. Select visible marker centers; allow
several pixels for skew/overlap, particularly at the transition.
Repeated or slightly reversed temperatures are graphical, not a
resolved temperature sequence. No digitization weights or inferred
experimental uncertainties. Skip ambiguous overlaps, not entire series.

- Figs. 1–3 and solid curves 4–6: analytical illustrations; keep inputs
  instead of sampling the predictions. Figs. 4–7 use linear panels only.
  Fe/Co/Ni circles: 64Bra captions, also 65Bra in text; see
  [Braun overlap](BraunKohlhaas1965-calorimetry.md). Ni triangles:
  81Mes. Gd: 54Gri; retain the printed J/(mol K) scale pending a
  check against the original units. The axis labels (e.g. Fe 1039 K) normalize
  these replots only. Fig. 8 Cr is **total** Cp despite the heading.
- Figs. 9–13: unpublished 95Ind subtractions per mole formula, not
  mol atom. MnO circles and NiO triangles; add only the off-scale MnO
  peak from Fig. 13. Fig. 10 caption Fe₀.₉₄₇O overrides shorthand FeO
  for composition, not Table III. MnF₂ circles, NiF₂ triangles
  (73.2 K label vs 73 in Table III). Fig. 12 NiCl₂.
- Fig. 14 schematic. Fig. 15: see model JSON for selected marker
  coordinates; render PDF 37 at `-scale-to 2080`, crop `(340,1100,1090,1630)`,
  linear axes. The legend reuses circles, triangles and squares; retain
  shape without assigning an alloy, author or molar basis beyond the
  axis. Neither trend line is an identified pure Fe excitation energy.
- Fig. 16: PDF 38 at `-scale-to 3120`, crop `(430,610,1480,1490)`;
  categorical x, y=623/58 for 0/5 Bohr magnetons. Selected separable
  trend markers only; do not count alongside Table IV. No assignment
  of merged symbols or zero line extensions to V and Cu.

## Bibliography and next checks

[66 printed entries](deFontaine1995-references.csv), pp. 516–517.
Keys refer to bibliographic matches, not completed primary ingestion.
75Ind(a,b) share a page with conflicting years. 78Ben(a,b) share
volume and page but different authors; the Crossref DOI matches (a).
88Mor ends at 1620 in metadata, not 1520. 90Mor(b) is volume **42**,
not 41; 90Mor(c) is Moroni. Check 52Vle year and 78Chi metadata.
90Eri(b) is a ChemSage software citation, not orbital moment evidence.
93Asa(b) private, 95Mio and 95Ind unpublished, 95Sch submitted
but cited as 96Sch. See [Fe](future-sources/Fe.md), [Ni](future-sources/Ni.md),
[Cr](future-sources/Cr.md) and [Gd](future-sources/Gd.md).

## How to improve the fit

1. Reconcile Braun background assumptions and original total Cp before
   interpreting the Fe peak/flank difference. Test against independent
   total calorimetry and entropy, not the same subtraction twice.
2. If revisiting branch flexibility, constrain the integrals anew and
   hold out entire sources. Check both tails, magnetic enthalpy and
   third-law closure before attributing gains to critical behavior.
3. Before adding competing γ states, recover matched state energies,
   volumes and magnetic evidence. Test against FCC enthalpy and phase
   stability; neither Fig. 15 nor the glass analogy establishes a gap.
