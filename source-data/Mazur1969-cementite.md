# Mazur and Zacharko (1969): specific heat of cementite at 2–20 K

*Acta Physica Polonica* **35**(1), 91–99. The title page says received
April 22, 1968, but the volume and citation year are 1969. Source: the
supplied nine-page scan, SHA-256
`c9a1eca43fb80162745fb8414f7c46aa0dd8d42c4d02ce9dfc767f6222320960`.

## What was measured and what was derived

- [Tables I–III](Mazur1969-steel-specimens-tables-I-III.csv), pp. 91, 93–94:
  specimen composition and mass, steel coefficients, and the cementite
  coefficients inferred from each steel. In the scaled \(\alpha\times10^6\)
  columns the lowered last digit is part of the integer, e.g. \(34_0=340\),
  not 34.0. In the decimal \(\gamma\) column, e.g. \(0.086_9=0.0869\).
- The authors assume a mass-weighted mixture of cementite and iron with
  all carbon assigned to cementite: \(C_\text{steel}=wC_\text{Fe₃C}
  +(1-w)C_\text{Fe}\), \(w=0.1499y\), where \(y\) is the steel carbon
  content expressed as a numerical weight percent. They subtract Armco
  iron using \(\gamma_\text{Fe}=0.0877\ \mathrm{mJ/(g\,K^2)}\) and
  \(\alpha_\text{Fe}=0.000336\ \mathrm{mJ/(g\,K^4)}\) (p. 94,
  Ref. 1). These are not measurements on an isolated cementite specimen.
- [Table IV](Mazur1969-cementite-table-IV.csv), p. 95: the 12 lattice
  coefficient and Debye-temperature estimates from the three higher-carbon
  steels, preserving repeated temperatures and specimen association. These
  come from smoothed steel curves; they are not independent phonon data.
  The paper reports a low-temperature Debye temperature of 259.5 K.
- [Table V](Mazur1969-cementite-tables-V-VI.csv), p. 96: \(C=C_e+C_s\),
  with \(C_e=\gamma T\) and \(C_s=\alpha T^3\). For 2–15 K the authors give
  \(\gamma=6.25\ \mathrm{mJ/(mol\,Fe_3C\,K^2)}\) and
  \(\alpha=0.111\ \mathrm{mJ/(mol\,Fe_3C\,K^4)}\); the effective lattice
  coefficient increases above about 15 K. The `CPM` file uses the 19
  **printed totals**, without recalculating them from the rounded
  components or coefficients. At 18 K the printed components sum to
  782.3, not the printed total of 812.3 mJ/(mol Fe₃C·K). The total
  implies a lattice term of 699.8, within the range from Table IV at
  18 K; the CSV keeps the printed 669.8 unchanged. The prose means on p. 94
  (\(\gamma=0.0384\ \mathrm{mJ/(g\,K^2)}\),
  \(\alpha=0.000612\ \mathrm{mJ/(g\,K^4)}\)) do not exactly recover the
  printed molar coefficients under formula-mass conversion. Use the
  direct molar table, not a correction inferred from the mass means.
  The text on p. 93 says 15–50 K for a change in Debye temperature;
  Table IV, Fig. 4, and the discussion on pp. 94–96 support only the
  reported 15–20 K range.

The reported molar scale is per mol Fe₃C: the mass-to-molar scaling
on p. 94 is on the order of the formula mass, not the mean atomic
mass. The records therefore divide the printed millijoule quantities
by 4000 to give joules per mole of atoms. The stored pressure of
101325 Pa is nominal; no pressure was reported or correction applied.

The plotted **bulk steel** \(C/T\) in Fig. 1 includes old and new points;
the paper does not tabulate their coordinates or identify which were
new. No single-phase assignments or extra datasets were made from that
plot, from the separated components, or from model coefficients.

## Integrated functions and table issues

Table VI (p. 98) is based on graphical integration, as described on p. 99.
The authors use \(S(T)=\int_0^T C(T')/T'\,dT'\) and
\(H(T)-H(0)=\int_0^T C(T')\,dT'\), extrapolating the low-temperature
polynomial below 2 K. Thus `SM` is absolute entropy with \(S(0)=0\),
and `DH` is relative to cementite's own 0 K enthalpy, not any elemental
reference. The positive last column, although headed \((F-H_0)/T\),
agrees with \(u=S-(H-H_0)/T\). The `GM` comparison stores
\(G(T)-H(0)=-Tu\), not formation Gibbs energy or a function relative to
SER. The CSV preserves the positive printed column.

The 12 K enthalpy cell reads `021`. The `DH` record flags its
reconstruction as 1021 mJ/mol Fe₃C from
\(12(139.32-54.24)=1020.96\), rounded to the nearby table precision.
The raw CSV retains `021`. The small remaining inconsistency at 6 K
(printed \(H-H_0=148.7\) versus \(T(S-u)=148.2\) mJ/mol Fe₃C) is
preserved; the table is not enforced to be exactly self-consistent.

All four datasets are disabled by default. The 19 `CPM` rows can be
selected as one derived source for low-temperature assessment; the 57
`SM`, `DH`, and `GM` rows are comparisons, not new constraints independent
of `CPM`. The 20 K entropy is 0.10842 J/(mol atoms·K); this does not fill
the 20–68 K heat-capacity gap or determine the 298.15 K entropy by itself.
The built-in ESPEI thermochemical fitting filter excludes this entire
temperature range; retain the original temperatures in custom review.

References 1–5 are keyed in `references.bib`. The two earlier
Mazur–Zacharko entries give specimen/calorimeter provenance, not extra
cementite data. Ref. 3 is cited inconsistently as Vensen/Yensen and
Ref. 4 as Piling; the bibliography uses the authors verified by
journal, volume and page (T. D. Yensen and Norman B. Pilling). No
solubility dataset was inferred from the paper's literature summary.
