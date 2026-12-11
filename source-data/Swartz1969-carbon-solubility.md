# Swartz (1969): carbon in α- and δ-ferrite and the cementite solvus

`Swartz1969`, *Transactions of the Metallurgical Society of AIME* **245**(5),
1083–1092, May 1969. The [OneMine catalog](https://www.onemine.org/documents/part-v-may-1969-papers-the-solubility-of-graphite-and-cementite-in-alpha-delta-iron)
gives 1970; the supplied scan's printed issue gives May 1969 and the references
continue onto p. 1092. SHA-256:
`0ac38d80847ba9f7eb16d9625ff23d535f89bcf2909864e14aa5829183f15ace`.

## Source records and eligibility

| Primary locator | Disposition |
| --- | --- |
| [Table I](Swartz1969-table-I.csv), p. 1084 (PDF p. 2) | Feed analyses for Ferrovac E (I), five-nines iron (II), and the 0.06 wt% C external cementite donor (III). Impurity entries are atom ppm, with blanks and reporting limits retained. The paper gives no paired post-treatment oxygen, nitrogen or other alloying-element assays. It supplies no independent multicomponent equilibrium data. |
| [Tables II](Swartz1969-table-II.csv) and [III](Swartz1969-table-III.csv), pp. 1086–1087 (PDF pp. 4–5) | 41 treatments; 40 printed gas activities and 17 bulk combustion assays archived separately as disabled custom outputs. The joined peak and treatment tables yield 85 enabled α and nine enabled δ specimen-level `ACR_C` rows. Four additional α rows use eligible Table II combustion assays. Six Snoek-based rows are held. |
| [Fig. 11](Swartz1969-fig-11.csv), p. 1090 (PDF p. 8) | Two enabled external-cementite ferrite endpoints, at the protocol temperatures 550 and 500 °C. Four identifiable internal-precipitate averages archived disabled because their strain state does not establish a stress-free solvus. |
| [Table IV](Swartz1969-table-IV.csv), p. 1090 (PDF p. 8), and Summary, p. 1091 (PDF p. 9) | 44 smoothed/calculated values and four reported self-stressed comparison values archived disabled. The caption says Table IV comes from the lines in Fig. 11; the “Direct Measurements” column heading does not make its grid independent experimental states. |
| Figs. 9–10, pp. 1088–1089 (PDF pp. 6–7) | Three reported gas-activity estimates for ferrite coexisting with cementite, archived disabled: \(1.8\pm0.1\) and \(1.9\pm0.1\) at 589 °C, and \(4.9\pm0.4\) at 481 °C. These reductions share the gas/solid and peak evidence and do not supply an independently assayed phase composition. |

## Activity reduction

The furnace was open to the atmosphere through a long gas outlet. Reported
activities use the authors' measured feed rates, atmospheric pressure and the
equilibrium constants of [Wagman et al.](Wagman1945-smith-graphite-calibration.md).
The paper's gas partial pressures are in atm. Store nominal 101325 Pa for the
alloy and pure graphite at the same \(T\); no run-resolved absolute pressure
or pressure correction is implied.

Using numeric pressures on the 1-atm standard, the source has
\(K_1=p_{\rm CO}p_{\rm H_2O}/(p_{\rm CO_2}p_{\rm H_2})\) for the water-gas
reaction, \(K_2=p_{\rm CO}^2/p_{\rm CO_2}\) at graphite equilibrium, and
\(K_3=p_{\rm CH_4}/p_{\rm H_2}^2\) at graphite equilibrium. For the CO₂/H₂
inlet, solve \(r=R(1+R)/(K_1^{-1}+R)\), where \(r\) is the inlet ratio
CO₂/H₂ and \(R=p_{\rm CO_2}/p_{\rm CO}\) after water-gas equilibration.
Then \(a_C=P_R/[K_2(2R+R^2+K_1^{-1})]\), where \(P_R\) is the total
reactive-gas pressure excluding argon. The direct CO/CO₂ and CH₄/H₂
reductions are \(p_{\rm CO}^2/(K_2p_{\rm CO_2})\) and
\(p_{\rm CH_4}/(K_3p_{\rm H_2}^2)\), respectively (p. 1085, Eqs. 2–10).
Use the published \(10^3 a_C\) divided by 1000. The exact high-temperature
extension of the equilibrium constants was not recovered; do not recreate
it by extrapolating the archived Wagman table beyond 1500 K.

Convert \(T=t_{\rm ^\circ C}+273.15\). For Eq. (1), multiplying the displayed
\(10^4 Q^{-1}\) by the printed specimen \(k\) in wt% directly gives wt ppm
of dissolved carbon. Raised final digits marked with `^` are read as the
last decimal digit; there are no corresponding footnotes. Set
\(w_C=\mathrm{ppm}/10^6\), then
\(x_C=(w_C/12.011)/(w_C/12.011+(1-w_C)/55.845)\), in mol C/mol atoms.
Use a phase-constrained `BCC_A2` calculation, including for graphite-
supersaturated measurements below the reported cementite boundary. The
records use the repository's `GRAPHITE` reference label. With the detached
LC-steels XML, use the existing Fe–C activity adapter to resolve this
as unary `GRAPHITE_A9`; native ESPEI's binary-composition reference
workspace returns `NaN` even after resolving the phase name. One file per
treatment retains a common gas activity across the specimen readings and
a scalar reference temperature.

The peak scale is shared: Swartz used 0.019 wt% graphite saturation at
1000 K from his combustion assays and prior data, including Smith, together
with the common slope in Figs. 6–7. Cross-source agreement with Smith is
therefore not an independent absolute-composition check. Eq. (12),
\(\ln a_C(0.01\,\mathrm{wt\%\ C})=24000/(RT)-12.72\), with \(R\) in
cal/(mol K), is an empirical regression with a reported solution-enthalpy
spread of ±0.5 kcal/mol C, not a separate `ACR_C` series or a direct
`VBBS` value. The paper gives no independent row uncertainty, covariance,
or fit weights. The gas/temperature control estimates on p. 1084 are
apparatus specifications. For an assessment, group by treatment and retain
specimen and calibration correlations; the shared gas activity is not
replicated merely because several specimens were assayed.

- **Held:** treatment 3 was excluded by Swartz because the water-gas reaction
  was uncatalyzed. The text assigns the ~130 wt ppm preparation for the
  Fig. 10 aging experiments to treatment 37, but Tables II–III imply a
  much lower carbon loading for 37. Keep the printed pairing disabled
  without moving the preparation label to another treatment. The possible
  low battery on treatments 15–21 was left uncorrected by the author.
- **Combustion:** 10 (ascending branch in Fig. 9), 17 (643 °C point in
  Fig. 9), 32 and 41 are separate α assays for nominally dissolved carbon.
  The 589 °C assays 12, 13 and 18 touch or exceed the cementite break and
  remain bulk observations only; assays 14, 21 and 30 share conditions
  with the selected Snoek rows. The two 802 °C rods of treatment 35 have no
  printed gas activity; 45 wt ppm in the text is an expectation from
  Eq. (12), not an assay. Treatment 31 has a gas activity but no solid assay.

### The δ treatments

| Treatment | \(t\) (°C) | Published \(a_C\) | Dissolved C by Snoek (wt ppm, range) | Bulk combustion C (wt ppm) |
| --- | ---: | ---: | ---: | ---: |
| 19 | 1428 | 0.000634 | — | 40.5 |
| 23 | 1435 | 0.001017 | — | 78 |
| 24 | 1433 | 0.000369 | 6.90–8.48 (4 specimens) | 18.5 |
| 27 | 1415 | 0.000969 | 19.21–21.43 (3 specimens) | 52 |
| 34 | 1422 | 0.001010 | 32.83–34.17 (2 specimens) | 57 |

The δ-carburized rods for Snoek analysis were water quenched, chemically
reduced, swaged, plated, and recrystallized in the α field before peak
measurement. The tabulated peaks give an indirect dissolved-carbon
estimate indexed to the δ equilibration, using the author's specimen
calibration. The paper does not give a rod-by-rod crosswalk to the
destructive combustion assays. Treatment 35 gives 68 wt ppm for the
previously δ-treated rod and 46 wt ppm for a fresh α-only rod, which
supports the author's interpretation that δ treatment retained a separate
trapped-carbon contribution. Do not subtract a universal 23–24 wt ppm
from the other bulk values. The three δ activities span 18 °C and end
61 °C below Buckley–Hume-Rothery's evaluated 1494 °C peritectic. They
provide useful high-temperature leverage with the α data, with no
independent estimate of a slope within δ or of the three-phase invariant.

## Cementite solvus

The external-buffer experiments used specimens 5, 9, 11 and 12 and iron III
milling chips (one week at 500 °C, two days at 550 °C; p. 1084).
The capsules were sealed with 250 torr H₂, with pressure at equilibration
temperature unreported; the JSON pressure is a nominal index. The stored
φ pair is `BCC_A2`–`CEMENTITE_D011` with graphite suppressed. The cementite
endpoint stays `null`. Iron III's Table I impurities and the unknown
equilibrated chip composition limit the interpretation as strictly binary.

Fig. 11 marker centers were picked manually from PDF p. 8 rendered at
300 dpi (`pdftoppm -gray -png -x 180 -y 1160 -W 1120 -H 1060`).
For the crop coordinates in the CSV, use \(1000/T=1+(x-160)0.5/(982-160)\)
and \(\log_{10}(\mathrm{wt\ ppm})=1+(699-y)/(699-330)\), calibrated to
the 1.0/1.5 and 10/100 labeled ticks. Carbon is reported to two significant
digits. The filled markers agree in \(T\) within the reading precision with
the two printed external-aging temperatures, which are used in the JSON.
The four open internal triangles are stored at the graph temperatures to
the nearest kelvin; the hottest unambiguous one reads about 634 °C, whereas
the summary reports an upper limit of 625 °C. Preserve that discrepancy.
Omit ambiguous overlaps, square markers already represented by the
Figs. 9–10 reductions, and the old 1967 diamonds and circles. The
external-series choices retain the two reported aging conditions; they
are estimates from plotted averages, not individual raw assay readings.

## Citation and overlap audit

- **[1–4]** `Swartz1967`, `Smith1946`, `DarkenGurry1953`, and Swartz's
  unpublished 1968 lab study. Table IV's previous-B column and Fig. 11
  A/B markers re-reduce the 1967 experiments using different \(k\);
  [the 1967 source records](C-Fe-cementite.md#swartz-1967-table-iv)
  remain separate. The unpublished source links specimens 14 and 16 to
  prior specimens 2 and 1. Smith (1962) is a further comparator in Fig. 8.
- **[5–10]** Levy [5], Wagenblast–Swartz [8], Jones [9] and Swartz [10]
  describe the flowmeter and internal-friction apparatus; they do not
  establish additional equilibria here. `Wagman1945` [6] and
  `DarkenGurry1945` [7] give the gas-reference and water-gas treatment;
  see the [C–O checklist](future-sources/C-O.md#open). The reaction
  gases and feed assays do not determine dissolved oxygen or nitrogen.
- **[11–12]** `RistChipman1958LiquidFeC` and `Hansen1958`: the high-
  temperature diamond in Fig. 8 comes from a liquid gas equilibrium
  combined with the evaluated phase diagram. It is a calculated
  comparison; the primary diamond inputs are not supplied in this paper.
- **[13–22]** `Browning1950` [13] is a comparison with a separate
  cementite formation experiment; the figures reproduce or reduce
  `DarkenGurry1953` [14], Hultgren–Orr–Kelley (1965) [15], McLellan
  (1965) [16], `Chipman1967AusteniteCementite` [17],
  `Orr_1967_thermody_functio_iron` [18], `Dijkstra1949` [19],
  `Smith1946` [20], `DarkenGurry1951` [21], and `Lindstrand1955` [22].
  The carbon-vapor reference [15] and Fe–N comparison [14] are tracked
  in the [C](future-sources/C.md#open) and [Fe–N](future-sources/Fe-N.md)
  source lists. Fig. 12's formation energies from Eq. (13) and the
  Fig. 13–14 curves are dependent reductions, not new formation or
  phase-boundary observations.

See [the C–Fe checklist](future-sources/C-Fe.md#ferrite-and-gas-reference-checks)
for remaining calibration and α/δ source leads.

## Validation

`python3 source-data/generate_swartz1969.py datasets --check` reproduces
the 45 JSON files. `espei --check-datasets datasets` passes, and the
loaders return 33 files by default and all 45 when disabled data are
requested. The nine δ concentrations and activities were independently
recomputed. With the unchanged detached `joint-011-pressure` XML, the
existing unary graphite-reference adapter gives finite targets and BCC
residuals for all 98 enabled activity rows, and the ESPEI ZPF workflow
evaluates both external-cementite states. This verifies observable and
phase/reference handling. No optimization was performed.
