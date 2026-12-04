# De Schepper et al. (1983): Fe-site monovacancies in α-iron

L. De Schepper, D. Segers, L. Dorikens-Vanpraet, M. Dorikens, G. Knuyt,
L. M. Stals and P. Moser, “Positron annihilation on pure and carbon-doped
α-iron in thermal equilibrium,” *Phys. Rev. B* **27**(9), 5257–5269
(1 May 1983), [DOI](https://doi.org/10.1103/PhysRevB.27.5257).
The supplied 13-page PDF, verified against the rendered pages, has SHA-256
`512e5645d585690b203302e708d3880dd9b8ed364b3af8e889d2a67c3689a836`.
Printed page 5257 is PDF page 1.

## Primary enthalpy inferences

| State | As printed (eV per monovacancy) | Evidence and scope |
| --- | --- | --- |
| Paramagnetic α | 1.79 ± 0.10 | §III A, p. 5262, Fig. 2 and Table III. Two-state fit to the very pure specimen (C ≤1 atomic ppm); positron trapping is noticeable near the 1043 K Curie point and above, with measurements ending at 1183 K. |
| Fully ordered ferromagnetic α limit | 2.0 ± 0.2 | §III B, pp. 5264–5265 and Table III. Three-state fit to Fig. 4 for 50 atomic ppm nominal bulk C. The sensitivity arises around 940–1043 K through C–vacancy pair trapping. The reported quantity is the extrapolated fully ordered limit of Eq. (4), not an observation at one temperature. |
| Alternative paramagnetic reduction | 1.76 ± 0.10 | Appendix A, p. 5268, parameter set (i), same Fig. 2. Preferred set (ii) gives 1.79 ± 0.10. Preserve the alternative as a correlated reduction. |

One eV per vacancy equals `96485.3321233100184` J per mole of
vacancies (exact SI e and Avogadro constant). The
[unary enthalpy record](../datasets/1-unary/Fe/evaluated/FE-VACANCY_FORMATION_H-BCC_A2-DeSchepper1983-table-III.json)
stores the three reductions once, with uncertainty and source ranges.
It is disabled because stock ESPEI has no isolated-monovacancy formation
enthalpy likelihood. These are defect formation enthalpies (one host Fe
transferred to bulk Fe), not bulk `HM_FORM`, a self-diffusion activation
enthalpy, or an energy assigned to a completely empty lattice. The
ferromagnetic inference uses a binary specimen; it estimates the same
isolated Fe monovacancy quantity, conditional on the binding and
dissolved-carbon model below. Table I's α/δ heading covers earlier
literature; the present work did not measure δ.

## Specimens, trapping and related Fe–C evidence

- Pure and 50 at. ppm C series: cooled in steps from 1183 K to about
  600 K (10 K intervals reported; stability better than 1 K). The 750
  at. ppm C series was measured on heating, binning over ±5 K (§II,
  pp. 5259–5260). The furnace-tube vacuum was about \(10^{-6}\) Torr;
  this describes the exterior of the sealed specimen, not a calibrated
  hydrostatic specimen pressure. The archive index `P=-1` denotes that
  no such pressure is specified.
- Fig. 2 plots the pure Fe measured Doppler line-shape \(S\), while
  Figs. 4 and 6 plot instrument-normalized \(S'\) after aligning their
  pre-trapping lines with the pure sample. Dots are the measured signals;
  solid and dashed curves are model calculations. Fig. 6 uses the same
  Table III parameters as a check, and its drop at 1160–1170 K is reported
  as the α→γ transition on the 750 at. ppm bulk-C specimen. That interval
  is archived as a [signal bracket](../datasets/2-binary/C-Fe/evaluated/C-FE-ALPHA_GAMMA_BRACKET_T_K-DeSchepper1983-fig-6.json);
  it gives neither a tie line nor an equilibrium phase composition.
  Raw signal values are not tabulated. A quantitative reuse of the plots
  requires marker recovery (some are close to the model curves),
  calibration and a positron-trapping likelihood; there is no direct
  vacancy fraction series to ingest as such.
- The [binding inputs](../datasets/2-binary/C-Fe/evaluated/C-FE-VACANCY_C_BINDING_E_EV-BCC_A2-DeSchepper1983-table-III.json)
  are **1.0 ± 0.1 eV** per pair in the fully ordered ferromagnetic
  limit (dissociation minus assumed migration enthalpy; refs. 5, 7, 20,
  21) and **0.65 ± 0.05 eV** in the paramagnetic limit (adjusted
  Masuda estimate, including private communication [41]). Eq. (9)
  uses the same squared reduced magnetization interpolation as Eq. (4).
  These were assumed in the Table III fit, not independently fitted by
  that experiment. Reported FM uncertainty is mainly due to binding.
- Table III fixes \(m=6\), \(A_v=A_p=(4\pm1)10^6\),
  \(S_v=S_p=0.595\pm0.008\), \(S_{f,0}=0.5070\) and
  \(\alpha=3.055\,10^{-5}\ {\rm K}^{-1}\). The alternative in Appendix A
  uses \(A_v=(2\pm1)10^6\) and \(S_v=0.624\pm0.008\).
  In Eq. (3), \(A_v=(\mu/\lambda_f)\exp(S_f^v/k_B)\):
  the experiment does not resolve formation entropy separately from the
  positron trapping rate. Ditto for pairs in Eqs. (6) and (11).
- Fig. 5 and Eq. (7) use Chipman's phase diagram [29,39]; Eq. (8)
  uses Swartz [30,40]. They supply dissolved interstitial C for the
  positron model, not new Fe–C solvus observations. Potter's magnetization
  [36] in Fig. 3 is a replot; the dashed Brillouin curve is a model.
- [Raw Table II](DeSchepper1983-table-II.csv) preserves all 27 bulk
  assay rows and inequality signs. This is one nominal Fe sample with
  residuals in atomic ppm, not independent unary/binary equilibria of
  the constituents or the composition of a vacancy. The published trace
  limits and the doped bulk-C specifications do not identify the
  dissolved defect fractions. The Fe and Fe–C checklists link this
  specimen evidence; no separate cross-system phase data are reported.

## Citation and overlap audit

- Table I: [Schaefer et al. [15]](Schaefer1977-iron-vacancies.md#reported-reductions-and-arithmetic), [Matter et al. [23]](Matter1979-positron-angular-correlation.md#tables-and-shared-comparisons), Kim–Buyers [24]
  and [Maier et al. [25]](Maier1978-bcc-positron-annihilation.md#what-the-fe-comparison-establishes)
  are older evidence, copied in the source notes below. The entries with
  identical FM and PM values are assumed common
  values, and Schaefer's FM value is a theoretical extrapolation to
  about 570 K; its PM result uses both α and δ BCC ranges. Maier prints
  one joint BCC estimate and no uncertainty; the ±0.1 eV in Table I is
  not a primary uncertainty from Maier's proceedings.
  Different signal observables and impurity trapping make simple
  pooling inappropriate. In particular, Kim–Buyers' specimen contents
  quoted in §III E (110 O, 12 N, 10 C **weight** ppm) are not Table II.
- [Schulte et al., ref. 47](Schulte1978-positron-annihilation.md#delta-iron-evidence-and-citation-overlap)
  provide the near-melting \(S\) signal used to estimate a ratio and
  select the preferred preexponential reduction in Appendix A.
  De Schepper flags uncertainty in whether δ trapping saturated and
  does not extract an independent δ formation enthalpy.
- Preliminary report [31] is overlapping evidence. Hettich et al. [18]
  and the De Schepper self-diffusion reanalysis [19] are a separate
  diffusion lineage; §IV's inferred migration values (PM \(0.6\pm0.1\)
  eV, FM 0.16–0.95 eV) are conditional on vacancy-mediated diffusion.
  They do not constrain formation entropy. Appendix A values quoted
  for V/Nb/Ta/Mo/W are a range-setting secondary comparison from [45],
  not new observations on those metals. The
  [Fe checklist](future-sources/Fe.md#thermal-vacancies) points to the
  primary methods, the [Fe–C checklist](future-sources/C-Fe.md#carbonvacancy-trapping)
  tracks binding and overlap, and the original refractory-metal study is
  queued for [V](future-sources/V.md), [Nb](future-sources/Nb.md),
  [Ta](future-sources/Ta.md), [Mo](future-sources/Mo.md), and [W](future-sources/W.md).

| Table I source | FM BCC, eV | PM BCC, eV | γ, eV | Method |
| --- | --- | --- | --- | --- |
| [25] | 1.5 ± 0.1 | 1.5 ± 0.1 | 1.5 ± 0.1 | Wing |
| [15] | 1.60 ± 0.15 (extrapolated) | 1.53 ± 0.15 | 1.54 ± 0.15 | Wing |
| [24] | 1.4 ± 0.1 | 1.40 ± 0.10 | 1.7 ± 0.2 | Normalized peak count |
| [23] | — | 1.60 ± 0.10 | 1.40 ± 0.15 | Normalized peak count |
