# Methane formation Gibbs reference for Browning (1950) Table II

The three [transcribed subsets](methane-formation-gibbs-500-800K.csv)
bracket the complete 593.65–741.15 K range of the
[Browning runs](Browning1950-cementite.md). They are evaluations of
\(\mathrm C(\text{crystalline graphite})+2\mathrm H_2(g)\to\mathrm{CH}_4(g)\),
per mole of methane, **not** formation values per mole of atoms. The
temperature nodes and original numerical precision are preserved. No
points outside the selected 500–800 K interval are represented here.

| Source | Locator and role |
|---|---|
| [Rossini et al., NBS Circular 461](https://doi.org/10.6028/NBS.CIRC.461) | Table **1x** (letter x), printed p. 352 / PDF p. 370, dated 31 August 1944; the cited historical reference. Footnote b defines graphite and gaseous hydrogen, and printed p. 18 / PDF p. 36 gives unit gas fugacity at **1 atm**. Table 1x footnote a permits interpolation. |
| [Wagman et al. (1945)](https://doi.org/10.6028/jres.034.004) | Table 8, facing p. 156 / PDF p. 15, methane free energy of formation row; p. 144 sets **1 atm**. The printed values match Rossini at 600, 700 and 800 K and differ by 0.001 kcal/mol at 500 K. The two NBS/API evaluations share authors, input functions and reference work; do not pool them. Table 11 is a lead for CO/CO₂ graphite calibration, not audited here for fitting Smith activities. |
| [NIST-JANAF C-067](https://janaf.nist.gov/tables/C-067.html) | Molecular methane gas, \(\Delta_\mathrm fG^\circ\) column at **0.1 MPa (1 bar)**. The table labels the underlying evaluation March 1961. This is a separately tabulated, SI/1-bar reference sensitivity, not newly measured methane thermochemistry or an independent validation of Browning. |

The JANAF elemental reference entries are [C-002](https://janaf.nist.gov/tables/C-002.html)
(graphite in this range) and [H-050](https://janaf.nist.gov/tables/H-050.html)
(molecular hydrogen gas), not their atomic gas entries.

The historical sources use the thermochemical calorie: Circular 461
printed p. 8 / PDF p. 26 lists 4.1833 international J and approximately
4.18401 absolute J per cal. The JSON uses the conventional modern
4184 J/kcal, consistent with the rest of the carbide archive. The NIST
values are multiplied by 1000 J/kJ. These are disabled custom
`GM_FORM_CH4` records for explicit external reaction reduction, not
generic ESPEI fit targets or an installation of a gas phase model.

For ideal-gas pressure-standard conversion at fixed \(T\), define
\(d=RT\ln(101325/100000)\) in J/mol CH₄. The graphite pressure
correction is neglected here. Then
\(\Delta_\mathrm fG^\circ_{\mathrm{CH}_4,\,1\,atm} =
\Delta_\mathrm fG^\circ_{\mathrm{CH}_4,\,1\,bar}-d\)
because the methane formation reaction has net gas stoichiometry −1.
For the Browning reaction (net +1),
\(K^\circ_{1\,bar}=(101325/100000)K^\circ_{1\,atm}\).
Using \([\Delta_\mathrm fG^\circ_{\mathrm{CH}_4}-RT\ln K^\circ]/4\)
on a consistent standard gives the same condensed-phase result either
way. This does not correct measured sample pressure or fugacity.

Use the printed Browning quotient once per run; do not pool it with
Table III or Darken–Gurry. Interpolated methane values, pressure
transformations and reduced carbide observations belong in an
assessment run's evidence, not in the raw datasets. Preserve both
610.35 K observations and separate the flagged run 73.
