# Ban-ya, Elliott and Chipman (1969): carbon in austenite at 1150 °C

“Activity of Carbon in Fe-C Alloys at 1150 °C,” *Transactions of the
Metallurgical Society of AIME* **245**(6), 1199–1206,
June 1969, `Banya1969`. The supplied eight-page scan agrees with the
[AIME volume index](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol245.html)
(entry `245-218.pdf`; the index's link redirected to the general library
when checked). SHA-256
`1a248dd6c5feabf88a8a84ef1792f516da48aeeadaaec92041d683c660912525`.
Table entries, footnotes and figure axes were checked on the rendered
pages.

## Table II: primary runs

The [raw transcription](Banya1969-table-II.csv) keeps all **26** heats
in printed order, with time, gas quotient, both carbon columns, printed
activity and foil thickness (Table II and footnote, p. 1201/PDF p. 3).
The last column of the CSV maps cautions from the text (p. 1202/PDF p. 4);
they are not superscripts in the table. Keep the two 0.80 wt% C assays
(heats 13 and 10), the two quotients of 306 (29 and 30), and the dash
for heat 13's weight-gain measurement. The foil was nominally binary
Ferrovac iron with 0.003 wt% starting C and trace impurities (assay on
p. 1200/PDF p. 2). The authors used the post-quench combustion **final
analysis**, not the weight gain, for the alloy compositions. No blank
subtraction is applied.

The foil was suspended in flowing CO–CO₂, weighed hourly to check
equilibration, then cooled in the furnace's carburizing atmosphere.
The inlet gas was checked gravimetrically for each run and by
chromatography for stability. [Table I](Banya1969-table-I.csv) retains
the two chromatograph series, blank repeats and printed means; these
are gas sampling checks, not alloy compositions or new quotient
calibrations. Position 2 was at the specimen level; the gas there
agreed closely with the inlet, while the above-specimen and outlet
readings show CO decomposition. Fig. 2 checks apparent equilibration;
heat 23 shown there is not in Table II. Separate pure-CO tests at
1125–1145 °C produced carbon-coated foils and irregular assays; the
reported range (1.53–2.01 wt% C after removing the coating) is not
a solubility series.

The authors identify heats **22 and 30** as most doubtful for
equilibration and give a separate caution for the thicker 0.50 mm
foils (**2, 5 and 9**; others 0.25 mm). Heat **29** approached from
high carbon. These rows remain eligible because the authors included
them as apparently equilibrated with reliable analyses; retain the
flags for separate sensitivity checks. They report a specimen-zone
variation of ±1.5 °C over 10 cm, run variation under 2 °C, and a
2 °C error equivalent to 0.0023 in \(\log_{10}a_C\). The reported
balance sensitivity is about ±1.5 mg in the method (p. 1200) and
not better than ±1 mg in the accuracy discussion (p. 1202). The
pressure quotients were held within about ±1% at the low end and
±2% at the high end; the error discussion estimates gas-analysis
uncertainty of about 1% and 3%, respectively, metal-analysis
uncertainty of 3–5% at low carbon and 1% at high carbon, and overall
\(\log_{10}a_C\) uncertainty of about ±0.025 (low), ±0.010
(intermediate), and ±0.015 (high). These are group estimates and
shared systematics, not per-run weights.

### Graphite reference and row disposition

For \(\mathrm{C(graphite)+CO_2(g)\rightleftharpoons2CO(g)}\), let
\(q=(p_{\rm CO}/p^\circ)^2/(p_{\rm CO_2}/p^\circ)\), with
\(p^\circ=1\) atm. Table II's pressure quotient numerically equals
\(q\) on this scale. Equation [4] uses \(a_C=q/K_{\rm gr}\), with
\(K_{\rm gr}=795\) at 1150 °C, adopted from Coughlin and Elliott–Gleiser
(common NBS evidence; [disabled reference record](../datasets/1-unary/C/equilibrium-thermochemical/Banya1969/C-KP_CO_GRAPHITE-GRAPHITE-Banya1969-eq-4.json)).
The graphite rod experiment at **1 atm** (Fig. 3, p. 1201/PDF p. 3)
checked the gas standard: the text reports zero net weight change
near 0.125 pct CO₂. This is corroboration, not the denominator used
to reduce each run. The check was performed under the same conditions
as the foils; store nominal \(P=101325\) Pa, not measured run pressures.
Do not infer pressure dependence or adjust the reported temperatures.

Use \(T=1423.15\) K, \(w=\mathrm{wt\%\,C}/100\), and
\(X_C=(w/12.011)/[(w/12.011)+(1-w)/55.845]\), with molar masses in
g/mol. Use the printed dimensionless \(a_C\), not \(q/795\) recomputed
from the rounded column. The largest difference is 0.00129 (heat 14,
0.995 printed vs 0.99371 by division). The graphite chemical potential
for comparison is evaluated separately in the unary system
([workflow check](Lobo1976-austenite.md#disposition-of-table-i-rows));
the alloy target is \(\mu_C^{\rm alloy}-G_m^{\rm graphite}=RT\ln a_C\)
in J/mol **C**, not J/mol alloy. The [1970 Eq. [7]](Banya1970-austenite.md#reference-and-composition-reduction)
gives 793.739 at this temperature, a common shift of about +19 J/mol C
if substituted on the same quotients. It shares the reference
literature and is not an independent calibration or an adopted shift.

- [25 enabled `ACR_C` rows](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1423.15K-Banya1969-table-II.json):
  heat 14 is near saturation, not reported at unit activity. Its
  2.10 wt% final analysis (2.08 wt% from weight gain) is not replaced
  by the lower model-evaluated limit. Test its leverage separately.
- [One enabled gas-imposed `ZPF` endpoint](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-Banya1969-table-II-saturation.json):
  heat 16 at \(q=795\), \(a_C=1.000\), 2.11 wt% final analysis
  (\(X_C=0.091089892225\)). This is an FCC composition under a
  graphite-buffer-equivalent gas potential, not evidence of solid
  graphite contact. The unmeasured graphite endpoint stays `null`.
  Do not also fit heat 16 as an activity row.
- [All 26 raw quotients](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-RP_CO_CO2-FCC_A1-1423.15K-Banya1969-table-II.json):
  disabled custom observable, overlapping the two uses above.

## Evaluations and reused data

The [Fig. 6 estimate](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-Banya1969-fig-6-evaluated.json)
is **2.08 ± 0.02 wt% C**, or \(X_C=0.0902\) as printed (p. 1204/PDF
p. 6). On the conversion above, 2.08 wt% instead gives \(X_C=0.0898862\);
retain the source's printed pair and use its explicit atomic fraction
for the disabled comparison. The estimate comes from intersecting
the Fig. 6 regression with the graphite-equilibrium locus, not from
observing an additional heat or a tie line. It is also distinct
from the [1970 extrapolation to the 1153 °C eutectic](Banya1970-austenite.md#table-iii-and-fig-4-evaluated-limits-not-new-tie-lines),
which also quotes 2.08 wt% C but refers to different evidence.

[Table III](Banya1969-table-III.csv) (p. 1206/PDF p. 8) gives ten
evaluated states. For the source's Model II, define \(y_C=X_C/(1-X_C)\)
and \(z_C=X_C/(1-2X_C)\), both dimensionless. Eq. [IIa] is
\(\log_{10}a_C=0.685+2.76y_C+\log_{10}z_C\), on the graphite scale.
The dilute-normalized coefficient is
\(\log_{10}\gamma_C'=2.76y_C-\log_{10}(1-2X_C)\). Gibbs–Duhem
integration gives \(a_{\rm Fe}=(1-y_C)10^{-2.76y_C^2/2}\) with
pure FCC Fe as the reference. These are fixed-coefficient replays
of the isothermal model at 1423.15 K; no optimization or new
weights were applied. The replay checks the reference and columns;
rounded coefficients need not reproduce the last printed digits,
particularly the imposed \(a_C=1.000\) at the evaluated endpoint.
The \(X_C=0\) carbon activity and normalized coefficient are exact
limits, not measurements at infinite dilution. All three Table III
columns are disabled comparisons, not new evidence.

Figs. 4–12 replot, transform or fit the same Table II runs. Prefer
the table to any of these symbols. The [1970 Fig. 8 digitization](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-banya1970activities1150C.json)
has 25 points, but that count does not establish the same selection
as the new 25 activity rows. Its highest coordinate is 0.09951,
close to the plotted \(y_C\) of heats 14 and 16 (about 0.09973 and 0.10022), not their
\(X_C\) (0.09069 and 0.09109). Its corresponding stored activity
is 0.89326, consistent with multiplying the plotted \(a_C/z_C\)
by \(y_C\) instead of \(z_C\). Do not assign ambiguous plotted
symbols to individual heats or use the legacy file along with
the tabulation. The 1970 Table II repeats the 1150 °C Model II
intercept and slope; it is not an independent isotherm.

## Citation and overlap audit

| Refs. | Use and overlap |
| --- | --- |
| [1–5], [22] | `DunwaldWagner1931` and [Smith 1946](Smith1946-carbon-activities.md) are prior gas measurements, not present runs. `Chipman1967AusteniteCementite` is a secondary review/reduction warning of moisture in CH₄/H₂ work and a route to cementite interpretations of pre-1969 evidence. `EllisDavidsonBodsworth1963` is a primary CH₄/H₂ check with water-vapor control; verify its reference and distinguish its own runs from its Model VII idea. Schürmann–Schmidt–**Wagener** (1964) is a route to both gas methods and the Scheil evidence; verify independent runs. Schenck–Kaiser (1960) is a primary low-temperature gas lead; Ban-ya's adjusted Model VIII is not their original calibration or new data. |
| [6–8] | `Coughlin1954` and `ElliottGleiser1960` supply the adopted graphite denominator, both tracing to the cited NBS *Selected Values*, Series III (1948). Identify the original gas entries and edition before treating these as separate references. Do not equate the 1948 citation with `Wagman1968`. |
| [9–16] | Fowler–Guggenheim, Gurney and `Chipman1967LatticeRatio` supply composition-variable/model conventions. Darken–Smith [12] is the modeling appendix to [2], not another experiment. Takeuchi–Kachi and `Poirier1968Austenite` are Model II comparators reusing earlier gas evidence. `ChipmanBrush1968` is a separate alloyed-austenite lead; trace its binary standard and any reuse of Smith or other gas data before counting points. Darken's alpha-function [16] supplies a Model IV transformation, not a measured activity. |
| [17–21], [23–28] | Site-exclusion and statistical model sources only for this comparison: Kaufman–Radcliffe–Cohen, Speiser–Spretnak, Scheil (1951, not Scheil et al. 1961), Temkin–Shvarzman, Zupp–Stevenson, Kirkaldy–Purdy (explicit Smith 1000 °C reuse), Moon, Lacher, Aaronson–Domian–Pound, McLellan et al. and Sprague–McLellan. The 1969 Model XI/XII curves reuse Table II; use these references to compare assumptions, not to supply more observations. |

See the [C–Fe checklist](future-sources/C-Fe.md#fcc-activities-and-solid-boundaries)
and [C reference checklist](future-sources/C.md#open) for remaining
primary and secondary leads. No existing record, flag, selected
assessment input or installed database was changed; no fit was run.
