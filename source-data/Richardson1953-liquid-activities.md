# Richardson–Dennis (1953): carbon in liquid iron

[Primary article](https://doi.org/10.1039/TF9534900171), *Transactions
of the Faraday Society* **49**, 171–180, `Richardson1953`. The supplied
publisher PDF matches the citation (SHA-256
`c95c31d31b730a632a190cf14c5afa9020ba513236fea6c578b2a15fbf32cb7d`).
Tables, braces, flags and figure axes were checked on rendered pages.
This corrects the Richardson entries flagged in the [liquid inventory
audit](C-Fe-liquid.md#richardsondennis-1953).

## Table 1: bead runs and equilibrium estimates

[Raw Table 1](Richardson1953-table-1.csv), pp. 174–175 (PDF pp. 4–5),
preserves **68** runs in order: 20 alumina, 21 lime, and 27 magnesia.
`C_initial_wt_pct` and `C_final_wt_pct` are initial and final carbon
contents of individual beads. `C_equilibrium_wt_pct` is the authors'
estimate for a brace of runs or a single run; the CSV records it on
the first run of each group only. There are **37** estimates, **8** marked
`*` for the authors' linear reduction of carbon gain/loss rates
(p. 175 calls it interpolation; the corresponding [thesis text](https://hdl.handle.net/10044/1/12505)
also mentions extrapolation). No estimates were recalculated. Not all
groups have a single gas quotient: 26–27, 55–56, and 59–61 retain their
different run values. Fig. 2 replots and sometimes pools these groups
(e.g., the group of ten midrange 1560 °C alumina runs); its solid and
broken curves summarize the measurements and its dotted curves are
model calculations. Neither provides independent observations.

The experiment is \(\mathrm{C(liquid\ alloy)+CO_2(g)\rightleftharpoons
2\,CO(g)}\). Table 1 lists \(q=p_{\rm CO}^{\,2}/p_{\rm CO_2}\) in
**atm**, as confirmed by Fig. 2's axis. This is neither the simple
CO/CO₂ ratio nor the pressure of the alloy. The authors already
corrected the quotient for nitrogen and tube back pressure. Exact
barometric/run pressures and separate partial pressures are not
tabulated; 101325 Pa is a nominal archive condition, not a correction.
The sample temperatures are the published 1560, 1660, and 1760 °C;
add 273.15 only. The pyrometer correction of \(+20\pm2\) °C is part
of the authors' measurement procedure, not a shift to apply again.
The maximum zone was uniform within ±5 °C and held within ±4 °C.
Chipman's [revised review, §IV](https://escholarship.org/uc/item/1p155860)
identifies the original temperature scale as ITS-48.

Carbon assay reproducibility was ±0.01 wt% C; this is not a per-group
confidence interval. The authors downweighted values below 0.2 wt% C
when constructing the curves because cooling could remove C as CO.
Their upper estimates of C loss were 0.01 and 0.02 wt% at 0.2 and
0.1 wt% C, respectively. Magnesia reduction appreciably biased the gas
over the beads at 1660 and 1760 °C. The uncorrected raw records retain
these runs, with the boat and temperature identifying the affected
series. Alumina and lime agreed at the resolution of Fig. 2 despite
the pickup checks described below. All procedure variations, including
traps and lowered/raised gas flow, remain with their runs.

The disabled [final-assay record](../datasets/2-binary/C-Fe/evaluated/C-FE-FINAL_C_WT_PCT-LIQUID-Richardson1953-table-1.json)
and [grouped equilibrium record](../datasets/2-binary/C-Fe/evaluated/C-FE-EQUILIBRIUM_C_WT_PCT_CO_CO2-LIQUID-Richardson1953-table-1.json)
preserve these two different observables. ESPEI has no native
finite-hold assay or gas-imposed composition residual. An absolute
activity reduction would use \(Q=q/p^\circ\), \(p^\circ=1\) atm, and
\(a_C=Q/K^\circ(T)\) for \(\mathrm{C(\beta\!-\!graphite)+CO_2(g)
\rightleftharpoons 2\,CO(g)}\). Convert each accepted equilibrium
wt% by \(w=C_e/100\) and
\(X_C=(w/12.011)/[(w/12.011)+(1-w)/55.845]\) for the binary
approximation (molar masses in g/mol). The exact K values of ref. 17
are not printed in the article and the cited sheets have not been
verified. Do not estimate K by matching Fig. 4 to individual Table 1
runs or silently extrapolate the archived Wagman 1945 nodes; they
stop below this temperature range.

### Direct-fit relative activities

Within each boat material and isotherm, let \(r\) be the reference
group and \(i\) a different group, both at the nominal archive pressure
of 101325 Pa. With the same gas reaction and standard,
\[
A_i=\frac{a_{C,i}}{a_{C,r}}=\frac{q_i}{q_r},\qquad
\mu_{C,i}-\mu_{C,r}=RT\ln A_i.
\]
Both printed quotients are in atm; \(A_i\) is dimensionless and the
chemical-potential difference is in J/mol C, using
`float(pycalphad.variables.R)`. The unknown graphite \(K^\circ(T)\)
cancels. The ratios constrain composition dependence at each
temperature; they supply no absolute graphite-relative activity.

Each enabled `ACR_C` record uses the authors' \(C_e\) for both sample
and liquid `reference_state` compositions on the binary mole-fraction
basis above. The group number is the first run in the published brace;
the order within each record is the printed order. Each group contributes
at most one ratio and the reference's self-ratio is omitted. No group
quotient was averaged. Repeat setpoints, including alumina groups 6 and 8,
are separate determinations. Asterisks are retained for author reductions
with observed carbon gain and loss on opposite sides of the estimate.

| Boat | T (K) | Reference group | Sample groups (asterisks as printed) |
|---|---:|---:|---|
| [Alumina](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1833.15K-Richardson1953-table-1-alumina-relative.json) | 1833.15 | 1 | 4\*, 6\*, 8, 10, 12\*, 14 |
| [Alumina](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1933.15K-Richardson1953-table-1-alumina-relative.json) | 1933.15 | 15 | 17 |
| [Lime](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1833.15K-Richardson1953-table-1-lime-relative.json) | 1833.15 | 21 | 22, 23, 24 |
| [Lime](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1933.15K-Richardson1953-table-1-lime-relative.json) | 1933.15 | 25 | 28 |
| [Lime](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-2033.15K-Richardson1953-table-1-lime-relative.json) | 2033.15 | 36 | 37, 39, 41 |
| [Magnesia](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1833.15K-Richardson1953-table-1-magnesia-relative.json) | 1833.15 | 45 | 47, 49, 51\* |

The 14 remaining groups stay in the disabled Table 1 archive:

- **18:** the only alumina group at 1760 °C, with no same-boat reference
  and near the conditions of the separate Al pickup control.
- **26:** the runs under one brace have different printed quotients.
- **30 and 32:** the asterisked \(C_e\) estimates use runs that all lost
  carbon; the experiments do not bracket equilibrium.
- **34 and 42:** \(C_e<0.2\) wt% C, where the authors identify possible
  quench loss of a material fraction of the measured carbon. No loss
  correction was inferred.
- **53, 55, 57, 59, 62, 64, 66 and 68:** magnesia at 1660 or 1760 °C,
  where the authors identify appreciable gas bias. Groups 55 and 59
  also have mixed quotients; 57 is an unbracketed starred estimate, and
  62 and 68 are below 0.2 wt% C. The 1560 °C magnesia groups agree with
  the other boat materials at Fig. 2 resolution.

For fitting, select these six records **in place of** the overlapping
Richardson Fig. 4 `ACR_C` records. Fig. 3 and the Table 2 partial properties
also share the evidence. A source holdout must exclude all Richardson
representations from training. Shared gas preparation and the per-series
denominators correlate the ratios; the assay reproducibility does not
specify an activity uncertainty. No fitting weights are assigned here.
In ESPEI 0.9.1 restrict the activity likelihood's candidate phases to
`LIQUID`; the record's phase list alone does not restrict samples. `VA`
permits the detached MQM spectator and is excluded from the composition
basis.

Replay the six JSONs into a new directory from the dataset root:

```sh
python source-data/generate_richardson1953_relative_activities.py /path/to/new-directory
```

## Figs. 3–4: published activity reductions

Fig. 4 (p. 178, PDF p. 8) gives open circles at 1.0, 1.5, 2.0, and
2.5 at.% C for each of three isotherms. These are author-reduced
values at fixed composition, from smoothed gas-equilibrium evidence
and the authors' graphite calibration, without one-to-one heat IDs.
The ordinate is **\(-\log_{10}a_C\)** and the abscissa **\(10^4/T\)**
decreases to the right. The three corrected `ACR_C` records are
[1833.15 K](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1833.15K-Richardson1953.json),
[1933.15 K](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1933.15K-Richardson1953.json),
and [2033.15 K](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-2033.15K-Richardson1953.json).
They retain their enabled status. The legacy file names and
both sample and reference temperatures were 25 K too high. The graph
already reports graphite-relative activity; re-digitizing it at the
caption's isotherms requires no gas-calibration change. \(a_C\) is
dimensionless relative to pure β-graphite at the same \(T,P\).
Use a separate unary graphite reference calculation, as in the
[Ban-ya compatibility note](Banya1970-austenite.md#reference-and-composition-reduction),
and map `GRAPHITE` to `GRAPHITE_A9` for LC-steels. A fitted line in
Fig. 4 is not a source of additional activity points.

The [Fig. 4 digitization](Richardson1953-fig-4.csv) uses top-left
pixel coordinates in a 260 dpi render of PDF page 8 (1430 × 2405 px,
cropped at `(285,565)` to 880 × 710 px). Open-circle centers and
distinct MgO crosses were read by symbol, not the fitted lines. The
ordinate ticks `(y, -log10(a_C)) = (117.5, 2.2), (617.5, 1.6)` define
the linear calibration; the intermediate 2.0 and 1.8 ticks agree
within a pixel. The abscissa ticks `(x, 10^4/T) = (106, 5.6), (772, 4.8)`
confirm left-to-right assignment to 1560, 1660, 1760 °C; use exact
caption temperatures rather than fitted pixel temperatures. Divide
atomic percent by 100 and convert the digitized ordinate \(y\) to
activity by \(a_C=10^{-y}\).
The digitized ordinates are rounded to 0.001 and the JSON activities
to five decimal places for reproducibility; one to two pixels is
about 0.001–0.002 log units, not experimental uncertainty. The
broken MgO trace departs from the 1 at.% C series; the [two resolved
crosses](../datasets/2-binary/C-Fe/evaluated/C-FE-A_C_GRAPHITE_MGO-LIQUID-Richardson1953-fig-4.json)
are held as biased comparisons at the two higher temperatures.
The right cross sits just above the 1.5 at.% open circle; it is not
that circle or a second 1.5 at.% datum. The overlapping 1560 °C
region gives no separate resolvable MgO point.

Fig. 3 (p. 177, PDF p. 7) shows rising graphite-relative carbon
curves and descending pure-liquid-Fe-relative iron traces. The
[Fig. 3 digitization](Richardson1953-fig-3.csv) samples the latter
and the clear carbon segments beyond Fig. 4's composition coverage.
Render at 260 dpi (1430 × 2405 px); crop at `(285,650)` to 870 ×
1010 px. The horizontal at.% C axis is calibrated at `(x, at.% C)
= (28.5, 0), (835.5, 5)`; read curve centers at the indicated
composition, within about one pixel. Use the left ticks `(y, 100 a_C)
= (847, 1), (205, 5)` for carbon and right ticks `(y, a_Fe)
= (40, 1.00), (844.5, 0.95)` for iron. The carbon snapshots are
[1560 °C](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1833.15K-Richardson1953-fig-3.json)
and [1660 °C](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_C-LIQUID-1933.15K-Richardson1953-fig-3.json);
no clear 1760 °C curve extends beyond Fig. 4's 2.5 at.% point.
The [iron archive](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_FE-LIQUID-1833.15K-Richardson1953-fig-3.json)
records the shared low-C trace once and the separate 1560 °C
high-C trace, skipping the obscured/intersecting region. Do not
connect the segments through the break. No Raoult lines or duplicate
carbon grid were digitized. All are disabled because these smoothed
samples and the graphical Gibbs–Duhem integration for Fe share the
Table 1 / Fig. 4 evidence.

## Table 2: partial solution enthalpy and entropy

[Raw Table 2](Richardson1953-table-2.csv), p. 178 (PDF p. 8), reports
\(\Delta\bar H_C=6.4\pm2.0\) kcal/mol **C** at **1.0, 2.0, and
2.5 at.% C**, and \(\Delta\bar S_C=13.32,\ 11.82,\ 11.27\)
cal/(mol C K) with quoted accuracy ±1.2 cal/(mol C K).
The estimate is the slope/intercept of the relationship
\(-\log_{10} a_C=(\Delta\bar S_C-\Delta\bar H_C/T)/(R\ln 10)\)
at fixed composition across the three isotherms, relative to
β-graphite at the same \(T,P\). These are partial properties of
carbon, not integral properties per mole of alloy. The old
`HM_MIX` and `SM_MIX` entries reversed carbon and iron occupancies,
used erroneous numerical values and units, and represented the
wrong observable and reference. Their history remains in `ce75ddb`;
the records are replaced by the disabled
[partial H](../datasets/2-binary/C-Fe/evaluated/C-FE-H_C_PARTIAL_REL_GRAPHITE-LIQUID-Richardson1953-table-2.json)
and [partial S](../datasets/2-binary/C-Fe/evaluated/C-FE-S_C_PARTIAL_REL_GRAPHITE-LIQUID-Richardson1953-table-2.json)
records. Multiplication by 4184 or 4.184 gives J/mol C or J/(mol C K)
respectively, with no alloy-mole or fraction multiplier. No single
temperature was measured for either estimate; 1933.15 K indexes
the disabled JSON, not a model evaluation condition. The printed
[ideal entropy column](../datasets/2-binary/C-Fe/evaluated/C-FE-S_C_PARTIAL_IDEAL_MIX-LIQUID-Richardson1953-table-2.json)
is the ideal configurational partial entropy \(-R\ln X_C\), a
comparison rather than another experimental property.

The authors infer \(\Delta\bar H_{\rm Fe}\approx0\) relative to pure
liquid iron (estimated error ≤20 cal/mol Fe up to 2.5 at.% C) and
integral formation from liquid Fe and graphite of \(6.4\pm3\)
kcal for a dilute solution **containing one mol C**. These are
related summary estimates, not individual state points or
calorimetry. The \(0.6\pm0.5\) kcal estimate for one formula-equivalent
of **liquid** at Fe₃C composition uses earlier literature, not a
measurement of cementite formation. The p. 179 statistical model's
3600 cal interaction energy (1560 °C) and −380 cal per gram-atom
estimate at 1 wt% C are model reductions of the same gas evidence;
the range at the two higher temperatures could not independently
test the interaction energy. The abstract's “about \(3\frac12\)
kcal” is not 34 kcal.

## Other systems and citation audit

- **Cross-system controls.** The [Al–C–Fe pickup archive](../datasets/3-ternary/Al-C-Fe/evaluated/AL-C-FE-AL_PICKUP_WT_PCT-LIQUID-Richardson1953-p176.json)
  preserves the 0.15 wt% Al control at 1760 °C, 1 h, \(q=800\) atm
  (p. 176), with no reported bead C content. The lime/Mo cup result
  is only **<0.01 wt% Mo**, with no run ID, \(T\), duration or
  carbon assay attached; keep it as a limit in the
  [C–Fe–Mo checklist](future-sources/C-Fe-Mo.md#open). The p. 172
  approximate Si and S pickups (0.006 and 0.05 wt%) also have no
  specimen/condition pairing. No O assays are reported for these
  beads. The 0.0025 carbon–oxygen product in the p. 173 footnote
  cites ref. 8, so it supplies no new [C–Fe–O observation](future-sources/C-Fe-O.md).
- **[1–4], method and purity.** Bookey–Richardson–Welch [1]
  independently studied P/O in liquid Fe (corroborated as *JISI*
  **171**, 404 by Ban-ya–Matoba); here it is the precedent for
  interpolating uptake/loss. Brick–Creevy [2], TP 1165 (1940), is
  cited for nitrogen solubility; Dancy [3], *Trans. Brit. Ceramic
  Soc.* **49**, 360, for refractory preparation. Their complete
  entries have not been verified. `DarkenGurry1945` [4] supports the
  gas-flow/thermal-segregation argument; none supplies binary points
  to Table 1.
- **[5–7], [10–11], [14], evaluated or related evidence.**
  `DarkenGurry1951`, `Kelley1949` and `Umino1935` are inputs to
  the liquid Fe₃C-composition comparison. Kelley is a compilation
  and may reuse Umino. Geller–Dicke [6], *Arch. Eisenhüttenwes.*
  **16**, 431 (1943), is an external alumina-attack observation;
  the complete original article and matching composition remain open.
  `RichardsonJeffes1948` [10] and Richardson–Jeffes [11] give
  oxide reducibility estimates. [11] prints **163**, 417 (1949);
  bibliographies give 397 as the starting page of their blast-furnace
  paper. Check the issue to distinguish a page within that work from
  a miscitation. None is a new alloy run in this article.
- **[8–9], [12–13], [15–16], earlier work.** `MarshallChipman1942`
  [8], Phragmén–Kalling [9] (*Jernkontorets Ann.* **123**, 199, 1939),
  `Vacher1933` [15] and `VacherHamilton1931` [16] are distinct early
  gas/metal series. Reconcile paired C/O assays and solidification
  before reduction. For [16], Vacher's own 1933 paper confirms
  pp. 124–140; the present paper gives 125. [12] `RuerBiren1920`
  gives separate graphite saturation evidence. [13] `Smith1946`
  concerns ferrite/austenite and supplies a model analogy and
  comparison values, already covered in the [Smith audit](Smith1946-carbon-activities.md).
- **[17], graphite gas reference.** `NBSSelectedValuesSeriesIII1948`
  identifies the cited loose-leaf Series III, 1948–49, without
  inventing precise sheets or a high-temperature extrapolation.
  The bound NBS Circular 500 is Series I/II, not confirmation of
  this numerical reduction. See the [C–O calibration queue](future-sources/C-O.md).
- **Shared and subsequent evidence.** [Dennis's 1953 thesis](https://hdl.handle.net/10044/1/12505)
  reports the same 68-run inventory. Check rendered Table 4 before
  transcribing any additional control data; [C–Cr–Fe](future-sources/C-Cr-Fe.md)
  tracks the separate ternary runs outside this article.
  [Rist–Chipman](https://doi.org/10.21236/AD0094193) includes new
  experiments and reanalyzes these runs alongside them.
  [Chou (1956), part I](https://en.cnki.com.cn/Article_en/CJFDTOTAL-JSXB195601001.htm)
  and [Chipman (1972)](https://doi.org/10.1007/BF02680585) reuse the
  dilute activities in broader liquid estimates. They are source
  guides and evaluated comparisons, not additional Richardson points.

## Validation

The original 13 Richardson records passed ESPEI's `check_dataset`.
Cross-checks reproduced those JSON values from the four CSVs and
verified the Table 1 grouping, flags and per-run quotients.

After the relative reduction, ESPEI loads nine Richardson records by
default and 19 with disabled records included. The six new files replay
byte-for-byte from Table 1; the 17 sample groups, six reference groups
and 14 held groups account for all 37 equilibrium estimates. Explicit
BibTeX keys resolve. Stock ESPEI 0.9.1 gives 17 finite liquid-only
residuals on both the installed `LC-steels-thermo.xml` and the detached
zero-curvature MQM model, agreeing with separately calculated
\(\mu_{C,i}-\mu_{C,r}-RT\ln A_i\) to within \(10^{-11}\) J/mol C.
`espei --check-datasets datasets` passed. No optimization was performed.
