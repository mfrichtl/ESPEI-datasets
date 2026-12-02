# Naraghi–Selleby–Ågren (2014): binary Fe–C assessment

R. Naraghi, M. Selleby and J. Ågren, *Calphad* **46**, 148–158
(September 2014; online 27 March),
[DOI 10.1016/j.calphad.2014.03.004](https://doi.org/10.1016/j.calphad.2014.03.004),
`Naraghi2014`. Publisher metadata matches the supplied 11-page PDF
(SHA-256 `0c30ae37582491e29e73142d73e34a3500253881c2b2d244085aee0b3f566543`).
The [publisher's Appendix A ZIP](https://ars.els-cdn.com/content/image/1-s2.0-S0364591614000285-mmc1.zip)
(SHA-256 `e757837506a92626cc7ce918b8b8374392d2ac157fef31baf5de3004dcdfaeee`)
contains `Fe-C.TDB`, headed as written by Naraghi on 2014-02-20
(SHA-256 `35397f2ee8c0e9e1f29264721a5edad1bcc07da7d3a58e162a48bdf169c76ef2`).
It is a model file, not the numerical experimental input set or weights.
Neither the PDF nor the original supplement is redistributed here.

## What was ingested

- [Table 3](Naraghi2014-table-3.md), p. 153 (PDF p. 6), is transcribed
  as a published model. The supplement was inspected separately; no
  model was run, fitted, or installed. The evaluation is binary; it
  does not provide C–Fe–Mo records.
- Five **disabled, temperature-only** benchmarks in
  [`datasets/2-binary/C-Fe/zpf`](../datasets/2-binary/C-Fe/zpf/)
  preserve the evaluated labels below without digitizing any phase
  composition. All endpoints are `null`; the ZPF container records
  the phase assemblage, not data for a ZPF residual. Pressure is
  the paper's 1 bar model convention, not a measurement or a
  pressure correction. Compare these only to independently computed
  invariant temperatures in the matching phase set.

| Evaluated reaction | \(T\) (K) | Locator and caveat |
| --- | ---: | --- |
| \(\gamma \leftrightarrow \alpha+\) graphite | 1011 | Section 5 (p. 153) and Fig. 6 (p. 154), PDF pp. 6–7; also shown in Fig. 5, not a second result. |
| \(\gamma \leftrightarrow \alpha+\theta\), graphite suppressed | 1001 | Same locators; the cited `SmithDarken1959` result is separately reported as \(1000.8\pm0.4\) K. Do not use the assessment as another measurement. |
| Liquid \(\leftrightarrow \gamma+\) graphite | 1427 | Figs. 8–9, p. 155 (PDF p. 8); repeated label stored once. |
| Liquid \(\leftrightarrow \gamma+\theta\), graphite suppressed | 1421 | Fig. 8; §4 says a 1421 K result from Chicco–Thorpe [64] was used for the cementite offset. Not an independent liquid–cementite solubility series. |
| Liquid \(+\delta\leftrightarrow\gamma\) | 1768 | Fig. 7, p. 155 (PDF p. 8); the text describes the peritectic region as essentially unchanged from Gustafson, and the figure has one label, not two resolved predictions. |

The paper reuses much of Gustafson's selection, itself drawn in part
from Chipman. It reports adjustments to ITS-90 and recomputing carbon
activities relative to graphite (Eqs. 23–28) with NIST-JANAF constants.
The CO and methane reactions have different pressure dimensions:
the printed gas quotients in atm are \(p_{\rm CO}^2/p_{\rm CO_2}\)
and \(p_{\rm CH_4}/p_{\rm H_2}^2\), respectively. Any later replay must
match each raw quotient to the same gas standard as its \(K\):
divide the CO quotient by the standard pressure and multiply the
methane quotient by it, using the same pressure units as the raw
quotient. Do not combine numeric 1-atm quotients directly with 1-bar
constants.
The figures do not identify all row-level transformations or
weights. Section 4 gives only the qualitative weighting rule
(according to experimental uncertainty). These recalculations, fits
and replots are not independent measurements. Nothing is newly
enabled and no existing record or assessment selection changed.

## Reading the model with the supplement

| Topic | Finding and consequence |
| --- | --- |
| BCC/FCC reference basis | The printed affine `Fe:C` terms are additions. In `GFEC3` the BCC addition sits on `GHSERFE + 3*GHSERCC`; the FCC parameter adds `GFEFCC + GHSERCC`. These are on the respective `(1,3)` and `(1,1)` CEF formula bases, not energies per mole C or absolute endmember energies. The bundled Fe lattice references are not the installed ones. `GHSERFE` and `GFEFCC` start at 298 K in the file although their phase parameters start at 0.01 K. Check the source engine's range behavior in any future replay. |
| Ferrite identifiability | Section 4 explicitly notes that dilute ferrite cannot separately identify \(G_{\mathrm{Fe:C}}\) and \(L^0_{\mathrm{Fe:C,Va}}\). It holds Franke's [59] \(150000-290T\) fixed for high-temperature stability (not a measurement; also noted to create a low-temperature BCC miscibility gap), and fits the `Fe:C` term with both α and δ evidence. Gustafson used \(-190T\) instead. These coupled choices are not settings for an independent dilute α-only fit. |
| Cementite basis | Eq. (9) gives \(C_p\) per mol atoms, Eq. (10) gives \(G\) per mol Fe₃C at 1 bar, and Table 3 omits the visible factor of four on the nonmagnetic terms. The supplement resolves it: `GPOLYCE=4*GMPOLYCE` and `GEINVCE=4*GMEINVCE`, then add `GMDOINCE` and engine magnetism **once** per formula unit. This is \(4[-1900-0.002808T^2+GEIN(320.91)]+GMDO+GMO\) in J/mol Fe₃C; divide the full result by four for J/mol atoms. There is no \(T^5\) term in the selected model, although the general Eq. (10) allows one. `GFECEM` is defined but is not referenced by the cementite parameter. The model fixes \(T_C=485\) K and \(p=0.25\) and fits the magnetic moment to the selected Cp data. |
| Magnetism and R | The printed modified Inden/Hillert–Jarl series (Eq. 7) puts \(\tau^{21}\) inside the \(0.63570895(1/p-1)\) factor and takes \(\tau=1\) in the low branch. This is not the Xiong model used in the detached cementite fit. The TDB declares native magnetic types, `TC` and `BMAGN` rather than expanding the series (FCC uses \(-201,-2.1\) and AFM factor \(-3\), vs 67 K and 0.7 in print). The TDB also calls `R#` without defining `R` in the file. Do not assume a reader reproduces the original magnetic truncation, constants, or reference offsets automatically. |
| Graphite and diamond | The text describes matching the low-temperature curves at “300 K”; Table 3 and the supplement place the join at 298.15 K. For diamond, both sources use a positive \(T^5\) coefficient, but Table 3 prints \(GEIN(1571.63)\) and the TDB sets `TEMD=1604.56` K. Preserve both; do not splice the two sources or replace installed unary descriptions. |
| Liquid, BCT and pressure | `GLASS_LIQ` is the supplement's liquid–amorphous phase, with an explicit Fe two-state contribution and magnetic parameters not listed in Table 3; preserve its literal interaction order `C,FE` when checking odd-order signs. `BCT_Z1` and `BCT_Z2` are separate ordered CEF models (not the \(M_s\) prediction API). The supplement lists a BCC `V0` term not in Table 3, and no gas phase; this audit does not assign pressure dependence or validate either the inverse liquid miscibility gap above 4000 K or high-temperature BCC reappearance. |
| Other carbides | \(\chi\)-Fe₅C₂ and orthorhombic \(\eta\)-Fe₂C borrow the **ferromagnetic ground-state**, not total, cementite function and add graphite, an offset and their own magnetism (Eqs. 13–22). Their Cp is not independent calorimetry. Fig. 12 is per mole of **carbon atoms** (one Fe₃C, half an Fe₅C₂, or one Fe₂C); conversion from that plot's energy basis to per mol atoms would divide by \(4,\ 3.5,\ 3\), respectively. These model comparisons do not alter the detached cementite selection or establish a \(\chi/\eta\) equilibrium phase field. |

Cementite's fitted offset in this study is constrained by the Smith
1959 FCC–cementite solvus and the Chicco–Thorpe eutectic, not by
Browning's gas data. Browning's values in Fig. 12 are a **comparison**.
The published study thus provides a useful alternative calibration
for later review, but it cannot independently validate the solvus
or eutectic used in its fit. It is not a replacement for the
detached Browning-only candidate.

## Secondary tables: do not use as independent measurements

**Table 1**, p. 151 (PDF p. 4), gives literature summaries. The
table's \(\beta\) column is in \(\mu_B\) per Fe atom at 0 K, not
formula-unit `BMAGN`; brackets are the paper's reference numbers.

| Phase | Pearson / space group / Strukturbericht | \(T_C\) (K) | \(\beta\) (\(\mu_B\)/Fe) |
| --- | --- | --- | --- |
| \(\theta\)-Fe₃C | oP16 / Pnma / D0₁₁ [42] | \(480(\pm20)\) [43]; 483 [29] | 1.86 [35]; 1.80 [44] |
| \(\chi\)-Fe₅C₂ | mC28 [45] / C2/c [45], C12/c1 [44] / — | \(520(\pm3)\) [36] | 1.69 [35]; 1.72 [44] |
| \(\epsilon\)-Fe₂C | hP* / P6₃22 [46] / — | 653 [36] | 1.60 [35] |
| \(\eta\)-Fe₂C | oP6 / Pnnm [34] / — | — | — |

The 653 K row is assigned to \(\epsilon\), not a direct measurement
of the modeled \(\eta\) phase. Do not substitute it for the 663 K
model parameter or use the fitted \(485\) K as a measurement.

**Table 2**, p. 152 (PDF p. 5), summarizes reported ranges
from different tempering experiments, not fixed equilibrium
temperatures. Printed ranges and inequality directions are retained.

| Process | Reported \(T\) (K) and references |
| --- | --- |
| A1, carbon clustering/segregation in martensite | 233–373 [11]; 298–373 [49] |
| A2, modulated clusters | \(<370\) [9]; 293–373 [11]; 333–423 [49] |
| A3, long-period carbon order | 333–353 [11] |
| T1, \(\epsilon/\eta\) precipitation | 370–470 [9]; 373–473 [11]; 473–513 [33]; 423–498 [49]; \(>363\) [50]; 350–430 [51]; 353–453 [52] |
| T2, transformation of retained austenite | 473–623 [11] |
| \(\chi\) precipitation | 470–720 [9]; 513–743 [33] |
| T3, ferrite and cementite formation | \(>720\) [9]; \(>743\) [33]; 523–973 [11]; 470–550 [51]; 498–548 [49] |
| T4, alloy-carbide formation | 773–973 [11] |
| Impurity and solute segregation | 623–823 [11] |

In §4 and Figs. 12, 14–15, 370 K, 470 K and 720 K are adopted
constraints based on Nagakura [9], not three independently measured
invariants. The reported room-temperature threshold of 0.18 wt% C
comes from Xiao [58]; its use in Figs. 14–15 is one observation, not
two. No single exact temperature was assigned in this audit.
Specimen composition, aging time, heating rates, and original
assignments must be recovered before quantitative use. \(M_s\)
points are transformation starts, not equilibrium solvi. Keep
phase-ordering data, spinodal predictions, and \(M_s\) separate.

## Citation and overlap audit

Reference numbers below refer to this paper. No unexamined primary
numeric values were transferred from its figures.

| Locator | References and how to use them |
| --- | --- |
| §2; Figs. 1–2 | `Dinsdale1991` [13], `ChenSundman2001` [14] and Vřešt'ál et al. [15] are unary models. `Chase_1998_NISTJAN-Thermoc-Tables` [48], `DeSorbo1953` [65] and Vasil'ev et al. [66] are the plot's unary evidence; audit overlap with existing carbon records, not new binary evidence. `Chipman1972` [2], `Gustafson1985` [4] and `Hallstedt2010` [5] are evaluations, not fresh measurements. |
| Figs. 3–4, activities | `Smith1946` [67] and `Banya1970` [68] for FCC; `DunnMcLellan1971` [69] and `Lobo1976` [70] for BCC. The [Ban-ya audit](Banya1970-austenite.md) replaces Fig. 8 digitizations for audited use with primary Table I runs; Table III is a shared, evaluated comparison. See also the [Smith](Smith1946-carbon-activities.md) and [Lobo](Lobo1976-ferrite.md) original-source audits. Dunn was also re-reduced in Lobo; recover the original runs, note the foil-dependent blanks, and check above-unit activities and actual phase assignment. `Bradley1980FCC` [47] is a useful **secondary** calibration analysis, not new runs. The distinct `LoboGeiger1976Austenite` is not the ferrite paper [70]. |
| Figs. 5–6, solvi | Hasebe [71], Lindstrand [72] and Stanley [73] are primary leads for ferrite solubility; verify the reported phase on each branch and separate new runs from replots. `Mehl1937` [74], `Gurry1942` [76] and `Smith1959` [63] already have primary audits or records. Wada [75] is a Fe–Ni–C/Ni–C paper: check whether the plotted Fe–C marks are binary measurements or limiting evaluations before using them. Smith–Darken [77] is distinct from Smith's 1959 cementite solvus [63]; “ion–carbon” in [77] is a printed typo for “iron–carbon.” |
| Figs. 7–10, liquid | `Benz1961` [1] and `Banya1970` [68] are already represented; do not count their replots. The [Chicco–Thorpe audit](Chicco1982-1983-austenite-boundaries.md) [64,78] encodes 23 unique primary boundary states and separate temperature-only eutectic arrests. Distinguish Buckley [79], **1960**, vol. 196, from `Buckley1963`, vol. 201, cited for Ban-ya's plot. [80–87] are graphite/liquid sources, including Cahill [86] to 3160 K and ternary-context sources [81,83,84,87], not all independent binary series. Åkesson [85] is an internal report, not recovered. [88–91] supply liquid activity leads; `Richardson1953` [91] is already cataloged. Check source temperature scales and liquid/graphite vs metastable cementite before using any points. |
| Fig. 11, cementite Cp | `Naeser1934` [60], `Seltz1939` [61] (1940 reprint), Andes [62] (1936 publication, check against `Andes1935`) and `Umemoto2001` [29] are existing source families. The authors cite only [60–62] as Cp fit inputs; Umemoto, `Dick2011` [94], Gustafson and Hallstedt are comparisons. Their line does not add measured coverage below 68 K or above the highest verified Cp temperatures; the original Näser intervals remain a priority. |
| Fig. 12, formation energies | `Browning1950` [95] and `Kelley1937` [96] overlap the [Browning](Browning1950-cementite.md) archive; the JANAF re-reduction is not independent. `SchneiderInden2001` [97] is worth reading for its separate 773 K \(\chi\) carburization constraint, but not for its reuse of Browning's gas runs. Keep Browning's historical “Fe₂C” assignment separate from modern orthorhombic \(\eta\). Fang [35] and Ande–Sluiter [98] are leads for original DFT phase/basis corrections; [44,99–103] mix different computational and experimental methods. Lee–Simkovich [102] is not established as a 0 K DFT point by this plot, and its legend names Jang et al. (2010) without a matching citation in the caption list. Verify every primary value and reference state before quantitative comparison. |
| Figs. 13–15, martensite | [7,21,22,53–56,104] are historical model estimates of ordering, whereas [58] is the plotted XRD threshold. [9,11,33,49–52] supply the tempering summaries, [24–25] microstructure leads (including Fe–Ni–C evidence), [105] is molecular dynamics, and [106–111] are \(M_s\) sources. [112] is used to interpret multiple starts. Ref. 59 is an SGTE estimate attributed to Franke, not a recoverable experiment. |

## Most useful follow-ups

1. **Independent FCC fit:** review the [Ban-ya–Elliott–Chipman (1970)
   audit](Banya1970-austenite.md), their distinct [1150 °C study
   (1969)](Banya1969-austenite.md), and the [Lobo–Geiger austenite
   audit](Lobo1976-austenite.md) for lower-temperature FCC activities.
   Review [Smith's FCC reduction](Smith1946-carbon-activities.md#fcc-reduction-of-tables-ii-and-iii)
   with the gas/isotherm groups separate.
   Read [Bradley–Leitnaker–Horne
   (1980)](https://www.osti.gov/biblio/7150568) for the CO/CO₂
   reference sensitivity. It helps assess the FCC activities but reuses
   the experimental evidence.
2. **BCC comparison and extrapolation:** audit [Dunn–McLellan
   (1971)](https://doi.org/10.1007/BF02664239), [Hasebe–Ohtani–Nishizawa
   (1985)](https://doi.org/10.1007/BF02814843), and [Lindstrand
   (1955)](https://doi.org/10.1016/0001-6160(55)90130-9). For modeling
   rather than new observations, [Hallstedt–Djurovic
   (2009)](https://doi.org/10.1016/j.calphad.2008.09.013) addresses BCC
   interstitial extrapolation; [Jacob et al.
   (2023)](https://doi.org/10.1016/j.calphad.2023.102531) compares
   low-temperature BCC/FCC energies and \(T_0\) and cites overlapping
   Fe–C evidence.
3. **Stable versus metastable invariants:** [Chicco–Thorpe
   (1982, 1983)](Chicco1982-1983-austenite-boundaries.md) give separate
   primary arrests and curve-derived comparisons. The independent
   [Ruer–Goerens arrests](RuerGoerens1917-iron-carbon.md#eutectic-arrests)
   are archived; Ruth–Turpin's eutectic assays and the remaining
   Buckley–Hume-Rothery δ-region boundaries are open. High-temperature comparisons
   include Cahill et al. (1964) and the [Shubhank–Kang
   (2014)](https://doi.org/10.1016/j.calphad.2013.12.002) evaluation.
   The latter is a model comparator, not independent liquid data.
4. **Transition carbides:** [Bhadeshia–Chintha–Lenka
   (2019)](Bhadeshia2019-transition-carbides.md) directly
   challenges the inferred \(\alpha+\chi\) and \(\alpha+\eta\) fields,
   using a literature review and additional observations. Distinguish
   its reuse of Naraghi's model (Fig. 1) from new evidence. The
   [2026 solid-state review](https://doi.org/10.1007/s13632-026-01362-y)
   likewise reuses the model and has a [published Table 1
   correction](https://doi.org/10.1007/s13632-026-01402-7). To test
   specific constraints, recover [Nagakura et al.
   (1983)](https://doi.org/10.1007/BF02670441) and
   [Schneider–Inden (2001)](https://doi.org/10.1002/srin.200100158);
   tempering sequences and carburization thresholds are not automatically
   equilibrium phase boundaries.
