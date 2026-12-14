# Kattner and Burton (1993): Al–Fe phase diagram

U. R. Kattner and B. P. Burton, “Al-Fe (Aluminum-Iron),” in H. Okamoto
(ed.), *Phase Diagrams of Binary Iron Alloys*, ASM International, 1993,
pp. 12–28. The [ResearchGate scan](https://www.researchgate.net/publication/334684428)
was uploaded in July 2019; see the 1993 imprint on PDF p. 19. Inspected
PDF SHA-256: `2aac55df5794dcd4abe5f00af20df5fb75551ce26eb8332ebf07a69cdce7fa7c`.

[Table 1 JSON](../datasets/2-binary/Al-Fe/evaluated/AL-FE-EVALUATED_PHASE_DIAGRAM_T-KattnerBurton1993-table-1.json)
transcribes all 15 rows (printed p. 13 / PDF p. 3), including the metastable
eutectic, unary points and three ordering events. The source rows retain
the cells and approximation marks as printed. The temperature conversion
is the Celsius-to-kelvin offset only; neither a temperature-scale nor a
pressure correction was made. The archive uses `X_AL: [-1]` only as a
loader index; all compositions are in the source rows. For the 1165 °C
eutectic, the composition columns list liquid, η and ε in that order, as
indicated by Fig. 3 and the respective homogeneity ranges. The first cell
of the 1102 °C eutectoid is
printed `~71`; it is inconsistent with ε in Fig. 3 and the text (about
58–65 at.% Al). Its phase assignment remains unresolved in the record.
The unknown θ-formation reaction retains the printed notation and the
unknown classification. The single compositions at congruent, unary or
ordering events remain single values.

`BCC_A2` represents both α- and δ-Fe; `FCC_A1` represents γ-Fe and (Al).
`BCC_B2` and `BCC_D03` label ordered states of the bcc family, not fixed
stoichiometries. `CU5ZN8_D82` maps ε to Fe₅Al₈ using Stein et al. (2010);
`AL2FE_AP19` and `AL5FE2_OC24` identify ζ and η; `AL13FE4_MC102` maps the
historical FeAl₃ label to θ-Fe₄Al₁₃. `AL6FE` is metastable FeAl₆. The
JSON phase list is for source comparison; the transcribed rows retain
the chapter's labels and do not specify sublattice occupancies.
The reported pure-Al melting temperature (660.452 °C) is a historical
comparison distinct from the existing [ITS-90 fixed point](../datasets/1-unary/Al/evaluated/AL-FREEZING_T-FCC_A1-LIQUID-BIPM-ITS90.json).
The Fe γ/δ point is also a historical value, distinct from
[Desai's rounded IPTS-68 value](../datasets/1-unary/Fe/evaluated/FE-EVALUATED_TRANSFORMATION_T-FCC_A1-BCC_A2-Desai1986-section-2-1.json).
Neither historical value replaces the adopted unary reference.

## Figure and table crosswalk

| Printed locator (PDF page is printed page minus 10) | Evidence and disposition |
| --- | --- |
| Fig. 1, p. 12; Tables 1–2, pp. 13, 16 | Evaluated topology, event temperatures and structure/phase labels. Fig. 1 uses at.% Al on the bottom and wt.% Al on the top. The printed Table 1 takes precedence for the archival transcription; the drawing is not an additional data series. |
| Figs. 2–5, pp. 13–15 | Replotted primary liquidus, solidus, solvus and Al-rich eutectic data. Recover methods, measured sample compositions, run direction and impurity limits from the originals; heating and cooling arrests may reflect different processes. |
| Fig. 6, p. 15; Figs. 8, 10–13, pp. 17–20 | Replotted γ-loop, ordering, coherent and incoherent phase boundaries, dilute Fe in FCC Al, Curie points and moments. Keep coherent and incoherent measurements separate; keep resistivity and Mössbauer/chemical measurements traceable by method. |
| Fig. 7 and Table 3 / Fig. 9, pp. 16–18 | Supersaturated Al and lattice parameters: primary crystallography/volume leads. Fig. 9 plots half the conventional D0₃ cell edge. Room-temperature lattice data from quenched, as-cast and annealed specimens are not interchangeable. The Fe₂Al₉ composition in Table 3 differs from the ideal label in Table 2 and is tied to a Si-bearing alloy. |
| Table 4 and Fig. 14, pp. 20–21 | Historical Gibbs parameterization and its predictions. It omitted bcc chemical ordering and modeled three Al-rich compounds as stoichiometric. Keep separate from Table 1 and from primary thermochemistry. |
| Figs. 15–18, pp. 22–23 | Formation and mixing enthalpies, and partial Gibbs energies. Prefer original runs; several Gibbs series were transported to common temperatures using the chapter's model, and partial heats were sometimes integrated. Do not count both forms or merge salt-assisted and salt-free runs. |
| Table 5 and Figs. 19–21, pp. 24–25 | Interchange energies inferred from short-range order and competing ordering calculations. No direct CALPHAD coefficient mapping. |

This source yields a disabled evaluated record, with no new independent
experimental Al–Fe series or other-system equilibrium data. Primary
reprints, model curves, and numerical values outside the ingested phase
diagram table have not been digitized. See the
[prioritized Al–Fe checklist](future-sources/Al-Fe.md) for sources to recover
and scope-specific overlap flags. The chapter's multiproperty bibliography
also points to silicon-bearing Fe₂Al₉, Al–Fe–Si solidification, Al–Fe–Ni
phase reports, and activity/calorimetry sources with multiple systems.
Those references require the original specimens, conditions and phase
assignments before the corresponding data can be separated.
