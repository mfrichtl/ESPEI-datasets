# Lobo–Geiger (1976): carbon in austenite and Fe–Mo austenite

J. A. Lobo and G. H. Geiger, *Metallurgical Transactions A* **7A**,
1359–1364, [DOI 10.1007/BF02658821](https://doi.org/10.1007/BF02658821),
`LoboGeiger1976Austenite`. The supplied six-page scan prints September
1976; Springer lists August 1976, vol. 7(8). The title, authors and pages
agree. SHA-256 `efe237b45d1dfc1e3e897f094fc2e73032873de5d7bfe0088fdd8e5851ac2320`.
Table and figure assignments were checked on the rendered pages. This
is distinct from the companion [binary ferrite](Lobo1976-ferrite.md)
and [Fe–Mo ferrite](Lobo1976-ferrite-C-Fe-Mo.md) observations.

## Table I: measured carbon at controlled gas ratios

The [raw transcription](Lobo1976-austenite-table-I.csv) preserves all
25 gas-ratio rows (19 binary and 24 ternary composition cells), the
printed blanks in \(K\), missing-composition dashes and trailing zeros.
Table I is on p. 1360 (PDF p. 2); Fig. 1 plots gas quotient versus wt% C,
and Figs. 2–4 plot activity versus atomic fraction C (p. 1361, PDF p. 3).
The apparent `G` in the Table I heading is carbon, as stated in the
surrounding text and confirmed by Table III. Row numbers index the
printed rows within an isotherm; the paper gives no run IDs or per-row
approach directions. A shared gas setting is not a replicate gas
calibration. The 800 °C Fe-only series is the authors' own apparatus
check; only the dashed comparison curve in Fig. 1 is Smith's.

The authors weighed thin foils on a Cahn electrobalance in flowing
CH₄–H₂ at **1 atm (101325 Pa)**. Carbon came from weight change,
not from assigning the graphite-saturation value. Five decarburized
specimens at no more than 0.0001 wt% C by weight change tested below
the chemical detection limit (0.0005 wt% C); another gave 0.018 wt% C
chemically versus 0.0184 wt% by weight change. These are method checks,
not extra activity observations. Do not apply Smith's blank or a
pressure correction. The error analysis (p. 1362/PDF p. 4) gives
±1 °C, ±2% weight change, and gas-ratio estimates ±1.2% at 848 °C
and ±0.1% at **682 °C** as printed (below the austenite series).
The method summary on p. 1359 says “1 pct of the temperature”;
retain the more specific error-analysis statement without treating
either as a row weight. Estimated activity errors are ±0.005 at
848 °C and ±0.007 at 783 °C, not supplied independent errors for
each specimen. No numerical Mo-assay uncertainty is given.

### Reference and conversions

Use the **printed** dimensionless activity, not a recalculation from
rounded entries. For \(\mathrm{C(graphite)+2H_2(g)\rightleftharpoons
CH_4(g)}\), \(q=p^\circ p_{\rm CH_4}/p_{\rm H_2}^2\) and \(a_C=q/K\),
with \(p^\circ=1\) atm. The numeric gas-column value (atm⁻¹) then
equals \(q\). Use the first printed \(K\) at each temperature for
checking the rows, not as separate experiments. For the 800 °C
0.589 wt% C row the rendered number is **0.604**, not the parsed
text's `0.6134`; Table III and \(0.0284/0.0470\) corroborate it.
The largest \(|q/K-a_C|\) is about 0.00208. \(K\) at 783, 813 and
848 °C matches the ferrite tables exactly; the companion method
explicitly uses the evaluated Elliott–Gleiser methane reference
(`ElliottGleiser1960`). The 800 °C tabulated \(K=0.0470\) is from
the austenite series and is not Smith's direct graphite calibration
(0.0453). Do not silently put both sources on one calibration.
Use \(\mu_C^{\rm alloy}-G_m^{\rm graphite}=RT\ln a_C\), in J/mol **C**,
with graphite at the same \(T,P\). Map `GRAPHITE` to `GRAPHITE_A9`
explicitly in LC-steels.

Use \(T=t_{^\circ\rm C}+273.15\) and \(x_i=(w_i/M_i)/\sum_j(w_j/M_j)\).
The reported carbon wt% is for the carburized material:
\(w_C=\mathrm{wt\%\,C}/100\). Treat 0.48 and 1.16 wt% Mo as the
starting foil compositions, as in the companion work:
\(w_{\rm Mo}=(1-w_C)w_{\rm Mo}^{\rm foil}\) and
\(w_{\rm Fe}=(1-w_C)(1-w_{\rm Mo}^{\rm foil})\).
Use \(M_C=12.011, M_\mathrm{Fe}=55.845, M_\mathrm{Mo}=95.95\) g/mol.
Stored `X_C`/`X_MO` are paired atomic fractions, not site fractions or
separately measured Mo partitioning. At the FCC limit with incipient
ferrite, the nominal foil Fe:Mo ratio gives the FCC Mo coordinate
by mass balance. It gives no ferrite composition.

## Disposition of Table I rows

| Paper's composition column | 848 °C | 813 °C | 800 °C | 783 °C | Archived role |
| --- | --- | --- | --- | --- | --- |
| Fe, single-phase FCC | 1–4 | 1, 4, 7 | 1–6 | 1, 3, 5 | **16 enabled `ACR_C`** rows in four isotherms |
| Fe, lower FCC limit | — | 8 | 7 | — | **Two enabled partial `ZPF`** states, FCC endpoints only |
| Fe, disputed phase | 5 | — | — | — | One disabled `ACR_C` row; not a `ZPF` |
| Fe–0.48 wt% Mo, FCC | 1, 2, 3, 5 | 1, 2, 3, 5, 6 | — | 1, 2, 3, 5 | 13 disabled `ACR_C` rows |
| Fe–1.16 wt% Mo, FCC | 1, 2, 4, 5 | 1, 4, 7 | — | 1, 2, 4 | 10 disabled `ACR_C` rows |
| Fe–1.16 wt% Mo, lower FCC limit | — | 8 | — | — | **One enabled partial `ZPF`** state, FCC endpoint only |

The runs are in the [binary FCC activity folder](../datasets/2-binary/C-Fe/activity/FCC_A1/)
and [ternary FCC activity folder](../datasets/3-ternary/C-Fe-Mo/activity/FCC_A1/),
using the `-LoboGeiger1976Austenite-table-I` suffix for the ordinary
activity series. The 23 ternary activities are disabled for the
[same stock ESPEI unary-graphite reference failure](Lobo1976-ferrite-C-Fe-Mo.md#reference-and-compatibility)
as the ternary ferrite records. A toy FCC check in ESPEI 0.9.1 with
pycalphad `0.12.0+twostate.981af50` found that stock ESPEI also
returns `NaN` for the **binary** pure-graphite reference when evaluated
with Fe still in the component list. In both systems, specifying
the sample phase and evaluating pure graphite separately with
`components=["C"]` and only \(T,P\) gives finite activity residuals.
The binary observations are enabled for the explicit binary assessment
path, **not** for a stock `ACR_C` pass on this engine. A separate toy
phase-boundary calculation evaluated all three partial `ZPF` states
without supplying a ferrite composition. These are workflow checks,
not database validation.

The [binary endpoints](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LoboGeiger1976Austenite-table-I.json)
are **0.273 wt% C** at 813 °C and **0.306 wt% C** at 800 °C. The
[ternary endpoint](../datasets/3-ternary/C-Fe-Mo/zpf/C-FE-MO-ZPF-BCC_A2-FCC_A1-LoboGeiger1976Austenite-table-I.json)
is **0.294 wt% C** in Fe–1.16 wt% Mo at 813 °C. The list on p. 1359
and the plateaus and arrows in Figs. 2 and 4 identify these as FCC
compositions at the lower α/γ limit, not graphite or cementite
saturation. Fig. 1 also has the 800 °C plateau at the corresponding
gas setting. Keep ferrite endpoints `null`; no same-specimen
paired analyses are supplied. In particular the binary 813 °C
gas quotient (0.0109 atm⁻¹) matches the companion's held ferrite
point, whose carbon readings conflict (Table I 0.010 wt% versus
text 0.0103 wt%). The companion's Fe–1.16 wt% Mo ferrite limit at
813 °C is extrapolated. The **measured** ferrite boundary at the same
temperature and \(q=0.0109\) in Fe–0.48 wt% Mo is from a different
foil, not the partner to this new FCC endpoint. Do not complete any
tie line using these rows or count the three endpoint activities again.

At 848 °C, Fig. 1 marks the Fe point at **0.204 wt% C** and
\(p_{\rm CH_4}/p_{\rm H_2}^2=0.0051\) atm⁻¹ as a boundary; Fig. 2
places it unmarked on the 848 °C FCC curve, the text omits 848 °C
from the list of measured FCC limits, and Table III includes the
point under “Experimental.” Table III is a reprint, not independent
evidence. This quotient also differs from the companion's disputed
binary ferrite value (`0.039` as printed, \(a_C=0.127\); `0.0039`
in the two **ternary** ferrite rows). Preserve \(a_C=0.169\) in the
[held archive](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1121.15K-LoboGeiger1976Austenite-table-I-held.json)
without choosing either phase interpretation or repairing the
companion record. Figs. 3–4 do not mark the corresponding two
848 °C **ternary** FCC points as boundaries.

The upper limits in Figs. 2–4 are dashed extrapolations to \(a_C=1\)
(p. 1360), not graphite-contact or gas-imposed saturation measurements.
No new graphite ZPF states or figure digitizations were made.

## Derived quantities and literature comparisons

[Table II](Lobo1976-austenite-table-II.csv) (p. 1362/PDF p. 4) is
the partial molar enthalpy of graphite-to-FCC carbon solution from
slopes of \(\ln a_C\) versus \(1/T\) at selected \(X_C\) interpolated
from the same activities (Fig. 5). It is not calorimetry or an
integral alloy enthalpy. The nine non-average values are archived in
disabled `H_C_SOLUTION` records in J/mol C (4.184 J/cal).
The numeric 1056.15 K condition indexes the 783–848 °C range,
not a point condition. Printed averages (9700, 10030, 10150 cal/mol C)
are preserved only in the raw table; the reported ±500 cal/mol C
and ±0.44 cal/(mol C·K) excess-entropy error are method estimates.
There are no independent entropies. Eq. [24] and Figs. 6–8 are a
regression of the dilute-carbon intercepts. The reported **−11.3,
−12.1, −12.9** at 848, 813 and 783 °C are retained as a disabled
`EPSILON_C_MO` comparison, not as independent observations or
CALPHAD interaction energies. The derivative is
\((\partial \ln \gamma_C^0/\partial X_{\rm Mo})_{X_{\rm Mo}\to0}\);
Eq. [24] is in base 10 and requires multiplication by \(\ln 10\).
Use the printed coefficient values, not a rounded regression replay.

[Table III](Lobo1976-austenite-table-III.csv) (p. 1363/PDF p. 5)
keeps the 19 binary activities at rounded \(X_C\) and all four
published comparison columns, without any new fit records. Its
experimental column repeats Table I, including held and boundary
rows. Eq. [6] is the authors' binary regression,
\(\log_{10}a_C=1835/T-0.399+(8833/T-6.290)X_C+\log_{10}X_C\)
(\(T\) in K, 783–848 °C, graphite reference); it shares all four
isotherms, including 800 °C, even though Fig. 6 omits the 800 °C
points. Eqs. [25]–[27] are comparison calculations, not new
observations. The printed Eq. [27] omits \(1/T\) in the interaction
term. Chipman's original Eq. [5] (p. 56/PDF p. 2,
SHA-256 `32887cbcd52347e9cf9767a950b67875620337ed8689368f32c45a57ba83592e`)
has \((3860/T)y_C\) with \(y_C=X_C/(1-X_C)\), and ideal term
\(\log_{10}[y_C/(1-y_C)]\). The original form agrees with the
Table III column to within about 0.0015 in activity on its rounded grid.
No published column was overwritten. Also, the Fe–1.16 wt% Mo
conclusion prints `5922` for the coefficient of \(X_C\) in
\(\overline G_C^M\), while Eqs. [21]–[22] give `59,222`, consistent
with Eq. [20]'s `13,096/T` term on the cal/mol C basis. Neither
expression was adopted as an assessment model.

## Citation and overlap audit

| Refs. | Use and overlap |
| --- | --- |
| [1–4] | `DunwaldWagner1931`, [Smith 1946](Smith1946-carbon-activities.md), Scheil–Schmidt–Wünning (1961) and [Ban-ya 1970](Banya1970-austenite.md) are earlier gas-equilibrium work. Smith has both CO/CO₂ and CH₄/H₂ runs; don't digitize its comparison curve from Fig. 1 or count the reanalyses below as new evidence. Scheil's FCC-only and cementite-buffered states must be checked separately. |
| [5–8] | Schenck–Kaiser (1960), *Arch. Eisenhüttenw.* **31**, 227–235, is a primary 800 °C methane comparison, cited by the authors as Fig. 3 of that paper; recover the primary plot and its reference. `EllisDavidsonBodsworth1963` is a primary 925 and 1050 °C methane lead; Eq. [25] is their regression, not a new measurement at Lobo's temperatures. Schürmann–Schmidt–Wegener (1964), *Giessereiforschung* **16**, 91–98 (Ban-ya prints Wagener), is also a **secondary** route to Scheil; identify any independent CH₄/H₂ runs. Bungardt–Preisendanz–Lehnert (1964), *Arch. Eisenhüttenw.* **35**, 999–1007, is a primary lead; separate binary baseline from alloy-specific data and Poirier's reuse. |
| [9–10] | `BodsworthDavidsonAtkinson1968`, *Trans. Metall. Soc. AIME* **242**, 1135–1143, is a separate gas study, not another citation for Ellis [6]. Audit binary versus alloy observations and shared apparatus. `HawkesMorris1968`, **242**, 1083–1089, is a primary **electrochemical** activity check with different systematic errors; confirm the reference electrode, scale and temperature. AIME credits **O. R. Morris**, not the **D. R.** printed by Lobo. |
| [11–14] | Four primary ternary leads: Nishizawa (1967), Swedish Council report 4602; Bungardt et al. (1969), *DEW-Techn. Ber.* **9**, 439–462; `Greenbank1971`; and [`WadaEtAl1972MoCrV`](https://doi.org/10.1007/BF02652854). Audit the CH₄/H₂ references, Mo contents and phase assignments. The Wada paper also studies Cr and V, and counts as a distinct paper from Wada's Fe–Ni–C work. At 848 °C the numerical Wada coefficient in the prose is a secondary quotation, not a Lobo observation. |
| [15] | `Lobo1976`, the companion ferrite study, supplies the apparatus and methane calibration, but not a direct measurement of these FCC compositions or of the missing endpoints. |
| [16–19] | `Poirier1968Austenite` is a **secondary** quasi-chemical reanalysis of Smith, Scheil et al., Schenck–Kaiser and Bungardt et al. `Chipman1972` is a **secondary** assessment based on Ban-ya and other selected evidence, including [Gurry](Gurry1942-graphite-solubility.md) and `Benz1961` for limits. Chipman notes CO decomposition and questions the precision of the 1300 °C results; its Eq. [5] is not a new activity series. Trace the original temperature scale and underlying observations before model comparisons. |

The [C–Fe checklist](future-sources/C-Fe.md) and
[C–Fe–Mo checklist](future-sources/C-Fe-Mo.md) track the remaining
sources. Existing records, flags, selected assessment inputs, and
installed databases were not changed. No fit was run.
