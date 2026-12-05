# Ferrier and Olette (1962): high-temperature iron drop calorimetry

Albert Ferrier and Michel Olette, “Mesure de la capacité calorifique du fer
entre 910 et 1937 °C,” *Comptes rendus hebdomadaires des séances de l’Académie
des sciences* **254**(13), 2322–2324, issue of 26 March 1962 (presented 19
March, per p. 2324), `FerrierOlette1962Iron`. [Primary scan, part 2, starting
at p. 2322](https://archive.org/details/ComptesRendusAcademieDesSciences0254/ComptesRendusAcadmieDesSciences-Tome254-Janvier-juin1962Partie2/page/n631/mode/1up).
Printed pp. 2322–2324 are Archive leaves 631–633, full-volume PDF pp. 632–634,
and three-page extract pp. 1–3. The visually inspected extract SHA-256 is
`e1cd3a687cc9a763417c06e17b41aab3ceddf3e9be7413b0ad69e8f1f23ab6ad`.

## Specimens, apparatus and reference

- The specimens were vacuum-melted Fe of at least 99.95% purity. After
  heating above 1650 °C in the liquid state, some specimens contained
  0.02–0.04% O₂ and 0.005–0.008% N₂, as printed. No specimen or assay
  identifier is attached to a plotted marker; no correction or alloy
  composition has been inferred.
- The furnace used a molybdenum heater protected by flowing nitrogen with
  10% hydrogen and a recrystallized alumina tube. The apparatus was filled
  with argon at **20 mm Hg** (2666.45 Pa in JSON). The sample sat in a pure
  alumina box inside a molybdenum container. **A (filled triangle)** was
  helium-filled and arc-sealed; a thermocouple measured above the container.
  The pressure inside the sealed container was not reported. **B (open
  circle)** used a blackbody container viewed at its center by a pyrometer.
  The Rh(13%)-Pt/Pt thermocouple and optical pyrometry were calibrated against
  adopted Au, Pd and Pt fusion points of 1063, 1552 and 1769 °C.
- Enthalpies are referred to the final 25 °C state, stable α-Fe, per 55.85 g
  Fe (one gram-atom in the paper). Convert plotted kcal/g-atom by 4184 J/kcal
  to J/mol Fe and temperatures by +273.15 K; no extra mass or site-ratio
  conversion, pressure adjustment, or retrospective temperature-scale
  correction. The common \(H_\alpha(298.15\,\mathrm K)\) reference differs
  from the printed 298 K reference of Morris and Schaefers.

## Printed tables and reductions

The [first table](FerrierOlette1962-regressions.csv) on p. 2323 reports
least-squares fits, counts by method, extreme signed deviations and RMS
deviations. With \(\theta\) in °C, \(H_\phi(\theta)-H_\alpha(25\,^\circ
\mathrm C)=a\theta+b\) in cal/mol Fe:

| Phase and printed interval | A / B count | \(a\), cal/(mol Fe·K) | \(b\), cal/mol Fe | Extreme deviations, cal/mol Fe | RMS, cal/mol Fe |
| --- | ---: | ---: | ---: | ---: | ---: |
| γ, A₃–A₄ | 24 / — | 8.460 | +526 | +101 / −80 | 52 |
| δ, A₄–fusion | 24 / 15 | 9.998 | −1352 | +162 / −166 | 91 |
| Liquid, fusion–1836 °C | 14 / 20 | 11.226 | +54 | +190 / −199 | 107 |

The slopes correspond to branch-average \(C_p\) of 35.397, 41.832 and
46.970 J/(mol Fe·K). The slopes and RMS scatter are regression summaries;
the paper provides neither pointwise \(C_p\) nor individual drop
uncertainties. The table does not report individual γ observations.

The [second table](FerrierOlette1962-transformations.csv) gives the
differences between adjacent fitted lines at temperatures **adopted from
Boulanger**. At \(1392\pm1\) °C the γ→δ heat is \(263\pm70\) cal/mol Fe
(1.1004 ± 0.2929 kJ/mol); at \(1536\pm1\) °C the δ→liquid heat is
\(3292\pm80\) cal/mol Fe (13.7737 ± 0.3347 kJ/mol). Direct subtraction
of the printed lines gives 262.896 and 3292.208 cal/mol Fe. The heat
half-widths are the authors' 95% intervals under Gaussian errors and
linearity; the temperature half-widths are separate. Both heats are
archived disabled because they are reductions of the same calorimetry.
Neither adopted temperature is a new equilibrium observation.

The dotted liquid curve is a hypothetical alternative discussed on p. 2324,
with short-range order as a possible interpretation of a change in slope.
Extrapolating its upper segment gives 3600–3700 cal/mol Fe for δ fusion;
extrapolating also the γ line gives at least 4100 cal/mol Fe for hypothetical
γ fusion near 1520 °C (versus 4400 inferred from Fe–C in ref. 7). These are
discussed scenarios. The dotted/dashed curves, arrows, and inferred heats
have no individual measurement tuples to ingest.

## Figure digitization

[Raw marker coordinates](FerrierOlette1962-figure.csv) are in the full
4267 × 6400 px raster from `pdftoppm -f 2 -l 2 -r 300 -png` on the extract,
with origin at the upper-left, \(x\) rightward, \(y\) downward. The figure
axes are linear in °C and kcal/g-atom. Four grid-frame intersections anchor
the calibration:

| \(\theta\) (°C) | \(H_\theta-H_{25}\) (kcal/mol Fe) | \(x\) (px) | \(y\) (px) |
| ---: | ---: | ---: | ---: |
| 1400 | 22 | 834 | 3477 |
| 2000 | 22 | 3229 | 3481 |
| 1400 | 12 | 841 | 5486 |
| 2000 | 12 | 3225 | 5502 |

Solve the bilinear calibration for \(u=(\theta-1400)/600\) and
\(v=(22-H)/10\), namely \(x=834+2395u+(7-11u)v\),
\(y=3477+4u+(2009+12u)v\). Marker centers are manual estimates;
use the center of the ring or the triangle's centroid. Round the
digitized coordinates in data space to 1 °C and 0.01 kcal/mol, keeping
the prose temperatures for the two rightmost drops, 1836 and 1937 °C.
The rounding is a transcription convention. A digitizing allowance of
roughly ±3 °C and ±0.05 kcal/mol Fe covers graphical reading and grid
distortion; this is not a source uncertainty.

The CSV orders the assignable markers by branch and plotted position;
acquisition order is unavailable. It retains seven δ drops (three A, four B)
and 16 liquid drops (one A, 15 B, including the far-right B marker).
Crowded clusters and unreadable symbols were omitted. The second and third
δ markers happen to have the same rounded enthalpy; the A/B pair near
1638 °C remains two observations. The subset cannot reconstruct
the printed regressions or establish the relative prevalence of A and B.
The 1937 °C drop is archived separately and disabled, preserving the authors'
exclusion because it is 101 °C beyond the preceding drop. Its temperature is
printed and its enthalpy is digitized.

The 22 in-range, phase-assigned observations are enabled as `DH` for a
caller with an explicit solid-reference residual
\(H_\phi(T,P)-H_\alpha(298.15\,\mathrm K,P)\); stock ESPEI does not score
this as a native enthalpy-increment objective. Hold out both phases and both
methods together when testing an assessment with this acquisition. It
can check the phase-constrained δ and liquid enthalpy levels and extend
liquid coverage above the Morris series; it cannot isolate vacancy
enthalpy. Do not treat the δ drops as an independent source from the 1959
solid series until their run-level relationship is established.

## Citations and overlap

| Paper locator | Source and status |
| --- | --- |
| [1] 1959 symposium | `OletteFerrier1959`: “High temperature enthalpy of gamma and delta pure iron,” NPL Symposium 9, vol. 2, paper 4H, pp. 100–109. The meeting was 4–6 June 1958; the [HMSO 1959 vol. 2 scan](https://hdl.handle.net/2027/mdp.39015016009428) is search-only (OCLC 2682837, LCCN 59004437). The [1960 US edition](https://catalog.hathitrust.org/Record/006221892) is also search-only. The 1962 introduction calls ref. 1 its prior compilation and then describes the present measurements; this is not a specimen/run key. The earlier title and available citations concern solids, with no identified earlier liquid series. |
| [2] Previous calorimeter | Michel Olette, “Calorimètre du type Nernst-Magnus pour la mesure des capacités calorifiques jusqu'à 1600 °C,” [*Comptes rendus* **244**, 891–894 (1957)](https://archive.org/details/ComptesRendusAcademieDesSciences0244), `Olette1957Calorimeter`. The separate apparatus paper also tabulates alumina calibration measurements; see the [Al–O queue](future-sources/Al-O.md). |
| [3] Drop mechanism | `Ferrier1962DropMechanism`, [*J. Sci. Instrum.* **39**, 233–234](https://doi.org/10.1088/0950-7671/39/5/421), published after the in-press citation on p. 2324. Verify the mechanism and series-B temperature measurement without treating the apparatus report as another Fe series. |
| [4] Corundum standard | `Kelley1960Bulletin584`, [USBM Bulletin 584, p. 10](https://digital.library.unt.edu/ark:/67531/metadc12739), evaluated alumina comparison. The iron paper mentions agreement with the selected function and promises a separate communication. It prints no alumina drop rows. |
| [5] Fe preparation | Olette and Chaillou, *Le Vide* **76**, 177 (1958), vacuum-melting source; title and specimen relation unverified. |
| [6] Adopted A₄ and fusion temperatures | `Boulanger1956Fe`, [*Rev. Métallurgie* **53**, 311–319](https://doi.org/10.1051/metal/195653040311). Compare with Boulanger's earlier communication before counting fixed points. |
| [7] Diagram-based fusion heats | `Ferrier1962FusionDiagrams`, [*Comptes rendus* **254**, 104–106](https://archive.org/details/ComptesRendusAcademieDesSciences0254/ComptesRendusAcadmieDesSciences-Tome254-Janvier-juin1962Partie1/page/n106/mode/1up). The separate paper infers unary Fe fusion heats from C–Fe, Fe–P and Fe–S. It reuses binary activity and boundary evidence; the present calorimetry reports no new alloy endpoints. |

[Morris et al.](Morris1966-iron-drop-enthalpy.md#table-3-reductions-and-cited-comparisons)
quote Ferrier–Olette's slopes and fusion heat; the Morris Table 2 drops
were measured separately. [Desai (1986), §2.2](https://srd.nist.gov/jpcrdreprint/1.555761.pdf)
lists the two Ferrier/Olette papers separately. [Orr and Chipman](https://escholarship.org/uc/item/54h8q7r6)
use the 1959 record for γ and the 1962 regression for δ and liquid; their
summary mentions liquid data up to ~2210 K, whereas the primary regression
ends at 2109.15 K. [Haas and Chase (1989), Fig. 33 and discussion](https://doi.org/10.3133/ofr89138)
combine the literature series and state that their liquid values were read
from the 1962 figure. The discussion prints “1968” for the Olette-first
citation; its own bibliography names the 1958 symposium, paper 4H.
These secondary uses do not identify shared solid-run IDs or supply a
second liquid acquisition. The 1959 paper is deferred for a possible
library scan request; the [Fe checklist](future-sources/Fe.md)
records the request details. The separate [corundum paper](future-sources/Al-O.md)
at pp. 4293–4295 is the next source for the 1962 alumina validation work.
