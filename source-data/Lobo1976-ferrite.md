# Fe–C ferrite datasets before fitting

The initial audit covered the 24 pre-existing binary JSON records
listing `BCC_A2` in `datasets/2-binary/C-Fe` (19 enabled, five disabled
at that revision). The follow-up cleanup disables superseded BCC
records, enables the audited Smith activity reduction, and consolidates
two evaluated invariants for comparison only. No fit or historical
assessment was rerun. **Do not recursively load all enabled Fe–C
files as the new fit selection**.

## Lobo and Geiger (1976): use Table I, not Figure 1

J. A. Lobo and G. H. Geiger, *Metallurgical Transactions A* **7A**,
1347–1357, [DOI 10.1007/BF02658820](https://doi.org/10.1007/BF02658820),
`Lobo1976`. The supplied 11-page copy (SHA-256
`a1fcdfe45d64cff16d1035e75f0ace34a5cedf1b225499f099d1802dbfa7869b`)
prints September 1976; the Springer landing page reports August 1976.
Volume, pagination, title and authors agree. The [raw Table I
transcription](Lobo1976-ferrite-table-I.csv) keeps all 37 rows in printed
order, with blank cells, printed precision and visible superscripts.
Table I and Fig. 1 are on p. 1350 (PDF p. 4). The printed `b` quotient
flags align with arrowed limits in Fig. 1, though Table I's footnote
only defines composition superscripts `c` (carburized) and `d`
(decarburized). An unmarked approach is left unspecified. For the
753 °C and 783 °C endpoints, p. 1354 (PDF p. 8) also confirms the
tabulated ferrite composition.

The binary runs used 99.98% Fe foils on a Cahn electrobalance in
flowing CH₄–H₂ at a reported total pressure of **1 atm** (p. 1349/PDF
p. 3). The reported weight gains assume a zero line obtained by
decarburization in hydrogen. Five decarburized specimens checked by
combustion had no detectable carbon (<0.0005 wt% C; p. 1353/PDF
p. 7); do not apply Smith's blanks to this series. The authors
estimated ±1 °C, ±1% gas-ratio control and ±2% weight-change
uncertainties (p. 1357/PDF p. 11), not independent per-row standard
deviations. Individual specimen IDs are not attached to Table I
rows. In particular, preserve both 727 °C determinations at 0.0090
and 0.0089 wt% C, rather than sorting, averaging or fitting away the
carburizing/decarburizing difference.

The paper calculated its \(K_{\mathrm{eq}}\) from interpolated values
in Elliott–Gleiser (Ref. 14, `ElliottGleiser1960`); it did not measure
its own graphite gas equilibrium. Its atmosphere-based
\(p_{\mathrm{CH_4}}/p_{\mathrm{H_2}}^2\) column is in atm⁻¹, so at the
1 atm standard the numeric column is the dimensionless \(q\) for
\(\mathrm{C(graphite)+2H_2(g)\rightarrow CH_4(g)}\).
Both \(a_C=q/K_{\mathrm{eq}}\) and \(a_C\) as printed are dimensionless.
Use the **printed activity**, not a second reduction of rounded
columns; the printed \(K\) values are retained as part of the primary
table. For comparison on an energy basis,
\(\Delta\mu_C=RT\ln a_C\) is in J/mol **C**, not J/mol alloy.
`GRAPHITE` means pure graphite at the same \(T,P\); map it explicitly
to `GRAPHITE_A9` in LC-steels. The JSON uses \(T=t_{\!^\circ\mathrm C}+273.15\)
and \(x_C=(w/12.011)/[(w/12.011)+(1-w)/55.845]\) with \(w\) the
printed wt% divided by 100 and masses in g/mol. This is atomic mole
fraction, not interstitial occupancy; no pressure correction is implied.

| Table I evidence | Rows | Treatment |
| --- | ---: | --- |
| Single-phase activities, 682–848 °C | 29 | Eight enabled `ACR_C` isotherms with the `Lobo1976-table-I` suffix. Use one series, not both table and figure. |
| Gas-imposed graphite saturation, 702 and 682 °C | 2 | Enabled `BCC_A2–GRAPHITE` record, measured ferrite carbon at \(q=K_{\rm eq}\); not experiments packed in graphite. The same methane calibration applies. The graphite endpoint was not measured and is `null`. |
| Ferrite–austenite boundary, 783 and 753 °C | 2 | Enabled `BCC_A2–FCC_A1` ferrite endpoints. FCC composition was not reported and is `null`. Use when both solution phases are available. |
| Activity, 702 °C, rows 2–3 | 2 | Disabled `ACR_C` archive. Printed quotients 0.0077 and 0.0136 yield \(a_C=0.05946\) and 0.10502, not 0.600 and 0.800. Fig. 1 replots the activities, so does not settle which quotients were measured. |
| Ferrite–austenite boundary, 848 and 813 °C | 2 | Disabled `ZPF` archive. The 848 °C boundary quotient 0.039 gives \(a_C=1.279\), not 0.127. The 813 °C boundary is 0.010 wt% in Table I but 0.0103 wt% in the p. 1354 narrative; 0.0103 also appears at **797 °C** in Table I, without `b` and with extrapolation beyond that point in Fig. 1. Retain that 797 °C entry only as a single-phase activity. No decimal or temperature was repaired. |

The eight legacy `...-Lobo1976.json` activity files are now disabled and
contain 45 digitized pairs: eight artificial `(x_C,a_C)=(0,0)`
origins and 37 nonzero points representing this same table, including
six boundary rows and the disputed readings. The digitized unit
saturation points are slightly above one due to digitization. The
origins are not experimental observations and \(\ln(0)\) is undefined;
do not repair or pool these files with Table I. Also do not count the
Fig. 1 slopes, Fig. 4 re-reduction, Table VI derived thermochemistry,
or Table V's Eq. 13 values as extra observations. The 682 and 702 °C
Table V experimental values duplicate Table I. Table V lists 145 ppm
at 727 °C as “Experimental Value”, but the same page explicitly calls
0.0145 wt% an extrapolation. The 739 °C/0.0176 wt% stable eutectoid
is an intersection of fitted curves, not a measured invariant point.
Do not impose either as an independent observation or introduce a
sharp magnetic break from the authors' two temperature regressions.
The Fe–Mo runs are outside the binary assessment; see the separate
[C–Fe–Mo audit](Lobo1976-ferrite-C-Fe-Mo.md) for Tables II–III and VI–VIII.

### Citation and overlap checks

- Refs. 1–5 are diagram/evaluation context (including `Hansen1958`,
  `Benz1961`, `Chipman1972`); not independent reruns. Refs. 6–7 are
  `DunwaldWagner1931` and `Smith1946`. Table IV's Smith footnote points
  to Ref. 6 although the argument and reference list identify Smith
  as Ref. 7. Its Smith line is a re-reduction of his electrolytic runs.
- Refs. 8–10 are Schürmann–Schmidt–Tillmann (1967), Swartz **1969**
  (distinct from `Swartz1967`) and [Dunn–McLellan (1971)](https://doi.org/10.1007/BF02664239).
  Table IV's Dunn footnote points to Ref. 9 rather than 10; the text
  describes filtering that series before re-reduction. Check originals
  and shared methane calibrations, not the reprinted slopes.
- Refs. 11–13 concern background or apparatus (including
  `DarkenGurry1945`). Ref. 14 is the methane reference
  (`ElliottGleiser1960`, catalog checked, underlying book table not
  re-audited). Do not substitute Wagman without an explicit
  reference-sensitivity calculation; the authors' tabulated \(K\)
  already records their reduction. Independence of the two evaluated
  reference compilations is not established.
- Ref. 15 is Rist–Chipman (δ-Fe evidence lead); Ref. 16 is
  [Stanley (1949)](https://doi.org/10.1007/BF03398933), re-plotted in
  Fig. 6. Ref. 17 is background. Ref. 18 is the [companion austenite
  paper](Lobo1976-austenite.md), `LoboGeiger1976Austenite`,
  used for some extrapolated α/γ limits. Its verified FCC-side
  endpoints do not resolve the held ferrite rows. Ref. 19 is `DarkenGurry1953`,
  a thermochemistry comparison. Ref. 20 is the distinct Smith 1962 work (volume 224
  per the Dunn–McLellan bibliography; Lobo–Geiger print 244). Do not
  add values from the secondary plots.

## Disposition of the pre-existing BCC files

| Existing records | Files | Finding and use |
| --- | ---: | --- |
| Smith 1946 raw Table I gas quotients | 2 | Validated custom outputs. The detached `activity-001` reduction gives **27** positive BCC rows: 20 at 1073.15 K with direct graphite calibration and seven at 1023.15 K with bracketed Wagman calibration. Three H₂ blanks and two censored transition bounds are not targets. Retain grade-specific 0.0040/0.0008 wt% corrections (electrolytic/carbonyl) and flag the two corrected 0.0005 and 0.0006 wt% observations against the reported 0.0007 wt% combustion-accuracy scale. Direct vs external reference is a group distinction, not a row uncertainty; replacing Smith's direct 800 °C constant by Wagman shifts all 20 activities by −334 J/mol C on the log-energy scale. |
| Smith 1946 legacy and narrative `ACR_C` | 5 | All disabled. The legacy 738 and 800 °C narrative values are swapped (correct 0.454 and 0.242 respectively); the legacy 800 °C array also turns a censored `>0.03 wt%` row into a point and uses the extrapolated \(K_3=0.0456\) rather than the direct 0.0453. The correctly assigned 750 °C value of 0.365 and two corrected narrative values are derivative estimates, not extra observations. |
| Smith 1946 `HM_MIX` | 1 | Disabled, **unsupported as stored**: 1500 J/mol alloy at 1073.15 K. Smith's p. 1171 gives a slope-derived graphite-to-ferrite dissolution enthalpy of about 20,000 cal/mol **C**, not an integral mixing enthalpy at that state and not independent calorimetry. No replacement state assigned. |
| Lobo 1976 legacy Figure 1 `ACR_C` | 8 | Disabled in favor of Table I; archived numeric values unchanged. |
| Smith 1946 `BCC_A2–FCC_A1` | 1 | Disabled graphical transition estimates, sharing the Table I–III runs. Not independent constraints or a measurement of the missing endpoints. |
| Mehl–Wells 1937 and Smith 1959 `BCC_A2–FCC_A1` | 2 | Keep 12 zero-rate \(A_3\) estimates and two local austenite interface compositions for the joint boundary review. All 14 give only the **FCC** endpoint. Smith's two rods also give distinct FCC–cementite interfaces; do not infer a three-phase tie line or treat later comparisons as fully independent. |
| Benz–Elliott 1961 `BCC_A2–FCC_A1`, `BCC_A2–GRAPHITE`, `BCC_A2–LIQUID` | 3 | Disabled evaluated diagram records, not primary measurements from the authors' austenite solidus runs. The 738 °C stable eutectoid (0.02 wt% C in ferrite, 0.69 wt% in austenite) and 1499 °C peritectic each have one separate disabled three-phase benchmark. The corresponding pairwise rows no longer load from the otherwise unchanged FCC companion files. The 1536 °C pure-Fe point cannot constrain carbon. The δ/liquid coordinates do not validate a dilute α fit at high temperature. Recover primary ferrite/liquid evidence and audit the remaining companion rows before using them. |
| Swartz 1967 `BCC_A2–CEMENTITE_D011` and Benz–Elliott 1961 metastable eutectoid | 2 | Preserve for later graphite-suppressed checks, never use to select the independent BCC fit. The 14 Swartz rows come from two specimens with one calibration to Smith's ferrite eutectoid solubility. Benz–Elliott is one evaluated three-phase invariant at 727 °C, not another independent solvus. |

Detailed primary provenance for records already audited is in the
[Smith 1946](Smith1946-carbon-activities.md),
[Wagman](Wagman1945-smith-graphite-calibration.md),
[Smith 1959](Smith1959-cementite-solubility.md), and
[cementite boundary](C-Fe-cementite.md#swartz-1967-table-iv) audits.
The Benz–Elliott invariant cross-check used the
[reproduced diagram](https://www.ceesvandevelde.eu/ironcarbondiagrams/BenzElliott1961a.htm)
and previously verified Table V context; individual legacy α/γ and
δ/liquid rows were not independently recovered from primary specimens.

## Recommended first assessment

- Start a **detached dilute α-ferrite** trial with the 29 tabulated Lobo
  and 27 reduced Smith activities. Select the eight enabled
  `*-Lobo1976-table-I.json` `ACR_C` files and the two
  `*-Smith1946-table-I-reduced.json` `ACR_C` files from
  `activity/BCC_A2`. Track the two gas-imposed graphite-saturation
  compositions separately. Keep source/isotherm,
  specimen/grade where known, and calibration grouping visible.
  Compare source-separated results and test the two near-blank Smith
  points and the seven externally calibrated points as sensitivities.
  Do not infer fitting weights from counts or published method scales.
- Use \(\Delta\mu_C\) from the graphite reference and a phase-constrained
  ferrite calculation, with the installed Fe and graphite unaries fixed.
  The present BCC structure is `(FE)1:(VA)3`; for a detached
  `(FE)1:(C,VA)3` trial \(y_C=x_C/[3(1-x_C)]\). This occupancy is not
  interchangeable with \(x_C\). The observed range is very dilute
  (\(2.32\times10^{-5}\le x_C\le9.48\times10^{-4}\), rounded),
  with ten distinct isotherms at 955.15–1121.15 K. This is enough to
  start with a local two-coefficient temperature dependence for
  the effective dilute solution energy, but
  its decomposition into a hypothetical fully occupied endmember,
  higher-order interactions and carbon-dependent magnetism is not
  independently established. This evidence does not cover δ-ferrite.
- Select inputs explicitly; the `activities.py` plotting script is not
  a fitting input selector. The installed stock ESPEI activity
  residual uses the caller's phase list rather than each record's
  single-phase label, and evaluates `log(a_C)`; neither an unrestricted
  multiphase call nor the legacy zero rows is suitable.
- Hold the BCC–FCC endpoints (two verified BCC and 14 FCC) for checking
  or reconciling the two independently assessed solution phases.
  Keep cementite detached and unchanged; test graphite-enabled
  stability and graphite-suppressed carbide equilibria only after
  both solution descriptions are reviewed.
