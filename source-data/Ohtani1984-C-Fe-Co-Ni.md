# Ohtani, Hasebe and Nishizawa (1984): Fe–C, Co–C and Ni–C

*Transactions of the Iron and Steel Institute of Japan* **24**(10), 857–864,
[DOI 10.2355/isijinternational1966.24.857](https://doi.org/10.2355/isijinternational1966.24.857),
`OhtaniHasebeNishizawa1984`. The supplied eight-page scan matches the
[J-STAGE citation](https://www.jstage.jst.go.jp/article/isijinternational1966/24/10/24_10_857/_article/-char/en).
Inspected PDF SHA-256: `bcdc420a1ae84f4f0cafa5fe09b8df1c8dd4f2c380f05d91383fa7c4b6e067f4`.

This paper is a joint thermodynamic assessment, not an independent set of
activity runs. Table 1 (p. 859/PDF p. 3) lists selected references and
temperature groups, not the 149 individual Fe–C inputs or their weights.
Table 2 gives evaluated parameters. No selection, flag, unary reference,
or installed model was changed; no optimization or model evaluation was
performed in this ingestion.

## Extracted observations and calculated comparisons

**Primary tables now available:** [Hasebe et al. (1985)](Hasebe1985-carbon-solubility.md)
resolves ref. 42 for these branches. Use its tables instead of the 36
plot readings below. The original, disabled digitized records are
retained unchanged to preserve provenance; they are not holdout data
independent of the 1985 tables.

| System | Held diffusion-couple comparison | Other disabled records |
| --- | --- | --- |
| [C–Fe](../datasets/2-binary/C-Fe/zpf/) | 5 FCC-side α/γ endpoints (Fig. 8); Fig. 9 has 5 BCC-side α/γ, 4 BCC/graphite and 7 BCC/cementite endpoints | 5 calculated invariants from the annotations in Figs. 7–10 |
| [C–Co](../datasets/2-binary/C-Co/zpf/) | 8 FCC/graphite points (Fig. 11) | Calculated eutectic and separate Table 1 literature eutectic summary |
| [C–Ni](../datasets/2-binary/C-Ni/zpf/) | 7 FCC/graphite points (Fig. 12) | Calculated eutectic and separate Table 1 literature eutectic summary |

The 36 digitized points are the separately identifiable symbols attributed
to **ref. 42**, cited as “to be submitted.” The likely primary publication is
[Hasebe, Ohtani and Nishizawa (1985), *Metall. Trans. A* **16**, 913–921](https://doi.org/10.1007/BF02814843).
Its publisher abstract confirms the same authors, diffusion-couple method,
and bcc Fe and fcc Co–Ni scope; the full article was not accessible for
matching rows, specimen conditions or uncertainties. Treat the two papers'
ref. 42 observations as shared evidence, not separate experiments. The
1984 figures do not give any ternary Co:Ni ratios. In Fig. 8 the printed
α/α+γ label does not identify the measured side: the symbols are on the
**austenite-composition** side at ~0.16–0.68 wt% C, whereas Fig. 9 shows the
ferrite side. Keep these branches separate; matching temperatures do not
identify paired specimens. Leave the partner composition `null` in each
digitized record, including graphite and cementite.

[Raw marker centers](Ohtani1984-ref42-markers.csv) use local pixels (x right,
y down) of 300 dpi grayscale `pdftoppm` renders of the supplied PDF. The
crops are `900x1110+300+320` (Fig. 8), `900x1110+1370+320` (Fig. 9),
`905x1020+105+700` (Fig. 11) and `960x1240+625+1930` (Fig. 12). The
[replay](generate_ohtani1984.py) specifies the left-axis zero positions,
bottom and top Celsius calibration, and the horizontal span of the
**linear wt%** axis. It compensates for the small left-axis skew in
Figs. 9, 11 and 12. The upper at.% axes are not used. Pick the round
marker center, not the stem (Fe) or fitted curve; skip the crowded 850 °C
Ni group where the ref. 42 point cannot be separated confidently from
neighboring symbols. For Fe use the discrete temperatures from Table 1
(Fig. 8 and Fig. 9 α/γ: 740, 750, 775, 800, 850 °C; graphite:
550, 600, 650, 700 °C; cementite: 500, 550, 600, 650, 675, 700, 720 °C).
For Co and Ni the table gives only the 800–1150 °C range: the JSON
temperatures are **axis estimates**, not recovered furnace setpoints.
Conservatively allow about ±5 °C and ±0.02 wt% C for the Co/Ni graph
readings, ±0.02 wt% C for Fig. 8 and ±0.0005 wt% C for Fig. 9.
These are reading tolerances, not observed experimental error bars or weights.
All ref. 42 records remain disabled pending the full companion study.

The [invariant transcription](Ohtani1984-invariants.csv) preserves the
printed labels and bases. For Fe–C the model gives 1494 °C (peritectic),
1154/1147 °C (graphite/cementite eutectics) and 740/727 °C
(graphite/cementite eutectoids). The Co and Ni **calculated** graphite
eutectics are 1310 and 1321 °C. Do not confuse these with Table 1's
1319 °C / 2.68 wt% C (Co) and 1314 °C / 1.96 wt% C (Ni), attributed to
Turkdogan et al. [47]. Table 1 does not name the phase associated with
that composition column, so it stays in metadata, not a phase endpoint,
until the primary paper is checked. Other printed unary/diagram labels
(including the metastable Fe₃C maximum in Fig. 10) are not new observations.
No curves were sampled as new data.

For all archived compositions, \(w\) is the printed or digitized wt%
divided by 100 and \(X_C=(w/M_C)/(w/M_C+(1-w)/M_M)\), with
\(M_C,M_\mathrm{Fe},M_\mathrm{Co},M_\mathrm{Ni}=12.011,55.845,58.933194,58.6934\)
g/mol. Use \(T[\mathrm K]=t[{}^\circ\mathrm C]+273.15\). Pressure is not
specified for these phase-equilibrium records; 101325 Pa is a nominal
index only, with no pressure dependence or correction.

## Model and calibration transcription

The [source JSON](Ohtani1984-model-transcription.json) transcribes Table 2,
Eqs. (17)–(18), and the “Supplement to Omissions” (p. 864/PDF p. 8).
These are coefficients, not measurements or sampled values at an invented
temperature. No TDB or runnable model was constructed.

For host \(M=\mathrm{Fe,Co,Ni}\), let \(x\) be the carbon atom fraction,
\(r=c/a\) the number of interstitial sites per host atom, and
\(y=x/[r(1-x)]\) the carbon site fraction. Eqs. (3)–(8) use \(r=3\) for
BCC Fe and \(r=1\) for FCC or liquid. Written relative to the source's
pure host and graphite, Eq. (4) is
\[
G=(1-x)G_M+x(G_C^{\mathrm{gr}}+\Delta G_C)-L_{\mathrm{CV}}xy
+rRT(1-x)[y\ln y+(1-y)\ln(1-y)]+\Delta G_{\rm mag}.
\]
Here \(G\) is per mole of atoms, \(\Delta G_C\) is the graphite-relative
infinite-dilution term in J/mol C, and \(L_{\mathrm{CV}}\) is the paper's
carbon–vacancy coefficient in its Eq. (4) normalization (J/mol). For
phases with an explicit magnetic correction, the host and carbon terms
in the first part are paramagnetic. The graphite-relative carbon
chemical potential without that correction is
\(\Delta\mu_C=\Delta G_C-2L_{\mathrm{CV}}y+RT\ln[y/(1-y)]\)
in J/mol C (Eq. (8) or (14)). Missing coefficients are not fitted zeros;
the paper describes neglecting the FCC interaction contribution for Co
and Ni, and Table 2 does not tabulate a BCC interaction coefficient.

For BCC Fe and analogously FCC Co, the proportional-conversion term
(Eqs. (9), (10), (13), with the carbon dilution factor \(m_C=1\)) is
\[
T_C=T_{C,0}+\Delta T_C x,\quad T^*=T T_{C,0}/T_C,\quad
\Delta G_{\rm mag}=(1-x)\frac{T_C}{T_{C,0}}\,
     \Delta G^{M}_{\rm mag}(T^*).
\]
\(T_{C,0}\) is the pure-host Curie temperature in K and \(\Delta T_C\)
is the tabulated slope in K per unit \(x\), **not** a shift at every
composition. \(\Delta G^{M}_{\rm mag}\) is the pure-host term in J/mol
element; the paper refers to its earlier magnetism treatments [11,12]
rather than tabulating a complete transferable unary function. For BCC,
Eq. (25)'s total dilute coefficient adds
\(\Delta H^{\mathrm{Fe}}_{\rm mag}(T)\Delta T_C/T_{C,0}\) to the
paramagnetic coefficient (enthalpy per mole Fe). These are coupled
historical fit terms, not justification to change the present dilute BCC
trial or import a carbon-dependent magnetic parameter. Table 2 does not
resolve a Ni magnetic shift. The unary lattice differences in the
supplement are per mole of element; they are not replacements for the
installed functions.

The source's cementite function is
\[
\frac{G_{\mathrm{Fe_3C}}-3G_{\mathrm{Fe}}^{\mathrm{FCC}}-G_C^{\mathrm{gr}}}{4}
=\frac{-8900+141.1T-18.99T\ln(T/\mathrm K)}{4}
\quad[\mathrm{J/mol\ atoms}].
\]
The numerator is the Table 2 expression in J/mol **formula units**,
referenced to FCC Fe, not BCC Fe. Do not apply this offset to the detached
cementite model. The paper reports minimizing squared deviations of
linear equations derived from the boundary and activity conditions
(Eqs. (19)–(24)); per-row choices and weights are not printed. Co and Ni
activity points were not used for the parameter evaluation (p. 861).

For the cited JANAF second edition reference [13], the paper prints
\(\ln K_1=20.65-20062\,\mathrm K/T\) for
\(\mathrm{C(gr)+CO_2(g)\rightarrow2CO(g)}\), and
\(\ln K_2=-13.28+10970\,\mathrm K/T\) for
\(\mathrm{C(gr)+2H_2(g)\rightarrow CH_4(g)}\).
Eq. (15) uses \(a_C=q/K\), with partial pressures understood relative to
the reference pressure (1 atm in the cited JANAF edition).
The paper does not state uncertainty or validity ranges for the two
approximations. Eq. (17) shares JANAF evidence with
[Bradley's calibration](Bradley1978-graphite-calibration.md); it is not
independent and does not by itself resolve the Ban-ya 1400 °C hold.
Eqs. (17)–(18) were not used to re-reduce any alloy data.

## Source overlap and next checks

| Locator | Attribution and disposition |
| --- | --- |
| Table 1 and Figs. 1, 3: FCC Fe activities | Selected Smith [15] CO–CO₂ at 800/1000 °C, Bungardt [19] CH₄–H₂ at 1000 °C, Ban-ya 1969 [23] at 1150 °C and Ban-ya 1970 [24] at 900/1000 °C. Fig. 1 compares Smith gas methods and Bungardt methane in the authors' transformed \(y_C\) coordinates, not new points. Fig. 3 also plots Smith, Schenck–Frohberg–Jaspert [20] and Lobo–Geiger [25], not necessarily inputs. Its Ban-ya legend cites [23] despite the 800/1000/1200 °C comparison; do not assign the points to a particular Ban-ya table by eye. [25] has the wrong year (1968); the pagination identifies `LoboGeiger1976Austenite`. Ellis [18] and Hawkes–Morris [22] are citations, not reproduced independent rows; [22] misspells Hawkes and gives wrong initials for Morris. |
| Table 1 and Fig. 4: liquid Fe activities | `Richardson1953` [31], Ban-ya–Matoba [34] (only <1% C in the selection) and Mori et al. [35] were selected; El-Kaddah–Robertson [36] is a comparison in Fig. 4. The Mori symbols are at 1550 °C, not the caption's 1560 °C. Check original gas, composition and temperature scales, including the legacy Richardson files, before using any for a liquid assessment. |
| Table 1, Figs. 7–10: Fe–C boundaries | Benz–Elliott [2] (FCC solidus), Buckley–Hume-Rothery **1960** [58] (liquidus), Schenck–Perbix [59] (liquid/graphite), and Scheil–Schmidt–Wünning [17] (FCC/graphite and FCC/cementite) are distinct inputs. Chicco–Thorpe [43,44] and Ruer–Goerens [57] appear in Fig. 7; check which branches and whether assessed vs measured. Fig. 8 ref. [60] says Mehl–Wells in the legend but “Darken and C. Wells” in references; volume 125 p. 429 matches `Mehl1937`, not a new source. Darken–Gurry [61] is a secondary reduction; use already audited [Smith 1959](Smith1959-cementite-solubility.md) [62] and check Heumann–Große-Wördemann [63] in the primary paper. Fig. 9 also shows Smith [15,46], Stanley [45] and Dijkstra [38]; the paper does not adopt the internal-friction series [38–41,54] for the ferrite fit. Do not conflate Swartz 1969 [54] with Swartz 1967. |
| Table 1, Figs. 6, 11–12: Co and Ni | Turkdogan–Hancock–Herlitz [47], Kojima–Sano [48] and Schenck–Frohberg–Steinmetz [49] cover liquid graphite saturation in both; Daines–Pehlke [50] is a Co comparison and Hashimoto–Kawai [51] supplies Co liquidus evidence. Check the primary tables for specimen identity, exact temperature, phase and alloying additions rather than splitting crowded mark clusters. Schenck–Frohberg–Jaspert [20], Rao–Nicholson [52], Dunn–McLellan–Oates [53], Wada et al. [55] and Smith (1960) [56] also appear in the solid-phase evidence; Fig. 6 plots Ni activity comparisons already attributed to [20,55,56]. None measures a new Ni activity in this PDF. Keep these distinct from Bradley's independent Ni runs and from his re-reductions. |
| Figs. 2, 5, 7 and p. 864 | Chipman [4] and Ågren [6] are model comparisons with shared Fe–C data; use their original reference conventions. Ref. [7] is the sublattice formalism, [11,12] are proportional-conversion model precedents, and [64] (`Orr_1967_thermody_functio_iron`) and [65] (`Hultgren1973`) are unary evaluations behind the supplement, not new experiments. |

Open items are tracked for [C–Fe](future-sources/C-Fe.md),
[C–Co](future-sources/C-Co.md), [C–Ni](future-sources/C-Ni.md),
[C–Co–Ni](future-sources/C-Co-Ni.md), and the [gas references](future-sources/C.md).
Run `python3 source-data/generate_ohtani1984.py --check datasets` to check
the records without rewriting them, and `espei --check-datasets datasets`
for repository schema validation.
