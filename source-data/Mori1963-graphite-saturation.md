# Mori, Fujimura and Kanoshima (1963): graphite saturation in liquid Fe alloys

*Memoirs of the Faculty of Engineering, Kyoto University* **25**(1),
83–105. [Kyoto repository](https://hdl.handle.net/2433/280551);
`MoriFujimuraKanoshima1963GraphiteSolubility`. The supplied 23-page scan
matches the repository PDF (SHA-256
`311d11ed2a6dd4b864f418bc0ea991402155daa2e16b5066f6388cdc3237ea40`).

## Measurement and reference basis

The authors melted and stirred the alloys under dry Ar in high-purity
graphite crucibles. They measured temperature with an immersed Pt–PtRh
thermocouple calibrated by the wire method. The stated temperature
deviation is ±5 to 10 °C (§2.3.1); use the reported ±10 °C for the
series, not as an assay uncertainty. The reported temperatures are
1350, 1450 and 1550 °C (1623.15, 1723.15 and 1823.15 K).
Equilibration pressure is unreported; encode nominal 101325 Pa. The
vacuum in §2.1 was for preparing the mother alloy. The binary melts
and time-series controls were sampled by silica suction and water
quenched; the multihole alloy experiments used whole-crucible water
quenching, followed by assays (§§2.3.2–3). The assays use combustion
gravimetry for C, oxine gravimetry for Al, combustion volumetry for S
and perchloric-acid oxidation for V. Individual assay uncertainties
are unreported.

The equilibrium is liquid–graphite, i.e. unit activity relative to
pure graphite at the same \(T,P\). Encode the assayed liquid endpoint
as `ZPF`; the graphite endpoint was not assayed and is left `null`.
The concentrations are total liquid mole fractions with Fe as balance
on the authors' impurity-corrected nominal system basis, not
interstitial site fractions. No activity record is inferred from
these same saturation measurements.

## Binary reference and feed

| Temperature (°C) | Assayed wt% C reported in §4.1 | Corrected wt% C | Printed corrected \(X_C\) |
| ---: | ---: | ---: | ---: |
| 1350 | — | 4.80 | 0.1899 |
| 1450 | — | 5.03 | 0.1976 |
| 1550 | 5.29 | 5.31 | 0.2068 |

The authors state that the C values in §4.1 and the later results
were corrected for Si and S in the mother alloy. The +0.02 wt% C net
correction is explicit at 1550 °C; neither the separate Si and S
contributions, a correction expression, nor the uncorrected
lower-temperature saturation assays are given. The source does not
give matched final Si assays, so the feed percentages are not
liquid-phase endpoints and are not applied again. Table 1 (p. 84 /
PDF p. 2) gives one example mother-alloy assay in wt%:
C ~4.35, Si 0.022, Mn 0.017, P 0.005, S 0.010, Cu 0.016, Ni 0.03,
Cr 0.0013, total Al 0.002, H 0.0002, O 0.0055, N 0.0012. Other feeds
were described as similar except for C. Al and V metal were 99.99 and
99.7% pure, respectively. §2.3.1 (p. 85 / PDF p. 3) reports separate
central-hole checks of 4.78/4.80, 5.01/5.04 and 5.25/5.24 wt% C at
1350, 1450 and 1550 °C. These check holding temperature; unknown
run linkage and the unreported correction on those specific assays
preclude counting them as more equilibrium determinations.

The [binary JSON](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Mori1963-sec-4-1.json)
uses the three corrected values once. `C-C`, `C-1`, `C-2` and `C-3`
in Tables 2–6 repeat those coordinates and are retained only in the
table transcription. The 1968 gas-equilibration paper borrows the
1963 **5.31 wt%** coordinate. The earlier [1960 determination](Mori1960-graphite-saturation.md#binary-reference-and-feed),
adopted by Ueda, measured **5.28 wt% C** in a different melt and
corrected it to the same displayed 5.31 wt%. Neither borrowed row
adds a measurement.

## Alloy saturation assays

The [Tables 2–7 transcription](Mori1963-graphite-tables-2-to-7.csv)
preserves all 82 rows and both printed bases. Tables and figures at
the same conditions share observations. There is no S-Al-8 entry in
Table 7. Retain the printed mole fractions where corroborated by the
mass columns. Check each nominal composition by
\(X_i=(w_i/M_i)/\sum_k(w_k/M_k)\), with \(w_{\rm Fe}=100-\sum_{i\ne
\rm Fe}w_i\) and \(M_C=12.011,\ M_{\rm Fe}=55.845,\ M_{\rm Al}=26.9815385,\
M_{\rm S}=32.06,\ M_{\rm V}=50.9415\) g/mol. Allow half a printed
digit on both composition bases. Do not replace the experimental
columns with the authors' fitted curves.

| Evidence | Enabled liquid–graphite states | Holds |
| --- | --- | --- |
| Table 2 / Fig. 7, Al at 1550 °C, hold 2.5 h | [14](../datasets/3-ternary/Al-C-Fe/zpf/AL-C-FE-ZPF-LIQUID-GRAPHITE-Mori1963-table-2.json) | [3 composition conflicts](../datasets/3-ternary/Al-C-Fe/zpf/AL-C-FE-ZPF-LIQUID-GRAPHITE-Mori1963-table-2-held.json) |
| Table 3 / Fig. 8, S at 1550 °C, hold 4 h | [15](../datasets/3-ternary/C-Fe-S/zpf/C-FE-S-ZPF-LIQUID-GRAPHITE-Mori1963-table-3.json) | [S-7-5, two layers](../datasets/3-ternary/C-Fe-S/zpf/C-FE-S-ZPF-LIQUID-GRAPHITE-Mori1963-table-3-held.json) |
| Tables 4–6 / Fig. 10, V at 1550/1450/1350 °C, hold 3 h | [15/9/12](../datasets/3-ternary/C-Fe-V/zpf/C-FE-V-ZPF-LIQUID-GRAPHITE-Mori1963-tables-4-to-6.json) | None |
| Table 7, joint Al/S at 1550 °C, hold 4.5 h | [6](../datasets/4-quaternary/Al-C-Fe-S/zpf/AL-C-FE-S-ZPF-LIQUID-GRAPHITE-Mori1963-table-7.json) | [2 composition conflicts](../datasets/4-quaternary/Al-C-Fe-S/zpf/AL-C-FE-S-ZPF-LIQUID-GRAPHITE-Mori1963-table-7-held.json) |

| Heat | Printed composition and check |
| --- | --- |
| Al-3-2 | 4.18 wt% C / 7.60 wt% Al give \(X_C\approx0.15751,\ X_{\rm Al}\approx0.12749\), vs. printed 0.160 and 0.1292. |
| Al-2-5 | 3.89 wt% C / 8.11 wt% Al give \(X_C\approx0.14720,\ X_{\rm Al}\approx0.13661\), vs. 0.148 and 0.1393. |
| Al-4-2 | 3.08 wt% C / 14.05 wt% Al give \(X_{\rm Al}\approx0.23030\), vs. 0.2315. |
| S-Al-1 | 4.78 wt% C / 0.37 wt% Al / 1.17 wt% S give \(X_{\rm S}\approx0.01717\), vs. 0.0213. |
| S-Al-6 | 4.70 wt% C / 1.50 wt% Al / 0.97 wt% S give \(X_{\rm Al}\approx0.02599\), vs. 0.0263. |
| S-7-5 | §4.4 and Fig. 9 show an S-rich upper and C-rich lower layer at 4.73 wt% C and 2.04 wt% S. Fig. 13 identifies a two-liquid range. The paper gives only one sample composition without an unambiguous layer assignment. No tie line or quantitative miscibility endpoint is encoded; the label “FeS” on the quenched photograph is not a high-temperature solid assignment. |

The other records follow the authors' single-liquid-plus-graphite
assignment. They do not establish a carbide or sulfide boundary.
The authors omitted four filled Fig. 11 points (Al-5-2, Al-0,
Al-3-2 and Al-4-5) from a regression as statistical outliers.
Only Al-3-2 is held, for its separate composition conflict. The
printed \(\log_{10}N_C\) column disagrees with \(\log_{10}(X_C)\)
for 15 Table 3 rows (including S-7-5) and four V rows (15-3-5,
15-2-4, 14-2-5, 13-1-4). It is a derived column; the corroborating
mass and mole fractions determine the encoded assays.

## Hold-time controls

The [figure CSV](Mori1963-graphite-hold-time.csv) preserves 47 plotted
assay rows from Figs. 2–6, including two marks at 30 min at 1450 °C
in Fig. 2. Read time from the printed time stations. Pick the center
of each C or solute marker; for points on a line use the circular
contour, not the line. The numbers in wt% are plot estimates, with
the last digit retained for reproducibility rather than assay
precision. The paper does not specify a correction per plotted
point. The source uses these time courses to choose the holding times.
In Fig. 5 it attributes the elevated V at 180 min to possible
insufficient agitation. The time series may share heat or plateau
evidence with Table 2 `Al-0`, Table 3 `S-0`, and Table 6 `C-V-5` and
`C-V-10` based on the plotted concentrations; no sample IDs tie
individual time stations to table rows. Keep the figure observations
as source evidence without adding equilibrium JSON rows.

The crop coordinates below are from the native 2150×3036 page
rasters extracted with `pdfimages -f 5 -l 7 -png`; coordinates are
`width×height+x+y` and the CSV pixels start at the crop's upper-left.
For each concentration axis, the two y positions at each x correspond
to the upper and lower labeled wt% ticks. Interpolate the upper and
lower tick y positions across x, then interpolate concentration
linearly in y between them. Calibrate each side of an axis break
independently.

| Fig. / printed page | Crop | Axis (upper/lower wt%) | Left \((x,y_{\rm upper},y_{\rm lower})\) | Right \((x,y_{\rm upper},y_{\rm lower})\) |
| --- | --- | --- | --- | --- |
| 2 / 87 | `760×550+1070+970` | C 5.40 / 4.50 | (115, 30, 459) | (735, 23, 453) |
| 3 / 88 | `1080×550+530+390` | C 5.10 / 4.70 | (148, 48, 286) | (1041, 41, 280) |
| 3 / 88 | same | Al 3.80 / 3.60 | (151, 346, 463) | (1045, 340, 457) |
| 4 / 88 | `1080×550+540+1210` | C 5.20 / 4.90 | (148, 50, 226) | (1040, 42, 220) |
| 4 / 88 | same | S 0.70 / 0.50 | (152, 343, 462) | (1043, 337, 455) |
| 5 / 88 | `890×560+680+2025` | C 5.40 / 5.10 | (98, 51, 230) | (812, 44, 224) |
| 5 / 88 | same | V 4.30 / 3.70 | (100, 287, 467) | (811, 283, 462) |
| 6 / 89 | `935×520+565+410` | C 5.20 / 5.00 | (188, 37, 157) | (905, 36, 155) |
| 6 / 89 | same | V 2.80 / 2.50 | (189, 275, 453) | (905, 275, 450) |

## Derived comparisons and citations

The [Table 10 transcription](Mori1963-graphite-table-10.csv) preserves
all eight pairs of activities calculated by Eqs. (6) and (7) from
the same Table 7 heats. The entries are dimensionless on the
graphite standard: \(a_C=X_C\gamma_C\), and the authors subtract
the rounded binary model value 0.996 to report \(\Delta a_C\);
the physical graphite-saturation reference is unity. At 1550 °C the
printed equations are equivalent to using the Rist–Chipman binary
function \(B(x)=2.437(2x-x^2)-0.223\) for \(\log_{10}\gamma_C\).
Eq. (6) adds \(3.01X_{\rm Al}+5.99X_{\rm S}\) to \(B(X_C)\).
Eq. (7) uses \(B(X'_C)+1.06X_{\rm Al}+2.11X_{\rm S}\), with the
graphite-saturated binary \(X'_C=0.2068\) in §4.1 (rounded to 0.207
in §6). These are the paper's first-order approximations with
coefficients derived from its 1550 °C results, not independently
measured activities or fit targets. Both calculations for S-Al-1
use the disputed S fraction and cannot reconcile the assays.
For S-Al-3, the Eq. (6) printed logarithms yield \(a_C\approx0.985\),
not the printed 0.980. The printed \(\Delta a_C=-0.016\) follows
0.980 minus 0.996. All columns are retained as printed.

Figs. 11–16 and Tables 8–9 use the same composition evidence,
literature comparisons or derived saturation derivatives, including
the \(\ln\gamma_C\) derivatives at fixed binary saturation composition
(Al +6.93, S +13.8, V −4.52/−4.77/−4.87 at 1350/1450/1550 °C for
V). These do not measure the infinite-dilution slopes. The mass-basis
S slope in §4.4/Fig. 8 is −0.37 versus −0.462 in the summary; the V
slopes in §4.5/Fig. 10 are +0.094/+0.102/+0.106 in ascending
temperature order versus +0.095/+0.108/+0.124 in the summary. The
quadratic Al coefficient in the \(\Delta X_C\) equation is +0.2474
in §5.2 versus +0.2472 in §6. These evaluated discrepancies do not
change any table cell.

| Ref. | Role and follow-up |
| --- | --- |
| [1–4] | Sawamura–Mori–Kobayashi–Miyashita (1959), earlier [As](future-sources/As-C-Fe.md)/[Sn](future-sources/C-Fe-Sn.md); `MoriAketaOnoSugita1960GraphiteSaturation` for [Cu](future-sources/C-Cu-Fe.md), [Mo](future-sources/C-Fe-Mo.md) and [W](future-sources/C-Fe-W.md) and source of the 0.996 convention; Mori–Ogasawara–Hasegawa–Yamada (1962) for [Ni](future-sources/C-Fe-Ni.md), [P](future-sources/C-Fe-P.md), Sn and the approximations; Hatakeyama's 1960 thesis/proceedings for earlier [S](future-sources/C-Fe-S.md) measurements. |
| [5–9] | Carbon, Al, S and V analytical methods and standards; no additional alloy equilibria. |
| [10], [15–16] | Turkdogan–Hancock, Ohtani–Gokcen and `KitchenerBockrisSpratt1952`, Fig. 13 and Table 8. Trace the original [S assays and liquid separation](future-sources/C-Fe-S.md) rather than using the replots. Mori cites [15] as *Trans. Metall. Soc. AIME* **218**, 533–540 (1960); the AIME catalog's 1961 note confirms the 1500 ± 5 °C method and Table I, but the volume/page discrepancy needs a primary crosswalk. |
| [11], [19] | Fuwa–Chipman, *Tetsu-to-Hagané* **45**, 682–689 (1959) for the S holding-time comparison and `FuwaChipman1959LiquidCarbonActivity` for the V comparison. The AIME listing of the latter is dated 1960; the full text is needed to distinguish original gas and graphite-saturation assays, borrowed comparisons and overlap between publications. |
| [12], [14] | `RistChipman1956FrenchLiquidFeC` supplies Eq. (2), an evaluated [binary](future-sources/C-Fe.md#high-temperature-and-invariant-checks) reduction, with pp. 796–808 in publisher metadata. Turkdogan–Leake (1955) supplies the constant-activity approximation in Eq. (8); trace its [primary series](future-sources/C-Fe-Si.md) separately. |
| [13] | `ChipmanFloridis1955AlActivity` supplies the Al literature comparison in Fig. 11. The primary paper measures Al distribution involving [Ag–Al](future-sources/Ag-Al.md), [Al–Fe](future-sources/Al-Fe.md), [Al–C–Fe](future-sources/Al-C-Fe.md) and [Al–C–Fe–Si](future-sources/Al-C-Fe-Si.md). Verify how Mori obtained the carbon-saturation slope from the published activity work. |
| [17–18], [22] | Neumann–Schenck (1962) supplies the cited 1320/1410/1490 °C [V](future-sources/C-Fe-V.md) comparison. Ref. [18] names Neumann–Schenck–Patterson (1959), whereas the curve is attributed to Piwowarsky. `NeumannSchenck1959GraphiteSaturation` is a distinct reference [22]; trace the original data and overlap before extracting points. |
| [20–21] | Sanbongi–Ohtani–Toita (1956) and Turkdogan–Hancock–Herlitz–Dentan (1956) support the §5.3 trend comparison. [Related systems](future-sources/C-Fe-Mn.md) have separate source items; neither reference supplies an equilibrated Si assay for Mori's heats. |

## Validation

Checked the 82 table rows, all 47 figure observations, and eight
Table 10 comparison pairs against their source and checked the ZPF
row order, compositions, flags and bibliographic links. ESPEI
validated all eight records and loaded five with default filtering
and eight with `include_disabled=True`. The full
`espei --check-datasets datasets` check passed.
