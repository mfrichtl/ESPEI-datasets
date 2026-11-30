# Bradley (1978): JANAF-based graphite–CO/CO₂ calibration

D. J. Bradley, *The Thermodynamics of Carbon in Nickel-Based
Multicomponent Solid Solutions*, Michigan State University PhD thesis
issued as [ORNL/TM-6282](https://doi.org/10.2172/5004927), April 1978,
`Bradley1978Thesis`. The supplied two-page excerpt is printed pp. 26–27
(excerpt PDF pp. 1–2), SHA-256
`93a3338bb0d66446bbbf76b7c0e7a93b9c11e1cbf2a1bb3da8220cb0d726267e`.
It agrees with [the full INIS scan](https://inis.iaea.org/records/ra0m7-bbt09/files/9401111.pdf?download=1)
(PDF pp. 55–56, full-scan SHA-256
`48845fcd22e12e4cd9b5f8795eef1e48f8bd143b370ea2b68d078cfac6b8eaf8`).
This audit separates the gas calibration from the Fe–C comparison.
The thesis predates the unrecovered
[Bradley–Leitnaker–Horne (1980) article](https://www.osti.gov/biblio/7150568).
Do not attribute the thesis coefficients or isotherm selection to that article.

## Table 3.1 and Eq. (3.3)

The [raw transcription](Bradley1978-table-3.1.csv) retains the six
1000–1500 K rows, all three formation Gibbs-energy columns (kJ/mol
of species), and the printed \(\log_{10}K\). The table heads the CO₂
column `CO₂(c)`; footnote d explicitly uses `CO₂(g)`, and the values
match the **ideal gas** entry. Keep the label as printed in the
transcription, but use the gas in the reaction
\(\mathrm{CO_2(g)+C(graphite)\rightleftharpoons 2CO(g)}\).

The [1971 JANAF second edition](https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds37.pdf)
(`JANAF1971`, NIST scan SHA-256
`0efa9fc496e06f929db283ded64babf943b4a722fc3e78b071549a5b35b540ac`)
specifies **1 atm**, not 1 bar, in “Symbols and Terminology” (printed
p. 3, PDF p. 17). Its CO(g), CO₂(g), and graphite entries (PDF
pp. 443, 447 and 367, respectively) reproduce Bradley's printed
formation Gibbs energies to 0.01 kJ/mol using the edition's
4.184 kJ/kcal conversion. Graphite is the elemental reference
with zero formation Gibbs energy, not zero absolute Gibbs energy.
For a check of the transcription only, the relation is
\(\log_{10}K=-[2\Delta_fG^\circ(\mathrm{CO})-
\Delta_fG^\circ(\mathrm{CO_2})-\Delta_fG^\circ(\mathrm C)]/(RT\ln 10)\),
with formation energies in J/mol. The JANAF *species* formation
constants are not themselves the reaction constant.

Bradley's Eq. (3.3), obtained by least squares on the same nodes, is

\[
\log_{10}K=A/T+B+CT,\qquad
A=-9137\ {\rm K},\quad B=9.602,\quad C=-2.272\times10^{-4}\ {\rm K}^{-1}.
\]

The table spans 1000–1500 K; do not extrapolate this fit to the 1400 °C
Ban-ya isotherm. Reported parameter sigmas are \(4.9\) K, \(0.0083\),
and \(3.38\times10^{-6}\ {\rm K}^{-1}\), respectively; no covariance is
given. Table 3.1 footnotes b–d give the CO and CO₂ formation-enthalpy
sigmas (129 and 45 J/mol), both entropy sigmas (0.04 J/(mol·K)),
and \(\sigma_{\log_{10}K}=0.014\) under the stated assumption that
the entropy and enthalpy sigmas do not vary with temperature.
These describe a common reference and are not independent alloy
error bars or prescribed weights. No new optimization was performed.

The [disabled reference record](../datasets/1-unary/C/equilibrium-thermochemical/Bradley1978/C-LOG10_KP_CO_GRAPHITE-GRAPHITE-Bradley1978-table-3.1.json)
keeps the printed logarithms and the published equation. The record is
an evaluated reference, not a second set of gas measurements or a
graphite phase target. Existing JANAF graphite, monatomic carbon GAS,
and methane records are species or phase properties, not this CO/CO₂
reaction constant. No new JANAF species records were added.
A future sensitivity check can substitute
this denominator in \(a_C=q_2/K\) for the same
[primary Smith CO–CO₂ quotients](Smith1946-carbon-activities.md#fcc-reduction-of-tables-ii-and-iii),
compare against the direct Smith and bracketed Wagman reference choices,
and leave CH₄–H₂ untouched. Do not adopt this calibration by default,
pool re-reductions, or infer pressure dependence.

## Fe–C comparison on pp. 29–37

Table 3.2 (p. 29) reports **calculated** graphite solubilities for the
four literature fits and quotes Gurry and Buckley–Hume-Rothery for
comparison. Its percentage residuals are fit statistics, not
uncertainties on independent solubility measurements. Bradley excluded
Ban-ya's 1300 and 1400 °C runs from that table's fit. Fig. 3.3 still
shows those temperatures for comparison; that does not verify a
high-temperature graphite calibration.

Table 3.3 (pp. 32–33) reproduces **47** Smith CO–CO₂ rows: 19 at
800 °C, 16 at 1000 °C and 12 at 1200 °C. The 800 °C listing ends
at \(q_2=7.24\); Smith's 0.878 wt% C row (\(q_2=7.31\)) and four
higher-assay rows are absent. The final 1200 °C assay is **0.942 wt% C**
at \(q_2=352.2\) in both Bradley and Smith. The printed \(y_C=X_C/X_\mathrm{Fe}\)
is an atom ratio, not the alloy atomic fraction. Prefer Smith's primary
table; the thesis listing does not add experiments or define an approved
row selection. Eq. (3.6) on p. 31 is Bradley's Smith-based FCC activity
fit, distinct from the gas calibration in Eq. (3.3). Figs. 3.2–3.5 show
transformed literature results and model comparisons, not new data.

## Citation and overlap

- Thesis §III.B traces the CO-entropy difference to the older
  Snow–Rideal (1929) spectrum used by Clayton–Giauque (1932) and the
  Herzberg–Rao (1949) spectroscopic evidence underlying the adopted
  JANAF evaluation. JANAF's CO entry cites the calculation of
  Belzer–Savedoff–Johnston (1953); these are a source and its
  evaluation, not independent alloy observations. Rank et al. (1961)
  and Plyler et al. (1955) are follow-up spectroscopy leads, not
  additional graphite-buffer measurements.
- Thesis §III.C reuses Smith (1946), Ban-ya et al. (1969, 1970),
  Scheil–Schmidt–Wünning (1961) and Dünwald–Wagner (1931). Prefer their
  primary observations, not the thesis transcriptions or fitted curves.
- [Naraghi et al.](Naraghi2014-Fe-C.md#citation-and-overlap-audit)
  cites the **1980 article** but uses the 1998 fourth-edition
  JANAF tables for its own reductions. That is not the 1971
  reference archived here.

For a separate Ni-based audit, start with Table 6.1 (pp. 89–90) for
Bradley's own C–Ni carburization runs, Table 8.1 (p. 132) for C–Ni–Ti,
and Chapter IX for the Mo- and Cr-bearing alloys. Appendix A identifies
individual carburization runs and the co-carburized iron standards.
The alloy assays are new measurements, but the activity scale depends
on the iron standards and the Smith-based Eq. (3.6), not an independent
measurement of gas composition. Chapter X's Fe–Ni–C Tables 10.3–10.4
re-reduce Smith (1960) and Wada et al. (1971). No Ni-based data were
extracted or added in this audit.

Follow the [carbon reference checklist](future-sources/C.md#open)
and the [Fe–C activity checklist](future-sources/C-Fe.md#fcc-activities-and-solid-boundaries)
for the remaining source work. No alloy record, assessment selection,
or installed database was changed.
