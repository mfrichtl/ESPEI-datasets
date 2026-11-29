# Watasé (1930): heat of formation of cementite

Takeo Watasé, *Zeitschrift für Physikalische Chemie* **147A**, 390–395,
[DOI: 10.1515/zpch-1930-14733](https://doi.org/10.1515/zpch-1930-14733).
Translated by A. Lindner; received 6 March 1930 as printed.
Supplied six-page PDF SHA-256:
`24430346061712245bd8f6ac9f1f4962bc1e2626d515f6111663e81f522dcc5d`.

This is a recalculation, **not new calorimetry**. The
[1928 original](https://books.google.com/books?id=RteBRNEw1dEC&pg=PA1091),
*The Heat of Formation of Cementite*, First Series **17**, 1091–1109,
reports the same five benzoic-acid and three sucrose trials (Tables 3
and 5 on pp. 1099 and 1101). Page 1091 gives the oxygen charging
pressure as 30 kg/cm² in the bomb; it is not the formation reference
pressure. Page 1109 confirms that the earlier formation result was also
assigned to 20 °C. The 1930 footnote cites p. 1090, but the original
article begins on p. 1091, as cited by Roth. The inspected scans of
pp. 1091 and 1109 have SHA-256
`6125645a0bf01841f51a24f3b1b7da3f58da93dfad6df04d00bffcfa71b4eab1`
and `76e9733e416e595fe74e6972902b7d047c0d7a20c036c4720633d1040f9dfa3d`.

## Reactions, signs, and basis

Watasé writes heat evolved \(q\) on the product side. The reduction is
to combustion of one mole of Fe₃C to magnetite and CO₂:
\(\mathrm{Fe_3C(s)+3O_2(g)\rightarrow Fe_3O_4(s)+CO_2(g)}\).
The measured solid residue contained magnetite and hematite. The
product correction uses
\(\mathrm{2Fe_3O_4+\tfrac12O_2\rightarrow3Fe_2O_3}\) with heat evolved
\(3q_{\mathrm f}(\mathrm{Fe_2O_3})-2q_{\mathrm f}(\mathrm{Fe_3O_4})\).
Watasé changes it from **51.2 to 61.4 kcal** per reaction as written.
Page 390 reverses the oxide names in the sentence giving Roth's
numbers; the equations on pp. 392 and 394 and Roth's own paper confirm
**265.7 for Fe₃O₄** and **197.6 for Fe₂O₃**, in kcal/mol oxide.

For \(\mathrm{3\alpha\text{-}Fe(s)+C(\beta\text{-}graphite)\rightarrow Fe_3C(s)}\),
the reported cycle uses
\(q_{\mathrm f}(\mathrm{Fe_3C}) =
q_{\mathrm f}(\mathrm{Fe_3O_4})+q_{\mathrm f}(\mathrm{CO_2})
-q_{\mathrm{comb}}(\mathrm{Fe_3C})\).
The rounded inputs give \(265.7+94.27-362.5=-2.53\) kcal/mol Fe₃C.
Use the printed rounded **−2.5**, not −2.53. The earlier calculation
used \(267.2+94.27-366.3=-4.83\), reported as **−4.8**. Neither printed
heat-evolved value is the sign of the modern reaction energy.

Both archived outputs use the modern sign and per-atom basis,
\(\Delta U=-q\,4184/4\) J/mol atoms of Fe₃C for \(q\) in kcal/mol
Fe₃C. The assigned **20 °C = 293.15 K** is from experiments run at
19–21 °C, not a placeholder or 298.15 K. Nominal 101325 Pa is not the
bomb pressure; no pressure or standard-state correction was inferred.

| Disabled output | Printed heat evolved (kcal/mol Fe₃C) | Stored (J/mol atoms of Fe₃C) |
| --- | ---: | ---: |
| `UM_COMB`, revised weighted combustion result | +362.5 ± 0.1 | −379175 |
| `UM_FORM`, revised formation result | −2.5 | +2615 |

The custom `UM_COMB` is a **reaction** energy, not a same-phase
property or a formation datum. The archived 1928 reduction of the
same experiments is metadata, not a second set of targets. No
constant-pressure formation enthalpy was independently reported.
The present ESPEI thermochemical path does not use these custom
outputs; do not move this observation above the 298.15 K cutoff.

## Experiments, transcription, and uncertainty

The cementite was electrolytically isolated from approximately 2% C
steel and analyzed as 93.30% Fe and 6.65% C. No free graphite was
detected by Debye–Scherrer XRD. Watasé judged occluded gas negligible
after prolonged vacuum drying; he did not give a quantitative bound.
The nominal `FE:C` configuration does not correct the sample.

- [Tables 2 and 3 transcription](Watase1930-tables-2-3.csv) keeps all
  eight rows, split by binder. `delta_T` is the calorimeter rise, not
  the reaction temperature. Table 2 run 1 gives **3993.2 cal** in 1930,
  versus **3883.2 cal** in 1928; the two agree on the 964.0 cal
  assigned to cementite. Do not use the apparent printing discrepancy
  to change the revised result. The final subscript digit of ΔT for
  Table 2 run 2 is unclear in the supplied scan (`1.686?` in the CSV);
  it is not used in either JSON. Read run 3's corrected heat and final
  column as **1150.7 cal** and **365.6 kcal**, not the OCR values.
- The revised benzoic-acid mean is **366.8 ± 0.3** (5 runs) and the
  revised sucrose mean **362.3 ± 0.1** (3 runs), both in kcal/mol Fe₃C.
  Use Watasé's printed weighted **362.5 ± 0.1**, not a new pooled
  mean or weights inferred from rounded digits. The earlier series
  differ as well; p. 1104 of the 1928 paper discusses the sensitivity
  to pellet composition. The revised means differ by **4.5 kcal/mol
  Fe₃C**, far more than the quoted ±0.1, which applies to the
  *combustion* summary, not to a full formation uncertainty.
- [Table 1 transcription](Watase1930-table-1.csv) records secondary
  literature values as printed, including the two stated temperatures
  and Baykoff's “no measurable heat developed,” not an exact zero.
  These are leads, not new records or admitted observations.

Watasé's combustion observations are separate from Roth–Doepke's,
but the 1930 reduction uses Roth's oxide inputs. Roth's −5.4 kcal/mol
recommendation already combines his result with an inference from
Watasé's 1928 experiments. Do not count that recommendation or the
1928 and 1930 reductions as independent of the underlying trials.
The 293.15 K assignment does not establish a temperature for
Roth–Doepke. No Cp data are supplied and the planned Fe₃C Cp trial
is unchanged.

## Citation audit

The two Watasé papers are `Watase1928` and `Watase1930`. The numbered
notes in 1930 identify the translator, the 1928 experiments, and
`Roth1929` and `Roth1929Beitrage`. The method footnote refers to p. 307 of
`OstwaldLuther1910` (edition corroborated by the [1910 notice](https://doi.org/10.1002/bbpc.19100160908)).
The oxide compilation and the attribution of the CO₂ value to Roth
and Wallasch refer to `LandoltBornstein1912`; the exact CO₂ entry
has not been independently verified.

| Table 1 row | Bibliography or verification status |
| --- | --- |
| 1 | `Campbell1901`; pp. 211–228, also cited in the 1928 paper. |
| 2 | `SchenckSemillerFalcke1907`, pp. 1704–1725; the 1928 paper cites p. 1709 of vol. 40 but gives 1904, which the 1930 table repeats. Preserve the printed year in the transcription. |
| 3 | The 1928 p. 1092 note points to the Russian Metallurgical Society (1911) and *Stahl und Eisen* **32**, p. 65. The exact original title and publication details remain unverified. |
| 4 | `Baykoff1911`, pp. 315–319, identified by the 1928 p. 1093 footnote. |
| 5 | `RuffGersten1912Fe3C`, cited at p. 63 in the original Watasé paper; distinct from the 1913 paper in the bibliography. |
| 6 | `MaxwellHayes1926`, cited at p. 584 in the original Watasé paper. |
| 7 | `BrodieJenningsHayes1926`, starting p. 615 in the 1928 citation. The surname Jennings is corroborated by the [published index listing](https://books.google.com/books?id=lD7KAQSnbREC&pg=PA659); the 1930 table prints “Jennigs.” The publication's data and their reduction were not verified. |
| 8 | Schenck (1926) as printed; exact paper and basis for the rounded value not verified. |
