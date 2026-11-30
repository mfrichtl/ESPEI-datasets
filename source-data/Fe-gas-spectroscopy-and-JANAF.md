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
Both level records use archive indices for unreported thermodynamic
conditions; the transition records have custom interphase outputs.
All eight records are disabled for stock ESPEI fitting: the levels
are fixed spectroscopic inputs, the transition outputs are unsupported,
and Fe-008 is an evaluated comparison series that is retained outside
the selected Hultgren Cp review to avoid pooling related evaluations.
