# Smith (1946): carbon in ferrite and austenite equilibrated with gases

Rodney P. Smith, *J. Am. Chem. Soc.* **68**(7), 1163–1175 (July 1946),
[DOI 10.1021/ja01211a010](https://doi.org/10.1021/ja01211a010), `Smith1946`.
The supplied 13-page PDF has SHA-256
`13606ac2ac70705b03ea0697fbd784d81515ef56253d662f4c7ac0ff56f43a51`.
The bibliographic record was checked against ACS/Crossref; tables,
notes, and figure assignments were checked on rendered pages. This
paper concerns carbon dissolved in α-Fe and γ-Fe. It is not Smith's
[1959 cementite-solubility study](Smith1959-cementite-solubility.md)
or the [Browning et al. cementite gas series](Browning1950-cementite.md).

## Tables I–III: primary gas/solid results

[Raw tables](Smith1946-tables-I-III.csv) follow the printed column
order and retain the original gas quotient, measured carbon wt%,
iron grade, footnote, and inequality, where applicable. Row numbers
are one-based within each printed column, not specimen IDs.

| Table (print/PDF page) | Solid and gas | Temperature (°C) | Rows |
|---|---|---|---:|
| I (1165/3) | Electrolytic BCC, CH₄–H₂ | 750, 800 | 9, 16 |
| I (1165/3) | Carbonyl BCC, CH₄–H₂ | 800 | 7 |
| II (1166/4) | Electrolytic FCC, CH₄–H₂ | 800, 1000 | 13, 14 |
| III (1167/5) | Mostly electrolytic FCC, CO–CO₂ | 800, 1000, 1200 | 24, 16, 12 |

The seven disabled `RP_CH4_H2`/`RP_CO_CO2` JSON records retain all
**111** rows: **109** exact pairs in the numerical arrays and the
two censored phase-transition rows in metadata, not as fictitious
point compositions. Three of the exact pairs have \(r_1=0\) and
nonzero measured carbon: they are hydrogen blanks, not finite
chemical-potential observations. Keep the Table I electrolytic
(0.0040 wt% C) and carbonyl (0.0008 wt% C) blanks distinct. Smith
subtracted them before comparing the two grades in Fig. 2, and
did not identify a definitive cause. The archived mole fractions
are from measured total C; choose and document any grade-specific
blank correction in a later reduction, before converting the
corrected wt%. Do not fit the two censored values as ferrite
endpoints or the blanks as \(a_C>0\).

Table I footnote **a** and Table II **a** denote approach by
decarburization; unmarked rows are not assigned an approach here.
Table II **b** used the 10% methane primary mixture, versus 60%
for the other 800 °C FCC entries; these are stock mixtures, **not**
the final experimental gas compositions. The first 800 °C Table II
composition reads **0.356** wt% C, not the OCR's 0.350; the first
single-phase FCC point in Fig. 3 corroborates the reading. Table
III **a** is the one carbonyl specimen; **b** is a specimen ten
times thicker and half the weight of the others. At 1000 °C Table
III prints **56.2** at 0.810 wt% and **1.206** wt% at 99.4.
Both 0.726 wt% C rows at 800 °C are kept. Four rows at 0.898,
0.911, 0.929 and 0.916 wt% exceed Smith's adopted 0.88 wt%
graphite saturation; Smith explicitly discusses 0.929 and 0.916
as following metastable FCC (p. 1169). Keep them for a
phase-constrained FCC review, not as equilibria with graphite.
Do not confuse the 0.765 wt% in Table III (an FCC gas measurement
at 800 °C) with Smith's 1959 estimated cementite eutectoid.

Smith flowed controlled mixtures over thin iron strips; specimens
were quenched and analyzed by combustion (low-pressure combustion
below 0.05 wt% C). The outlet was atmospheric (p. 1164); 101325 Pa
indexes this nominal pressure, not a run-specific barometric record.
At the nominal isotherms \(T=t_{^\circ\!C}+273.15\) K; Smith
corrected \(r\) when the final measured temperature differed,
by no more than 1 °C. The reported short-term variation was less
than ±0.1 °C, occasionally up to about ±1 °C over 24 hours.
Flowmeter-constant reproducibility was better than ±0.5%; the
methane stock analysis reproduced to about ±0.5% **of methane
present**, and the low-pressure combustion method had claimed
accuracy 0.0007 wt% C and reproducibility ±0.0003 wt% C. These
are method checks, not per-row error bars or fit weights. Near
1.4 wt% C in CH₄–H₂ at 1000 °C, Smith reports silicon uptake
of about 0.011 wt% per day. The unreported 1200 °C CH₄–H₂ runs
were discontinued for stronger Si pickup; the reported **CO–CO₂**
series at 1200 °C is separate. Smith discusses possible quench,
O/Si/H, and gas preparation effects without establishing a
correction.

## Table IV: graphite calibration and reference convention

The measured ratios for a dissolved-carbon equilibrium, converted to
dimensionless ideal-gas pressure quotients, are

\[
q_1 = \frac{p_{\mathrm{CH_4}}/p^\circ}{(p_{\mathrm H_2}/p^\circ)^2}
    = p^\circ r_1,\qquad
q_2 = \frac{(p_{\mathrm{CO}}/p^\circ)^2}{p_{\mathrm{CO_2}}/p^\circ}
    = r_2/p^\circ .
\]

Here \(r_1=p_{\mathrm{CH_4}}/p_{\mathrm H_2}^2\) is in atm⁻¹ and
\(r_2=p_{\mathrm{CO}}^2/p_{\mathrm{CO_2}}\) is in atm in the paper.
The numeric columns are already the numeric \(q_1,q_2\) when
\(p^\circ=1\) atm. Smith's \(r_1\) uses the inverse gas quotient of
Browning's cementite reaction. In Eq. (4) the printed separator
between CO₂ and graphite looks like an equals sign; the balanced
reaction is CO₂(g) + C(graphite) → 2CO(g), as in Eq. (2) for
dissolved carbon. The other graphite reaction is
C(graphite) + 2H₂(g) → CH₄(g). With both quotient and graphite
calibration on the same convention, \(a_C=q_1/K_3^\circ=q_2/K_4^\circ\)
for the respective mixture. This dimensionless activity is relative
to pure graphite at the same \(T,P\); the corresponding chemical
potential difference is \(RT\ln a_C\), in J/mol **C**, not per
mole of alloy. A change of gas standard cancels only when applied
consistently to numerator and calibration. No condensed-phase
pressure correction is used.

The JSON composition basis is binary atomic mole fraction:
\(w=\mathrm{wt\%\,C}/100\) and
\(X_C=(w/M_C)/[(w/M_C)+(1-w)/M_\mathrm{Fe}]\),
with \(M_C=12.011\) and \(M_\mathrm{Fe}=55.845\) g/mol.
This is not a site fraction or \(n_C/n_\mathrm{Fe}\).
`GRAPHITE` is the existing dataset reference phase label (map
explicitly to `GRAPHITE_A9` in LC-steels).

Table IV (p. 1168/PDF 6), transcribed as printed. The equilibrium
constants use the same units as the respective pressure quotient;
the apparent heats are in cal/mol of the graphite reaction as
written, obtained over 800–1000 °C rather than measured at one T.

| Quantity | 1: Direct | 2: Extrapolated \(r\) | 3: Wagman et al. | 4: Chipman |
|---|---:|---:|---:|---:|
| \(K_3\), 800 °C | 0.0453 | 0.0456 | 0.0469 | 0.051 |
| \(K_3\), 1000 °C | 0.00962 | 0.00950 | 0.00949 | 0.0102 |
| \(\Delta H'_3\) | −21,000 | −21,330 | −21,700 | −21,850 |
| \(K_4\), 800 °C | 7.33 | 7.28 | 7.68 | 6.22 |
| \(K_4\), 1000 °C | 138.6 | 137.2 | 151 | 117 |
| \(\Delta H'_4\) | 39,900 | 39,970 | 40,300 | 39,830 |

Column 1 is in two disabled graphite calibration records. Smith
interpolated the gas at zero rate of weight change of
iron-impregnated Acheson graphite. Fig. 6 (1000 °C) is one
illustration of that calibration, not an extra measurement.
The quoted interpolation precision (about ±0.2% at 1000 °C and
±0.4% at 800 °C; the percent sign appears after the latter)
concerns the zero-change partial pressure, **not** uncertainty in
\(K_3^\circ\) or \(K_4^\circ\). Column 2 uses Smith's alloy
experiments **and** adopted graphite solubilities of 0.88 and
1.50 wt% C interpolated from Wells and Gurry. The columns share
the gas preparation, so agreement is not an independent gas
calibration check. Columns 3 and 4 are secondary comparisons, not
new Smith measurements. No K is tabulated at 750 or 1200 °C.
Both reductions use bracketed Wagman references as described below.
The Table IV values are too hot to substitute for a methane function
over Browning's 593.65–741.15 K interval.
The [Wagman reference audit](Wagman1945-smith-graphite-calibration.md)
archives evaluated 1-atm nodes bracketing both temperatures without
direct Smith calibrations. These are external reference functions, not
additional Smith measurements or a change to the historical raw records.

## FCC reduction of Tables II and III

All **79** tabulated FCC gas quotients were converted using \(a_C=q_1/K_3\)
or \(a_C=q_2/K_4\), on the 1-atm convention above. The original carbon
assays, specimen flags, and printed row order are retained in the linked
raw CSV and quotient records. The \(X_C\) arrays use total measured carbon:
Smith applied the grade-specific blanks to the ferrite comparison, not
to the FCC assays. No silicon or other impurity correction, pressure
correction, or row weighting was applied. Digits retained for reproducible
conversion do not imply extra measurement precision.

| Table and gas | °C | Graphite denominator | Converted rows |
|---|---:|---:|---|
| II, CH₄–H₂ | 800 | \(K_3=0.0453\), Smith IV col. 1 | [13 eligible](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1073.15K-Smith1946-table-II-reduced.json) |
| II, CH₄–H₂ | 1000 | \(K_3=0.00962\), Smith IV col. 1 | [14 eligible](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1273.15K-Smith1946-table-II-reduced.json) |
| III, CO–CO₂ | 800 | \(K_4=7.33\), Smith IV col. 1 | [20 eligible](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1073.15K-Smith1946-table-III-reduced.json), [4 held](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1073.15K-Smith1946-table-III-reduced-phase-constrained.json) |
| III, CO–CO₂ | 1000 | \(K_4=138.6\), Smith IV col. 1 | [16 eligible](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1273.15K-Smith1946-table-III-reduced.json) |
| III, CO–CO₂ | 1200 | \(K_4=1274.10756426\), Wagman Table 11 | [12 eligible](../datasets/2-binary/C-Fe/activity/FCC_A1/C-FE-ACR_C-FCC_A1-1473.15K-Smith1946-table-III-reduced.json) |

At \(T=1473.15\) K, interpolate \(\log_{10}K_4=2.79835+
(3.21033-2.79835)\,(1/T-1/T_1)/(1/T_2-1/T_1)\) with \(T_1=1400\) K
and \(T_2=1500\) K; then exponentiate base 10. This gives
\(\log_{10}K_4=3.10520609408\). The evaluated denominator is common to all
12 rows, not an independent uncertainty for each. At 800 and 1000 °C,
use the directly calibrated column 1, not column 2, which uses the same
alloy trends and adopted graphite solubilities. Keep the gas/isotherm
groups separate when reviewing shared calibration effects. At 800 °C
and the same measured 0.356 wt% C, for example, the two gas routes give
\(a_C=0.350993\) (CH₄–H₂) and \(0.335607\) (CO–CO₂); neither is averaged
or shifted to force agreement.

The 800 °C CO–CO₂ rows 21–24 were held based on their **assays**, not
by filtering on \(a_C>1\). At 0.898 wt% C, row 21 is above the adopted
0.88 wt% limit but \(7.32/7.33=0.998636\). Only rows 23–24 are explicitly
discussed as metastable by Smith. Keep all four for phase-constrained FCC
review only; none of the 79 runs was promoted to a graphite tie line.

The 75 eligible rows are enabled for workflows with
[explicit unary graphite evaluation](Lobo1976-austenite.md#disposition-of-table-i-rows).
For LC-steels, evaluate pure `GRAPHITE_A9` at the same \(T,P\) independently
of the alloy, not through the stock binary ESPEI activity reference call.
Use the five eligible files explicitly; do not pool them with either
legacy FCC file, Table V, or replot values. No pre-existing record, flag,
approved selection, or database changed, and no optimization was performed.
This reduction uses already audited sources; it adds no new citation leads.
See the [FCC checklist](future-sources/C-Fe.md#fcc-activities-and-solid-boundaries)
for independent experiments and calibration comparisons.

## Derived activities and phase boundaries

[Raw Table V](Smith1946-table-V.csv) (p. 1170/PDF 8) preserves all
printed values and empty cells. The **44** printed activities are
archived as four disabled `ACR_C` comparisons, not primary
observations. They use interpolated/extrapolated alloy trends
from Tables II–III and the Table IV **column 2** constants. The
two unity points at each temperature are normalizations at the
adopted graphite saturation. The 800 °C 0.3 wt% C rows are below
Smith's single-phase FCC range, and the first three 1000 °C CH₄–H₂
compositions are below Table II's lowest 1000 °C composition.
At 1000 °C and 0.9 wt% C, the CO–CO₂ column prints **0.447** even
though \(65.0/137.2\approx0.474\) and the printed \(r_2/r_1\)
supports the printed \(r_2\). Hold the printed activity from
quantitative comparison; the quotient discrepancy is flagged,
not repaired. Minor rounding does not explain or resolve the
mixture-dependent activity difference discussed by Smith.

| Temperature (°C) | Gas | Transition bracket | BCC wt% C | FCC wt% C |
|---:|---|---|---:|---:|
| 750 | CH₄–H₂ | \(r_1=0.053\)–0.055 | 0.020 | — |
| 800 | CH₄–H₂ | \(r_1=0.0138\)–0.0141 | 0.0128 | 0.315 |
| 800 | CO–CO₂ | \(r_2=2.18\)–2.25 | — | 0.323 |

These are Smith's graphical estimates (pp. 1166, 1168) from the
gas transitions, not independent specimens in addition to Tables
I–III. The 800 °C CH₄-based FCC estimate is a graphical intersection
with Smith's gas ratio and agrees with Mehl–Wells; it is not a
new Mehl–Wells observation. The summary's **0.319 ± 0.004 wt% C**
(p. 1175) summarizes the two 800 °C FCC values, not a third row
or a statistical standard deviation. The disabled ZPF record
retains the separate determinations with unreported endpoints
null. The 723 °C, 0.025 wt% C BCC cementite-eutectoid endpoint
on p. 1166 is an extrapolation of Smith's ferrite boundary,
not a measured cementite constraint. It is preserved in Table VI.

Smith's attempted graphite-packed specimens at 1000 °C did not
maintain a fixed dissolved-carbon content as gas ratio changed
(p. 1169). His **1.497 wt% C** estimate is the intersection of
the two CO–CO₂ trends. It is archived as a disabled ZPF
comparison, not as direct graphite solubility or an independent
row in addition to Table III. The nearby **1.50 wt% C** adopted
from Wells/Gurry is not that estimate. Fig. 10 uses Smith's
gas-curve estimates and other authors' observations with a
different, infinite-dilution reference; do not treat them as
graphite-reference activity observations.

## Legacy records and appendix

The initial audit left existing JSON untouched. The follow-up
[BCC cleanup](Lobo1976-ferrite.md) disables the four superseded
or unsupported BCC legacy files without changing their numeric values.
The enabled `*-Smith1946-table-I-reduced.json` BCC records contain
the 27 positive runs in the detached `activity-001` reduction:
20 at 800 °C using Smith's direct graphite constant, and seven at
750 °C using bracketed Wagman log-\(K\) interpolation in \(1/T\).
The records cite the archived raw and calibration inputs separately.
The BCC and FCC reductions do not revise the raw custom outputs or
legacy FCC files. In particular, do not use the following legacy
records as independent activity or calorimetric targets:

- The two `C-FE-ACR_C-FCC_A1-1273.15K-Smith1946{,_1}.json` files
  are byte-identical, each with 32 entries including a zero
  endpoint not listed in Table V. They do not match Table V
  (15 compositions at 1000 °C, each for two gas mixtures). The
  arrays resemble a mix of digitized/reduced Tables II and III,
  but their exact provenance is not established. Don't pool
  either copy with the audited rows.
- The p. 1171 ferrite evaluation is at 0.01 wt% C and gives
  **0.242 at 800 °C, 0.365 at 750 °C, and 0.454 at 738 °C**, in
  that order. Only the 750 °C value is correctly assigned in the
  legacy records; reuse the existing `1023.15K-Smith1946.json`
  for that derivative comparison instead of duplicating it.
  The 738 °C legacy entry and the leading 800 °C legacy entry
  have their activities reversed. The correct values are in
  two disabled `-narrative` records. The remaining 800 °C array
  subtracts the grade-specific blanks and uses \(K_3=0.0456\);
  it also treats the \(r_1=0.0141\), **>0.03 wt%** potentially
  two-phase observation as a point at 0.026 wt% C after
  subtraction. Do not use that point as single-phase BCC.
- The legacy BCC `HM_MIX` value of 1500 J/mol alloy at 1073.15 K
  is not supported by p. 1171. Smith inferred **20,000 cal/mol C**
  for dissolution of graphite in ferrite (83,680 J/mol C using
  4.184 J/cal), from the temperature slope including extrapolations,
  and **26,000 cal/mol C** when adding a model-dependent δ-Fe
  estimate at 1490 °C. These are not single-state integral mixing
  enthalpies. Likewise the FCC `.bak` record at 770 J/mol
  alloy does not represent p. 1172: the paper derives
  **10,300** and **9,940 cal/mol C** for dissolution from its
  CO and methane routes, respectively, and **9,800 cal/mol C**
  from the appendix's graphite-solubility treatment. The reported
  **10,100 cal/mol C** is cited as obtained by a different
  method and agrees with the rounded mean of the preceding two
  gas-route values; do not count it as a fourth measurement.
  No single evaluation state is assigned to these source-only
  slope estimates.
- [Table VI](Smith1946-table-VI.csv), p. 1174/PDF 12, preserves
  the printed **741 then 742 °C** order. The appendix combines
  Mehl–Wells FCC compositions and Smith's ferrite boundary with
  calculated **iron**, not carbon, activities relative to
  pure Fe in each corresponding phase. Some rounded columns
  do not close exactly (e.g. the 741 °C \(-\ln K_5\)); no arithmetic
  fixes have been made. Do not make it a second BCC–FCC series.
- Table VII, same page, is given below as printed (cal per gram
  atom of Fe). Smith's column estimates the pure α→γ enthalpy
  difference from the slope \(-R\,d\ln(a^\gamma_\mathrm{Fe}/
  a^\alpha_\mathrm{Fe})/d(1/T)\), using Table VI. Austin's
  column collates calorimetry. The existing unary
  `FE-DH-BCC_A2-FCC_A1-Smith1946.json` already contains the five
  Smith values, in ascending temperature and with its historical
  4.1868 J/cal conversion. They are not independent pure-Fe
  calorimetry and are not used to alter the installed unary.

| °C | Smith | Austin |
|---:|---:|---:|
| 906 | — | 218 |
| 910 | 215 | — |
| 850 | 330 | 292 |
| 800 | 495 | 434 |
| 750 | 825 | 693 |
| 723 | 1000 | — |

## Citation and overlap audit

| Smith ref. | Identification and use |
|---|---|
| 1–2, 4–5 | Oxide caveat, sample analysis, commercial methane, and *International Critical Tables* gas viscosity. Not separate binary data. |
| 3 | `DarkenGurry1945`, furnace and CO–CO₂ apparatus; distinguish the Fe–O study from `DarkenGurry1951`, which reuses Smith's activity model. |
| 6–8 | `GurryTrigg1944`, carbon analysis method; `Gurry1942`, carbon diffusion/solubility context; Brower–Larsen–Schenk, AIME **113**, 61 (1934), oxygen diffusion. Not added as new activity observations. |
| 9, 12 | `DunwaldWagner1931`, CO–CO₂ measurements; Fig. 2 re-reduces their values, Figs. 4–5 reuse them. `SchenckKurzenWesselkock`, methane series; the DOI metadata gives 1931 but Smith cites 1932. It also cites earlier Schenck work; check for shared experiments. |
| 10–11, 13 | Epstein's handbook; Whitely, *J. Iron Steel Inst.* **116**, 293 (1927), microscopic ferrite-solubility comparison; `Mehl1937`, dilatometric boundary and input to Table VI. Smith's footnote prints vol. 126; use the verified vol. 125. |
| 14–17 | `BramleyLord1932`, Johansson–von Seth, Becker, and Takahashi are comparison series in Fig. 4; use originals, not the replot. Smith's Johansson volume is apparently transposed (411; Dünwald–Wagner cite 114). Becker is JISI **121**, 337 (1930) and Takahashi is *Sci. Rep. Tohoku Imp. Univ.* **15**, 157 (1926) as cited. |
| 18–21 | `Wells1938` and `Gurry1942` supply the adopted graphite solubilities (see the [Gurry primary audit](Gurry1942-graphite-solubility.md) for the graphite and toluene exposures). `Wagman1945` and `Chipman1932` supply Table IV columns 3 and 4, not independent Smith runs. |
| 22–25 | Sieverts–Zapf–Moritz, Marshall–Chipman, and the Fe–Si monograph concern impurity effects; Adcock's high-T boundaries and Marshall–Chipman's liquid gas equilibria enter Smith's derived δ-Fe comparison. Marshall–Chipman is referred to as ref. 25 in the narrative but listed as ref. 23; verify originals before use. |
| 26–34 | Darken/Smith appendix credit and prior solution models; Kelley Bulletin 407 is the same general thermochemical reference cited in the Browning audit, not independent evidence from this appendix. The remaining structural/statistical references do not supply new equilibrium rows here. |
| 35–38 | `Austin1932`, calorimetry compilation in Table VII; Cleaves–Thompson, handbook summary; Klinkhardt and `Awbery_1940`, separate historic calorimetry. None is another Smith measurement. |

Figs. 1–5 and 7–10 are boundary diagrams, replots, interpolations,
or model reductions with shared evidence. No figure points beyond
the source's tabulated or narrative values were digitized. A future
BCC/FCC assessment can use Tables I–III with explicit gas references,
keeping gas routes and sample grades identifiable; do not pool
Table V, Appendix quantities, and derivative boundaries as
independent confirmations. No fit was performed in the raw archive or
in either activity reduction.
