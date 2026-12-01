# Okamoto et al. (1983): carbon partition between austenite and liquid

Taira Okamoto, Zen-ichiro Morita, Akio Kagawa and Toshihiro Tanaka,
“Partition of Carbon between Solid and Liquid in Fe-C Binary System,”
*Transactions of the Iron and Steel Institute of Japan* **23**(3), 266–271,
[DOI](https://doi.org/10.2355/isijinternational1966.23.266) ·
[PDF](https://www.jstage.jst.go.jp/article/isijinternational1966/23/3/23_3_266/_pdf/-char/en).
Supplied PDF SHA-256:
`36b82427a10478a87ebde9026d2632162e72a78f07bfc04eaea8e6753c495f6f`.
The [Japanese original](https://doi.org/10.2355/tetsutohagane1955.68.2_244)
in *Tetsu-to-Hagané* **68**(2), 244–250 (1982; inspected PDF SHA-256
`443ada9a7b9872e8d478c3ec93f0b50702c61d45a502a68339fa18baecd480f2`)
reports the same runs. It confirms the measured means are in **Fig. 5**
(p. 247, PDF p. 4), resolves the English §III.1 “Fig. 1” misreference,
and preserves Mn qualifiers lost in the English Table 1.

## Measured tie lines

Fig. 5, p. 268 (PDF p. 3), shows ten open circles on the two experimental
branches. Pair them by row with the five Table 1 holding temperatures
(p. 267, PDF p. 2; also labels in Photo 1 and Fig. 4). The plot is not used
to measure temperature. Table 1 carbon is a **bulk assay** and is not used
as either phase endpoint.

| Specimen | T (°C) | Bulk C (wt%) | FCC C (wt%) [bar ends] | Liquid C (wt%) [bar ends] |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1173 | 3.81 | 1.80 [1.71, 1.89] | 4.07 [3.94, 4.22] |
| 2 | 1248 | 3.30 | 1.55 [1.40, 1.69] | 3.43 [3.22, 3.65] |
| 3 | 1323 | 2.57 | 1.26 [1.12, 1.41] | 2.74 [2.53, 2.96] |
| 4 | 1359 | 2.41 | 1.11 [1.01, 1.20] | 2.44 [2.33, 2.54] |
| 5 | 1399 | 1.79 | 0.75 [0.58, 0.94] | 1.96 [1.88, 2.03] |

[Raw Fig. 5 coordinates](Okamoto1983-fig-5.csv) are in pixels from the
upper left of the `1660×1170` crop at `(2800, 2050)` of the PDF's
native `4677×6874` embedded page-3 raster. Circle centers were taken from
the interior of the open symbols and the cap midlines picked separately.
At about y = 1050 the bottom 0–4 wt% ticks are at x = 38.5, 376.5, 718.5,
1059.5 and 1401.0; the straight-line calibration gives x = 37.2 at zero
and 340.8 pixels/wt%. The frame shifts right by about 0.0046 px per
vertical pixel, so \(C_{\mathrm{wt\%}} =
[x-0.0046(y-1050)-37.2]/340.8\) before rounding to 0.01 wt%. The left-axis
1400 and 1150 °C ticks are near y = 143 and 985 and confirm the pairing.
The Japanese plot corroborates the picks. Neither edition defines the
horizontal bar statistic or an uncertainty in temperature; the bars
are recorded as drawn, without interpreting them as standard deviations.

The [enabled ZPF record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Okamoto1983-fig-5.json)
uses nominal binary atomic mole fraction:
\(x_C=(w/12.011)/[(w/12.011)+(100-w)/55.845]\), where \(w\) is the
digitized phase wt% C and the molar masses are in g/mol. No impurity
correction or renormalization using bulk assays is possible. Temperature
is the reported °C + 273.15 (scale unspecified); pressure was unreported
under purified Ar and is encoded nominally as 101325 Pa.

## Measurement limits and sample chemistry

- The authors held 7 g samples in alumina under purified Ar and dropped
  them into oil. The Fe–3.8 wt% C hold-time test at 1173 °C (Fig. 2,
  §II.3) was used to select 60 min. The eleven [digitized Fig. 2 points](Okamoto1983-fig-2.csv)
  retain the repeated 35, 45 and 60 min times. Coordinates are in the
  `1610×855` crop at `(490, 3245)` of the native page-2 raster. The
  time axis uses x = 47 and 1410 for 0 and 180 min (rounded to
  nearest minute); the vertical calibration uses y = 786 and 181
  at the left for 0 and 2 wt%, with about 3 px of downward tilt
  across 1515 px. The centers are rounded to 0.01 wt%; the upper
  60 min symbol overlaps the lower one and its center is read from
  the exposed arc. The [disabled archive](../datasets/2-binary/C-Fe/evaluated/C-FE-FCC_CENTER_C_WT_PCT-Okamoto1983-fig-2.json)
  is a hold-time check with no equilibrium residual; there are no
  specimen IDs establishing whether it shares runs with Fig. 5.
- FCC compositions were taken from the flat centers of the original
  solid grains, not from enriched interfaces. The liquid estimate is
  an average over the former liquid region scanned over two to three
  grain diameters, not an in-situ liquid assay. The EPMA intensity
  calibration (Fig. 3) uses electrolytic Fe, 0.69 wt% C steel and
  4.24 wt% C cast iron. Fig. 4 shows disturbance from quench dendrites;
  the Japanese §2.5 notes specimens 1 and 5 lack clear dendrites in
  the former liquid and have relatively uniform profiles there.
- The one-dimensional calculation (§III.2, Figs. 6–8) uses
  diffusivity from a 0.6 wt% C alloy, an assumed solidification
  endpoint 100 °C below the eutectic, and dendrite-spacing-derived
  cooling rates (extrapolated for specimens 1 and 5). The predicted
  penetration is under 100 µm even at the highest hold temperature,
  compared to about 300 µm grain diameters there and 100–200 µm at
  lower temperatures. A preliminary 0.35 s fall and ~15 °C drop
  made little difference in their calculation. This supports use of
  the grain-center carbon; it does not quantify liquid redistribution.
  The bulk/phase central values imply FCC mass fractions of about
  11.5, 6.9, 11.5, 2.3 and 14.0% by a binary lever rule. The authors'
  5–10% range was a target; the range implied by the composition
  bars overlaps that target for each specimen. This is a consistency
  check, not a phase-fraction measurement. No fraction is imposed and
  no endpoints are adjusted.
- The [Table 1 transcription](Okamoto1983-table-1.csv) preserves bulk
  Si (0.065–0.164 wt%), Al (0.025–0.164 wt%), and Mn, P and S.
  The original p. 245 (PDF p. 2) has **<0.005 wt% Mn** for 1, 2,
  3 and 5, where the English edition prints 0.005. Neither edition
  measures the impurities separately in FCC and liquid or resolves
  their effect. The five author-assigned two-phase specimens provide
  usable nominal-binary carbon endpoints, with these qualifications.
  See the [multicomponent checklist](future-sources/Al-C-Fe-Mn-P-S-Si.md).
  There are no independently resolved ternary observations, pure-Fe
  equilibria, or graphite/cementite tie lines in the paper.

## Comparisons and citation audit

Fig. 5's smooth experimental lines are fits through the same open
symbols, and the extrapolated eutectic is not an arrest. The long-dash
solidus was calculated from the experimental liquidus with
\(x_C^{\rm FCC}/x_C^{\rm liq}=\gamma_C^{\rm liq}/\gamma_C^{\rm FCC}\)
(Eq. 12) using graphite-relative activity coefficient functions from
Ueda (Eq. 13) and Ban-ya (Eq. 14). It shares the liquid measurements
and the external thermodynamic inputs. Figs. 9–10 are literature
comparisons at 1200, 1300 and 1400 °C. None of these curves was encoded
as another observation.

| Ref. | Source and role |
| --- | --- |
| [1] | `BuckleyHumeRothery1960`: replotted liquidus. Use the [primary Table I arrests](Buckley1960-liquidus.md) for measurements; they are different experiments from the EPMA series. |
| [2] | `Benz1961`: replotted solidus. Its [Table IV cell assays](Benz1961-austenite-solidus.md#table-iv-diffusion-couples) are independent of the EPMA series; the drawing is not another set of cells. |
| [3] | Both editions print Adcock, *JISI* **135**, p. 720. The [bibliographic match](https://doi.org/10.1007/BF02665767) for the 1937 Fe–C diagram is `Adcock1937`, pp. 281–292. The exact curve and page are unresolved; no replot values were extracted. |
| [4] | `HondaEndo1927MagneticSolidus`: magnetic solidus comparator, *Sci. Rep. Tohoku Imp. Univ.* **16**, 235–244. Verify original specimens and possible overlap with the authors' other 1927 accounts. |
| [5] | `KalinovichKovenskiiSmolin1971Austenite`: source of the diffusivity assumption; the translated edition confirms original issue 9, pp. 116–118. Verify original diffusivity units and scope before reuse. |
| [6] | T. Okamoto and H. Matsumoto, 39th International Foundry Congress, Philadelphia, May 1972: Eq. (6) dendrite spacing/cooling-rate calibration. The title, paper number and original calibration have not been verified. |
| [7] | `UedaFujimuraMori1975LiquidFeC`: both editions cite vol. 61, p. 42, but the [publisher entry](https://doi.org/10.2355/tetsutohagane1955.61.14_2962) is pp. 2962–2971. Primary Fe effusion at 1550 and 1630 °C; carbon activity is a Gibbs–Duhem reduction. Its use at 1173–1399 °C is an extrapolation relative to those runs. |
| [8–10] | `Chipman1970LiquidFeC` derives part of its low-temperature liquid assessment from austenite and coexistence. `RistChipman1956FrenchLiquidFeC` combines own gas runs and a Richardson–Dennis reanalysis; compare with the 1956 report before counting rows. `SchenckSteinmetzGloz1971FeC` covers the carbon-rich liquid; check original evidence and overlap rather than assigning independent points to the Fig. 9 curve. |
| [11–13] | `Banya1970` supplies the FCC activity function in Eq. (14). The [primary record audit](Banya1970-austenite.md) distinguishes gas observations and evaluations, including use of the Benz solidus. `Chipman1967AusteniteCementite` and `Poirier1968Austenite` are FCC model comparators; trace shared earlier gas data before quantitative use. |

## Validation

Both JSON records passed ESPEI validation and the enabled-only and
include-disabled loads. The checks reproduced the digitization from the
archived coordinates, back-converted the ZPF endpoints to the source wt%,
checked the hold-time and specimen order, and resolved the BibTeX keys.
`espei --check-datasets datasets` passed. See the
[C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for open primary sources. No assessment was fitted or reselected.
