# Cezairliyan–McClure (1971): solid W pulse thermophysics

A. Cezairliyan and J. L. McClure, *J. Res. Natl. Bur. Stand. A*
**75A**(4), 283–290, [DOI](https://doi.org/10.6028/jres.075A.027),
`CezairliyanMcClure1971W`; primary [NIST PDF](https://nvlpubs.nist.gov/nistpubs/jres/75A/jresv75An4p283_A1b.pdf),
SHA-256 `01f405f51151e03cc0179c88a43dcc687a6474dc54f6627b4d8476d337c8f9f0`.
The Appendix tables are on printed p. 289 (PDF p. 7). Located via
[Kraftmakher](Kraftmakher1998-vacancies.md#secondary-tables-and-shared-evidence)
[67]; confirmed against the rendered Appendix and the
[PMC transcription](https://pmc.ncbi.nlm.nih.gov/articles/PMC6715981/#APP1).

## Measurements

The BCC specimen was one W tube machined from a rod, annealed through
approximately 30 pulses to 3200 K. The post-test trace-impurity total
was 450–740 ppm by mass (Table 1; Mo 310 ppm, Fe 60 ppm). This is nominal
elemental W. Temperature is the authors' IPTS-68 optical pyrometer scale;
no rescaling was applied. Chamber pressure was approximately \(10^{-4}\)
Torr, encoded as 0.0133322 Pa. Current pulses lasted 410–630 ms; average
heating rates were 7100, 5600 and 3700 K/s at 2000, 3000 and 3600 K.

- [Table A-1](CezairliyanMcClure1971-W-table-A-1.csv): 78 individual-run
  \(C_p\) and 78 corresponding electrical resistivity reductions, ordered
  by printed temperature row and run within each pyrometer range. These
  are computed from the measured traces within individual pulses. They
  share calibration, specimen and reduction; repeated temperatures remain
  separate. The last four first-run cells are blank and remain absent.
  The printed `32,80` is a decimal comma and is encoded as `32.80`.
  \(C_p\) is J/(mol W K) on the paper's 183.85 g/mol basis, unchanged.
  The condensed-phase Cp series is enabled. This is the measured total
  heat capacity with a radiation correction, usable in a conventional unary
  fit, not a measurement with known zero thermal-vacancy population.
  The four values below 2000 K are printed in the Appendix; the published
  smooth correlation and error range start at 2000 K. The paper estimates
  \(C_p\) inaccuracy of 2% at 2000 K and 3% at 3600 K, not a runwise
  standard deviation. The resistivity uses room-temperature dimensions,
  has estimated 1% error, and is stored in \(\Omega\,\mathrm m\) using
  the printed \(10^{-8}\) factor.
- [Tables A-2 and A-3](CezairliyanMcClure1971-W-tables-A-2-A-3.csv):
  20 hemispherical total (radiative-loss calibration) and 17 normal
  spectral emittances at 650 nm (10 nm bandwidth), dimensionless, with
  estimated 3% inaccuracy. The first property is part of the \(C_p\)
  reduction; these are not extra thermal observations. Resistivity and
  the emittances are archived disabled because ESPEI cannot fit them.
  The room-temperature resistivity control (Table 5, 293 K, separately
  measured at a Kelvin bridge before the pulses) is also archived
  disabled, without assigning the pulse chamber pressure to that control.

## Related evaluations and leads

Table 2 is sampled from the authors' smooth fits and does not add
measurements. The [Table 6](CezairliyanMcClure1971-W-table-6.csv) split compares excess \(C_p\) above a baseline
\(24.943-7.72\times10^4/T^2+2.33\times10^{-3}T\) in J/(mol W K)
with a dilute vacancy estimate assuming 3.3 eV per vacancy and a
melting-point fraction of \(10^{-3}\). The baseline uses Hultgren et al.
(1963), ref. [6], at 298.15 and 1000 K. Table 6 is held as a correlated
comparison and unsupported output; neither column measures vacancy
heat capacity. The NIST authors concluded that the entire observed excess
could not be assigned to vacancies under their reduction. Their
ref. [14] is the same Kraftmakher–Strelkov modulation series as
Kraftmakher [56], despite the different year printed by the bibliography.

The [W checklist](future-sources/W.md#thermal-vacancies) tracks the
independent modulation/drop and rapid-heating series and the Hultgren
baseline. The related primary NBS [Mo](future-sources/Mo.md),
[Ta](future-sources/Ta.md) and [Nb](future-sources/Nb.md) papers
use related apparatus but separate specimens; do not share measurements
across the elements. Tables 3–5 compare literature curves and are not a
source of new point measurements from the present experiment.
