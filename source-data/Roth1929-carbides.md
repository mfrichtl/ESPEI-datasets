# Roth (1929): thermochemistry of iron, manganese, and nickel

W. A. Roth, *Zeitschrift für angewandte Chemie* **42**(41), 981–984,
12 October 1929, [DOI: 10.1002/ange.19290424102](https://doi.org/10.1002/ange.19290424102).
Use the printed issue date and received date (19 June 1929), not OCR.
Supplied four-page PDF SHA-256:
`700ab8a95de593d51ef46e691248007a52ca2c6a0341674141135cf5fab07a6a`.
Roth's paper ends in the middle of p. 984; the article below it is unrelated.

## What the source reports

Roth and his collaborators inferred heats of formation from combustion
bomb calorimetry and product analyses, not direct synthesis. Roth writes
**heat evolved** on the product side: a negative number means formation
is endothermic. Convert a printed heat evolved \(q\) in kcal per mole of
carbide formula units to the modern reaction-energy sign and per-atom
basis by \(\Delta_{\mathrm f}X=-q\,4184/4\) J/mol atoms, where \(X=U\) for
the bomb-derived result and \(X=H\) for the summary table's constant-pressure
column. This uses the repository's 4.184 J/cal conversion; no independent
pressure or temperature correction was applied.

| Carbide | Evidence | Roth's heat evolved (kcal/mol formula units) | Stored (kJ/mol atoms) |
| --- | --- | ---: | ---: |
| Fe₃C | Roth–Doepke, degassed specimen, §I(d) | −3.9 | +4.0794 `UM_FORM` |
| Fe₃C | Roth's recommendation combining that result and Watasé, p. 984 | −5.4 (30%) | +5.6484 `HM_FORM` |
| Mn₃C | Roth group, impurity- and product-corrected, §III(d) | +17 | −17.782 `UM_FORM` |
| Mn₃C | Roth's recommendation combining that result and older work, p. 984 | +23 (10%) | −24.058 `HM_FORM` |
| Ni₃C | Roth group, mean of four trials, §II(b) and p. 984 | −9.2 (10%) | +9.6232 `HM_FORM` |

Percentages in parentheses are Roth's *probable error limits*, not
standard deviations or fit weights. The extra digits in stored quantities
come from conversion. Both volume and pressure columns give identical
printed carbide values; they are not duplicates to import separately.
For Fe₃C and Mn₃C the laboratory-only values in the text are archived as
custom `UM_FORM` because of the bomb context; no separate pressure-corrected
value for either laboratory-only result is stated.

No numerical reference temperature is specified for the carbide
formation results in this paper. Fe₃C's **400 °C** is a degassing
temperature, and **18 °C** in §II(b) is the Ni₃C density measurement.
Neither licenses assigning a 298 K reference. All five records are
disabled; `conditions.T=0` is only an index and `source.temperature_K`
is `null`. The nominal 101325 Pa is not the bomb pressure or a
stated numerical reference pressure. These are historical comparisons,
not ready-to-use calibration targets.

### Fe₃C — §I(d), p. 982 (PDF p. 2)

Acid separation of cementite and ferrite can leave occluded H₂ and
CH₄. The specimen contained 6.63% C against a nominal 6.68%; graphite
was not detected by Debye–Scherrer XRD after heating. Roth reports
2150 ± 4 cal/g before degassing, which would give **−26 kcal/mol
evolved**, and 2027 ± 7 cal/g after degassing, giving **−3.9 kcal/mol
evolved**. The former is a rejected preparation artifact, not another
formation datum. The combustion products used for the inference are
Fe₃O₄ and CO₂. The `FE:C` 3:1 mapping does not correct the specimen.

In the continuation at the top of the right column, Roth infers
**−7.0 kcal/mol evolved** from Watasé's 1928 work and recommends the
printed **−5.4** for ordinary β-graphite, using the original rounding.
The **−5.7** if using *Temperkohle* (α-graphite in Roth's terminology)
is a different carbon reference, not another measurement. Neither the
inferred Watasé number nor Roth's recommendation is independent of
its inputs. Do not count the recommendation alongside the Roth–Doepke
row or any future primary Watasé record as separate measurements.

### Mn₃C — §III(d), pp. 983–984 (PDF pp. 3–4)

The specimen contained substantial MnO and free graphite, as well as
FeSi₂, Fe₂P, and a trace of Fe₃C. Roth corrected for those constituents
and assumed 55% oxidation to Mn₃O₄; he states that using 60% would
raise the heat evolved on formation by 3 kcal/mol. The printed
combustion equation in the heading has three CO₂ on the product
side for one Mn₃C and is not atom-balanced. The records transcribe the
reported results; they do not recalculate a reaction from that equation.

The authors' +17 kcal/mol heat evolved is relative to metal and
β-graphite. Roth compares it with +27 inferred from Ruff–Gersten
and mentions Le Chatelier, then recommends **+23**, with about 10%
uncertainty. Use +23 as printed, not the arithmetic mean of the two
rounded inputs. No Mn allotrope is specified and no structure is
inferred for the single-sublattice archival placeholder.

### Ni₃C — §II(b), p. 983 (PDF p. 3)

The nominal carbide sample was 96.37% Ni₃C and 3.63% Ni, with no free
graphite detected. Carbon burned to CO₂; only 8–17% of Ni oxidized.
The four inferred formation heats evolved are −7.9, −10.6, −7.7,
and −10.5 kcal/mol. Keep the reported **−9.2 ± 0.8** in the text and
**10%** in the summary without interpreting either as a fit weight.
The formation equation specifies solid carbon but not its allotrope;
the absence of free graphite in the sample does not settle the reference.
The previously established Ni₃C archival configuration is reused,
not the 298 K or graphite assumptions of Meschel–Kleppa.

## Summary table outside the carbides

The [p. 984 table transcription](Roth1929-summary.csv) keeps the
printed signs, estimates, error limits, and separate volume (`V`) and
pressure (`P`) columns. Blank cells are printed dashes, not zeros.
The `MMe3C` row is the `Me3C` carbide series identified in the text.
The `MeO+CO2` row describes formation of carbonate **from oxide and
CO₂**, not from the elements. `Me(Co)5` refers to Fe(CO)₅ from iron
and CO in §I(f), not from the elements. Asterisks mark the cobalt
values as external to Roth's institute and probably too low.
The oxide, carbonate, and carbonyl entries are archived here, not
encoded as carbide inputs or assigned to phases in this review.

## Citation audit

| In the supplied paper | Bibliography or verification status |
| --- | --- |
| Method reference on p. 981 | `Roth1928Uebungen`, 4th edition, corroborated by the [1928 book review](https://doi.org/10.1002/ange.19280414814). |
| Footnote 1 | `RothChall1928` (publisher metadata spells Roth “Rot”; the supplied paper cites Roth) and `RothBertram1929` (verified article starts on p. 296 and contains the cited p. 297). |
| Footnote 2 | Acknowledgment of A. Lindner's XRD work, not a separate publication. |
| Footnote 3 | `Watase1928`, *The Heat of Formation of Cementite*, **17**, 1091–1109. The [Watasé audit](Watase1930-cementite.md) verifies the original citation and distinguishes the original reduction, Roth's inference, and Watasé's later recalculation using Roth's oxide inputs. |
| Footnote 4 | `Roth1928Carbon`, vol. 2, no. 4, October 1928. |
| Footnote 5 | `Mittasch1928`, the article covering the cited p. 828. |
| Footnote 6 | `RuffGersten1913MnNi`, p. 400; their preceding cementite article is `RuffGersten1913Fe3C`. Related experimental data have not been independently extracted. |

`Roth1929Beitrage` is a separately published related paper, not the
supplied PDF. Watasé reports 20 °C for his own experiments, not for
Roth–Doepke. Check the related Roth paper for Roth's reference
temperature and check for duplicate data before importing it.
Named literature values without full citations in the text remain
attributed only as reported by Roth.
