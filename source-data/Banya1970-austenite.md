# Ban-ya, Elliott and Chipman (1970): carbon in binary austenite

*Metallurgical Transactions* **1**(5), 1313–1320,
[DOI 10.1007/BF02900248](https://doi.org/10.1007/BF02900248), `Banya1970`.
The supplied eight-page scan agrees with the publisher citation.
SHA-256 `62b1843dc6adffac823d69a412bcae5883b4877f9f051e8194c3752aaa7a47d3`.
Table entries, flags, figure axes and captions were checked on the
rendered pages. This paper extends the authors' [1969 1150 °C
study](Banya1969-austenite.md);
its original 1150 °C table is not printed here.

## Table I: primary CO/CO₂ runs

The [raw transcription](Banya1970-table-I.csv) keeps all **41** run IDs,
printed precision and the two asterisks (p. 1313, PDF p. 1). Within each
isotherm, order is as printed. The experiment pairs carbon analysis of
iron foils with a CO/CO₂ gas equilibrium, \(\mathrm{CO_2(g)+C(FCC)\to
2CO(g)}\); the experimental method is referred to Ref. 1. No absolute
run pressures, per-run analytical error bars, or separate inlet/outlet
values are tabulated here. The authors report that the gas at the
specimen agreed closely with the inlet at 1150 °C; they did not repeat
that check at higher temperatures. They observed CO decomposition in
the outlet at high CO/CO₂, and near agreement at low ratios. This makes
the high-temperature composition slope less certain, but does not
establish a row-specific correction. Preserve the 162.0/159.0 inversion
(runs 51/52), both 970.0 entries (46/47), and both 0.12 wt% entries
at 1400 °C (100/65).

| Temperature | Raw rows | Disposition |
| --- | ---: | --- |
| 900 °C (1173.15 K) | 9 | Enabled `ACR_C`. Run 89 is unstarred; \(a_C=0.99737\) at 1.23 wt% C is near saturation and above the **evaluated** 1.20 wt% solvus composition. It is not a measured tie line. |
| 1000 °C (1273.15 K) | 12 | Ten enabled `ACR_C` rows. Runs 75* and 70* (1.50 and 1.55 wt% C) are separate gas-imposed graphite-saturation endpoints, not activity rows. |
| 1300 °C (1573.15 K) | 14 | Enabled `ACR_C`. Keep this group distinguishable for a later high-temperature sensitivity; do not invent per-run errors or weights. |
| 1400 °C (1673.15 K) | 6 | Raw quotients only. Eq. [7] is stated for 1000–1600 **K**, not °C; no higher-temperature graphite calibration was verified. Table II has no reported slope at this temperature. |

The four `C-FE-RP_CO_CO2-FCC_A1-*-Banya1970-table-I.json` records in
[`activity/FCC_A1`](../datasets/2-binary/C-Fe/activity/FCC_A1/) retain
all rows and are disabled because the raw quotient is a custom observable.
The three corresponding `ACR_C` records are the **33** eligible
gas-derived FCC activities. The separate [enabled saturation
record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-Banya1970-table-I-saturation.json)
keeps both compositions without averaging them. The footnote explicitly
says the printed quotient (150.0 for each) is **for graphite**. These
are reported saturation compositions with gas imposing the carbon
potential, not proof of solid graphite contact and not two independently
measured gas calibrations. Only the FCC endpoints are specified; the
graphite endpoints are `null`. Do not also fit them as \(\,q/150.474\).

### Reference and composition reduction

For the graphite reaction \(\mathrm{CO_2(g)+C(graphite)\to2CO(g)}\),
define \(q=(p_{\rm CO}/p^\circ)^2/(p_{\rm CO_2}/p^\circ)\).
The table omits a unit for \(p_{\rm CO}^2/p_{\rm CO_2}\); its
numeric scale, the Eq. [7] calibration, and the comparison to Smith
are consistent with atm (so the printed quotient numerically equals
\(q\) at \(p^\circ=1\) atm). The gas standard is distinct from the
working pressure. The JSON uses nominal \(P=101325\) Pa for indexing;
no pressure correction or inference of run-resolved pressure is made.

The [disabled reference record](../datasets/1-unary/C/equilibrium-thermochemical/Banya1970/C-KP_CO_GRAPHITE-GRAPHITE-Banya1970-eq-7.json)
stores the three in-range calibration values from Eq. [7] (p. 1315,
PDF p. 3): \(\log_{10} K_{\rm gr}=-9460/T-1.26\log_{10}T+13.52\),
where \(T\) is in K. This is a literature-based reference, not a fit to
the alloy runs. The reduction is \(a_C=q/K_{\rm gr}\) at the **measured**
composition. It does not evaluate the alloy fit in Eq. [9], and does
not use the infinite-dilution standard in Eqs. [2]–[5]. \(a_C\) is
dimensionless, relative to pure graphite at the same \(T,P\).
Use \(RT\ln a_C\) for the chemical-potential difference in J/mol **C**;
map `GRAPHITE` to `GRAPHITE_A9` explicitly for LC-steels.
On the tested engine, use a separate unary graphite calculation
instead of passing Fe to the stock ESPEI reference evaluation
([FCC compatibility check](Lobo1976-austenite.md#disposition-of-table-i-rows)).

Use \(T=t_{^\circ\rm C}+273.15\), \(w=\mathrm{wt\%\,C}/100\), and
\(X_C=(w/12.011)/[(w/12.011)+(1-w)/55.845]\), with molar masses in
g/mol. Neither the atomic ratio \(y_C=n_C/n_{\rm Fe}=X_C/(1-X_C)\)
nor \(z_C=y_C/(1-y_C)\) is \(X_C\). There is no blank correction
reported here; do not borrow Smith's.

At 1000 °C the paper's \(K_{\rm gr}=150.4744\) is higher than Smith's
direct value 138.6 (and close to the Wagman value 151 quoted in Smith's
Table IV). Using Smith's direct rather than Ban-ya's Eq. [7] on the
same quotient would raise \(\mu_C-\mu_C^{\rm graphite}\) by about
0.87 kJ/mol C for the entire isotherm. This is a shared reference
shift, not row scatter or a recommendation to change the reference.
Ban-ya reports a Smith offset of 0.02–0.03 in \(\log_{10}K\) in its
discussion of Fig. 2; do not use that narrative range as a fixed
correction.

### Table II: uncertainty of fitted intercepts and slopes, not of runs

Table II (p. 1313/PDF p. 1) reports least-squares \(1\sigma\) limits
for \(\log_{10}K'(z)=\log_{10}K+0.434\theta_C y_C\), with
\(K'(z)=q/z_C\). These statistics reuse Table I and the earlier 1150 °C
series; the intercept \(K\) is for dilute austenite, **not**
\(K_{\rm gr}\). Do not use these limits as independent observations,
per-run standard deviations or fitting weights.

| °C | \(\log_{10} K\) | \(0.434\theta_C\) |
| ---: | ---: | ---: |
| 900 | 2.634 ± 0.010 | 3.13 ± 0.2 |
| 1000 | 3.070 ± 0.010 | 3.00 ± 0.15 |
| 1150 | 3.585 ± 0.011 | 2.76 ± 0.1 |
| 1300 | 4.08 ± 0.016 | 2.50 ± 0.3 |
| 1400 | 4.28 ± 0.03 | — |

## Legacy Fig. 8 activities

Fig. 8 (p. 1318/PDF p. 6) plots **\(y_C\)** on the abscissa and
**\(\log_{10}(a_C/z_C)\)** on the ordinate. Open symbols are reductions
of the gas data, including the 1969 runs at 1150 °C; the lines are
Aaronson–Domian–Pound model predictions with \(w=1800\) cal/mol.
There is no 1400 °C series in this figure. The four legacy
`banya1970activities*` files (9/12/25/13 points at 900/1000/1150/1300 °C)
say “curve taken from Figure 8,” but the stored values are consistent
with digitized **symbols**, not four independently sampled smooth
curves. In the 900/1000/1300 °C files, compositions resemble the
plotted \(y_C\), not atomic mole fractions. The stored activity divided
by that plotted coordinate is also consistent with \(a_C/z_C\), as if
the back-conversion multiplied by \(y_C\) rather than \(z_C\). For
example, for run 89 the stored pair is about (0.05802, 0.93988);
Table I gives \(y_C=0.05790\), \(X_C=0.05473\) and \(a_C=0.99737\).
The 1000 °C digitization includes both starred runs as ordinary
activities; 1300 °C has fewer points than Table I. Do not attempt
to repair or pool these files. Use the tabulated primary runs,
including the [1969 Table II archive](Banya1969-austenite.md#table-ii-primary-runs)
for 1150 °C. The same composition and activity basis problem is
consistent with the 1150 °C digitization. No new figure digitization
was needed.

## Table III and Fig. 4: evaluated limits, not new tie lines

The [raw Table III](Banya1970-table-III.csv) (p. 1315/PDF p. 3) retains
both printed composition columns and all **12** rows. Only the graphite
branch is solved from the authors' Eq. [9],
\(\log_{10}a_C=3770/T+2.72\log_{10}T-10.525+3860y_C/T+\log_{10}z_C\),
at \(a_C=1\). It shares the gas runs, earlier dilute gas work, Gurry
solubilities and the Benz–Elliott solidus extrapolation used to constrain
the activity equation. The text emphasizes two Gurry determinations
whereas Fig. 3 shows three squares attributed to Gurry; do not assign
those symbols to individual Gurry specimens by assumption. The separate
solidus branch is a slightly curved representation of Benz–Elliott,
extrapolated to the authors' 1153 °C stable eutectic. It is not a
transcription of Benz–Elliott's measured diffusion-couple series.

The [legacy Table III JSON](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-LIQUID-banya1970.json)
uses the printed \(y_C\) as \(X_C\), lists 1493 °C as 1766.16 K rather
than 1766.15 K, and represents the 1153 °C invariant twice as pairwise
rows. The [new disabled comparison
record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-GRAPHITE-LIQUID-Banya1970-table-III-evaluated.json)
uses \(X_C=y_C/(1+y_C)\) from the more precise ratio column. It stores
11 states: Fig. 4 assigns the 740 °C graphite eutectoid (α/FCC/graphite),
the single 1153 °C graphite eutectic (FCC/liquid/graphite), and the
1493 °C peritectic (δ/FCC/liquid). Only FCC compositions are given in
Table III. For instance at 1153 °C, \(y_C=0.0981\), \(X_C=0.0893361\),
2.07 wt% C as printed. The text's **2.08 wt% C** is the curved
extrapolation of Benz–Elliott discussed in constructing the activity
equation, not another measured eutectic. Ban-ya and Benz–Elliott
share the 1153 °C anchor; their evaluated FCC compositions differ and
are not independent measurements. Likewise the 740 °C result is not
another measurement of Wells's 738 °C eutectoid.

Fig. 4 also replots Mehl–Wells α/FCC, Wells and Gurry graphite,
Buckley–Hume-Rothery liquidus and Smith's cementite solvus. The two
legacy `*Buckley163.json`/`*buckley1963.json` files had identical
conditions and five endpoint arrays from Fig. 4. Both were replaced
with a single [primary-source record](Buckley1960-liquidus.md) from
Buckley–Hume-Rothery's 1960 Table I. The five points belong to the
austenite liquidus; comparing the triangles with the stored values
indicates that the digitization had already converted \(y_C\) to
\(X_C\). The metastable 1147 °C label comes from the 6 °C offset
discussed by Darken–Gurry, not a new observed eutectic or a
liquid–cementite solubility series.

Fig. 7 derives cementite formation Gibbs energy assuming Fe₃C
stoichiometry, from the austenite carbon and iron activities plus
Smith's solvus, Scheil et al.'s gas equilibrium and the inferred
metastable eutectic. The natural formation reference for that
reduction is pure **FCC** Fe and graphite (Eq. [17] applies to FCC):
\(3RT\ln a_{\rm Fe}+RT\ln a_C\) per mole of Fe₃C formula units,
before any change of Fe reference or division by four. This is not
independent Browning or calorimetric evidence and does not justify a
nonstoichiometric cementite model. Figs. 1–3 and 5–6, Eqs. [3]–[34],
and Tables IV–V reuse or model the same measurements or literature;
in particular the inferred partial enthalpy, entropy and heat capacity
are not independent calorimetry. No new targets were generated from them.

## Citation and overlap audit

| Refs. | Source and follow-up |
| --- | --- |
| [1] | [Ban-ya 1969](Banya1969-austenite.md), *Trans. Metall. Soc. AIME* **245**(6), 1199–1206. Original 1150 °C Table II and its graphite reference are archived separately. Fig. 8 reuses the runs despite its Table I caption. |
| [2–3,13–15] | `DunwaldWagner1931`, `Smith1946`, Takahashi (1926, *Sci. Rep. Tohoku Imp. Univ.*, ser. 1, **15**, 157) and Becker (1930, *J. Iron Steel Inst.* **121**, 337) are primary gas leads; Fig. 2 uses earlier reductions of Dünwald–Wagner (reported ±7 °C, not a Ban-ya error) and Smith. Chipman (1934, *Trans. ASM* **22**, 385–436) is a **secondary** source guide to the same early runs. Use the [separate reduction of Smith's original FCC tables](Smith1946-carbon-activities.md#fcc-reduction-of-tables-ii-and-iii), not the replot. |
| [4–5] | `Coughlin1954` and `ElliottGleiser1960` are **secondary** sources behind Eq. [7]. Trace graphite/CO/CO₂ values, range and pressure convention and check shared evaluations before treating any as a reference sensitivity. Elliott–Gleiser is also cited by Lobo–Geiger for methane, not a shared alloy run. |
| [6–9,11–12] | `Gurry1942`, `Benz1961`, `Wells1938`, `Smith1959`, `Mehl1937` and `Buckley1963` are sources behind Fig. 4. The p. 1314 prose shifts the Gurry/Benz numbers by one; the reference list and following page identify them. Retain the three [Gurry sealed-tube](Gurry1942-graphite-solubility.md) observations independently of the Table III model, not the toluene series. Use [Buckley's primary 1960 table](Buckley1960-liquidus.md) and the [Benz–Elliott Table IV assays](Benz1961-austenite-solidus.md#table-iv-diffusion-couples) instead of their replots; see the separate [Wells audit](Wells1938-graphitization.md). |
| [10,16–18] | Scheil–Schmidt–Wünning (*Arch. Eisenhüttenw.* **32**, 251–260, 1961) is a **primary** lead for separate FCC and cementite-buffered gas runs. Schürmann–Schmidt–Wagener (*Giesserei* **16**, 91–98, 1964, as cited) is a **secondary** route to parts of the same evidence; check for any genuinely new runs. Chipman [17] prints 1957 with vol. 239, pp. 2–7; the AIME index and Ban-ya 1969 [3] resolve this to `Chipman1967AusteniteCementite`. [Darken–Gurry 1951](DarkenGurry1951-cementite.md) is the **secondary** eutectic offset source and does not verify a new invariant. |
| [19–26] | Darken–Smith [19] is the modeling appendix to Smith 1946; not independent. Aaronson–Domian–Pound [20] and McLellan et al. [25] are model comparators for Fig. 8/Table V; Gallagher et al. [26] is the [Monte Carlo calculation](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol245.html) replotted in Fig. 9 (caption misnumbers it [28]). Lacher [21], Fowler–Guggenheim [22], Moon [23] and Takeuchi–Kachi [24] are model background. Takeuchi–Kachi's quoted energies already use Smith. These works can guide interpretation of interactions and site blocking, not add measurements. |
| [27] | N. J. **Petch** (*J. Iron Steel Inst.* **149**, 143–150, 1944; reference list reads “Perch”, prose “Petch”) is a structural lead. Verify lattice-parameter evidence before attributing composition changes to cementite. |

See the [C–Fe checklist](future-sources/C-Fe.md#fcc-activities-and-solid-boundaries)
for the next primary and secondary audits and the [unary C checklist](future-sources/C.md)
for the gas-reference sources. This audit left the Ban-ya dataset flags
and values unchanged. For a new audited assessment, use explicit file
selection, not all enabled files or all records with `bibtex: Banya1970`.
No fit or database update was performed.
