# Morris et al. (1966): δ and liquid iron drop calorimetry

J. P. Morris, E. F. Foerster, C. W. Schultz, and G. R. Zellars,
*Use of a Diphenyl Ether Calorimeter in Determining the Heat of Fusion of Iron*,
U.S. Bureau of Mines Report of Investigations 6723 (1966), 14 printed pages,
`MorrisFoersterSchultzZellars1966`. The title page says the manuscript was
completed in February 1965. [Catalog and public scan](https://hdl.handle.net/2027/mdp.39015078525220);
[Google Books scan](https://books.google.com/books?id=TFppC2vC1FoC&printsec=frontcover).
The inspected 17-page PDF was assembled from the reader's high-resolution
page images; its SHA-256 is
`ea7b72fc122790e43f3147ec22859280f9df65f1d9e4963e3f013f4031a73480`.
Printed page \(n\) is PDF page \(n+3\).

## Specimens, calibration, and reference

- The authors cut specimens from one ingot of commercial electrolytic
  iron (reported 99.95% Fe), first melted in hydrogen to remove oxide.
  Drops used alumina crucibles. The apparatus maintained He with 10%
  H₂ in the furnace and flushed the receiving well with Ar before
  assembly (pp. 4–6); numerical pressure was not reported. The JSON's
  101325 Pa is nominal. Specimen weights are preserved without inferring
  sample identifiers or an impurity composition.
- Diphenyl ether near its 26.9 °C freezing point converted heat to a
  measurable displacement of the mercury meniscus. The authors used the
  pre/post heat-leak rates (Fig. 4, p. 7) and separate empty-crucible drops
  (pp. 8–11). The accepted calibration was 22.76 cal/cm, equivalent to
  19.03 cal per g of displaced mercury. Their optical pyrometer used
  metal freezing points, including adopted Ni 1725 K and Fe 1808 K.
  Neither is a new independent melting-point observation or a modern
  temperature-scale correction.
- [Table 2](Morris1966-table-2.csv) prints \(H_T-H_{298}\), with common
  stable α-Fe at the printed 298 K reference for both hot branches.
  As a reduction check, using 55.85 g/mol and multiplying the measured
  displacement by 22.76 cal/cm leaves 11.16–12.79 cal/mol between the
  calculated drop to the bath and the printed \(H_T-H_{298}\). The sign
  and size are consistent with the warm bath versus the reference; the
  report does not spell out the exact correction or additional reference
  digits. Use the published enthalpy column directly, converting only by
  4.184 J/cal, with no further mass, site, temperature, or bath correction.

## Table 2: measured drop enthalpies

| Printed rows | State on drop | Range (K) | Dataset decision |
| --- | --- | --- | --- |
| 1–5 | δ-ferrite (`BCC_A2`) | 1725–1807 | Five enabled `DH` observations |
| 8–21 | Liquid | 1808–1875 | Fourteen enabled `DH` observations, preserving both 1869 K drops |
| 6, 7, 22 | Partly melted δ + liquid | 1808, 1808, 1809 | Three disabled `DH_MIXED_DELTA_LIQUID` observations; no measured phase fractions |

Table 2 does not label states by row. The text on p. 11 identifies
three partly melted specimens; Fig. 5 shows the same Table 2 observations
and assigns the two drops at 1808 K with 15196 and 15616 cal/mol and the
1809 K drop at 16786 cal/mol to the intermediate segment. The 1808 K
drop at 17347 cal/mol is on the liquid branch. Regressing the assigned
single-phase rows reproduces the printed fits (enthalpy in cal/mol Fe,
\(T\) in K):

\[
H_\delta(T)-H_{298}=-4262+10.109\,T
\quad(1725\text{–}1808\ \mathrm{K}),\qquad
H_\ell(T)-H_{298}=-344+9.766\,T
\quad(1808\text{–}1875\ \mathrm{K}).
\]

The corresponding regression standard errors of estimate are 39 and
63 cal/mol Fe (not individual experimental uncertainties).
The slopes imply branch-average \(C_p\) of 42.296 and 40.861
J/(mol Fe·K) over the respective fitted intervals; they are derived,
not additional \(C_p\) measurements. Fig. 5 was checked for assignments
and was not digitized.

For use in a caller-selected fit, evaluate \(H_\phi(T)-H_\alpha(298\,\mathrm K)\)
with the measured phase constrained. For liquid, a generic same-phase
`DH` calculation cannot reproduce this reference; stock ESPEI does not
score these `DH` outputs as a native property. Use an explicit common-reference
enthalpy residual. Group both branches as one acquisition for source
holdouts; they share the calibration, sample ingot and reference. These
drops constrain high-temperature total enthalpy and its slope, but do
not isolate vacancy enthalpy or measure the γ→δ latent heat.

## Table 3: reductions and cited comparisons

[Table 3](Morris1966-table-3.csv) prints the two fitted phase enthalpies
at 1808 K and their difference: **3298 ± 100 cal/mol Fe**
(13.798832 ± 0.418400 kJ/mol Fe). The report labels this and the two
Morris branch intervals as 95% confidence limits. The two regressions
predict 14015.24 and 17312.74 cal/mol Fe at 1808 K before rounding.
The three Morris reductions are disabled to avoid counting Table 2
twice. The Ferrier–Olette and Hultgren columns are transcribed as quoted
comparisons; they are not attributed to the Morris acquisition. The
Ferrier–Olette source is now separately [verified from the primary
paper](FerrierOlette1962-iron-drop-enthalpy.md); the Hultgren source
remains access restricted. On p. 14, quoted δ/liquid slopes are
9.998/11.226 for Ferrier–Olette and 9.94/10.52 for Hultgren,
in cal/(mol Fe·K); only the Hultgren δ average is explicitly scoped to
1725–1808 K in that discussion.

## Cross-system calibration and citation audit

[Table 1](Morris1966-table-1.csv) preserves all 31 calibration drops:
16 Mo, seven recrystallized alumina and eight Pt. The temperature, mass,
imported heat content, net mercury displacement and apparatus factor
are kept in printed order. The three corresponding JSON records archive
the factors as disabled instrument evidence. Specimen heat contents
were supplied by prior publications to determine those factors; the
present report does not independently measure Mo, Pt or corundum
enthalpy. The table gives mean/standard deviation in cal/cm of
22.760/0.084 (Mo), 22.734/0.062 (alumina), and 22.769/0.105 (Pt).
Page 10 instead states 0.052 for alumina. The rounded alumina factors
give a sample standard deviation of about 0.0613; both printed values
are preserved.

| Morris locator | Source and evidence boundary |
| --- | --- |
| n. 5, 13 | Hultgren, Newcombe, Orr and Warner, *A Diphenyl Ether Calorimeter for Measuring High Temperature Heat Contents of Metals and Alloys*, NPL Symposium 9, paper 1H (Morris cites the 1960 Chemical Publishing edition, pp. 118–124). Apparatus predecessor; its 18.95 cal/g of displaced Hg was calibrated with Pt. The Morris Pt trials are separate, but check what reference enthalpies each used. |
| n. 6, 14 | [Giguère–Morissette–Olmos (1955)](https://doi.org/10.1139/v55-077), *Can. J. Chem.* **33**, 657–664. Independent glass apparatus and ice/electrical and water-evaporation calibrations (19.01 and 19.04 cal/g displaced Hg, as quoted). Apparatus comparison, not Hg thermochemistry. |
| n. 8 | [Morris–Zellars (1956)](https://doi.org/10.1007/BF03377824), `MorrisZellars1956`: same furnace temperature-control design and separate primary [Cu](future-sources/Cu.md)/[Cu–Fe](future-sources/Cu-Fe.md) vapor-pressure and activity lead. RI 6723 gives no new alloy values. |
| n. 10, 16, 18 | [Hultgren–Orr–Anderson–Kelley (1963)](https://archive.org/details/selectedvaluesof0000ralp), `HultgrenOrrAndersonKelley1963`. The report cites pp. 177 and 221 for the Mo/Pt calibration inputs and cites the same edition for the selected iron comparison. It cannot incorporate the later Morris report as a published source. The full tables are access restricted at the linked scan; do not substitute the 1973 edition or its Fe data. |
| n. 11 | Ferrier–Olette (1962), corundum high-temperature enthalpy, *C. R. Acad. Sci.* **254**, 4293–4295. Primary [Al–O lead](future-sources/Al-O.md); separate article from the iron study. |
| n. 15, 17 | [Ferrier–Olette (1962), iron](FerrierOlette1962-iron-drop-enthalpy.md), *C. R. Acad. Sci.* **254**, 2322–2324, `FerrierOlette1962Iron`. The original tables, A/B states and assignable plotted markers are archived separately. The 1959 solid-series relationship remains unverified. |

The later Fe evaluations in the [solid calorimetry crosswalk](Fe-solid-calorimetry-crosswalk.md#braun-anderson-and-evaluated-references)
cite Morris or discuss related evidence. Check shared input data before
treating any evaluation as a holdout. The existing assessments and dataset
flags were not changed.
