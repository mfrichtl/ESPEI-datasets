# Neutral atomic Fe: spectroscopic levels and JANAF gas references

## Fe I levels

The [NIST Handbook table](https://physics.nist.gov/PhysRefData/Handbook/Tables/irontable5.htm)
lists 148 neutral Fe I levels, from `a 5D`, \(J=4\), at 0.000 cm⁻¹
through 43210.022 cm⁻¹ in the listed `y 5G°` multiplet. The order is
term order, not energy order. The separate Fe II ionization limit at
63737 cm⁻¹ is not an extra neutral level. The Handbook traces every
selected row to [Nave et al. (1994)](https://doi.org/10.1086/192079),
Table 1, printed pp. 224–225 (PDF pp. 4–5). The
[joint transcription](FeI-NISTHandbook-Nave1994.csv) preserves both
sets of wavenumbers, \(J\), and the primary RMS errors. The primary
ground zero has no printed error. The primary labels `d 3P` and
`e 7D` should not be used to infer a new Handbook row: the former
appears as `c 3P` in the Handbook, and the latter term is outside the
selected Handbook list. Three `z 7D°` values differ by 0.002 cm⁻¹
between the Handbook and print; both sets are retained. No Handbook
uncertainty was inferred from print precision or transferred between
the discrepant values.

### Full Nave Table 1

[Nave et al. (1994)](https://doi.org/10.1086/192079), *ApJS* **94**,
221–459 (`NaveEtAl1994FeI`), report 846 neutral levels. Section 3 describes
how the authors obtained the levels by least squares from Fourier-transform
transition wavenumbers, weighting the lines by inverse squared wavenumber
uncertainty. The measurements used iron–neon and iron–argon hollow-cathode
lamps and also included grating spectra for line identification. The table
reports excitation wavenumbers per neutral Fe atom relative to the `a 5D`
ground level (\(J=4\), statistical weight \(2J+1=9\)). No common thermodynamic
temperature or pressure applies.

The [transcription](Nave1994-FeI-Table1.csv) retains the original table order,
printed page, column, and one-based row within the column. It preserves the
AAS configuration and term fields as given (including blank continuation
fields and `Unknown` assignments), \(J\), the row novelty flag, and the exact
decimal strings for the level and its reported error, both in cm⁻¹.
A `*` in the term field denotes odd parity; a `*` in the separate flag field
marks one of the 28 levels the authors reported as new. The other 818 are
revisions; 698 of the 846 are outside the Handbook subset, a different count
from the 28 flagged levels.

The [printed Table 1](https://articles.adsabs.harvard.edu/pdf/1994ApJS...94..221N)
spans pp. 224–230 (PDF pp. 4–10). All 846 wavenumbers match the electronic
table in printed order, left column then right. The printed error column
matches, including blanks at row 1 (ground zero) and row 748
(59390.68 cm⁻¹, \(J=3\)); both are `null` in JSON. Rendered pages were checked
for notation and OCR exceptions, including \(J=7\) at 58792.251 and
59277.454 cm⁻¹. The three pairs sharing printed wavenumbers (59718.13,
60000.71 and 60192.14 cm⁻¹) each have different \(J\) and remain separate.
The highest level is 63035.752 cm⁻¹. No ionization limit is included.

| Inspected snapshot | SHA-256 |
| --- | --- |
| [Printed paper (ADS PDF)](https://articles.adsabs.harvard.edu/pdf/1994ApJS...94..221N) | `6c337186c71be50b65c0333018d300647d79090754bd73b25e6a3f725c334fcf` |
| [AAS electronic Table 1](https://aasfiles.blob.core.windows.net/files/archive/cdrom/volume4/volume3/apjs/v94/p221/table1.dat) | `566d800c258686159b6745ab36fd52e2c76e348cafca2d3c256d5c77033b8873` |
| [AAS column guide](https://aasfiles.blob.core.windows.net/files/archive/cdrom/volume4/volume3/apjs/v94/p221/table.doc) | `4748663ff93aa8f47495d77d4ac946efdbf5dc20f1006719bf3acca33b930832` |

`handbook_row` gives a one-based data-row index into the joint transcription
for all 148 shared levels, matched on \(J\) and the original Nave wavenumber
with printed page and reported error checked. Choose one level edition for each
partition sum. If a model requires unique energy coordinates, add the weights
\(2J+1\) of levels with exactly equal energies at model preparation; keep
their source rows distinct.

### Calibration, related evidence, and system scope

[NIST ASD v5.12](https://doi.org/10.18434/T4W30F) attributes its neutral Fe
table to Nave (L11631) and documents a \(+6.7\times10^{-8}\) fractional
correction from the Norlén to the Whaling Ar II reference scale. Its Fe I
query (accessed 2026-11-30) has 846 neutral levels plus the separately sourced
Schoenfeld et al. Fe II limit. The neutral \(J\) counts match Nave, but some
values do not follow from scaling the printed digits alone: for example,
Nave row 817 is 59998.12 cm⁻¹ (\(J=1\)), whereas ASD gives 59998.132 cm⁻¹.
A full edition crosswalk is still open. The Handbook instead attributes its
limit to [Sugar–Corliss (1985)](https://www.nist.gov/document/jpcrds2vol14pdf);
the separate [Fe II Handbook table](https://physics.nist.gov/PhysRefData/Handbook/Tables/irontable6.htm)
is relevant to ionic speciation.

Nave §3 cites [Nave–Johansson (1993b)](https://ui.adsabs.harvard.edu/abs/1993A%26AS..102..269N/abstract)
and [O’Brian et al. (1991)](https://doi.org/10.1364/JOSAB.8.001185) as
antecedents for high-lying identifications and prior level values; trace
shared assignments before using either. [Nave–Sansonetti (2011)](https://doi.org/10.1364/JOSAB.28.000737)
is a calibration lead. The NIST-derived [Barklem–Collet (2016)](https://doi.org/10.1051/0004-6361/201526961)
partition sums are a model comparator with shared source evidence. Later
[Peterson–Kurucz (2022)](https://doi.org/10.3847/1538-4365/ac596b) stellar
identifications are a lead for levels outside the Nave inventory.

Table 2 reports transitions between levels (with observed and Ritz
wavelengths), Table 3 grades line uncertainties, Table 4 indexes the
transitions, and Table 5 lists unassigned Fe I lines. These supply no
additional assigned neutral levels or thermodynamic observations. Neon and
argon are lamp gases, and the Ar II lines are calibration standards. The
paper yields no separate chemical-system dataset for this assessment.

### Peterson–Kurucz (2022) supplement and revisions

[Peterson and Kurucz (2022)](https://doi.org/10.3847/1538-4365/ac596b),
*ApJS* **260**, 28 (`PetersonKurucz2022FeI`), used observed stellar
and laboratory lines, supported by calculated spectra, to assign additional
ground-referenced Fe I excitation energies. The
[transcription](PetersonKurucz2022-FeI.csv) retains Tables 1 and 2 from the
[published PDF](https://iopscience.iop.org/article/10.3847/1538-4365/ac596b/pdf)
(SHA-256 `e7cb71315e7a136992217c386d5332b042f6c1d22c8a3bcbedaa180ddb89a2e1`).
Printed and PDF pages coincide: Table 1 is on p. 3 and Table 2 on pp. 9–10.
The numerical columns and row order also match [arXiv v2](https://arxiv.org/abs/2112.14742v2).

- Table 2 gives 99 assignments: 39 LS (one even, 38 odd) and 60 odd jK;
  the energies span 42880.56–63571.96 cm⁻¹. These are author-assigned
  levels, not a complete inventory or the calculated Kurucz line list.
  Sections 3 and 8 report two matches for three high-\(J\) LS levels and a
  possible interchange of the two highest LS labels. Section 8 gives
  approximate level uncertainties, not row-wise uncertainties: LS
  comparable to 0.01–0.03 cm⁻¹; most s5f/s6f levels about 0.015 cm⁻¹,
  four specified s6f levels about 0.020 cm⁻¹ and one about 0.026 cm⁻¹.
  The JSON leaves pointwise uncertainty unspecified.
- Table 1 prints 14 reviews of earlier assignments: eight numerical
  revisions and six `Drop` entries. The “Five even levels” heading
  contains six printed rows; all are retained. None is an additive new
  level. Seven rows cite `N+94` (Nave): three revisions, four drops.
  `nave_row` identifies each by \(J\) and its former wavenumber, which
  is 0.004 cm⁻¹ above the corresponding Nave printed value in all seven
  cases. Use the identities and the respective edition values separately.
  Apparent core-label differences are retained as printed. The other
  seven rows cite [PK15](https://doi.org/10.1088/0067-0049/216/1/1) or
  [PKA17](https://doi.org/10.3847/1538-4365/aa6253); the two quoted
  revisions above the first ionization limit are archived as assignments,
  not bound states eligible for the neutral partition sum.
- No Table 2 row has a Nave row of the same \(J\) within 1 cm⁻¹. This
  screens proximity; it does not resolve all identity changes or
  establish a merged inventory. PK15 and PKA17 include shared assignments
  and should be compared by level identity before any combination. The
  2022 text also identifies two PK15 odd levels it reassigned in §3 outside
  Table 1. [Brown et al. (1988)](https://doi.org/10.1364/JOSAB.5.002125)
  supplies lines used in the 2022 LS assignments; do not count that
  shared evidence twice. [Schoenfeld et al. (1995)](https://ui.adsabs.harvard.edu/abs/1995A%26A...301..583S/abstract)
  is a possible high-lying level and ionization-limit source as well as
  an uncertainty comparator.

Figure 1 compares solar/Arcturus infrared spectra with synthesis and
identifies transitions, including one already in Nave. Table 3 gives predicted
line lists and astrophysical oscillator-strength adjustments. Neither adds
independent thermodynamic inputs or data for another chemical system;
other species in the figure are spectral blends/comparators.

## Evaluated Fe vapor and boiling references

[JANAF Fe-008](https://janaf.nist.gov/tables/Fe-008.html) is the March
1978 evaluation in the 1-bar convention, adopted in NIST SRD 13
(`Chase_1998_NISTJAN-Thermoc-Tables`). The
[original columns](JANAF-Fe-008-gas.tsv) include \(C_p^\circ\),
\(S^\circ\), \(-[G^\circ-H^\circ(298.15)]/T\), and the same-gas
enthalpy increment. The four JSON records keep them separate,
converting kJ to J where applicable. Preserve the printed zero and
infinite entries in the raw table; the \(T=0\) entries are outside
positive-temperature ideal-gas model evaluation. Formation columns
are retained in the transcription and not assigned as same-phase
properties. No pointwise uncertainties are reported. The integrated
columns are linked by thermodynamics and are not independent targets.

[JANAF Fe-003](https://janaf.nist.gov/tables/Fe-003.html) prints two
branches at 3133.345 K. The [paired rows](JANAF-Fe-003-boiling.tsv)
give \(G^\circ_{\rm gas}=G^\circ_{\rm liquid}\) by the stated 1-bar
transition, and \(\Delta_\mathrm{vap}H=482.989-133.404=349.585\)
kJ/mol Fe. Fe-008 shares the gas row's Cp and entropy, and its
enthalpy is referenced to gas at 298.15 K instead of Fe1(ref).
The two tables' gas entries are not independent and the rounded
Gibbs-function columns in Fe-003 do not override the stated
coexistence. No pressure correction is applied to the source records.

The Hultgren (1973) Fe GAS Cp JSON already exists and is unchanged.
It is an evaluated comparison with similar values to JANAF; the degree
of shared input is unresolved. No additional chemical system is
represented by the scoped Fe I and elemental Fe tables.

## Replay and eligibility

`python3 source-data/generate_fe_gas_sources.py --check datasets`.
The [Nave JSON](../datasets/1-unary/Fe/non-equilibrium-thermochemical/GAS/LEVELS/FE-LEVEL_WAVENUMBER-GAS-Nave1994-FeI.json)
contains all 846 rows, with wavenumbers, \(J\), reported errors, and novelty
flags aligned in source order.
The level and level-review records use archive indices for unreported thermodynamic
conditions; the transition records have custom interphase outputs.
All ten records are disabled for stock ESPEI fitting: the levels
are fixed spectroscopic inputs, the transition outputs are unsupported,
and Fe-008 is an evaluated comparison series that is retained outside
the selected Hultgren Cp review to avoid pooling related evaluations.
