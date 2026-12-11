# Wood et al. (2004): cementite lattice parameters and molar volume

[J. Appl. Cryst. **37**(1), 82–90](https://doi.org/10.1107/S0021889803024695),
accepted in 2003 and published in 2004. The inspected nine-page [article
snapshot](https://discovery.ucl.ac.uk/id/eprint/8923/) has SHA-256
`663df7b5f08c6136c3a2245acbb1d6764553b8e68230aa1029e37d3132f76c28`.
Printed pages are PDF page + 81.

## Specimen and state

The 90 mass% Fe / 10 mass% C starting mix was pelleted at 50 MPa and
sintered at 1.5 GPa and 1473–1523 K for 30 min. Graphite was removed after
synthesis; the neutron specimen pooled three batches (about 1.3 g).
Weak impurity peaks were attributed to wüstite and were omitted from the
structural refinement. No separate oxide lattice or composition series was
reported. The diffraction target is nominal stoichiometric Fe₃C, rather
than the starting mix.

ISIS HRPD time-of-flight diffraction was measured at 4.2 K and on heating
from 20 to 600 K in 20 K steps. Temperature was controlled to better than
±0.1 K during measurement using a Rh–Fe thermometer. The cryofurnace used
30 mbar He exchange gas, recorded as **3000 Pa**. There is no correction
to the database's 101325 Pa reference pressure. Synthesis pressure is
unrelated to the diffraction pressure; the paper reports no compression
measurements. In the earlier furnace runs the authors saw decomposition
above about 650 K, rapid above 800 K (§1); this study gives no measurement
at the eutectoid temperature.

## Crosswalk between figures and supplements

- **Figures 2 and 3(a)** (p. 85/PDF p. 4): 31 sets of \(a,b,c\) and the
  same 31 cell volumes. The backscattering-only Pawley-type CAILS refinement
  is the authors' chosen cell series (§2). The [raw marker coordinates and
  ticks](Wood2004-fe3c-figures.json) are measured in the two embedded
  rasters extracted with `pdfimages`, with the origin at the top left.
  Ordinate ticks are linearly interpolated. Figure 2 reports ±1 estimated
  standard uncertainty; the graphic cap positions are preserved, including
  the obscured upper `a` cap at 600 K. Figure 3(a) uncertainties lie within
  the symbols. The product of the separately digitized axes agrees with
  Figure 3(a) within 0.003 Å³ throughout. Figure 3(a) is the single volume
  observation at each temperature; do not count the axes as extra volume
  data. No uncertainty weights were inferred from symbol sizes or an
  assumed axis covariance.
- **[CIF](https://doi.org/10.1107/S0021889803024695/ks0206sup1.cif)** and
  **[ZIP](https://doi.org/10.1107/S0021889803024695/ks0206sup2.zip)**:
  IUCr's [CIF download](https://scripts.iucr.org/cgi-bin/sendcif?ks0206sup1)
  and [ZIP download](https://scripts.iucr.org/cgi-bin/sendsupfiles?cnor=ks0206&file=ks0206sup2.zip&mime=multipart/x-zip)
  returned both original supplements. Their SHA-256 values are in the
  figure transcription.
  The ZIP has 31 GSAS `.exp` and `.LST` files and the 31 pairs of
  `_BS.DAT` and `_90.DAT` profiles. The experiment and both profile
  headers identify the temperatures for CIF blocks `G23753_phase_1`
  through `G23783_phase_1` (the CIF cell temperature field is `?`).
  The cell lengths, their estimated standard uncertainties, and cell
  volumes are preserved as supplied in the [structure
  transcription](Wood2004-fe3c-structure.csv). The CIF was produced by
  GSAS2CIF; the exact structural cell volumes are from the two-bank
  Rietveld refinement. They exceed the Figure 3(a) volumes by
  0.201–0.246 Å³. They share the same diffraction patterns and are a
  disabled comparison.
- **Table 1** (p. 88/PDF p. 7) supplies fractional coordinates and
  isotropic displacement parameters, preserved as printed in the structure
  transcription. In the paper's `Pnma` setting Fe1 is on 8d, Fe2 and C
  are on 4c with \(y=1/4\), and the two Fe displacement parameters are
  constrained equal. The columns \(100u_\mathrm{Fe}\) and \(100u_\mathrm C\)
  retain the printed scale (divide by 100 for Å²). The authors caution
  that omitting magnetic scattering can bias these structural results;
  their refinements did not resolve the magnetic structure.
- **Figure 3(b)**: 30 digitized differences at adjacent-temperature
  midpoints (12.1 K, then 30–590 K). They are derived from Figure 3(a)
  and are disabled. The continuous model segments and the fitted jump
  were not digitized as data.

## Volume basis and ESPEI eligibility

For cell volume \(V_\mathrm{cell}=abc\) in Å³,
\[
 V_\mathrm{formula}=\frac{10^{-30}N_A V_\mathrm{cell}}{4},\qquad
 V_m=\frac{10^{-30}N_A V_\mathrm{cell}}{16},
\]
with \(N_A=6.02214076\times10^{23}\ {\rm mol}^{-1}\). These are in
m³/mol Fe₃C and m³/mol atoms, respectively. `VM` uses the latter and the
`CEMENTITE_D011` configuration `(FE)₃:(C)₁`. The digitized volume spans
about 5.811–5.874 cm³/mol atoms. [Schneider–Inden](Schneider2007-carbides.md)
give 5.847 cm³/mol atoms from Pearson with no identified measurement
temperature; that value is retained in the detached seed as
\(2.3388\times10^{-5}\) m³/mol Fe₃C. No link between that handbook value
and this HRPD run is established.

The 16 Figure 3(a) rows at 300–600 K are enabled for opt-in ESPEI
`StepLogVA`. The 15 rows at 4.2–280 K are held separately because the
installed parameter-selection workflow filters \(T<298.15\) K. On the
hash-verified detached `joint-011-pressure/Fe-C.xml` (SHA-256
`527fc2585b2695e3bd280ed50be8029e6f8d786335ca434af88064bcdb8e3908`),
`Model.V0` is \(5.847\times10^{-6}\) m³/mol atoms and `VA` is zero at
the exact endmember. The 16 responses at 3000 Pa were finite and matched
independent \(\ln(V_m/V_0^{\rm atom})-VA\) using the native atom-basis
volume within \(3\times10^{-16}\) in dimensionless log volume. This
validates data selection and basis. The stock smooth `VA`
features do not explicitly describe a change in slope at the magnetic
transition. No optimization, pressure extrapolation or database change
was performed.

## Published fits and dependent estimates

Wood's Eqs. (1)–(3) fit eight points from 460–600 K to
\[
 V(T)=V_r\exp\big[\alpha_0(T-T_r)+\tfrac12\alpha_1(T^2-T_r^2)\big].
\]
\(T\) and fixed \(T_r=300\) K are temperatures; \(V_r\) is a fitted cell
volume in Å³, not the measured 300 K volume. \(\alpha_0\) and
\(\alpha_1\) have units K⁻¹ and K⁻². The authors report
\(V_r=154.8(1)\), \(\alpha_0=-4(2)\times10^{-5}\) and
\(\alpha_1=1.6(3)\times10^{-7}\) for the linear-in-temperature
expansion coefficient. Fixing \(\alpha_1=0\) gave
\(V_r=154.14(5)\) and \(\alpha_0=4.1(1)\times10^{-5}\).
The fitted interval includes the 460 K point below the full-range
fitted transition. Do not use these regressions to fill high-temperature gaps.

For the whole 4.2–600 K range the authors combined a third-order
Grüneisen approximation and a mean-field magnetostriction term
(Eqs. 4–7):
\[
 V(T)=V_0\left[1+\frac{U(T)}{Q-bU(T)+cU(T)^2}\right]+A m(T)^2,\qquad
 U(T)=9N k_B T (T/\theta_D)^3
      \int_0^{\theta_D/T}\frac{x^3\,dx}{e^x-1}.
\]
\(U\) is thermal vibrational energy (J per cell, excluding zero-point
energy), \(N=16\), and \(k_B\) is the Boltzmann constant. The reduced
magnetization \(m=M_S(T)/M_S(0)\) is determined by the mean-field
Brillouin function for fixed \(J=1/2\), with \(m=0\) above \(T_c\).
The fitted \(\theta_D,Q,V_0,c,A,T_c\) and fixed \(b=3/2\)
(\(K'_0=4\)) are transcribed separately. Here \(\theta_D,T_c\) are in K,
\(Q\) in J per cell, \(c\) in inverse J per cell, and \(V_0,A\) in Å³
per cell; \(b\) and \(m\) are dimensionless. This \(V_0\) is the authors'
extrapolated structural volume with disordered local moments and is
distinct from the database reference volume. The paper does not report
the fitting weights. No new fit or predictions were generated.

The transition \(472(3)\) K is estimated from the volume fit; \(483\pm5\)
K is the distinct Tsuzuki magnetization result quoted by Wood. The
pressure estimates in the transcription (including the ~9 GPa change
in bulk modulus) use the fitted expansion jump, literature compression
and assumed \(P\)–\(T\) slope. They are not independent compression or
magnetic measurements. None of these reductions constrain carbon
insertion in δ-ferrite or the 1-atm peritectic.

## Citation and overlap audit

| Citation | Role and follow-up |
|---|---|
| `VocadloBrodholt2002Cementite` | The earlier POLARIS pilot used the same preparation protocol, but Fig. 2 is a separate three-bank run at 300–650 K with graphite/Fe impurities included in refinement. Wood §3.2 expressly reuses its 300 K pattern for the magnetic symmetry comparison; the HRPD lattice series above uses different acquisitions. Batch identity is unverified. Keep pilot observations, DFT and derived EOS separate. |
| `ReedRoot1997Cementite`, Gachon–Schmitt (1971) | Higher-temperature neutron series (523–1073 K, multiphase Fe–2.77 mass% C) and five XRD states (73–773 K). Recover primary axes and the reported break near 873 K in Reed–Root. Wood's \(5.2(2)\times10^{-5}\) K⁻¹ value is a reduction. Wood cites 1998 and misprints the volume as 1; Crossref identifies vol. 38, issue 1, 18 December 1997. Gachon–Schmitt values reprinted by Okamoto are regressions. |
| `Scott2001Cementite`, `Li2002Cementite`, `Wood1993Core` | Scott and Li supply independent ambient-temperature DAC series; verify pressure calibrants, media, fixed volume choices and experimental rows. Bernard J. Wood (1993) supplies Fe–C/Fe–C–S high-pressure experiments and an inferred Fe₃C EOS based in part on Gachon–Schmitt; separate the two. |
| `Tsuzuki1984IronCarbides`, `HoferCohn1959Carbides`, `Haglund1991Cementite` | Synthesis, magnetization, decomposition and electronic-structure leads for iron carbides. Distinguish Fe₃C from Fe₇C₃ and other carbides, and separate moment calculations from observations. Wood's run does not add a magnetization dataset. |
| `HerbsteinSmuts1964Cementite`, `FasiskaJeffrey1965Cementite` | Structural XRD/neutron comparators. Check which earlier diffraction results Herbstein–Smuts reuses; the Fasiska–Jeffrey specimen compared here is Fe₂.₇Mn₀.₃C, tracked under [C–Fe–Mn](future-sources/C-Fe-Mn.md). Hyde–Andersson's *Inorganic Crystal Structures* (1989) is structural interpretation, not new diffraction. |
| `Kohlhaas1967Lattice`, `BasinskiHumeRotherySutton1955`; Krishnan et al. (1979), *Thermal Expansion of Crystals* | Unary [Fe](future-sources/Fe.md) diffraction and a handbook comparator for the 600 K expansion of α-Fe; trace common data rather than adding the quoted expansion as an independent datum. |
| `VocadloKnight2002FeSi`, `Wood2002KMgF3` | Distinct primary expansion experiments cited for the Grüneisen method. Track [Fe–Si](future-sources/Fe-Si.md) and [F–K–Mg](future-sources/F-K-Mg.md) separately. |
| Fei (1995), Angel (2000), Wallace (1998); Blundell (2001), Dekker (1964), Shiga (1981), Pippard (1981) | Reference conventions and models for expansion, compression, mean-field magnetostriction and the second-order transition slope. The instrument/software references (Ibberson et al., Brown–Matthewman, Pawley, Larson–Von Dreele) document the two refinement paths. These provide no new Fe₃C observations here. |

Regenerate or verify with `python source-data/generate_wood2004.py datasets
[--check]` in `ESPEI-datasets`. See the [Fe–C source checklist](future-sources/C-Fe.md#carbide-and-fe-c-solution-volumes).
