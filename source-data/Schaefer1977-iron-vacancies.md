# Schaefer et al. (1977): thermal-equilibrium positron Doppler wings in Fe

H.-E. Schaefer, K. Maier, M. Weller, D. Herlach, A. Seeger and
J. Diehl, *Scripta Metallurgica* **11**(9), 803–809,
[DOI: 10.1016/0036-9748(77)90079-5](https://doi.org/10.1016/0036-9748%2877%2990079-5),
`Schaefer1977IronVacancies`. Inspected the supplied seven-page scan
(PDF pp. 1–7 correspond to printed pp. 803–809). SHA-256:
`b086732dcb588c4a68b6b1f260736676e6b94536ba52436d7e2e7cb3e8600a0d`.
The publisher metadata and printed citation agree.

## Specimen and observable

The sealed-source Johnson–Matthey iron tube was nominally unary, with
about 10 at. ppm total metallic impurities. After 63 h in dry hydrogen
at 1020 K, the reported C and N contents were each below 1 at. ppm by
internal friction. The 300 K/4 K resistivity ratio measured at 500 Oe
was 1800 after H₂ annealing. The authors sealed 6 μCi of \(^{22}\)NaCl
evaporated on high-purity Fe foil inside the tube, then degassed for 2 h
at 1100 K and \(10^{-4}\) Pa. A separately heated dummy had a resistivity
ratio of 1270 before and 640 after the thermal program. No final
composition assay of the measured tube is reported. The C and N limits
describe preparation of this unary specimen; they supply no independent
binary C–Fe or Fe–N series.

The 400–1750 K furnace used \(10^{-4}\) Pa operating vacuum and a
Pt–Pt 10% Rh thermocouple; the authors estimate an axial gradient
below 10 K near melting. The low-temperature cryostat pressure is
unreported. The reversible signal \(W\) is a dimensionless Doppler
wing parameter sensitive to positron annihilation with core electrons.
[Herlach et al., ref. 12](Herlach1977-positron-lifetimes-lineshape.md#what-transfers-to-schaefers-fe-experiment)
defines it as both wings beyond \(\lvert E_\gamma-511\,\mathrm{keV}\rvert>
0.5p_Fc\) divided by total line counts. The numerical Fe window,
background and detector calibration remain unreported, as do Fe
counts and absolute lifetimes. Neither Schulte's \(S/W\) windows nor
Matter's angular-correlation counts define this \(W\).

## Figure 1 digitization

The [pixel CSV](Schaefer1977-fig-1-pixels.csv) preserves 61 readable
triangle centers from Fig. 1, p. 804 (PDF p. 2). Pixel coordinates are
relative to the native `pdfimages -png` page crop
`(left=410, top=1545, right=1850, bottom=2600)`, zero-based with y
increasing down. The triangles are the observations; read their
approximate filled-glyph centers. Keep the two γ markers that round to
the same temperature. Omit crowded low-temperature glyphs without
separable centers and the ambiguous glyphs on the vertical transitions
near crop x = 885 and 1241. No dotted thermal-expansion line, thin
straight onset guides, solid fit or dashed BCC extrapolation is sampled.

Fit \(T\) as an unweighted straight line against the bottom tick x
coordinates `29.5, 394.0, 758.0, 1123.0` for `0, 500, 1000, 1500 K`.
The ordinate **increases downward**. For `W = 0.23, 0.24, 0.25, 0.26,
0.27`, fit the left pixel y as a linear function of \(W\) through
`238.0, 430.0, 620.0, 808.5, 996.5`; fit the right y likewise through
the matching unlabeled ticks `231.0, 422.0, 611.0, 800.0, 989.0`.
Interpolate the two slopes and intercepts at each marker with fraction
`(x - 29.5) / (1419.0 - 29.5)` and solve for \(W\) at its y.
This accounts for the nearly 8-pixel tilt of the printed graph.
Round to 1 K and 0.0001 \(W\); these are replay conventions, not
measurement uncertainties. The residual scan distortion and marker
overlap can shift readings by several pixels; no error bars are
shown. Phase assignments follow the drawn breaks; do not snap markers
to the quoted temperatures or extend the curves to melting.

| Fig. 1 branch | Retained markers | Digitized temperature |
| --- | ---: | ---: |
| α, below stated furnace range | 5 | 57–360 K |
| α, furnace | 28 | 417–1152 K |
| γ, furnace | 25 | 1198–1642 K |
| δ, furnace | 3 | 1681–1727 K |

The plotted ordinate decreases numerically on entering δ from γ. The
δ dots lie near the fitted BCC endpoint and are consistent with the
authors' statement that the signal tends to saturate; three readable
points spanning 46 K do not establish a δ-only Arrhenius slope,
absolute trapping probability, or a vacancy concentration. The dotted
linear-expansion guide is normalized to the observed \(W\) around
4.2 and 1000 K per the caption, so it supplies no extra observations.
The prose gives a nominally flat 5–390 K region and a decline above
350 K; these descriptions overlap. The paper uses \(T_\mathrm{C}=1043\),
\(T_{\alpha\gamma}=1184\), \(T_{\gamma\delta}=1665\), \(T_m=1811\) K.
The separately archived \(T_3=1070\) K is a straight-line trapping
onset from the same curve. The 1.3–1.6 eV range inferred from the
empirical \(T_3\) correlation is not independent of that onset.

## Reported reductions and arithmetic

The published baseline and trapping equations (pp. 805–806, Eqs.
(1)–(5)) are:

\[
\begin{aligned}
W_1(T) &=
\frac{W_f-f_{\rm st}\big[W_f-(\tau_f/\tau_{\rm st})W_{\rm st}\big]}
     {1-f_{\rm st}\big[1-\tau_f/\tau_{\rm st}\big]},\\
f_{\rm st}(T)&=\big[1+A^{-1}T^{3/2}\exp(\epsilon_0/k_{\rm B}T)\big]^{-1},\\
A^{-1} &= V_A\left(\frac{m_+ k_{\rm B}}{2\pi\hbar^2}\right)^{3/2}
  \prod_j\frac{\nu'_j}{\nu_j}
 \simeq V_A\left(\frac{m_+ k_{\rm B}}{2\pi\hbar^2}\right)^{3/2}
  \left(1+\sum_j\frac{\nu'_j-\nu_j}{\nu_j}\right),\\
c_{1V}^{\rm eq}(T)&=\exp(S^F_{1V}/k_{\rm B})\exp(-H^F_{1V}/k_{\rm B}T),\\
W(T)&=\frac{W_1(T)+W_{1V}\sigma\tau_f c_{1V}^{\rm eq}}
                {1+\sigma\tau_f c_{1V}^{\rm eq}} .
\end{aligned}
\]

\(T\) is in K. \(W_f, W_{\rm st}, W_{1V}\) are free, self-trapped
and monovacancy-trapped wing parameters; \(f_{\rm st}\) is a
self-trapped positron fraction and \(\tau_f,\tau_{\rm st}\) are the
respective lifetimes in seconds. \(\epsilon_0\) is the positron
self-trapped state energy above the conduction-band minimum (eV).
\(m_+\) is the effective positron mass, \(V_A\) the host atomic volume
(m³), and \(\nu'_j,\nu_j\) the mode frequencies with a self-trapped or
free positron. The frequency ratios and their product are
dimensionless, and \(A\) has units K\(^{3/2}\). The first-order sum is
printed as an approximation; the alternatives use the full product.
\(c_{1V}^{\rm eq}\) is a dilute fraction of lattice sites in the
elemental parent structure; \(H^F_{1V}\) is eV per monovacancy
event, \(S^F_{1V}\) is entropy per event and \(k_{\rm B}\) is in
matching units. \(\sigma\) is the trapping rate per unit vacancy
fraction (s⁻¹). Eq. (5) and Table 1 print \(\tau_f\); the prose
following Eq. (5) instead lists constant \(\tau_{\rm st}\). With the
assumed lifetime ratio held constant, the identifiable prefactor in
the printed equation is still the product
\(A_v=\sigma\tau_f\exp(S^F_{1V}/k_{\rm B})\).

- **Below the main trapping rise (§4.2a):** [Both alternatives](Schaefer1977-self-trapping.csv)
  fix \(\tau_f/\tau_{\rm st}=0.9\) and the frequency product at 10
  (case α) or 30 (case β). The reported \(W_f\) is 0.266 in both;
  the returned \((\epsilon_0,W_{\rm st})\) are (0.32 eV, 0.2516)
  and (0.29 eV, 0.2453). Eq. (3) with the printed
  \(2.414\times10^{21}\,\mathrm{m^{-3}K^{-3/2}}\) mass factor
  (\(m_+=m_e\)) and \(V_A=12.1\times10^{-30}\,\mathrm{m^3}\)
  gives \(A=3.424\times10^6\) and \(1.141\times10^6\) K\(^{3/2}\),
  versus printed \(3.5\times10^6\) and \(1.17\times10^6\).
  Retain the printed alternatives; no unique baseline was established.
- **Above \(T_\mathrm{C}\) (§4.2b):** [Table 1](Schaefer1977-table-1.csv),
  p. 807 (PDF p. 5), and the Fig. 1 fit use case β. The joint PM
  BCC reduction gives \(H^F_{1V}=1.53\pm0.15\) eV,
  \(A_v=10^6\), \(W_{\rm st}=0.2453\), \(W_{1V}=0.226\).
  The γ fit gives \(1.54\pm0.15\) eV, \(10^5\), 0.2441, 0.220.
  The middle of the BCC trapping sigmoid is inaccessible in
  stable α+δ, and γ lacks both ends of its sigmoid. The fit uses
  temperature-independent trapping parameters (detrapping and
  divacancies neglected). Allowing \(\sigma\propto T^{\pm1/2}\)
  gives enthalpy shifts of \(\pm0.08\) eV with similar fit quality;
  allowing the relative slope \(4\times10^{-5}\,\mathrm{K^{-1}}\)
  of \(W_{1V}\), borrowed from the fitted trapped Au wing
  (Herlach Eq. (16)), can be absorbed by changing the fitted
  wing parameters. This is a sensitivity trial, not a measured
  Fe slope. The paper does not report the objective weights,
  covariances, or absolute Fe capture calibration; no new fit was
  performed. The ±0.15 eV is attributed to scatter, without a
  stated confidence convention.
- **Conditional fractions (§5.2):** \(S^F_{1V}=(1.0\pm0.5)k_{\rm B}\)
  is assumed. At the 1184 K α-side limit the paper gives
  \(7.7\times10^{-7\pm0.9}\). Eq. (4) with the rounded inputs
  gives \(8.351\times10^{-7}\) for \(k_{\rm B}=8.617333262145
  \times10^{-5}\) eV/K; the two extreme parameter combinations
  give \(1.164\times10^{-7}\) and \(5.989\times10^{-6}\)
  (±0.856 in the base-10 exponent about the recalculated center).
  Preserve the printed center and spread. At 1811 K the same
  inputs give \(1.5014\times10^{-4}\) monovacancies; adding
  20% of the monovacancy result yields \(1.8017\times10^{-4}\)
  total, consistent with the printed \(1.8\times10^{-4}\)
  (180 ppm). If 20% meant a share of the total, the result
  would instead be \(1.8768\times10^{-4}\). The counting
  convention is not specified. Neither estimate measures entropy,
  the divacancy fraction, or the absolute δ concentration.
- **Migration (§§5.3–5.4):** With the monovacancy-only assumption,
  \(D^{\rm tracer}=f_{1V}D_{1V}c_{1V}^{\rm eq}\) (Eq. (7)),
  with tracer correlation factor \(f_{1V}=0.72\) for BCC.
  The printed event enthalpies are \(Q^{\rm SD}-H^F_{1V}\):
  PM BCC \(2.45-1.53=0.92\) eV, FCC \(2.80-1.54=1.26\) eV,
  and FM BCC \(2.88-1.60=1.28\) eV. The FM formation value
  \(1.60\pm0.15\) eV at about 570 K uses the Ruch magnetic
  extrapolation and the PM fit. The reported migration estimate
  \(1.28\pm0.25\) eV (Eq. (11)) is tied to the Zener extrapolation
  of tracer diffusion at 573 K. The printed \(D_{1V}\) in
  Eqs. (8) and (10) is \(0.5\exp[-H^M_{1V}/(k_{\rm B}T)]\)
  in cm²/s for the PM α and extrapolated FM α cases, respectively;
  the text explicitly assumes \(S^F_{1V}=k_{\rm B}\) for Eq. (10).
  The 220 K Stage III interpretation contrasts with the imported
  0.53±0.03 eV recovery activation energy [26]. It is a
  mechanism interpretation and supplies no measured vacancy
  migration energy or C/N binding parameter.

The 14 JSON records are disabled. Native ESPEI has no Doppler,
trapping, or vacancy-event likelihood for these records, and the
derived quantities share the same observations and model assumptions.
Formation and migration enthalpies use
\(1\,\mathrm{eV/event}=96485.33212331002\,\mathrm{J/mol\,events}\).
This is distinct from J per mole of occupied Fe and from a phase
Gibbs energy. \(T=-1\) and \(P=-1\) are archive placeholders, not
physical conditions. No new measurements of vacancy \(C_p\) or
vacancy formation entropy are available here.

## Citation and overlap audit

- [Matter Table 2, ref. 15](Matter1979-positron-angular-correlation.md#tables-and-shared-comparisons)
  copies the Schaefer BCC and FCC results. Matter's own Fe
  angular-correlation experiment is separate. Both papers cite the
  same expansion compilation ([15] here, [6] in Matter); the shared
  underlying expansion rows have not been identified. Both BCC reductions
  combine α and δ and both BCC migration summaries reuse [5].
  Matter's reported ~280 ppm assumes \(2.1k_{\rm B}\) and Schaefer's
  ~180 ppm assumes \(1k_{\rm B}\) and an estimated divacancy correction;
  these are conditional estimates using different assumptions.
- [De Schepper Table I, ref. 15](DeSchepper1983-iron-vacancies.md#citation-and-overlap-audit)
  reuses Schaefer's PM reduction and FM extrapolation, which is
  near 570 K rather than a fully ordered limit. Their own fit and
  their use of [Schulte's near-melting Doppler data](Schulte1978-positron-annihilation.md#delta-iron-evidence-and-citation-overlap)
  do not supply the missing Schaefer calibration. The low-T
  [Jackman Fe \(S\) data](Jackman1978-low-temperature-positron.md)
  are a separate apparatus and specimen.
- **Apparatus and comparison sources:** [8] is [Herlach–Maier](HerlachMaier1976-integrated-source.md#what-carries-over-to-schaefers-fe-experiment),
  pp. 197–199 (cited as p. 199). Its sealed-disc method differs from
  Schaefer's Fe tube and foil; the Au diffusion and Cd spectrum tests
  do not calibrate Fe. The in-press Argonne item [9] is
  [Maier et al. (1978)](Maier1978-bcc-positron-annihilation.md#what-the-fe-comparison-establishes),
  *J. Nucl. Mater.* **69–70**, 589–592 (`Maier1978BccPositron`),
  with different documented specimen and apparatus conditions.
  Treat its scan as a separate acquisition whose δ signal agrees
  closely with Schaefer's; the related trapping reductions can share
  systematic errors. [12] is [Herlach et al.](Herlach1977-positron-lifetimes-lineshape.md),
  Cd/Au lifetimes and wings (`Herlach1977CdAuPositron`); [13] is [MacKenzie–Lichtenberger](https://doi.org/10.1007/BF00900459),
  the earlier empirical threshold method and Cu comparator. [14]
  resolves to [Maier et al.](https://doi.org/10.1103/PhysRevLett.39.484),
  Ta Doppler vacancy formation and migration; it compares thresholds
  and formation enthalpies across crystal structures, and is separate
  from the unresolved Argonne citation. [18] is
  [Segers et al.](https://doi.org/10.1007/BF00890720), the In
  prevacancy-trapping comparator. The paper gives no original
  cross-system measurements from those cited series.
- **Diffusion and defect mechanisms:** [5] [Hettich–Mehrer–Maier](https://doi.org/10.1016/0036-9748%2877%2990078-3)
  and [23] [Graham–Tomlin](https://doi.org/10.1080/14786436308207320)
  are primary tracer leads underlying Table 1
  (`Hettich1977IronDiffusion`, `GrahamTomlin1963IronDiffusion`). [6]
  [Diehl–Merbold–Weller](https://doi.org/10.1016/0036-9748%2877%2990080-1)
  and [7] [Mondino–Seeger](https://doi.org/10.1016/0036-9748%2877%2990081-3)
  are companion studies on recovery and interstitial–vacancy
  interactions; resolve C/N and group-V scope before importing
  binding estimates. [1]–[4], [26]–[30] and [31]–[37] are
  earlier quench, recovery, defect clustering and interpretation
  references; follow [6] to isolate which series underpin the
  0.2 at. ppm impurity criterion and the alternative Stage III
  assignments. [24] [Ruch et al.](https://doi.org/10.1016/0022-3697%2876%2990001-9)
  (`Ruch1976FerromagnetDiffusion`) and [25] Zener (1952), *Imperfections in Nearly Perfect Crystals*,
  p. 289, are model inputs, not independent measurements of FM
  vacancy formation or migration.
- **Secondary and baseline sources:** [10] Jehn in Fromm–Gebhardt
  (1976), *Gase und Kohlenstoff in Metallen*, p. 306, and
  [11] Hultgren et al. (1973), `Hultgren1973`, lead to the source
  of the Fe evaporation estimate at 1730 K. [15] Touloukian et al.
  (1975), *Thermophysical Properties of Matter*, vol. 12, is the
  expansion compilation; [22] [Basinski et al.](https://doi.org/10.1098/rspa.1955.0102),
  `BasinskiHumeRotherySutton1955`, is the primary Fe lattice comparator
  cited for the α→γ spacing change. [16] and [17] are Seeger's
  [self-trapping](https://doi.org/10.1007/BF00884216) and
  [temperature-dependent trapping](https://doi.org/10.1007/BF00900321)
  models. [19]–[21] compare [trap escape](https://doi.org/10.1016/0375-9601%2873%2990255-7),
  [trapping-model extensions](https://doi.org/10.1007/BF00892335)
  and [positron defect spectroscopy](https://doi.org/10.1007/BF00884229),
  respectively. They establish possible model alternatives,
  without providing the absent Fe calibration.
