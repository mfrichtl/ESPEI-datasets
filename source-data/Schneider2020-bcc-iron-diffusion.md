# Schneider–Fu–Soisson–Barreteau (2020): BCC iron vacancy and tracer diffusion

[APS citation](https://doi.org/10.1103/PhysRevLett.124.215901), *Phys. Rev. Lett.*
**124**(21), 215901, published 28 May 2020; BibTeX
`SchneiderFuSoissonBarreteau2020IronDiffusion`. Numerical extraction is
from the six-page [arXiv v2 author manuscript](https://arxiv.org/pdf/2002.03126v2)
(5 August 2020), SHA-256
`327f934799be801df9e59776060f3fd122264ccbcef3274359c8574ca9ce780e`.
Printed and PDF page numbers coincide in this copy. The
[HAL copy](https://cea.hal.science/cea-02927614v1/document) has the same
manuscript text and an extra cover; its numbered manuscript pages are one
PDF page later. APS metadata were verified, but the APS typeset contents
and [supplement, ref. 52](https://link.aps.org/supplemental/10.1103/PhysRevLett.124.215901)
were access-restricted. Neither open manuscript includes the supplement;
the arXiv v2 source archive contains the main TeX, bibliography and three
figure files only. The parameter tables, vibrational values, detailed MC
reduction and exact assignment of all jumps cannot be replayed from it.

## Model and basis

Equation (2) is a DFT-parameterized Landau–Heisenberg effective interaction
model (EIM), with onsite terms \(A_i M_i^2+B_iM_i^4\), neighbor-shell
exchange \(J_{ij}^{(n)}\mathbf M_i\cdot\mathbf M_j\), and chemical pair
terms \(V_{ij}^{(n)}\). The pure BCC Fe vacancy model changes onsite
coefficients in the first and second neighbor shells but retains the bulk
exchange coefficients for remaining sites. The saddle model independently
changes onsite and exchange coefficients for the saddle atom and its
neighbors. For Cu the authors add one substitutional solute and a vacancy
to a BCC Fe host and parameterize binding and barrier configurations
separately. The main paper does not specify the Cu supercell composition,
pressure, numerical DFT setup, or a numerical Cu vacancy-reservoir
definition. `X_CU=0` indexes the limiting solute property. Pressure and
missing temperatures are encoded as `-1` only for archival indexing.

For formation the two spin-MC populations share a BCC Fe lattice: one
is frozen FM and the second samples the temperature-dependent magnetic
distribution. The relative vacancy visits and the known FM vacancy
formation energy give the temperature-dependent magnetic-model formation
free energy. Migration is a saddle-minus-lattice quantity. Below the
Curie temperature the quantum branch uses Bose–Einstein spin statistics
in a quasiharmonic treatment; the classical comparison uses Boltzmann
statistics. The reported model \(T_C\) is 1050 K; 1044 K is the Keffer
handbook comparator [53]. The separately calculated FM vibrational entropy
and attempt frequencies enter the diffusion calculation; they are not in
Fig. 1's magnetic quantities. Magnon–phonon coupling is omitted.

In Eq. (3), \(D^*=\langle r^2\rangle/(6t)\) in \(\mathrm{m^2\,s^{-1}}\);
the reported diffusion calculation scales \(D^*\) by \(C_v/C_\mathrm{MC}\).
For Fe, Eq. (4) gives \(D^*=a^2 f_0 C_v\nu_0
\exp[-G_\mathrm{mag}^{m}/(k_\mathrm BT)]\), with
\(C_v=\exp[-G^f/(k_\mathrm BT)]\) in the dilute limit. For dilute Cu in
Eq. (5), \(f_2,C_v^{1nn},\nu_2,G_\mathrm{mag}^{m,\mathrm{Cu}}\) replace
the corresponding factors. Here \(a\) is the lattice parameter, \(f_i\)
are dimensionless correlation factors, \(C_v\) is the equilibrium vacancy
fraction (locally at a first neighbor of Cu for \(C_v^{1nn}\)), \(\nu_i\)
are attempt frequencies in \(\mathrm{s^{-1}}\), \(T\) is in K and
\(k_\mathrm B\) is Boltzmann's constant in eV/K for the archived per-event
energies. For Fe, the text defines \(Q(T)=G_\mathrm{mag}^{f}
+G_\mathrm{mag}^{m}\). Eq. (1) uses \(Q_\mathrm{PM}(1+\alpha S^2)\)
with reduced magnetization \(S\) and dimensionless \(\alpha\) fixed by
the FM and PM limits. The Fig. 3 Ruch comparisons reuse the EIM limits
and magnetization; they are not independent model evidence.

## Table and text

[Reported-value transcription](Schneider2020-reported-values.csv) preserves
Table I, its caption, and related numerical statements with original units.
The reported model limits are:

| Quantity (eV per stated event) | Fe FM | Fe PM | Dilute Cu in Fe FM | Dilute Cu in Fe PM |
|---|---:|---:|---:|---:|
| Formation \(H^f\) | 2.20 | 1.99 | 2.04 | 1.99 |
| Migration \(H^m\) | 0.69 | 0.43 | 0.55 | 0.39 |
| Activation \(Q\) | 2.92 | 2.46 | 2.66 | 2.44 |
| Printed \(Q\) minus printed \(H^f+H^m\) | +0.03 | +0.04 | +0.07 | +0.06 |

The caption calls these limiting free energies; rows retain the printed
symbols, and the prose calls them limiting energies. FM is the ground-state
limit; PM is an asymptotic BCC model calculation at 2000 K (above Fe
melting), not a measured δ point. The authors estimate errors from fitting
of 0.05 eV, with no covariance supplied. The reported activation values
are retained as separate comparisons: simple rounding to two decimals does
not explain the displayed offsets. Fig. 1 also gives approximate 2000 K
markers near 2.00 and 0.45 eV for formation and migration magnetic free
energy, respectively; do not overwrite the table's 1.99/0.43 eV limits
with raster readings or force the series to share endpoints. The precise
reduction behind these differences is unresolved. The Cu formation column
does not specify a shell; Eq. (5) alone does not identify that row as a
first-neighbor formation energy.

The calculated diffusion prefactors are \(1.8\times10^{-4}
\pm9\times10^{-5}\) (Fe) and \(6.7\times10^{-5}\pm3\times10^{-6}\) (Cu)
\(\mathrm{m^2\,s^{-1}}\). The Cu–vacancy binding energies use positive
values for attraction: 0.24 eV at first neighbor and 0.17 eV at second
neighbor in the FM limit (p. 3); the first-neighbor result is repeated on
p. 4 with a PM magnetic binding free energy of 0.09 eV. The prose does
not assign an exact temperature to that PM binding number. Do not infer
it by subtracting columns of Table I. The BCC \(f_0=0.727\) is sourced
to Le Claire [60]; the reported Cu \(f_2\) tends to about 0.73 at high
temperature, also resolved by the Fig. 2 curve.

## Figure transcription and eligibility

The [axis calibration](Schneider2020-axis-calibration.csv) and
[point coordinates](Schneider2020-figure-pixels.csv) use the native
arXiv v2 source figure images (`figure_1.png`, `figure_2.png`,
`figure_3.png`) with origin at the top left. Panel letters here are in
row-major reading order. The three PNG SHA-256 digests, in figure order, are:

- `a58e57289fb241a529f8ec4d27f7f2d3f79652f14711bcafa94a1fe2482bf520`
- `541fcd194adcce45fa0980c56ddfb6a335e0cdd354602dcda22aabdc8f5d928a`
- `e052b5a7d76b2feb4d782c2f604caf758d9170166a27b215eda3fc7a683ca713`

Fig. 1 and Fig. 3a EIM rows use visually checked symbol centers; for
open triangles the center is estimated from the triangle edges. Fig. 2
and the Fig. 3 Ruch branches use selected visible line centers, including
dash centers, with no interpolation across obscured sections. Fig. 3a
uses the 2.30 and 2.90 eV ticks, rather than the upper plot border.
`x_axis` and `y_axis` are calibrated linearly in the displayed coordinates;
`T_K` uses the nearest 5 K on linear plots and the nearest kelvin to
\(1/x_\mathrm{axis}\) on reciprocal-temperature plots. Fig. 2a/c
`y_axis` is \(\log_{10}(D/(\mathrm{m^2\,s^{-1}}))\); `value` takes
its anti-log. Other plots retain their displayed units (eV, \(k_\mathrm
B\) per event, or dimensionless). Digitizer precision is not scientific
uncertainty; entropy readings within raster resolution of zero may have
either sign and are not evidence for nonzero entropy at 0 K.

- Fig. 1 (p. 3): unary Fe formation/migration \(G,H,S\). Classical
  triangles only where distinct, with near-coincident sections omitted.
- Fig. 2 (p. 4): unary self diffusion (quantum, classical, asymptote);
  binary dilute Cu diffusion and the separate \(f_2\) and frozen-FM
  \(f_2\) curves. `F0`, `F2`, `F3`, `F3'`, `F3''`, `F4`, `F4'`,
  `F4''` and `F5` retain the source labels; the legend does not assign
  microscopic paths for all branches. Parts of `F3'` overlap other
  jumps and were left unsampled. The repeated Fe curve in Fig. 2c and
  the external constant \(f_0\) in Fig. 2b are not stored as new series.
- Fig. 3 (p. 4): unary EIM activation markers and all three Ruch curves.
  EIM formation and migration markers repeat the magnetic model
  quantities in Fig. 1 and are represented there.
- Fig. 2 experimental dots/triangles are pooled replots without
  pointwise attribution, with Fe points appearing in both panels.
  Table I experimental rows are secondary reductions and remain in the
  reported-value CSV only. Use verified primary records for experiments.

The [20 Fe records](../datasets/1-unary/Fe/evaluated) and
[17 Cu–Fe records](../datasets/2-binary/Cu-Fe/evaluated) are disabled
comparison datasets covering 18 reported model values and 368 digitized
model points. Stock ESPEI does not score these defect events, model spin
thermochemistry, or kinetic observables.

The closest crosswalk to [Li et al. 2021](Li2021-magnetic-vacancies.md)
is Schneider Fig. 1a (absolute magnetic-model vacancy \(G_f\)) versus
Li Fig. 4a (shift from FM \(G_f\)) and its Table IV (absolute values).
At 1500 K Schneider's quantum marker is about 2.00 eV vs Li's 2.03 eV;
both have a 2.20 eV FM reference. Schneider's Fig. 1e peaks near 1050 K
at roughly \(9.5k_\mathrm{B}\) of **magnetic** formation entropy, and
is near zero by 1300–1500 K in that model. Treat the two papers' BCC
predictions as shared model lineage, retaining their numerical
differences and spin treatments. Neither gives independent total δ-Fe
formation entropy or a measured vacancy concentration, and migration,
activation and Cu-related results cannot substitute for that evidence.

## Citation and overlap audit

- Table I note (a) includes [1–5, 7, 8, 10, 66]; Fig. 2 Fe uses
  [1–5, 7, 8, 10]. The archived [De Schepper 1983](DeSchepper1983-iron-vacancies.md)
  [66] (`DeSchepper1983Vacancies`) is a positron reduction and diffusion
  comparison, not an independent tracer series. [1] Hettich
  (`Hettich1977IronDiffusion`) and [8] Graham–Tomlin
  (`GrahamTomlin1963IronDiffusion`) also enter earlier vacancy audits.
  [2] Buffington, [3] Walter–Peterson, [5] James–Leak and [7]
  Geise–Herzig have separate phase or alloy branches; compare against
  the original studies rather than the composite range or plot.
- [4] is [Iijima–Kimura–Hirano](https://doi.org/10.1016/0001-6160(88)90127-7)
  on Fe self-diffusion/isotope effect. It is also cited for the Cu replot,
  but the matching bibliographic item does not establish a Cu point
  assignment. The manuscript repeats [4]'s year, volume and first page
  for [10]. The likely [10] match by author/topic is
  [Lübbehusen–Mehrer (1990)](https://doi.org/10.1016/0956-7151(90)90058-O);
  the marker crosswalk remains unresolved. [6] corrupts Birchenall's
  name; *Trans. AIME* **218**, 980 identifies the Borg–Birchenall paper.
- Cu: [14] [Salje–Feller-Kniepmeier](https://doi.org/10.1063/1.323934)
  gives chemical diffusion and solubility; these are distinct from
  tracer data. [67] [Toyama et al.](https://doi.org/10.1016/j.scriptamat.2014.03.009)
  is the 550–750 °C **FM** atom-probe diffusion-couple study, with
  published abstract slope 3.22 eV. The as-printed
  2.53 eV FM and 2.43 eV PM reductions attributed to [67] do not match
  that scope/slope as stated. Neither row is assigned to that study as a
  primary result. [11–13] are older Cu source leads mentioned in the
  text but not individually keyed in the figure.
- Fe magnetic and kinetic comparators include [16] Ding, [17] Sandberg,
  [18] Wen–Woo, [20] Domain–Becquart, [22] Ruban–Razumovskiy, [23]
  Gambino–Alling, and [26] Ruch (`Ruch1976FerromagnetDiffusion`). Several
  of these recur in Li; audit the original calculation before use.
  [53] Keffer, [58] Adda–Philibert, [59] Mehrer and [60] Le Claire are
  secondary/theoretical guides for the Curie comparator or diffusion
  definitions. [54] Körmann et al. is a route to the spin–phonon effects
  explicitly omitted here. [61] Bergqvist–Bergman and [63] Wu et al.
  concern the quasiharmonic/quantum spin treatment.
- Chemical and magnetic model lineage: [19] Tapasa et al. is a C–Fe
  defect model, [21, 30, 36–38] concern Fe–Cr, [31, 35] Fe–Cu,
  [32] Fe–Ni and [33] the FCC Cr–Fe–Ni cluster expansion.
  [24–25] are magnetic-state-dependent
  substitutional-solute calculations; check precise species and
  distinguish solute–vacancy from solute–solute energies. Ref. [29]'s
  author/journal locator is malformed; [Pierron-Bohnes–Cadeville–Gautier](https://doi.org/10.1088/0305-4608/13/8/014)
  is the matching Fe–Co local-order study. Ref. [50] prints `1440109`;
  the matching [Wolverton–Ozoliņš–Asta](https://doi.org/10.1103/PhysRevB.69.144109)
  is on H in Al, cited for computational methodology, not Fe data.
  The [Schneider dissertation](https://theses.fr/2019SACLS367) is a
  related source for the Fe method and its distinct Fe–Mn extension;
  compare versions and parameter tables before treating it as equivalent
  to the missing supplement.

Follow-up checklists: [Fe](future-sources/Fe.md#thermal-vacancies),
[Cu–Fe](future-sources/Cu-Fe.md), [C–Fe](future-sources/C-Fe.md#carbonvacancy-trapping),
[Co–Fe](future-sources/Co-Fe.md), [Cr–Fe](future-sources/Cr-Fe.md),
[Cr–Fe–Ni](future-sources/Cr-Fe-Ni.md),
[Fe–Mn](future-sources/Fe-Mn.md), [Fe–Ni](future-sources/Fe-Ni.md),
and [Fe–V](future-sources/Fe-V.md).
