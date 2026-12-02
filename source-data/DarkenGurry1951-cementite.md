# Darken and Gurry (1951): cementite and the two austenite solvi

L. S. Darken and R. W. Gurry, “Free Energy of Formation of Cementite
and the Solubility of Cementite in Austenite,” *Journal of Metals*
**3**(11), 1015–1018 (November 1951), [DOI: 10.1007/BF03397413](https://doi.org/10.1007/BF03397413),
TP 3128E. The supplied scan bears the *Transactions AIME* footer.
Springer's 2017 online date is not a different assessment. Four-page
PDF SHA-256: `4e915f36277595a67e54953314f39a78e61b06aceb8654f3a343795930fa3bab`.

All ten `*DarkenGurry1951*.json` records are **disabled comparisons**.
The paper contributes an evaluation, not new independent measurements
of cementite Cp, formation thermochemistry, or its austenite solvus.
For the stoichiometric endmember `FE:C` (3:1), the paper's calorie values
are per mole of Fe₃C, so multiply by \(4.184/4=1.046\) to obtain J/mol
atoms (or J/(mol atoms·K) for entropy-like properties). The paper's
isobaric \(F\) denotes Gibbs free energy, not Helmholtz energy. No
pressure is specified for the tabulated assessment. The records use
101325 Pa nominally, without a pressure correction.

## Table I: cementite heat content and reduced Gibbs function

Raw transcription, p. 1015 (PDF 1). The printed minus sign belongs to the
third column heading. A dash below means a blank cell, not zero.

| T (K) | \(H^\circ(T)-H^\circ(0)\), cal/mol Fe₃C | \(-[F^\circ(T)-H^\circ(0)]/T\), cal/(mol Fe₃C·K) |
|---:|---:|---:|
| 0 | 0 | 0 |
| 273.16 | 3699 | — |
| 298.16 | 4329 | 10.405 |
| 300 | 4376 | 10.493 |
| 400 | 7023 | 15.128 |
| 500 | 9952 | 19.304 |
| 600 | 12746 | 23.069 |
| 700 | 15452 | 26.410 |
| 800 | 18248 | 29.408 |
| 900 | 21073 | 32.131 |
| 1000 | 23951 | 34.627 |
| 1100 | 26939 | 36.934 |
| 1200 | 30042 | 39.089 |
| 1300 | 33165 | 41.113 |
| 1400 | 36315 | 43.020 |
| 1500 | 39508 | 44.824 |
| 1600 | 42744 | 46.536 |
| 1700 | 45970 | 48.165 |
| 1800 | 49211 | 49.718 |
| 1900 | 52499 | 51.204 |
| 2000 | 55798 | 52.627 |

`DH` is relative to cementite's own 0 K enthalpy, not its formation
enthalpy. `GM_H0_T` stores \((G^\circ-H^\circ(0))/T\), so its SI values
are negative of the converted third column. The printed zero is a limit;
the blank at 273.16 K is not filled. Neither series is a point Cp grid.

The authors integrate Seltz–McDonald–Wells from 68 K and use that work's
Debye extrapolation below 68 K. Their higher-temperature curve uses
Näser and Umino, with comparison to Kelley's evaluation. In Fig. 2
(p. 1016, PDF 2), Darken and Gurry re-extrapolate Umino's quench heats
of Fe–C alloys to a cementite mass fraction of one. The plotted example
uses alloys with 1.33–5.07 wt% C equilibrated at 900 °C and quenched to
0 °C. The two regressions use the same underlying data with and without
Umino's decomposition correction. Fig. 3 compares both reductions with
Näser and the evaluated curve. Do not count them as independent, extend
the experimental Cp coverage with this evaluated table, or assume
physically stable cementite up to 2000 K. Umino's original heat contents
could be useful at higher temperatures after verification of the alloy
subtraction, input solvus, quench reference, and phase identity.

## Tables II–III and Fig. 5: formation from α-Fe and graphite

Their reaction is \(3\,\mathrm{Fe}(\alpha)+\mathrm C(\mathrm{graphite})
\to\mathrm{Fe}_3\mathrm C\), at the same temperature. Eq. (4) uses the
intercept for \(\Delta_\mathrm f H^\circ(0)\) and the slope for
\(\delta\), a constant correction to the low-temperature contribution
to the reduced Gibbs function at and above room temperature. The
authors **did not** add a corresponding correction to Table I's
enthalpy. The line gives **5114 cal/mol Fe₃C** and
**0.952 cal/(mol Fe₃C·K)**, respectively, equivalent to
**+5.349244 kJ/mol atoms** and **0.995792 J/(mol atoms·K)**. The slope
is that assessment's correction, not an independent measurement,
an absolute entropy offset for our model, or a zero-temperature
residual entropy.

The strongest weights were on the [Browning–DeWitt–Emmett cementite/α-Fe
methane–hydrogen equilibrium](Browning1950-cementite.md) and the graphite/cementite eutectic
temperature difference. The Watasé comparison is the **1933 gas
equilibrium**, not the 1928/1930 combustion work. The authors also used
the Mehl–Wells cementite solvus, the compiled graphite solvus, Smith's
austenite activities, and room-temperature enthalpy and entropy context.
They considered the near-eutectoid points less reliable; these did not
drive the line. The reported roughly 10% deviation from a smooth gas
equilibrium curve, ~150 cal free-energy precision, and possible ~400 cal
heat-of-formation uncertainty are Darken–Gurry's discussion of
Browning et al., not new row-level uncertainties.

Raw Table II, p. 1016 (PDF 2), secondary eutectic temperatures in °C:

| Source | Cementite eutectic | Graphite eutectic | Difference | Printed qualifier |
|---|---:|---:|---:|---|
| Ruer and Goerens | 1146 | 1153 | 7 | |
| Kasé | 1151–1153 | 1155 | 2–4 | Cementite temperature rising on repetition |
| Kasé | (1130) | (1137) | 7 | White and gray irons, cooling curves |

The prose adopts \(7\pm2\) °C near 1153 °C, mentions a preliminary
~6 °C Darken–Filer result (1153 and 1147 °C), and says a 5 °C difference
near 1130 °C is equivalent for its reduction. The Fig. 5 legend labels
the eutectic point 5 °C; retain both conventions as printed. These
values are secondary evidence or inputs to the assessment, not new
three-phase rows or a measured liquid–cementite solvus. No compositions
are reported in Table II.
The [1917 primary audit](RuerGoerens1917-iron-carbon.md#eutectic-arrests)
identifies 1146/1153 °C as the authors' upper heating bounds; their
reported bracket midpoints are 1145/1152 °C. The pairs share evidence.

Raw Table III, p. 1017 (PDF 3). Temperatures are the printed subscripts
in K, so 298 is kept as written rather than replaced by Table I's 298.16.
Units are cal/mol Fe₃C for H and F, and cal/(mol Fe₃C·K) for S.

| Source row | ΔH₂₉₈ | ΔS₂₉₈ | ΔF₂₉₈ | ΔF₆₀₀ | ΔF₈₀₀ | \(S_{298}\)(cementite) |
|---|---:|---:|---:|---:|---:|---:|
| This computation | 5981 | 4.10 | 4760 | 2916 | 1477 | 24.92 |
| Kelley | 5500 | 2.99 | 4610 | — | — | 23.8 |
| Browning, DeWitt, and Emmett | 5453 | 3.39 | 4441 | 2850 | 1680 | — |
| Watasé | 5756 | 3.67 | 4661 | 2930 | 1720 | — |
| Seltz, McDonald, and Wells | — | — | — | — | — | 25.7 ± 1 |
| Näser | 5600 | (3.08) | (4684) | — | — | 23.9 (ref. 18) |
| Roth (ref. 19) | 5400 ± 1600 | — | — | — | — | — |
| Andes (ref. 20) | — | — | — | — | — | 23.55 |

Only “This computation” is in the Table III datasets. Do not infer a
measurement temperature for Roth from this secondary comparison, or
take the gas-equilibrium extrapolations to 298, 600 or 800 K as observed
state points. At 298 K, \(5981-298(4.10)=4759.2\) cal/mol Fe₃C agrees
with printed 4760 to within one calorie; do not replace it. The
absolute \(S_{298}\) is not \(\Delta_\mathrm f S_{298}\). All evaluated
outputs share the assessment and the phase functions of Table I. The
new \(\Delta_\mathrm f G\) rows are appropriate reference-matched
comparisons, not independent constraints that resolve the cementite
enthalpy and entropy offsets.

## Table IV and Figs. 1 and 6: pure γ-Fe versus graphite-saturated FCC

Raw transcription, p. 1018 (PDF 4). Preserve the integer K column, not
rounded °C plus 273.15 K. The final digits of \(a_\mathrm C\) are
subscripted in print.

| T (K) | °C as printed | ΔF from pure γ-Fe, cal/mol Fe₃C | ΔF from graphite-saturated γ, cal/mol Fe₃C | Graphite solvus, wt% C in γ | Calculated \(a_\mathrm C\) vs graphite | Calculated cementite solvus, wt% C in γ |
|---:|---:|---:|---:|---:|---:|---:|
| 1000 | 727 | +45 | 244 | 0.64 | 1.146 | 0.72 |
| 1100 | 827 | −183 | 154 | 0.95 | 1.085 | 1.01 |
| 1200 | 927 | −423 | 88 | 1.27 | 1.046 | 1.30 |
| 1300 | 1027 | −672 | 54 | 1.59 | 1.027 | 1.61 |
| 1400 | 1127 | −926 | 66 | 1.92 | 1.032 | 1.96 |

The pure-γ `GM_FORM` subtracts \(3G_\mathrm{Fe}^\gamma+G_\mathrm C^{gr}\)
per mole of Fe₃C. `GM_FORM_GRAPHITE_SAT_FCC` subtracts
\(3\mu_\mathrm{Fe}^\gamma(x_\mathrm{sat})+G_\mathrm C^{gr}\).
This uses the chemical potential of Fe in austenite at the
graphite-saturation composition, **not** the average Gibbs energy
of three moles of alloy. For energy per mole of atoms, divide each
reaction by four. A negative value relative to pure γ-Fe is consistent
with a small positive value relative to graphite-saturated austenite.
In the evaluation, the positive formation free energy on the latter
basis and the calculated \(a_\mathrm C>1\) support metastability and
a higher calculated carbon solubility for cementite than graphite.
These are linked outputs, not three independent tests.

The footnote on p. 1017 gives the activity relations from
[Smith (1946)](Smith1946-carbon-activities.md); these are not
independent of Smith's gas equilibria:
\(\ln a_\mathrm C=\ln r+6.6r\) and \(\ln a_\mathrm{Fe}=-r-3.3r^2\),
where \(r=N_\mathrm C/N_\mathrm{Fe}\). For the graphite standard state
in Table IV, the carbon expression is normalized to unity at the
graphite solvus (subtract its value in log space). Do not use the
printed raw carbon expression as an absolute graphite-referenced
activity. Table IV's activities are paired with the **calculated
cementite** solvus and retained as metadata of that series, not as
new activity experiments or additional fit rows.

The graphite solvus column called “observed” is sampled from the
compiled Fig. 1 curve (Wells, Gurry and Smith). It is useful for a
provisional FCC sanity check, but does not add five independent
experimental rows. The calculated cementite solvus uses that curve
and the same evaluated energetics, and is not the Mehl–Wells plotted
points already ingested from their primary tables. Only the austenite
carbon endpoint is tabulated for either branch; the other endpoint
is `null`. The wt% C conversion uses 12.011 and 55.845 g/mol, as for
Smith (1959), and never uses site occupancy as mole fraction. The
1000 K row is a two-phase solvus evaluation, not a three-phase
eutectoid. Fig. 1's graphite and cementite eutectoid lines have
different origins; the plotted Gurry turbostratic-carbon markers
are not silently treated as equilibrium graphite. The
[Gurry primary audit](Gurry1942-graphite-solubility.md) separates the
sealed-tube graphite endpoints from the toluene observations. Fig. 6 is a
calculated formation curve against the Fe–C phase in equilibrium
with graphite (α, γ or liquid), not an absolute pure-Fe reaction over
the whole range. Neither figure was digitized.

## Citation audit

Match references against the printed list (p. 1018) and publisher
metadata. Reuse the following keys or retain a lead until the
underlying result can be verified:

| Ref. | Source / relationship |
|---:|---|
| 1–4 | `Wells1938`, `Gurry1942`, `Smith1946`, `Mehl1937`. Fig. 1 reuses graphite and cementite solubilities; Smith 1946, not Smith 1959, supplies the activity relations. |
| 5 | `Seltz1939`, the same work reprinted in *Trans. AIME* 140 (1940), p. 263. |
| 6 | Kelley, U.S. Bureau of Mines Bull. 476 (1949); cited evaluation, not independent of the heat contents. |
| 7 | `Naeser1934`, vol. 16, p. 207, the heat-content work also cited by Hallstedt. |
| 8–9 | Umino, *Science Reports of the Tohoku Imperial University*, series 1, **15** (1926), p. 331 and **23** (1935), p. 665. Check each original for overlap and thermochemical conditions. |
| 10 | `Browning1950`, [primary audit](Browning1950-cementite.md): Table II, not the Fe₂C table. Keep the equilibrium quotients separate from the Table III reduction. |
| 11 | Watasé (1933), *J. Chem. Soc. Japan* **54**, p. 110; distinct from `Watase1928` and `Watase1930`. |
| 12 | `DarkenSmith1951`, [DOI](https://doi.org/10.1021/ie50500a037), unary iron thermal functions, not the carbon activity source. |
| 13 | Rossini et al., NBS Circular 461 (1947), cited graphite function. Check edition and graphite reference before reuse. |
| 14 | Näser, same journal and volume as ref. 7 but **p. 1**, cited for formation enthalpy. Not merged with the p. 207 calorimetry. |
| 15–17 | Epstein (1936), *The Alloys of Iron and Carbon*, vol. I (secondary review); Ruer–Goerens, *Ferrum* **14** (1917), p. 161; Kasé, *Science Reports of the Tohoku Imperial University*, series 1, **19** (1930), p. 17. |
| 18 | `SchwarzUlich1936`, [DOI](https://doi.org/10.1002/srin.193600794), compares with Näser; possible shared heat-content/entropy evidence. |
| 19 | `Roth1929`, same short paper already audited; not a source to resolve its measurement temperature. |
| 20 | Andes, *Journal of Science*, Iowa State College **11** (1936), p. 26 as cited. Check overlap with `Andes1935` before any new transcription. |

The Darken–Filer result is mentioned as forthcoming in the text, with
no resolved primary citation. No cited source was newly transcribed as
primary evidence in this ingestion.
