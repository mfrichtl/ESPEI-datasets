# Wagman et al. (1945): graphite reaction references for Smith (1946)

[Primary source](https://doi.org/10.6028/jres.034.004), *J. Res. Natl.
Bur. Stand.* **34**, 143–161, existing key `Wagman1945`. PDF SHA-256:
`40b6d52c243989728d35fe15c1418d853ddba45dee1a3f0d1611f521445b1d07`.
Checked the rendered Tables 8 and 11, facing printed p. 156 (PDF p. 15),
and the reaction and standard-state conventions on pp. 144 and 158.
The [transcription](Wagman1945-smith-graphite-calibration.csv) preserves
both printed columns with their original numerical precision. The two JSON
records use only the printed common logarithms, with no energy conversion:

- Table 8: `C(graphite) + 2 H2(g) → CH4(g)`, 1000–1300 K. This is
  Smith's graphite reaction 3. The 1000–1100 K bracket contains his
  uncalibrated 750 °C isotherm.
- Table 11, Eq. 40: `C(graphite) + CO2(g) → 2 CO(g)`, 1000–1500 K.
  This is Smith's graphite reaction 4. The 1400–1500 K bracket contains
  his uncalibrated 1200 °C isotherm. The lower nodes bracket his two
  directly calibrated isotherms for comparison.

The separate [800–900 K Table 8 record](../datasets/1-unary/C/equilibrium-thermochemical/Wagman1945/C-LOG10_KP_CH4_FORM-GRAPHITE-Wagman1945-800-900K.json)
brackets the [Smith (1962) 619 °C isotherm](Smith1962-ferrite-diffusivity.md#the-619-c-gas-equilibration).
The printed 800 K log equilibrium constant and the 800 K Gibbs value
archived for Browning describe the same evaluated reaction.

Both use the historical gas standard of **1 atm**, matching the numeric
quotients in Smith. For reference reductions use \(K=10^{\log_{10}K}\) at
the required temperature and \(a_C=q/K\) only with the matching reaction.
Document interpolation in the assessment; do not add interpolated K as
new source observations. Neither K nor log K is a phase-fitting target.
These evaluated references are disabled custom outputs for explicit
preprocessing, not standalone graphite or gas assessment inputs.

Smith Table IV column 3 is derived from the same Wagman evaluation, not
an independent calibration. When Smith provides a direct column 1 value
at the experiment temperature, prefer it for that reduction and compare
Wagman separately. For temperatures without a direct calibration, retain
the external-reference provenance with the reduced alloy rows; a reference
substitution cannot be treated as a second set of experimental observations.
The paper does not give pointwise uncertainties for these nodes, and
alternative interpolations are not uncertainty bounds.

Table 11 is related to the same standard thermochemical functions used
in Tables 8 and 10; neither the printed \(K\) duplicate nor a recomputed
value from those tables is independent. The [Browning methane archive](methane-formation-gibbs.md)
uses lower-temperature data from related historical evaluations. The
present subset neither changes those records nor extends the applicability
of the Browning reduction. See the [Smith audit](Smith1946-carbon-activities.md)
for the measured gas quotients, blanks and phase assignments.
