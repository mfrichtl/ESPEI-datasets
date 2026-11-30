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

Nave et al. cover both lamp spectra and a derived Fe I level analysis;
the line list is not a second set of thermodynamic inputs. The full
846-level primary inventory and NIST ASD are follow-ups for a
high-temperature sensitivity, not additional independent evidence
for the 148 shared levels. The separate [Fe II Handbook table](https://physics.nist.gov/PhysRefData/Handbook/Tables/irontable6.htm)
is a lead for ionic speciation, outside this neutral atomic assessment.
The Fe II limit in the neutral table is attributed to Sugar–Corliss
(1985), *J. Phys. Chem. Ref. Data* **14**, Suppl. 2.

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
The level record uses archive indices for unreported thermodynamic
conditions; the transition records have custom interphase outputs.
All seven records are disabled for stock ESPEI fitting: the levels
are fixed spectroscopic inputs, the transition outputs are unsupported,
and Fe-008 is an evaluated comparison series that is retained outside
the selected Hultgren Cp review to avoid pooling related evaluations.
