# Jacob et al. (2023): Fe–C and the low-temperature steel reassessment

A. Jacob, E. Povoden-Karadeniz, P. Retzl and E. Kozeschnik,
*Calphad* **81**, 102531 (June 2023; online 8 March),
[doi:10.1016/j.calphad.2023.102531](https://doi.org/10.1016/j.calphad.2023.102531),
`Jacob2023LowTemperatureSteel`. The supplied version of record has 14 pages
(printed page equals PDF page) and SHA-256
`14ebcf98969003833852b1832c9639cc045fb57a69b3bdb8fe98ad4111c6b1fa`.
The supplied DOCX is byte-identical to the
[publisher's Appendix A](https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000032-mmc1.docx);
it is a table of selected model parameters, not a full database or the
authors' fit inputs. [The parameter archive](Jacob2023-Fe-C-parameters.md)
transcribes its binary Fe–C block and reconciles it with MatCalc's
released files. The rest of the appendix covers other binary and ternary
systems; it has no Fe–C–Mo block.

## What the reassessment adds

- **Ferrite:** §1.2.4 (pp. 9–10) says the authors used Lobo and Dunn
  activities and two sets of BCC DFT results to constrain their
  description, and adjusted `G(BCC_A2,FE:C;0)` against BCC/FCC/graphite
  equilibria. Both the `Fe:C` increment and the regular interaction
  changed. They report very similar activities over the measured range,
  a suppressed BCC miscibility gap, and higher metastable ferrite carbon
  solubility than their predecessor. Those are properties of the
  full assessment, not outcomes verified here or constraints uniquely
  identified by dilute activity data. Row selections and numerical
  Fe–C fit weights are not given.
- **Austenite, liquid and cementite:** The FCC interaction comes from
  Naraghi; the FCC endmember's temperature coefficient was retuned
  against invariants. Fig. 17 compares activities from Smith and Ban-ya.
  The revised liquid changes the zeroth interaction relative to the
  MatCalc baseline; the first and second are retained. Cementite is a
  Hallstedt-based comparison, not a new cementite fit or a validation of
  the detached Browning-based description.
- **Low-temperature driving force:** At fixed composition, Eq. (6)
  defines \(T_0\) by \(G^\gamma=G^\alpha\); this is not a common tangent
  or a measured phase boundary. The paper's Eq. (7) estimate
  \((A_s+M_s)/2\) uses an austenite solvus temperature and a measured or
  evaluated transformation start under stated assumptions; the plotted
  “experimental” \(T_0\) is not direct thermometry of a Gibbs crossing.
  \(T_0'\) is a strain-energy-shifted calculation (Eq. 8; the paper
  discusses 400 J/mol for bainite), not \(T_0\) or a measured \(B_s\).
  Fig. 19 is **multicomponent** Fe–C–0.45Mn–1.52Cr–3.33Ni (wt.%),
  not a binary \(T_0\) curve, and its symbols are cited \(B_s\) values.
  Fig. 24 combines systems and source estimates; its plotted coordinates
  alone do not identify a sample composition or an independent binary
  target.

## Evidence and overlap

The rendered figures and captions on pp. 8–11 were checked. Temperature
and composition axes are not uniform: Figs. 13–14 and 16–19 use wt.% C;
Fig. 15 uses at.% C and plots model \(\Delta_\mathrm f H\) at **298 K**
against **0 K** DFT. The J/mol plot scale is a bulk formation quantity,
not a per-interstitial-C dissolution energy. No plot values, pressure
assumptions, composition conversions, or source-uncertainty estimates
were imported. In particular, the phase diagrams do not provide
tabulated Jacob temperatures and endpoints to archive. There are **no
new observation or comparison JSON records** in this ingestion; a later
numerical comparison to a published point needs a validated record
first. No model was run, optimized, or installed.

| Locator | Citation and eligibility audit |
| --- | --- |
| Figs. 13, 16, ferrite solvi and α/γ | [95] `Chipman1972` is an evaluation; [100] `Smith1946` and [101] `Lobo1976` already have [Smith](Smith1946-carbon-activities.md) and [Lobo](Lobo1976-ferrite.md) primary audits. [102] `Dijkstra1949`, [103] `Lindstrand1955` and [104] `HasebeOhtaniNishizawa1985` are source leads; separate graphite, cementite, and BCC/FCC branches and check precipitation/elastic-relaxation reductions. Fig. 13(c) labels Sato (1929) and Kono (1923), but does not identify separate primary references for them. Trace those labels through the cited evaluations rather than assigning specimens or digitizing them here. |
| Fig. 14, BCC activity | [101] `Lobo1976` replots Table I family evidence and [106] `DunnMcLellan1971` is a separate primary study; do not count the Dunn values as independent of Lobo's *reduction of those Dunn runs*. Fig. 14 labels Dunn isotherms 575, 610, 675, 735, 800 and 825 °C. Check raw pressures, foil blanks, calibration, above-unit activities and phase identification before use. Jacob did not report using the 27 Smith ferrite reductions in its activity fit; this paper does not change the selected 56-row trial. |
| Fig. 15, enthalpy | [107] `JiangCarter2003` and [108] `HristovaEtAl2011` are DFT families used in the reassessment, not independent evidence from Jacob. Inspect the actual supercells, magnetic state, relaxation/strain, carbon reference, zero-point convention, and conversion per mol C versus per mol atoms. Hristova separately treats strain and a grain boundary; do not assign those values to stress-free bulk BCC. Jiang's FCC calculations use ferromagnetic high-spin Fe, not the high-temperature paramagnetic FCC activity state. [36] `Gustafson1985`, [98] `HallstedtDjurovic2009` and [37,109] `Naraghi2014` are model curves; [37] and [109] duplicate the same paper. |
| Fig. 17, FCC activity | [100] `Smith1946` and [111] `Banya1970`. Figure symbols include Smith at 800 and 1000 °C and Ban-ya at 1000 and 1150 °C; lines are calculated. The 800 °C FCC activities are phase-constrained, not direct stable graphite tie lines. Use Smith's raw FCC runs and the [audited 1970 Table I](Banya1970-austenite.md), not the Fig. 8 digitizations. The 1150 °C series originates in the separate 1969 paper. The distinct Lobo–Geiger austenite study was not identified as a fit input here. |
| Fig. 18, δ peritectic | [95] `Chipman1972` is evaluated, [112] F. Adcock (1937), *J. Iron Steel Inst.* **135**, 281–292, is the cited preliminary δ-region study, and [113] `BuckleyHumeRothery1960` is distinct from `Buckley1963`. Verify solidus/liquidus assignments and check whether Chipman's marks reuse either source. These are not α-ferrite activity or cementite constraints. |
| Figs. 1, 19, 24, transformation temperatures | [40] `LiuSommerMittemeijer2008` is a massive-transformation study of ultra-low-carbon Fe–C; [41] `IshidaNishizawa1974` treats alloying-element effects, and [42–43] concern Fe–Mn / Fe–Mn–Co. Check original compositions and transformations before comparison. [105] `VanBohemen2012` analyzes published \(B_s,M_s\) datasets, so trace the Fig. 19 alloy series to the original rows instead of treating the four plotted points as new measurements from either paper. |
| Earlier Fe–C models, §§1.1.2 and 1.2.4 | [16] `Dinsdale1991` is the SGTE unary reference; [96] `Agren1979FeCFeN`, [97] `OhtaniHasebeNishizawa1984`, [99] `Okamoto1992CFe` and [95] `Chipman1972` are evaluations or compilations. [110] `Hallstedt2010` supplies the cementite model lineage. The Ågren DOI printed as `BF02662408` is not the publisher/Crossref DOI for the cited article (`BF02811728`). Figs. 14 and 17 label Gustafson “1987,” but the text and Ref. [36] identify the 1985 assessment. The prose's “Fig. 17b” for metastable solvi refers to Fig. **16b**; Fig. 17 is the FCC activity plot. |

## Use in the detached Fe–C review

The useful comparison is **similar dilute activities do not guarantee
similar low-temperature BCC/FCC driving forces or metastable solvi**.
After independent BCC and FCC fits, compare \(RT\ln a_{\mathrm C}\)
relative to each model's graphite (J/mol C), the stable and
graphite-suppressed boundaries, and the same-composition
\(G^\gamma-G^\alpha\) (J/mol atoms). Keep the authors' reference functions
and Hallstedt cementite with their comparator; keep the installed
references and detached Browning cementite with our candidate. For a
controlled comparison, identify the actual phase set and temperature
range and separate changes to solution energies from changes to
cementite. Do not use Fig. 19 as an independent binary calibration.

Useful next primary audits are Jiang–Carter and Hristova for the
low-temperature ferrite energy scale, and Dijkstra alongside Hasebe and
Lindstrand for the graphite-suppressed ferrite solvus. Neither replaces
the planned audit of primary FCC activity data.

Useful secondary follow-ups are Okamoto [99] for tracing the original
stable and metastable boundaries, Hallstedt–Djurovic [98] for testing BCC
interstitial extrapolation, and Ohtani–Hasebe–Nishizawa [97] for a
magnetic ferrite-solubility comparison. For the separate transformation
review, `Palumbo2008Martensite` [2] discusses inferred \(T_0\); the DOI
printed by Jacob (`10.1016/j.calphad.2008.06.005`) resolves to an
unrelated paper. The review is [10.1016/j.calphad.2008.08.006](https://doi.org/10.1016/j.calphad.2008.08.006).
`LeachEtAl2019` [3] separates binary Fe–C bainite trends from
alloying effects while reusing published transformation starts. See the
[C–Fe checklist](future-sources/C-Fe.md#secondary-guides-and-comparator-assessments)
for status and intended use.
