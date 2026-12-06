# Suzuki–Ban-ya–Fuwa (1970): carbon and oxygen in liquid iron alloys

[Primary article](https://doi.org/10.2355/tetsutohagane1955.56.14_1809),
*Tetsu-to-Hagané* **56**(14), 1809–1818,
`SuzukiBanyaFuwa1970LiquidCarbonOxygen`. The supplied Japanese edition with
English synopsis was checked against the publisher record. Inspected PDF
SHA-256: `042f43628e09af7e1c0a97dbc09874d0449deef6ff8e9d5ffb5564fda39b5446`.
Printed page 1809 is PDF p. 1. The rendered tables, equations and captions
were checked directly.

## Measured heats and units

[Tables 1–6](Suzuki1970-tables-1-6.csv) preserve 85 final quenched assays in
printed order, identified by `(table, table_row)`. Both `SV 8` rows survive
(Table 4, rows 3 and 20); their C, V and oxygen reporting differ. Blank
oxygen is unknown, as are its associated apparent constants. The compact
heat IDs remove typographic letter spacing only.

| Table | System and dataset folder | Journal / PDF page | Heats | O printed |
|---|---|---|---:|---:|
| 1 | [C–Co–Fe–O](../datasets/4-quaternary/C-Co-Fe-O/evaluated/) | 1810 / 2 | 12 | 11 |
| 2 | [C–Fe–Mo–O](../datasets/4-quaternary/C-Fe-Mo-O/evaluated/) | 1811 / 3 | 14 | 8 |
| 3 | [C–Fe–O–W](../datasets/4-quaternary/C-Fe-O-W/evaluated/) | 1811 / 3 | 8 | 6 |
| 4 | [C–Fe–O–V](../datasets/4-quaternary/C-Fe-O-V/evaluated/) | 1811 / 3 | 25 | 19 |
| 5 | [C–Fe–Nb–O](../datasets/4-quaternary/C-Fe-Nb-O/evaluated/) | 1812 / 4 | 18 | 13 |
| 6 | [C–Fe–O–Ta](../datasets/4-quaternary/C-Fe-O-Ta/evaluated/) | 1812 / 4 | 8 | 5 |

The authors used nominal 1560 °C (1833.15 K, optical pyrometry; temperature
scale and uncertainty unspecified), Fe stock with 0.001 mass% Si, 0.008
mass% Mn, 0.01 mass% P and 0.003 mass% S, graphite feed, and alloy additions
in laboratory MgO crucibles. They melted under H₂, switched to CO/CO₂
(200 mL/min), held six hours at temperature and quenched inside the tube.
Carbon is by combustion gravimetry, oxygen by vacuum fusion, V by titration,
and Co/Mo/W/Nb/Ta by gravimetry. Section 2.3 gives oxygen assay reproducibility
as \(\pm(0.06[\%O]+0.0002)\) mass%-points, without a statistical confidence
level. No per-heat C or alloy assay error is stated. Porous quenches were
unsuitable for oxygen analysis; the paper does not give a per-heat reason for
every blank. The six systems describe the assayed solutes, without treating
stock impurity specifications as final assays or imposing exact Fe balance.

The gas columns are \(q_C=p_{\mathrm{CO}}^2/p_{\mathrm{CO_2}}\) on the
historical atm scale inferred from \(p_{\mathrm{CO}}\simeq1\) in §4.3 and
the table ratios, and \(q_O=p_{\mathrm{CO_2}}/p_{\mathrm{CO}}\)
(dimensionless). The archive pressure of 101325 Pa is nominal; there is no
heat-specific pressure measurement. There is no pressure correction.
For the liquid solutes and gas reactions printed in §1,

| Reaction | Tables 1–6, \(\log_{10}K_i''\) from mass%-assays |
|---|---|
| \(\mathrm{C}_{(liq)}+\mathrm{CO_2}_{(g)}=2\mathrm{CO}_{(g)}\) | \(\log_{10}(q_C/[\%C])\) |
| \(\mathrm{O}_{(liq)}+\mathrm{CO}_{(g)}=\mathrm{CO_2}_{(g)}\) | \(\log_{10}(q_O/[\%O])\) |
| \(\mathrm{C}_{(liq)}+\mathrm{O}_{(liq)}=\mathrm{CO}_{(g)}\) | \(\log_{10}(p_{\mathrm{CO}}/([\%C][\%O]))\) |

The third reaction is the sum of the first two, so the third apparent
constant shares the same gas and assays. Here \([\%i]\) is the numeric mass
percentage (e.g. 0.443), not the mass fraction.

### Arithmetic and unresolved cells

Each printed value was bracketed by half its last printed digit. The checks
compare intervals for \(q_Cq_O(1+q_O)\) (the implied total pressure of the
two gases), each log against the gas and assays using \(p_{\mathrm{CO}}=q_Cq_O\),
and the sum of the two printed logs against the third. Interval overlap tests
rounding compatibility; they do not establish a common hidden set of values,
quantify experimental error, or adjudicate which printed column is wrong.

- Outside Table 5 and the four \(q_C=167\) rows of Table 4, the gas columns
  are compatible with a nominal 1 atm at printed precision. The \(167\),
  \(0.00585\) pairs imply about 0.983 atm if the gas consists of CO and CO₂
  alone; Fig. 4 explicitly includes the 167 group despite the 200–300
  range in §§1 and 3. Table 4 row 23, `SV 64`, prints \(2.510\) for
  \(\log_{10}K_1''\); the printed \(167\) and \(0.576\) imply \(2.462\).
- All 18 Nb rows print \(q_O=0.387\), incompatible with \(q_C=258\) near
  1 atm and with every reported \(\log_{10}K_2''\) and
  \(\log_{10}K_3''\). Using \(0.00387\) **only as a diagnostic** (as in
  other tables with \(q_C=258\)), both oxygen-related arithmetic checks
  become rounding-compatible in 11 of 13 paired rows. Exceptions are
  `ST 71` (row 5, reported \(-0.371/2.270\) vs derived
  \(-0.3665/2.2757\)) and `ST 80` (row 10, \(0.0892\) mass% O,
  \(-0.363/2.175\) vs \(-1.3627/1.1756\)). An oxygen number of
  \(0.00892\) would account for the `ST 80` offset but is not verified.
  `ST 81` (row 18) prints \(\log_{10}K_1''=2.223\) versus \(2.523\)
  using its \(q_C\) and carbon assay. The authors note stained Nb crucibles
  and possible oxide formation at high Nb and plot the heats they judged
  equilibrated in Fig. 5 without a heat-ID crosswalk.
- The other 83 \(\log_{10}K_1''\) entries and all non-Nb oxygen-related
  logs individually overlap the arithmetic from the rounded inputs. The
  printed log-sum check has two exceptions among the 62 paired rows:
  `SV 4` (Table 4 row 10, \(2.044\) vs \(2.042\)) and `SY 6` (Table 6
  row 4, \(2.350\) vs \(2.347\)). The Table 6 \(K_1''\) header prints
  \(p_{\rm CO}\) in the denominator instead of \(p_{\rm CO_2}\);
  Eq. (1) and the tabulated numbers support the same \(q_C/[\%C]\)
  interpretation as in the other five tables.

## Author reductions and shared evidence

[Tables 7–8](Suzuki1970-tables-7-8.csv) and the [section
equations](Suzuki1970-section-coefficients.csv) preserve separately printed
versions. In §4.1 the authors use a mole-fraction Henrian carbon convention
(\(N_i\) is mole fraction, \(a_C=\gamma_CN_C\), \(\gamma_C\to1\) at infinite
dilution in liquid Fe), neglecting oxygen's effect on carbon in that reduction:

\[
\log_{10}\gamma_C^j
=\log_{10}(q_C/N_C)-\left(3.975+6.40 N_C\right),\qquad
\epsilon_C^j=\partial\ln\gamma_C/\partial N_j.
\]

The baseline is the Fe–C–O result adopted from Ban-ya–Matoba [3]. The
tables' mass-percent \(\log_{10}K_1''\) cannot be subtracted directly from
that baseline. In Table 7, the alternative weight-percent reduction gives
\(\log_{10} f_C^j=e_C^j[\%j]+r_C^j[\%j]^2\) where a quadratic is reported;
\(a_C=f_C[\%C]\) on that Henrian scale. The last column is half the second
derivative, i.e. the polynomial coefficient itself. In §4.2 and Table 8,
\(a_O=f_O[\%O]\) on the infinitely dilute weight-percent scale in liquid Fe,
and the authors neglect the oxygen self-term:

\[
 \log_{10} f_O^j+\log_{10} f_O^{jC}
 =\log_{10}(q_O/[\%O])-\left(-0.0059-0.421[\%C]\right)
 =e_O^j[\%j]+r_O^{jC}[\%j][\%C].
\]

The cross term is used for Mo, V and Nb; the respective baseline terms
are taken from Matoba–Kuwana, Dastur–Chipman and Elle–Chipman. Such cross
terms depend on the borrowed baselines and the paper itself notes the
uncertainty in distinguishing them from experimental scatter. A dash in
the coefficient tables is retained as missing/not given. No coefficient
uncertainties are supplied.

In §4.3, \(K_3=p_{\rm CO}/(a_C a_O)\) with the two activities on the
mass-percent Henrian convention. For \(p_{\rm CO}=1\) the activity product
\(m=a_Ca_O\) differs from the concentration product \(m''=[\%C][\%O]\).
The paper gives \(\log_{10}m''=\log_{10}m'+s_j[\%j]\), where \(m'\) is the
Fe–C–O concentration product; the slopes and printed upper limits are in
the section CSV (including W's `±0.00`, which is printed notation, not a
standard error).

| Disagreement | Table | Text or figure |
|---|---|---|
| Ta \(\epsilon_C^{\rm Ta}\) | Table 7: −17.7 | §4.1.6: −177, consistent with \(2.303(-77)\), Fig. 6's slope and \(e_C^{\rm Ta}=-0.23\). |
| Nb \(r_C^{\rm Nb}\) | Table 7: −0.00024 | §4.1.5: −0.0024. The §4.1 second-order conversion from \(\epsilon_C^{\rm Nb}=-23.3\) gives about −0.000239 per squared mass%-point (using \(M_{\rm Fe}=55.845\) and \(M_{\rm Nb}=92.90637\)). |
| Co and Nb upper \(N_j\) | Table 7: \(<0.25\), \(<0.035\) | §§4.1.1/4.1.5: \(<0.24\), \(<0.034\). |
| Mo \(e_O^{\rm Mo}\) | Table 8: 0.0015 | §4.2.2: 0.005, explicitly attributed to Matoba–Kuwana; the cross coefficient is 0.013 in both. |
| Direction of concentration product change | English synopsis: P, Ni, Co decrease it; V, Nb, Cr, Mo increase it | §4.3 slopes and Fig. 14 support these directions (W is nearly flat). Japanese conclusion §5(3) reverses the listed groups. |

Fig. 15 summarizes the mole-fraction interaction representation and Fig. 16
the mass-percent representation. Figs. 1–6 and 7–11 plot reductions from
this work with author curves and earlier comparisons; Fig. 12 takes the Nb
cross term from that same oxygen series. Figs. 13–14 show the Co product
and alloy comparisons derived from the heats and earlier results. They
do not establish independent new assays or a complete heat crosswalk:
for instance, Table 2 includes one \(q_C=258\) heat outside the two groups
identified in Fig. 2. No curves or figure markers were digitized again.

## Citation audit and follow-up

The cited original papers remain separate sources. Bibliographic
identification below is not verification of their raw rows.

| Suzuki locator | Source and evidence lineage |
|---|---|
| [1], [2] | [Richardson–Dennis](Richardson1953-liquid-activities.md) (`Richardson1953`) and [Rist–Chipman](https://doi.org/10.1051/metal/195653100796) (`RistChipman1956FrenchLiquidFeC`): dilute liquid Fe–C gas studies, with overlapping Richardson–Dennis points in the Rist–Chipman reanalysis. Ref. [2] gives issue 10; the full volume is 53. Section 2 names Ban-ya–Matoba but points to [2]. |
| [3], §§4.1–4.2 | [Ban-ya–Matoba 1962](https://doi.org/10.2355/tetsutohagane1955.48.8_925) (`BanyaMatoba1962LiquidFeCO`) and related [1963 English edition](https://doi.org/10.2355/isijintoverseas.3.1_21) (`BanyaMatoba1963LiquidFeCO`). Compare the raw C/O assays and graphite-gas reference with the earlier 1961 chapter before treating any editions independently. Suzuki's Table 7 C self-term, \(14.7\), is consistent with \(6.40\ln10\) from that baseline. |
| [4], §§4.1.1–4.1.5 | [Fuwa–Chipman](https://www.onemine.org/documents/iron-and-steel-division-activity-of-carbon-in-liquid-iron-alloys) (`FuwaChipman1959LiquidCarbonActivity`): quoted carbon slopes Co 0.012, Mo −0.009, W −0.003, V −0.038 and Nb −0.060 on the weight-percent scale. Distinguish dilute gas runs from graphite saturation, and crosswalk the AIME and Japanese editions. |
| [5] | Richardson–Dennis, *JISI* **175** (1953), cited p. 257; the Cr paper is also cited at p. 275. Resolve the original pages and overlap with [Dennis's thesis](https://hdl.handle.net/10044/1/12505); this is distinct from [1]. |
| [6], Table 7 and Figs. 14–16 | [Goto–Ban-ya–Matoba](https://doi.org/10.2355/tetsutohagane1955.49.2_138) (`GotoBanyaMatoba1963LiquidCarbonOxygenNiCr`), the earlier Ni/Cr gas results (cited as [16] in the introduction). Check the [1961 proceedings](https://www.jstage.jst.go.jp/article/tetsutohagane1955/47/10/47_10_1322/_pdf), including a lead for combined Ni–Cr alloys and the Al quench addition at low gas ratios. Suzuki's Ni/Cr slopes and qualitative product plots add no new assays. |
| [7], Table 7 and Figs. 14–16 | [Ban-ya–Matoba, P](https://doi.org/10.2355/tetsutohagane1955.49.5_753) (`BanyaMatoba1963LiquidCarbonOxygenP`): compare the P gas equilibria at 1510/1560/1610 °C with the summarized 1560 °C slopes. The plotted product trend adds no new measurements. |
| [8], [9], [15] | Ban-ya–Chipman's *Sulfur in Liquid Iron Alloys* series (Part I, **242**, 940, printed **424**; Parts II–III, **245**, 133/391, with **193** printed for Part II) is a scale-conversion precedent in §4.1, cited there as [18]. [Lupis–Elliott](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol233.html) (`LupisElliott1965InteractionScales`) and [Wagner](https://books.google.com/books?id=fWkGAQAAIAAJ) (`Wagner1952ThermodynamicsAlloys`, cited as 1951) give interaction-parameter methods, not new heat data. |
| [10]–[12], §§4.2.1–4.2.3 | [Floridis–Chipman](https://www.osti.gov/biblio/4305517), [Matoba–Kuwana](https://doi.org/10.2355/tetsutohagane1955.51.2_163) and [Sakao–Sano](https://doi.org/10.2320/jinstmet1952.26.1_30) are earlier H₂/H₂O oxygen studies. Quoted Co slopes are 0.007/0.008/0.009 respectively; quoted Mo slopes are 0.0035/0.005 from the first two and W slopes 0.0085/0.0117. Check the 1600 °C calibration and the related [Matoba–Kuwana overseas edition](https://doi.org/10.2355/isijintoverseas.5.3_187) before pooling. |
| [13], [14], §§4.2.4–4.2.5 | [Dastur–Chipman](https://doi.org/10.1007/BF03397282), \(e_O^{\rm V}=-0.27\), and [Elle–Chipman](https://www.osti.gov/biblio/4840227), \(e_O^{\rm Nb}=-0.14\), supply the deoxidation baselines for the cross terms. OSTI dates the Nb paper 1961; Suzuki prints 1960. Recover the oxide equilibria and identify which values share the gas standard. |

The [C–Fe–O checklist](future-sources/C-Fe-O.md) tracks the shared baseline.
The [Ni](future-sources/C-Fe-Ni-O.md), [Cr](future-sources/C-Cr-Fe-O.md)
and [P](future-sources/C-Fe-O-P.md) checklists track the original series.
The highest-priority open checks are the 1962/1963 baseline crosswalk,
the 1963 Ni/Cr heats, and the V/Nb deoxidation baselines used in the
higher-order oxygen reduction.

## Conversion after liquid model coverage

The installed LC-steels thermodynamic XML has a Fe–C liquid; it does not
represent dissolved O or any of the six alloy additions below. Defer
`ACR_*` records until the intended liquid supports each full quaternary.
Review the Fe–C–O baseline and the relevant alloy subsystems at the
measured compositions before selecting what to fit.

| System checklist | Paired C/O/alloy assays | First reference heat to check | Conversion notes |
|---|---:|---|---|
| [C–Co–Fe–O](future-sources/C-Co-Fe-O.md) | 11 | Table 1 row 1, `ST 8` | Start here: paired assays and usable gas columns for both activities. |
| [C–Fe–Mo–O](future-sources/C-Fe-Mo-O.md) | 8 | Table 2 row 1, `ST 41` | Use printed gas quotients. The conflicting Table 8 and §4.2 slopes are separate comparisons. |
| [C–Fe–O–W](future-sources/C-Fe-O-W.md) | 6 | Table 3 row 1, `ST 51` | Retain distinct assays at repeated gas setpoints. |
| [C–Fe–O–V](future-sources/C-Fe-O-V.md) | 19 | Table 4 row 1, `SV 7` | Identify heats by table row. The four \(q_C=167\) runs have no O assay. |
| [C–Fe–Nb–O](future-sources/C-Fe-Nb-O.md) | 13 printed | None cleared | Resolve the gas-ratio column, disputed assays, and liquid/oxide status before choosing a reference or activating either activity series. |
| [C–Fe–O–Ta](future-sources/C-Fe-O-Ta.md) | 5 | Table 6 row 1, `SY 17` | The gas-derived O ratio is available even though the authors did not fit an oxygen coefficient. Keep the disputed Ta carbon slope separate. |

The [Fe–C–O](future-sources/C-Fe-O.md), [Ni](future-sources/C-Fe-Ni-O.md),
[Cr](future-sources/C-Cr-Fe-O.md), and [P](future-sources/C-Fe-O-P.md)
summaries provide no new paired heats in Suzuki. Use their own primary gas
and assay rows if assessing those systems.

### Relative activity recipe

For each eligible heat \(i\) and a verified reference heat \(r\) in the
same liquid series at 1833.15 K, use the gas columns from Tables 1–6:

\[
A_C = \frac{a_{C,i}}{a_{C,r}}=\frac{q_{C,i}}{q_{C,r}},\qquad
A_O = \frac{a_{O,i}}{a_{O,r}}=\frac{q_{O,i}}{q_{O,r}}.
\]

The equilibrium constants cancel at the shared temperature. \(A_k\) is
dimensionless and ESPEI's target difference is
\(\mu_{k,i}-\mu_{k,r}=RT\ln A_k\) in J/mol of component \(k\), using
`float(pycalphad.variables.R)`. This measures changes across the sampled
compositions at one temperature. It provides neither an absolute activity
standard nor an independent temperature dependence.

1. For both the sample and the reference, take the final paired C, O and
   alloy assays. State the quaternary Fe-by-difference approximation
   \(w_{\rm Fe}=100-w_C-w_O-w_j\) with minor stock impurities omitted, and
   compute \(x_k=(w_k/M_k)/\sum_\ell w_\ell/M_\ell\) using documented molar
   masses \(M_k\). Leave the 23 missing O assays unresolved. Review
   [arithmetic discrepancies](#arithmetic-and-unresolved-cells) in the
   input columns separately from discrepancies in the derived constants.
2. Encode the ratios as `ACR_C` and `ACR_O` with paired mole-fraction
   conditions, the nominal archive pressure of 101325 Pa, and a
   `reference_state` of `LIQUID` at the selected measured composition
   and the same \(T,P\). Cite the raw table rows and the reference heat;
   the reference's ratio to itself contributes no residual. Preserve
   repeated setpoints and the shared reference and gas-measurement
   dependence. Oxygen assay reproducibility concerns composition, not
   the uncertainty of the gas-derived activity.
3. Preflight the intended ESPEI likelihood on the target database. Check
   that both sample and reference use the measured liquid and give finite
   C and O chemical potentials. In ESPEI 0.9.1 the activity likelihood
   uses its candidate phase list for samples; `"phases": ["LIQUID"]` in a
   record does not restrict that calculation by itself. Check row counts
   and compare \(RT\ln A_k\) with the target chemical-potential differences
   ESPEI constructs. Do not count the published coefficients,
   \(\log K_i''\), or the C–O product as extra observations.

## Disposition

Six disabled `EQUILIBRIUM_C_WT_PCT_CO_CO2` records carry the printed carbon
assay as `values`, with aligned raw gas, O, alloy and apparent-constant
columns in `source`. Ten disabled `HENRY_C_EPSILON` records carry the
Table 7 value as printed, the associated coefficient tables and any section
equations under `source`. They include the [C baseline](../datasets/3-ternary/C-Fe-O/evaluated/),
and the [Ni](../datasets/4-quaternary/C-Fe-Ni-O/evaluated/),
[Cr](../datasets/4-quaternary/C-Cr-Fe-O/evaluated/) and
[P](../datasets/4-quaternary/C-Fe-O-P/evaluated/) literature summaries.
Section data retain their strict upper bounds and conflicts; the reused Ni,
Cr and P product curves have no additional printed numerical rows to archive.

The composition axes in these disabled JSONs are schema indices. The assays
stay on their measured mass-percent basis, and missing O remains unknown.
Activity conversion awaits the liquid coverage described above. Stock ESPEI
does not fit the gas-imposed assay or the author-reduced coefficients in
their reported form. The reductions share the raw heats and inherited
baselines. The study supplies no new unalloyed Fe–C–O heats, binary Fe–C
phase boundary, liquid mixing calorimetry or heat capacity.
