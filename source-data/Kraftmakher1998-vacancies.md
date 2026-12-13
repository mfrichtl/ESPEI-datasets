# Kraftmakher (1998): equilibrium vacancies and high-temperature thermophysics

Yaakov Kraftmakher, *Physics Reports* **299**(2–3), 79–188 (June 1998),
[DOI](https://doi.org/10.1016/S0370-1573(97)00082-3), `Kraftmakher1998Vacancies`.
The supplied 110-page issue PDF has SHA-256
`287d5bf206916e1d41897bd2f4ba6b348fe9554a069348a9d2a5030e4a0581a9`.
The title and pagination agree with the journal metadata. Printed page \(p\)
is PDF page \(p-78\), including the early title and contents pages.
Table transcriptions are from the rendered pages; the CSVs retain the printed
digits, column order within each entry, and limits. In two-column tables
the left block precedes the right block.

## Pure Fe and the vacancy-free baseline

The review does not report a pure-Fe vacancy fraction, formation enthalpy,
formation entropy, or phase-resolved Fe calorimetry. The Fe row in Table 7
(p. 125; PDF p. 47) is Volkov's [228] theoretical **specific vacancy
resistivity**, \(\Delta\rho/c_v=6.40\times10^{-4}\ \Omega\,\mathrm{cm}\)
(\(6.40\times10^{-6}\ \Omega\,\mathrm m\) per unit site fraction). The
review gives neither the Fe phase nor an evaluation temperature in this
row; its use also needs an independently isolated vacancy resistivity.
The Fe₃Al and Fe₃Si examples (§§7.2, 11.3, 12.6) concern ordered compounds.

- **What calorimetry identifies.** The curvature of measured total \(C_p\)
  can also contain anharmonic, dilation and electronic contributions. A
  defect-free extrapolation is part of the inference; it is not measured
  by extending a linear segment. The reduced temperature around \(0.8T_m\)
  used in §12.4.3 describes where the review's fitted excesses became
  relevant; it is not a universal threshold or an Fe reference prescription.
- **What rapid experiments identify.** §4.5 and Table 5 (p. 112;
  PDF p. 34) compare W and Mo solid enthalpy from slow measurements and
  rapid heating. \(H_1\) subtracts an assumed defect contribution and is
  correlated with \(H_2\). \(H_3\) is a different experiment. The summary
  alone does not identify the enthalpy zero, superheating or instrumental
  differences for each source. §11.2 Fig. 38 (p. 149; PDF p. 71) shows
  normalized low-/high-frequency response ratios in W and Pt from
  [77,123], not absolute \(C_p\). Overlapping markers, frequency response,
  grain history and the original temperature calibration are material to
  interpreting the ratios. The author explicitly notes that the effect
  has not been shown directly to originate in vacancy equilibration.
- **Fe follow-up.** Compare existing [phase-resolved Fe sources](future-sources/Fe.md#thermal-vacancies),
  including Braun–Kohlhaas and Cezairliyan–McClure, with the
  Chen–Sundman and Desai evaluations. Resolve overlap before combining
  them. Neither the rate comparison in W nor the populations of vacancies
  inferred from the excess \(C_p\) of other metals calibrates Fe. Positron
  trapping still needs an independent calibration, as in the
  [De Schepper audit](DeSchepper1983-iron-vacancies.md).

## Archived author evaluations

### Table 12: model-dependent entropy bounds

[Raw Table 12](Kraftmakher1998-table-12.csv), p. 163 (PDF p. 85):
12 separate unary comparisons derived from Varotsos [79]. The archive
output `VACANCY_FORMATION_S_OVER_KB_UPPER_LIMIT` stores the printed
dimensionless \(S_f/k_B\) (equivalently \(S_{f,\mathrm{molar}}/R\) per mole
of vacancies) at \(0.9T_m\). The formation reference is removal to the
same crystal's surface, before adding configurational site mixing (§2).
The elemental parent phases identify the near-melting solid, independently
of the paper's column labels. The paper does not specify a numerical pressure.

Eqs. (58)–(60) relate the estimated upper limit to
\(\beta B V_f\), with volumetric expansivity \(\beta\) in \(\mathrm{K^{-1}}\),
isothermal bulk modulus \(B\) in Pa, and volume of vacancy formation \(V_f\)
in \(\mathrm{m^3}\) per vacancy. The author substitutes
\(V_f=0.6\Omega(300\,\mathrm{K})\), \(B(0.9T_m)=0.7B(300\,\mathrm K)\);
the proposed lower limit is half the upper limit. The paper estimates
30–50% uncertainty in the computed limits, with no separate row
uncertainties. These are approximate bounds, not measured entropies or
statistical confidence intervals. For the ten elements shared with
Table 13, JSON indexes the nominal temperature using that table's
adopted \(T_m\); Table 12 only specifies the ratio. Ag and Ir have no
matching \(T_m\) in Table 13; `T: -1` only indexes those two disabled records.

There is a numerical inconsistency in the published bounds. The
stated volume and modulus factors give
\(0.42\beta B(300)\Omega(300)/k_B\), but the printed values imply a
factor of 0.575–0.582 across all 12 rows, to the precision of the
tabulated inputs. For W, the stated formula gives 4.77 versus the
printed 6.6. Archive the printed column; neither choose a correction
nor treat it as a validated physical constraint without tracing the
calculation.

### Table 13: calorimetric vacancy model

[Raw Table 13](Kraftmakher1998-table-13.csv), p. 164 (PDF p. 86):
22 unary model comparisons. JSON archives the **printed** \(H_f(T_m)\)
under `VACANCY_FORMATION_H`, converting eV per vacancy to J/mol of vacancies
with \(1\ \mathrm{eV/defect}=96485.33212331002\ \mathrm{J/mol\ defects}\).
All the printed fit inputs/coefficients are carried in each record; they
are correlated with that value. The parent is the elemental solid with
the §2 surface reference, on the solid side of the adopted \(T_m\).
The author gives no rowwise uncertainty, and §12.4.2 gives only general
uncertainty of about \(0.5\)–\(1\,k_B\) for inferred formation entropies.

At constant pressure the review assumes \(S_f(T)=aT\),
\(H_f(T)=H_0+A(T/T_m)^2\), and \(G_f(T)=H_0-A(T/T_m)^2\), with
\(a=S_f^*/(0.9T_m)\) and \(A=aT_m^2/2\) (Eqs. 61–64).
\(H_f^*,S_f^*\) are effective constant-parameter calorimetric reductions
assigned to approximately \(0.9T_m\). \(H_0\), \(A\), \(H_f\), and \(G_f\)
are per vacancy, \(T,T_m\) in K; \(a\) is entropy per vacancy per K.
The symbol \(A\) here is an energy, distinct from the Arrhenius prefactor
in Eq. (17). The analysis concerns high-temperature solid data (roughly
\(T\gtrsim 0.8T_m\) in the review's discussion); \(H_0\) is an extrapolated
intercept, not a measured 0 K formation enthalpy. In particular the β-Ti
and β-Zr coefficients do not describe low-temperature HCP. Table 13
is a reduction of prior calorimetry summarized in [369]. It is related
to Table 4 and Fig. 47; don't count those together as independent data.

The printed \(H_0+A\) reproduces the printed \(H_f(T_m)\) for all 22
elements. Recomputing the coefficients from \(H_f^*,S_f^*\) and exactly
\(0.9T_m\) can differ at the last printed digits; keep the printed inputs
and coefficients rather than replacing either set. The Cr
\(H_f^*=1.68\) eV in Table 13 differs from the 1.2 eV in Table 4
and the review does not give a row-by-row source crosswalk for the new
reduction. K, Na, Pb and Al also have multiple or combined earlier
reductions. Keep the table entries as printed. Both sets of JSON are
disabled because these computed vacancy properties have no stock ESPEI
likelihood; assigning them as experimental enthalpies or entropies would
also double-count source evidence.

## Secondary tables and shared evidence

- [Table 4](Kraftmakher1998-table-4.csv) (p. 110, PDF p. 32) is the
  **original authors' evaluated** \(H_f\) and melting-point vacancy
  fraction \(c_\mathrm{mp}\) from nonlinear calorimetry. \(c_\mathrm{mp}\)
  is the printed number times \(10^{-4}\), not a percent. A: adiabatic;
  D: drop; M: modulation; P: pulse. No independent vacancy-fraction
  measurement follows from fitting both numbers to the same \(C_p\).
  Ref. [69] traces to [Kramer–Nölting Table 1](KramerNoelting1972-calorimetry.md#disorder-reductions-and-shared-evidence),
  including Al's 22 in \(10^{-4}\) units. Kramer–Nölting Table 2's
  smaller Al estimate reuses the same calorimetry with a different background.
- [Table 6](Kraftmakher1998-table-6.csv) (p. 122, PDF p. 44) gives
  \(c_\mathrm{mp}\) in the same scale from thermal expansion. L: linear
  background extrapolation; D: differential dilatometry; M: modulation;
  Q: quenched lattice parameter and volume. Table 11 and Fig. 52 reuse
  data from previous tables. Both rendered tables show **≤0.3** for
  Sn [205] (D) in \(10^{-4}\) units; the PDF text layer drops the sign
  in Table 6 and misreads it as “4” in Table 11.
- Tables 2, 3, 7–10 and 14 compile previous calculations or inferences.
  Table 9 reprints [Schaefer's review](https://doi.org/10.1002/pssa.2211020104)
  [32]; its positron enthalpies do not give absolute vacancy fractions.
  Table 14 contains diffusion-fit coefficients from [421,422] which
  do not isolate vacancy formation. Preserve the methods and temperature
  ranges at the primary-source level instead of sampling replots or
  assigning secondary estimates independent fit weights.
- Fig. 15 redetermines effective vacancy energies using original pulse
  \(C_p\) work [65–68]. The same measured curvature underlies these
  reanalyses and the original data. Fig. 48 likewise compares the W
  pulse measurements against MacDonald–Shukla [402]; it also reuses the
  Maier et al. [71] formation estimate. That study is the same refractory
  source cited in De Schepper's Appendix A and uses an assumed entropy
  for its reported fractions. The primary
  [W pulse series](CezairliyanMcClure1971-tungsten.md) is archived separately.
- Fig. 49 (p. 168, PDF p. 90) replots bulk and X-ray densities of
  quenched V₂Ga₅ [223]. The abscissa is the **quench temperature** and
  the two symbols distinguish density methods. Neither density is
  a high-temperature site-occupancy measurement. Trace the assays,
  density measurement conditions and quench loss to the source before using
  the inferred two-sublattice vacancy interpretation.

## Source leads by system

The [checklist index](future-sources/README.md) links the system queues.
The review's [79] (Varotsos, entropy-volume model), [369] (Kraftmakher,
calorimetric reanalysis), [402] (MacDonald–Shukla), [403]
(Fernández Guillermet–Grimvall), and [408] (White) provide alternative
decompositions of high-temperature thermochemistry. The first two
underlie the new comparison records; the others are important when
deciding whether an upturn can be assigned to vacancies. [383,384]
are the adopted elastic-property sources for the Table 12 bounds, not
independent entropy evidence.

For ordered alloys the review is a locator: [Al–Fe](future-sources/Al-Fe.md)
and [Fe–Si](future-sources/Fe-Si.md) have positron-trapping inferences;
[Al–Ni](future-sources/Al-Ni.md), [Al–Co](future-sources/Al-Co.md) and
[Al–Ti](future-sources/Al-Ti.md) need probe-site or composition checks;
[Co–Ga](future-sources/Co-Ga.md), [Ga–Ni](future-sources/Ga-Ni.md) and
[Ni–Sb](future-sources/Ni-Sb.md) distinguish thermal vacancies from
nonstoichiometry and quench retention. The
[Ag–Sn](future-sources/Ag-Sn.md) comparison shares the Mosig et al. [81]
paper with the pure-Ag series. Keep the [Ga–V](future-sources/Ga-V.md)
quench data separate from both unary V and any direct equilibrium data.
