# Lobo–Geiger (1976): carbon in Fe–Mo ferrite

J. A. Lobo and G. H. Geiger, *Metallurgical Transactions A* **7A**,
1347–1357, [DOI 10.1007/BF02658820](https://doi.org/10.1007/BF02658820),
`Lobo1976`. The supplied 11-page scan is byte-identical to the copy in
the [binary audit](Lobo1976-ferrite.md) (SHA-256
`a1fcdfe45d64cff16d1035e75f0ace34a5cedf1b225499f099d1802dbfa7869b`).
No pre-existing dataset or selection changed. The new records are under
[`datasets/3-ternary/C-Fe-Mo`](../datasets/3-ternary/C-Fe-Mo/).

## Primary observations

The [Tables II–III transcription](Lobo1976-ferrite-tables-II-III.csv)
preserves all 33 rows from p. 1351 (PDF p. 5), in printed table and row
order. Blank \(K\) cells inherit the first value of their isotherm.
The activity-coefficient column gives one derived \(a_C/x_C\) value
per isotherm, not an additional row measurement. Footnote `c` indicates
carburizing and `d` decarburizing; Table II has one unmarked approach
(753 °C, fourth row). Quotient flag `b` is not defined in their
footnote, but all five marked entries match the arrowed endpoints in
Figs. 2–3 and the measured (`a`) rows of Table VIII exactly.

The method (p. 1349, PDF p. 3) is flowing CH₄–H₂ at 1 atm
(101325 Pa), with carbon uptake measured by electrobalance against the
hydrogen-decarburized zero line. No Smith blank, pressure correction,
or pressure dependence is assumed. The source reports ±1 °C in
temperature, ±1% in gas-ratio control and ±2% in weight change
(p. 1357, PDF p. 11); these are method estimates, not independent row
uncertainties or weights. No row-level specimen ID or uncertainty in
the nominal alloy Mo levels was reported in these tables.

For the recorded carbon wt%, let \(w_C\) be the value divided by 100
and \(w_{\rm Mo}^{\rm foil}\) be 0.0048 or 0.0116, on a carbon-free foil
mass basis. Set \(w_{\rm Mo}=(1-w_C)w_{\rm Mo}^{\rm foil}\) and
\(w_{\rm Fe}=(1-w_C)(1-w_{\rm Mo}^{\rm foil})\), so the Fe:Mo ratio is
unchanged when carbon is added. Compute \(x_i=(w_i/M_i)/\sum_j(w_j/M_j)\)
with \(M_C=12.011\), \(M_{\rm Fe}=55.845\), and
[\(M_{\rm Mo}=95.95\)](https://ciaaw.org/molybdenum.htm) g/mol.
Thus `X_C` and `X_MO` are paired atomic mole fractions, not site
fractions. The Mo values come from nominal alloy composition, not
directly measured partitioning. Use \(T=t_{\!^\circ\mathrm C}+273.15\).

| Evidence | Fe–0.48 wt% Mo | Fe–1.16 wt% Mo | Disposition |
| --- | ---: | ---: | --- |
| Single-phase α activities at 682, 727, 753, 783, 813, 848 °C | 16 | 12 | Six isotherm `ACR_C` records, disabled because the installed stock ESPEI cannot evaluate the unary graphite reference in the ternary calculation. |
| Measured α side of α/γ onset | 3 (848, 813, 783 °C) | 2 (848, 783 °C) | One enabled partial `ZPF` record, with both austenite composition coordinates `null`. The gas-run activities are kept in the CSV, not duplicated in `ACR_C`. |
| Extrapolated α side of α/γ | 1 (753 °C) | 2 (813, 753 °C) | Disabled comparison only; not measured tie lines. |
| Extrapolated α/graphite limit | 2 (727, 682 °C) | 2 (727, 682 °C) | Disabled comparison only; no measured ternary graphite-saturation series in this paper. |

Each onset was located by the change in specimen weight on entering
the two-phase region. In the incipient-austenite limit the ferrite Mo
coordinate is inferred from the bulk foil composition by mass balance;
there is no separate local Mo assay or FCC endpoint. Use the `ZPF`
record with both carbon-bearing solution phases defined, not as an
independent BCC-only constraint. The [Table VIII
transcription](Lobo1976-ferrite-table-VIII.csv) preserves three plus two
measured rows and seven separately flagged extrapolations (p. 1356,
PDF p. 10). The prose on p. 1355 refers broadly to extrapolation to
unit activity, but Figs. 2–3 put the 753 °C and the 1.16 wt% Mo
813 °C dashed limits on α/γ branches **below** unit activity. The
727 and 682 °C extrapolations reach unit activity on graphite
branches. Do not turn any part of Fig. 10 into additional
measurements, infer missing phase compositions or infer carbide
equilibria from the reported ferrite limits.

## Reference and compatibility

Use **printed** dimensionless \(a_C\), not a second reduction of the
rounded gas columns. The quotient \(q\) is the numerical value of
\(p_{\rm CH_4}/p_{\rm H_2}^2\) in atm⁻¹ multiplied by the 1 atm
standard pressure; \(a_C=q/K\) for
\(\mathrm{C(graphite)+2H_2(g)\rightleftharpoons CH_4(g)}\).
Across the 33 rows the largest absolute difference between \(q/K\) and
the printed \(a_C\) is 0.00167. The ternary series use the same
Elliott–Gleiser methane constants (`ElliottGleiser1960`, Ref. 14) and often
the same gas setpoints as binary Table I; they are not independent
reference calibrations. The ternary 848 °C boundary value `0.0039`
supports the suspicion of a decimal error in binary Table I's `0.039`,
but does not revise the binary hold.

The reference is pure graphite at the observation's \(T,P\):
\(\mu_C^{\rm sample}-G_m^{\rm graphite}=RT\ln a_C\) in J/mol C.
In a toy model using ESPEI 0.9.1 and pycalphad
`0.12.0+twostate.981af50`, the stock activity residual used the
sample components to evaluate graphite. The ternary reference
with `X_C=1, X_MO=0` returned `NaN` for \(\mu_C\); dropping `X_MO`
left a degrees-of-freedom error. All 28 archive rows produced finite
residuals in the toy model when constraining the sample to `BCC_A2`
at its paired coordinates and evaluating the reference separately
as **unary** graphite (`components=["C"]`, only \(T,P\) conditions).
Pure graphite \(G_m\) and \(\mu_C\) agreed with each other and with the
toy graphite energy. This is an implementation check, not an
assessment; a later explicit workflow should map `GRAPHITE` to
`GRAPHITE_A9` for LC-steels. A separate toy BCC/FCC calculation passed
all five partial `ZPF` rows through ESPEI's driving-force evaluation
without inventing FCC endpoint compositions. This does not validate the
actual Fe–C–Mo model or discretization accuracy.

## Derived thermochemistry and overlap

The [Tables VI–VII transcription](Lobo1976-ferrite-tables-VI-VII.csv)
preserves the as-printed values and temperature ranges, including
Table VI's binary columns for context. Table VI (p. 1355, PDF p. 9)
comes from separate activity regressions in Fig. 4 at \(x_C=10^{-4}\).
Its ternary partial molar solution enthalpy, solution entropy and
excess entropy are disabled custom outputs in J/mol C and J/(mol C K)
using 4.184 J/cal. The nominal foil mole fraction of Mo is multiplied
by \(1-x_C\) at the regression composition. `T=[1000,1026]` indexes
the printed ranges \(T<1000\) K and \(T>1026\) K; these are not
evaluation temperatures. The paper estimates ±600 cal/mol C for the
enthalpy and ±0.64 cal/(mol C K) for the excess entropy, not additional
calorimetry or weights. Do not impose a discontinuity from these
regressions; the data only bracket the change.

Table VII (p. 1356, PDF p. 10) gives
\(\epsilon_C^{\rm Mo}=(\partial\ln\gamma_C/\partial x_{\rm Mo})_{x_{\rm Mo}\to0}\)
with the authors' dilute-carbon \(\gamma_C\). The six temperatures
range from 955.15 to 1121.15 K; the slopes are positive at the two
lowest temperatures and negative at the other four. They are derived
in Fig. 9 using Tables I–III, not independently measured and not
CALPHAD interaction energies. Figs. 4 and 7–9 likewise do not supply
independent observations.

The [binary citation audit](Lobo1976-ferrite.md#citation-and-overlap-checks)
covers the prior ferrite comparisons and the methane reference. Ref. 18
is the distinct [Lobo–Geiger austenite paper](https://doi.org/10.1007/BF02658821),
*Metallurgical Transactions A* **7A**, 1359–1364,
`LoboGeiger1976Austenite` (publisher metadata verified; primary results
not ingested). This is a lead for binary and ternary austenite
activities and limits; check for shared calibration and boundary
evidence before pooling. No FCC series, fit, or database export is
part of this ingestion.
