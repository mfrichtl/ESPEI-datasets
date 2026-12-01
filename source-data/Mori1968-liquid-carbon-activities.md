# Mori–Fujimura–Okajima–Yamauchi (1968): carbon activity in liquid Fe alloys

The [Japanese edition](https://doi.org/10.2355/tetsutohagane1955.54.4_321),
*Tetsu-to-Hagané* **54**(4), 321–329, is `MoriFujimuraOkajimaYamauchi1968LiquidCarbon`.
The [Kyoto edition](https://hdl.handle.net/2433/280738),
*Memoirs of the Faculty of Engineering, Kyoto University* **30**(3),
**327–344**, is `MoriFujimuraOkajimaYamauchi1968Kyoto`. The Kyoto issue
contents and printed pages resolve the earlier 363–372 lead. Inspected
PDF SHA-256 hashes:

| Edition | SHA-256 |
| --- | --- |
| [Japanese PDF](https://www.jstage.jst.go.jp/article/tetsutohagane1955/54/4/54_4_321/_pdf/-char/en) | `fffde6905903c221324d54f9a8af54ed33346d5b8736e587fe1f224a65b11854` |
| [Kyoto PDF](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/e6b95a0c-38cf-47dc-8ad4-9b207069b51f/content) | `ef925265fb2e6b6d3bff229b3e6fa8d7ef249fe09984029d6522bab2d7ea6e1d` |

## Measured heats and reference

The [binary transcription](Mori1968-binary-gas-equilibria.csv) preserves
21 numbered heats plus the literature graphite row from Japanese Table 3
(p. 324/PDF 4). Kyoto Table 1 (p. 331/PDF 5) repeats the same values and
identifies the binary controls used for the ternary regressions. Ditto
marks are expanded, and a lowered last mass-percent digit is retained as
the last decimal digit. The [ternary transcription](Mori1968-ternary-gas-equilibria.csv)
preserves all 37 numbered heats from Kyoto Tables 2–4 (pp. 337–338/PDF 11–12).
Kyoto Figs. 6–7 (p. 339/PDF 13) and Japanese Figs. 8–9
(pp. 326–327/PDF 6–7) plot the same Cr, Cu and Sn series; the symbols
show carburization, decarburization or no change. Use the paired assays
from the tables, with no digitized or inferred extra runs.

The melts were held at **1550 ± 10 °C** (nominal **1823.15 K**) under
CO–CO₂ at **1 atm** (101325 Pa), then quenched for analyses. Binary MgO
heats were held 4–5 h; binary CaO and all ternary CaO heats about 3 h
(Japanese §§2.2–2.5, pp. 322–323/PDF 2–3; Kyoto §§2–3,
pp. 328–330/PDF 2–4). No individual temperature, gas-ratio errors or
assay uncertainties are stated. The initial C column is the charge
estimate; the final assays and their printed atomic mole fractions
describe the liquid. Japanese Table 1 reports wt% in the starting iron,
not in the liquid: C 0.018, Si 0.019, Mn 0.007, P 0.007, S 0.011,
Cu 0.008, Ni 0.008, Cr 0.012, Mo 0.0006, V 0.0014, Ti 0.004,
Al 0.017 and As 0.0025. The Fe–C mother alloy was prepared from similar
iron; no full minor-element or oxygen assay is given per equilibrium
heat. Compositions therefore use the authors' nominal systems.

For \(\mathrm{C(graphite)+CO_2(g)\rightleftharpoons2CO(g)}\), use
\(q=p_{\rm CO}^2/p_{\rm CO_2}\) in atm and \(a_C=q/q_{\rm graphite}\).
Both editions give \(q_{\rm graphite}=1.6\times10^4\) atm from
Rist–Chipman [8]; this is a shared thermodynamic calibration for the
whole series, not an extra measurement. Use the printed binary
quotients, not the apparent constant \(K'=q/X_C\) or the Henry-standard
activity. The ternary assays share the nominal \(q=474\) atm of the
associated binary controls, heats 167–179 (eight rows); the reported
approximate \(p_{\rm CO_2}/p_{\rm CO}=0.0021\) at 1 atm independently
implies 475 atm to the precision of the ratio. The resulting common
nominal \(a_C=0.029625\) retains calculation digits and has no per-run
precision implied. The authors' three \(a_C\) estimates (0.0293, 0.0299,
0.0296) are regressions from these same measurements and the empirical
binary activity equation. The alternate (0.0270, 0.0276, 0.0273) values
use Rist–Chipman's Eq. (15). Neither set is a separate gas measurement.

The activity reference is pure graphite at the same \(T,P\):
\(\mu_C^{\rm liquid}-G_m^{\rm graphite}=RT\ln a_C\) (J/mol C).
The [binary unary-reference workflow](Smith1946-carbon-activities.md#fcc-reduction-of-tables-ii-and-iii)
evaluates graphite separately from the alloy; use `GRAPHITE_A9` when
mapping to LC-steels. Stock ESPEI 0.9.1 passes the alloy components to
the graphite calculation; this returned `NaN` even in an illustrative
binary, and also in a ternary with the second solute set to zero.
The 20 eligible binary rows are enabled for explicit unary-reference
workflows, consistent with existing binary activity records. The
ternary records follow the [existing ternary compatibility convention](Lobo1976-ferrite-C-Fe-Mo.md#reference-and-compatibility)
and are disabled for stock loading.

## Disposition and overlap

| System | Dataset | Disposition |
| --- | --- | --- |
| C–Fe | [Table 3](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1823.15K-Mori1968-table-3.json) | 20 enabled gas-equilibrated assays, \(X_C=0.0123\)–0.0433. Retain repeat assays by heat number; gas setpoints are shared. |
| C–Fe | [Heat 3](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1823.15K-Mori1968-table-3-held.json) | Disabled: both editions print 0.565 wt% C (\(X_C\approx0.02574\)), \(X_C=0.0275\), \(q=285\) atm, and \(\log_{10}K'=3.972\). The printed \(q,X_C\) instead give 4.016; Fig. 3 repeats the low apparent constant. No original assay or gas sheet resolves the conflict. |
| C–Cr–Fe | [Kyoto Table 2](../datasets/3-ternary/C-Cr-Fe/activity/LIQUID/C-CR-FE-ACR_C-LIQUID-1823.15K-Mori1968-Kyoto-table-2.json) | 11 assays, disabled for stock ESPEI. |
| C–Cu–Fe | [Kyoto Table 3](../datasets/3-ternary/C-Cu-Fe/activity/LIQUID/C-CU-FE-ACR_C-LIQUID-1823.15K-Mori1968-Kyoto-table-3.json) | 16 assays, disabled for stock ESPEI; separate from the 1960 graphite-saturated Cu melts. |
| C–Fe–Sn | [Kyoto Table 4](../datasets/3-ternary/C-Fe-Sn/activity/LIQUID/C-FE-SN-ACR_C-LIQUID-1823.15K-Mori1968-Kyoto-table-4.json) | Nine internally consistent assays, disabled for stock ESPEI. |
| C–Fe–Sn | [Heat 184](../datasets/3-ternary/C-Fe-Sn/activity/LIQUID/C-FE-SN-ACR_C-LIQUID-1823.15K-Mori1968-Kyoto-table-4-held.json) | Disabled independently: 0.59 wt% C and 3.83 wt% Sn imply \(X_{\rm Sn}\approx0.01800\), outside the rounding interval of the printed 0.0184. Neither plot resolves the discrepancy. |

Nine binary controls already appear in [Mori–Fujimura–Noda (1967)](https://hdl.handle.net/2433/280696),
pp. 277–279/PDF 7–9: heats 7, 8, 36 (Table 2 alongside Ni), 72 and 78
(Table 3 alongside Mo; gas setpoint also used for V), and 119, 122, 136
and 139 (Table 5 alongside Co; setpoint also used for W). Keep them
once under the binary dataset; heat 122's charge estimate is 0.727 wt%
in 1967 and 0.730 wt% in 1968; the final assay is unchanged. The distinct
alloyed heats are tracked under their own systems for that paper.

The unnumbered **5.31 wt% C / \(X_C=0.207\)** row explicitly cites
[Mori–Fujimura–Kanoshima (1963)](https://hdl.handle.net/2433/280551) [7],
which reports a **5.29 wt%** determination at 1550 °C corrected to
**5.31 wt%** for its own Si/S-bearing feed (§4.1, p. 87/PDF 5).
[Mori–Aketa–Ono–Sugita (1960)](Mori1960-graphite-saturation.md#binary-reference-and-feed)
[25] measured **5.28 wt%** on different feed and corrected it to the
same 5.31 wt% value. The 1968 paper only reuses a saturation value; the
1963 primary series, including its distinct lower-temperature runs,
requires its own full audit. It is not the 1960 measurement adopted by
Ueda. The 1968 Cu saturation comparison **+4.77** does reuse Mori
et al. (1960), separately from the unsaturated 1968 Cu heats.

The binary \(\log_{10}\gamma_C=2.33(2X_C-X_C^2)-0.181\)
is the authors' regression and graphite saturation normalization. The
high-C extension in Figs. 4–7 (Kyoto Figs. 2–5) is derived; except for
the borrowed saturation row the binary assays stop at \(X_C=0.0433\).
Ternary slopes of \(\log_{10}X_C\) at fixed activity are \(+1.28,-1.57,-3.20\)
for Cr, Cu, Sn, respectively (Eqs. 25–27). With the binary derivative
these give dimensionless \((\partial\ln\gamma_C/\partial X_X)_{X_C}\)
as \(X_X\to0\) at \(X_C\approx0.032\): **−3.9, +4.8, +9.8**.
The [comparison transcription](Mori1968-interaction-comparisons.csv)
preserves Japanese Table 4 (p. 327/PDF 7) and Kyoto Table 5
(p. 341/PDF 15). Those rows and the saturation-anchored model curves
(Japanese Fig. 10 / Kyoto Fig. 8) add no independent assays. The
starred Sn estimate differs by edition (+9.7 / +9.4), and the Kyoto
medium rows carry a misleading [20] despite being labeled “this work.”
The comparison table gives only a group temperature range for the
unstarred saturation entries. No assessment uses these comparisons.

## Citations and open sources

| Citation | Scope and overlap |
| --- | --- |
| [1] | `MoriFujimuraNoda1967LiquidCarbon`; same apparatus and nine binary heats identified above; the separately reported Co, Mo, Ni, V and W runs are primary leads. The Japanese bibliography also cites the 1966 *Suiyō Kaishi* **16**, 95–100 version; verify coverage before pooling. |
| [2], [8], [18] | JSPS Committee 19 (1960) recommended reactions supplied starting estimates, not the graphite constant used in these records. `RistChipman1956FrenchLiquidFeC` supplies the graphite quotient and a secondary binary curve that partly reuses `Richardson1953` [10]. Richardson's separate 1953 review (JISI **175**, 33–51) supplied the graphite quotient class used to recalculate `MarshallChipman1942` [9] in Fig. 4, not these heats. |
| [3–6] | Thermometry reference in the Japanese edition, JIS G-1211 carbon assay in Kyoto, and JIS G-1217/1219/1226 Cr/Cu/Sn assays in both. No new thermodynamic observations. |
| [7], [25] | `MoriFujimuraKanoshima1963GraphiteSolubility` for the binary saturation row and Al/S/V plus [Al–C–Fe–S](future-sources/Al-C-Fe-S.md) leads; `MoriAketaOnoSugita1960GraphiteSaturation` for earlier Cu saturation. |
| [9], [11–15], [21–22] | `MarshallChipman1942`, Ban-ya–Matoba (1961), [Feldmann (1963)](https://doi.org/10.1002/srin.196303415), Sanbongi–Ohtani (1953), `TurkdoganLeakeMasson1956LiquidFeC`, Syu–Polyakov–Samarin (1959), Turkdogan–Davis–Leake–Stevens (1955), and Chipman (1955). Figures or equations in Mori are secondary comparisons. The Kyoto text gives JISI **181**, 123–128 for [21]. |
| [16–17], [19], [29–31] | `YagiOno1963LiquidFeC` and Shvartsman–Tomilin (1967) are binary model comparisons. Schenck–Frohberg (1965) provides a saturation-trend compilation, not the gas heats; use pp. 95–101 from the Kyoto bibliography. Wada–Saito (1961) and Hildebrand–Scott (1950; final misnumbered [20] in Japan) are theory sources. Kyoto [31] adds the Schenck–Steinmetz (1968) interaction-parameter compilation. |
| [20], [23–24], [26–28] | Fuwa–Chipman (1959), 708–716 in the Japanese bibliography (Kyoto prints 608–716); distinguish dilute observations from the fit. Sanbongi–Ohtani–Toita (1956), pp. 97–106 per Kyoto (87–106 in Japan); no primary scan verified. `BanyaMatoba1958GraphiteSaturation` has Si, Cr and Mn plus oxygen scope. Koros–Chipman (1956) is a Cu saturation lead. Committee report 19-5430 appears as 1959 in Kyoto, 1954 in Japan; compare with the 1960 printed abstract. Mori–Yamada (1962) is a Sn saturation lead. |

See the [binary](future-sources/C-Fe.md#high-temperature-and-invariant-checks),
[Cr](future-sources/C-Cr-Fe.md), [Cu](future-sources/C-Cu-Fe.md),
[Sn](future-sources/C-Fe-Sn.md) and [gas calibration](future-sources/C-O.md)
checklists. No assessed input selection, fit or database was changed.

## Validation

Checked raw order and heat IDs, the reference and phase conditions, and
the encoded composition pairs and gas reductions. Tested mass-to-mole
consistency across printed rounding intervals using Fe by balance and
atomic masses C 12.011, Fe 55.845, Cr 51.9961, Cu 63.546 and Sn 118.710
g/mol. Only heats 3 and 184 failed those checks. Checked both ESPEI
load modes (one enabled record, six including disabled) and the full
dataset tree.
