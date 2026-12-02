# Benz–Elliott (1961): measured austenite solidus and evaluated Fe–C diagram

M. G. Benz and J. F. Elliott, “The Austenite Solidus and Revised Iron-Carbon
Diagram,” *Trans. Metall. Soc. AIME* **221**(2), 323–331 (April 1961),
`Benz1961`. [Journal scan](https://archive.org/details/sim_transactions-metallurgical-society-of-aime_transactions-of-the-meta_1961-04_221_2/page/n114/mode/1up);
supplied nine-page PDF SHA-256
`375634e431b6904886d8978a0ccef3caa1ce4324019eecb952a9f21d21af70c4`.
The rendered paper supplies the data; AIME's own PDF is member-gated.

## Table IV: diffusion couples

[Table IV](https://archive.org/details/sim_transactions-metallurgical-society-of-aime_transactions-of-the-meta_1961-04_221_2/page/n117/mode/1up)
(printed p. 326 / PDF p. 4) contains 21 couples.
The [raw transcription](Benz1961-table-IV.csv) preserves printed order,
repeat EMF readings and combustion assays within each column (`;` separates
entries), treatment duration, fluctuation, and assay variation. Blanks
mean unreported. `*` is a rejected determination, `†` an estimated
temperature fluctuation, and `‡` a rejected sample thought to include
material from the “liquidus portion.” The C1395C correction reads
`±0.005 mV` as printed; the reported corrected EMF is consistent with
adding 0.005 mV before rounding. The two 1.75 wt% records are different
couples at different temperatures and are retained separately.

- The [enabled solidus record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961-table-IV.json)
  uses the **19 accepted** solidus temperature and composition pairs:
  1168.2–1493.1 °C and 0.19–2.02 wt% C. C1395C, C1300A and C1300B
  use section 5 after both section 4 assays were rejected; the authors
  still printed accepted endpoints for these couples. The
  [disabled record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961-table-IV-rejected.json)
  holds C1395B (1393.7 °C, 0.67 wt%, variation ±0.04 wt%) and C1340A
  (1343.1 °C, 1.04 wt%, variation ±0.06 wt%), which failed the authors'
  agreement criterion.
- The pellets were held under purified argon and assayed after cooling by
  combustion (pp. 323–326 / PDF pp. 1–4). Sections 1–3 sample the
  liquid-plus-austenite zone; Fig. 4 places section 7 at the pellet
  exterior. Austenite segregated from the melt during cooling, so none
  of these section assays supplies an equilibrium liquid composition.
  `LIQUID` is the coexisting phase with `null` composition in every
  Table IV ZPF row. The section assays are retained in CSV only.
- The accepted temperature is the observed median at the cell base
  plus 0.5 °C, already applied in Table IV. The thermocouples were
  calibrated at Au and Pd fixed points (Table III); add 273.15 to the
  reported ITS-48 temperatures without rescaling. The authors give
  probable uncertainties of ±1.5 °C and ±0.01 wt% C. Their actual
  furnace cycling and the row-specific spreads in analyses are distinct
  from those estimates; neither is a fit weight.
- The binary projection converts \(w\), numerical wt% C, to
  \(X_C=(w/12.011)/[(w/12.011)+(100-w)/55.845]\), with atomic masses in
  g/mol. Use nominal 101325 Pa for unreported pressure. The paper's
  least-squares line \(t/\mathrm{^\circ C}=1528.4-177.9w\) (Eq. [1])
  summarizes the same measurements; it is not a second data series.

## Table V and legacy crosswalk

The [raw Table V](Benz1961-table-V.csv) preserves the April diagram
(printed p. 327 / PDF p. 5), including the Celsius and Fahrenheit columns,
the printed limits and the anomalous 1300 °C entry. The
[disabled liquid archive](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-GRAPHITE-CEMENTITE_D011-Benz1961-table-V.json)
contains six FCC–liquid and eleven liquid–graphite branch rows, followed
by two three-phase eutectics. Two boundaries on a single Table V line
are separate states at the same temperature. The archived γ solidus is
from Eq. [1]; the γ liquidus is drawn using Adcock (with a +3 °C
adjustment in the April diagram) and Ruer–Goerens. The graphite
saturation branch is von Neumann–Schenck's selected relation,
\(w=1.30+2.57\times10^{-3}t/^\circ\mathrm{C}\) (Eq. [2]).
The authors explicitly describe the off-eutectic liquid–cementite
boundary as unknown; the broken curve in Figs. 5 and 7 is qualitative.

| Legacy file or row | Verified interpretation |
| --- | --- |
| [FCC–liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Benz1961.json), first six rows | Match the six ordinary Table V γ–liquid pairs, not cells in Table IV. The 3.93 wt% C liquid entry at 1300 °C is printed in Table V but disagrees with Fig. 7 and exceeds the 3.85 wt% entry at 1200 °C. The August discussion does not correct it; use no replacement inferred from the drawing. |
| Same file, 1153 °C | One evaluated stable `FCC_A1`–`LIQUID`–`GRAPHITE` eutectic: 2.11 and 4.26 wt% C in γ and liquid. Table V repeats the liquid value in the graphite-saturation column; it is a single state. |
| Same file, 1147 °C, and [legacy liquid–graphite file](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Benz1961.json), its only row | Both contain the **metastable** eutectic liquid (4.30 wt% C), not the stable entry. The legacy duplicate was mislabeled `GRAPHITE`. The archive encodes the shared state once, as `FCC_A1` (2.14 wt% C)–`LIQUID` (4.30 wt% C)–`CEMENTITE_D011`, with graphite suppressed. |
| [δ–liquid](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-LIQUID-Benz1961.json) and [April peritectic](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-peritectic.json) | Existing disabled April evaluations. The 1499 °C entries duplicate the same invariant and were superseded in August. The pure-Fe melt also appears in the unary comparison. |

The prior [liquid inventory](C-Fe-liquid.md) described the legacy
duplicate as the *stable* eutectic. Its stored 1420.15 K and composition
identify the 1147 °C cementite eutectic; the 1426.15 K stable row occurs
only in the legacy FCC–liquid file. Existing flags and numeric values
were preserved for compatibility. For a new assessment, select the
Table IV measurements explicitly and leave the legacy evaluated liquid
records out of the selection.

## August discussion

In [*Trans. Metall. Soc. AIME* **221**(4), p. 888](https://archive.org/details/sim_transactions-metallurgical-society-of-aime_transactions-of-the-meta_1961-08_221_4/page/n235/mode/1up)
(`ElliottBenz1961Discussion`; inspected page JPEG SHA-256
`73e3bedc4a6f2fc68d5120d7feb81d942d745c378b3a2c43d6069611ff1ec198`),
the authors reconsidered the peritectic in light of Buckley–Hume-Rothery
(1960) and adopted Adcock's temperature. Eq. [1] in the discussion
gives **1496 ± 2 °C** with **0.10/0.18/0.51 wt% C** in δ/γ/liquid,
superseding 1499 °C and 0.10/0.16/0.51 wt% C. It expressly revises the
fifth line of Table V and the peritectic regions of Figs. 5, 6, 7 and 9;
Table IV is unaffected. This is a
[disabled comparison](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-discussion-peritectic.json).
The separate *J. Iron Steel Inst.* discussion (1962, pp. 142–143)
remains access-restricted; p. 888 does not verify its contents.

The [June 1962 AIME exchange](Buckley1962-AIME-discussion.md) confirms
Buckley and Hume-Rothery's objection to the conversion of Adcock's EMFs.
Benz and Elliott bound the peritectic strictly between 1494 and 1498 °C
in their reply. The reply has no new phase compositions; its ±1.5 °C
refers to the uncertainty in their own data, not a stated calibration
shift.

## Figure and system scope

Figs. 1 and 6–8 show both literature points and evaluated curves;
Figs. 6–7 replot this study's Table IV assays. Table I summarizes
historical methods and impurity ranges, without assigning full
alloy chemistry to individual Fig. 1 points. The low-temperature
solvi and eutectoids in Table V are evaluations; retain the raw
table and the [existing cementite-solvus archive](C-Fe-cementite.md)
without treating these as independent observations. The authors'
Fig. 9 iso-activity curves and Eqs. [3]–[15] derive from other
activities and the diagram (hypothetical infinite dilution or graphite
for carbon, pure liquid or γ iron for Fe); there are no new gas,
activity, or calorimetry measurements in this paper.

The [unary Fe record](../datasets/1-unary/Fe/zpf/FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-fixed-points.json)
holds three evaluated fixed points: 1536 °C (δ melt), 1392 °C (γ/δ),
and 911 °C (α/γ). These represent Elliott–Gleiser's selection, not
three new Fe measurements or a resolution of Chipman's 1394/1396 °C
label discrepancy. Table II gives feed purity, and p. 326 gives
post-run checks of <0.02 wt% Al, <0.003 wt% Mo and <0.006 wt% Si
without specimen-specific concentrations. There is no separate
alloy-addition series to encode. The Pb–Sn paper starting on p. 331
is a separate article.

## Citations and overlap

| Source | Role and follow-up |
| --- | --- |
| [1–10] Table I; `Adcock1937` [5], `Gutowsky1909` [6], `Umino1935` [9], `Hansen1958` [10] | Historical solidus comparison; Fig. 1 retains these sources' reported scales except Adcock. Verify older impurity-controlled points in the originals, not by digitizing Fig. 1 as new data. Hansen–Anderko is an evaluation. |
| [11–15] Stimson, Corruccini, Seith, `DarkenGurry1953`, NBS Circulars 590 and 561 | Calibration and method sources. Seith's *Diffusion in Metallen*, 2nd ed. (1955), informed treatment times. The Au/Pd calibration uses Roeser–Lonberger's wire method, Shenker et al.'s tables and the 1948 scale; the paper cites Corruccini as vol. 43, p. 133 (RP2014). These are not extra phase boundary points. |
| [16–17] `ElliottGleiser1960`, `Boulanger1956Fe` | Trace the pure-Fe temperature selection to Boulanger's 1956 full paper and compare with the 1955 communication in the [Fe checklist](future-sources/Fe.md). |
| [18–21] `RuerGoerens1917FeC`, Piwowarsky (1934), `DarkenGurry1951`, Kasé (1930) | Sources for selected eutectic temperatures. The [1917 primary brackets](RuerGoerens1917-iron-carbon.md#eutectic-arrests) distinguish the upper heating values compiled by Darken–Gurry from the midpoints inherited by [Ruer–Biren](RuerBiren1920-liquid.md#table-3-and-the-two-eutectics). |
| [22–26] `NeumannSchenck1959GraphiteSaturation`, `RuerBiren1920`, Schichtel–Piwowarsky, Chipman–Alfred–Gott et al., `KitchenerBockrisSpratt1952` | Graphite saturation lineage for Eq. [2]. The [C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks) links distinct alloy subsets by system. Chipman's Table III reuses several of these sources; it is also evaluated. |
| [27–31] `Wells1938`, `Gurry1942`, `Smith1946`, `Smith1959`, `SmithDarken1959` | Austenite graphite/cementite solvi and the cementite eutectoid. The graphite solvus is extrapolated to the Table V eutectic. Track the original gas standards and zero-boron extrapolation separately. |
| [32–34] Glasstone (1947), Rist–Chipman (1958), Darken–Smith (1946) | Definitions and secondary activity treatments. Fig. 9 extrapolates the FCC curves above 1000 °C to match the liquid at the evaluated boundary; the authors limit the fixed interaction factor \(A=6.6\) to 800–1000 °C. Trace the cited Darken–Smith p. 1172 attribution: the publisher's `Smith1946` entry spans pp. 1163–1175. |
| [Ban-ya (1970)](Banya1970-austenite.md#table-iii-and-fig-4-evaluated-limits-not-new-tie-lines), [Chipman (1972)](Chipman1972-liquid.md) | Ban-ya's Fig. 4 and Table III evaluate the FCC boundary using Benz–Elliott, and the extrapolated solidus enters their activity reduction. Chipman's Table II interpolates the γ solidus/liquidus and adjusts the solidus near the eutectic; it shares this evidence and adopts a different, IPTS-68 peritectic. |
| [Okamoto et al. (1983)](Okamoto1983-carbon-partition.md#comparisons-and-citation-audit) | Fig. 5 replots this solidus for comparison. Its five measured EPMA pairs are independent of the Table IV diffusion couples, but the calculated Okamoto solidus uses Ban-ya's activity model, which in turn uses the Benz–Elliott diagram. |
| [Chicco–Thorpe (1982, 1983)](Chicco1982-1983-austenite-boundaries.md) | The supplied papers contain independent DTA observations and reprint or replot select earlier results. The 1982 Table II Benz entries are historical corrections, not new observations. The three 1982 solidus observations reappear in 1983; all ten unique Chicco–Thorpe solidus observations are encoded once. |

## Validation

All five new JSON records were validated against their source rows and
loaded with disabled records both excluded and included. The complete
`espei --check-datasets datasets` check passed. See the
[C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for Chicco–Thorpe and the Buckley–Hume-Rothery discussion. No assessment
fit or selection was run or changed.
