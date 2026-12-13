# McDonald (1967): Al and TiB₂ crucible drop calorimetry

R. A. McDonald, *Enthalpy, Heat Capacity, and Heat of Fusion of Aluminum
from 366° to 1647° K*, **12**(1), 115–118,
[DOI 10.1021/je60032a037](https://doi.org/10.1021/je60032a037),
`McDonald1967Al`. The supplied four-page article scan has SHA-256
`d9a9e987bde6806c9ffad676dce099aadc2698e509983e3a462b9c84b02938df`.
Printed pages 115–118 correspond to PDF pages 1–4. The adjacent papers
on pp. 115 and 118 are outside this source.

## Tables and record selection

| Source | Contents and selection |
|---|---|
| [Table I](McDonald1967-table-I.csv), p. 116 | 19 observed empty TiB₂ crucible drops (326.7–1765.6 K) and their printed deviations. One disabled `CRUCIBLE_HM_INCREMENT` record under [B–Ti](../datasets/2-binary/B-Ti/evaluated). |
| [Table II](McDonald1967-table-II.csv), p. 116 | 17 smoothed crucible enthalpies, including the 298.15 K zero; derived from Table I using Shomate [20]. One disabled crucible record. |
| [Table III](McDonald1967-table-III.csv), p. 116 | 16 independent [FCC Al drops](../datasets/1-unary/Al/non-equilibrium-thermochemical/FCC_A1/DH/AL-DH-FCC_A1-McDonald1967-table-III.json) (365.8–920.8 K) and 10 independent [liquid Al drops](../datasets/1-unary/Al/non-equilibrium-thermochemical/LIQUID/DH/AL-DH-LIQUID-McDonald1967-table-III.json) (941.4–1647.2 K) in two enabled `DH` records. Row 17 is the printed `(933.0) (M.P.)` marker; it has no measured enthalpy. Deviations from the smoothed curves are preserved in the CSV, including the internally inconsistent −4 cal/mol and −0.01% at 727.5 K. They are not uncertainties. |
| [Table IV](McDonald1967-table-IV.csv), p. 117 | Nine solid and nine liquid smoothed \(H\) and \(C_p\) values archived by phase and property (disabled `DH` and `CPM_SMOOTHED` records). Both sides of 933 K are retained. For solid Al, the author took rough 50 K averages from a curve drawn by eye through the drops, then smoothed the \(C_p\) with older data [4, 6, 11] and integrated a 20 K grid. Fig. 1 is that same smoothed \(C_p\) curve. |
| [Table V](McDonald1967-table-V.csv), p. 117 | Eleven literature quotations and one fusion estimate from this work. The literature rows are transcription/citation leads; their original temperatures, methods and input overlap have not been verified. Only the author's estimate has a JSON record here, disabled as a reduction of Tables III–IV. |

The author fitted the liquid Table III drops by least squares:
\(\Delta H(T)=7.588T-191.2\) cal/mol Al, with \(T\) in K, over 933–1650 K.
The slope is 31.748192 J/(mol Al·K) using the archival conversion; the
published \(C_p\) rounds to 7.59 cal/(mol Al·K). Table IV also tabulates
the regression through 1700 K, beyond its stated range. The fusion estimate
is the difference \(6888-4328=2560\) cal/mol Al between the two enthalpy
branches extrapolated to 933 K, or \(10711.04\pm209.2\) J/mol with the author's
±50 cal/mol scatter estimate. Omitting the near-melt solid upturn in the
smoothing gives about 2590 cal/mol. Neither result supplies an independent
fusion observation alongside the parent drops. Schmidt's measured fusion
heat is separate; the Kubaschewski critical mean quoted in both papers is
one evaluation.

## Specimens, units and reference

- Al was machined into cylinders; the paper reports 2.7 ppm Cu, 1.8 ppm Fe
  and 2.0 ppm Si. The copper-block drop calorimeter used previous empty
  Pt–10% Rh capsule measurements for the capsule correction. The
  TiB₂ loaded run used 6.072 g of Al in a 12.554 g crucible; the BN
  loaded run used 5.869 g of Al in a 5.336 g crucible. The two specimens
  share the apparatus. Table III superscript `b` identifies the TiB₂
  series; the unmarked rows and superscript `c` belong to the BN series.
- The TiB₂ crucible cracked, allowing molten Al to attack the capsule.
  The BN ware contained an oxide binder; methanol extraction reduced
  glazing but did not prevent reaction with the Al. Capsule corrosion
  was visible before the final BN drop at 727.5 K (`c`). The paper
  estimated a possible roughly 0.5% low bias in Al enthalpy from this
  reaction, with no rowwise uncertainty. No extra correction is applied.
  Review residuals by crucible and retain the final-drop flag.
- Tables I–II refer to the **empty** 8.736 g TiB₂ crucible with cover,
  sealed in a 15.029 g capsule; the crucible stuck to the capsule and
  was not reused as the Al container. TiB₂ was the only crystalline
  phase detected, but the reported purity was at most 95.7%. The printed
  impurity percentages are Al 0.02, Cr 3, Fe 1.2, Mo 0.07 and V 0.04.
  These are specimen enthalpies relative to the same specimen at 298.15 K.
  One source mole represents 69.54 g of that specimen. No correction to
  pure TiB₂, division by three, or native phase/endmember is assigned.
  `TIB2_CRUCIBLE_SPECIMEN` is an archival label and nominal \(X_\mathrm B=2/3\)
  is only the required loader index; the actual bulk mole fraction is unresolved.
  The extracted empty BN measurements are described but not tabulated;
  reaction products provide qualitative apparatus context only.
- The records use 101325 Pa as a nominal comparison condition. About
  8 cm Hg of He was used at sealing; the hot pressure was not reported.
  Temperatures are retained as printed. The adopted 933 K fusion point
  is attributed to IPTS-48; Stimson [22], Table 2, lists 660.1 °C at
  standard atmosphere. This does not verify the Al-run thermocouple
  calibration or justify shifting the drops to ITS-90.
- The Al basis is one mole of metallic Al, using the paper's gram atomic
  mass of 26.98 g. Convert the printed caloric values by \(4.184\) J/cal
  without rescaling the mole. The paper does not specify the calorie
  variant; the thermochemical calorie is the archival assumption. The
  apparatus citation [12] was identified, but the publisher PDF returned
  403. McDonald's [1965 graphite paper](https://doi.org/10.1021/je60026a011)
  cites the same apparatus and describes an NBS-traceable Pt/Pt–10% Rh
  comparison calibration for that run; neither its calibration nor the
  later Dow JANAF thermochemical-calorie convention verifies the Al run.

## Explicit enthalpy comparison

Use \(H_\mathrm{phase}(T,P)-H_\mathrm{FCC}(298.15\,\mathrm K,P)\) for both
Table III branches, with matched pressure assumption and per-mole-Al units.
These drops are independent of the direct \(C_p\) measurements used in the
Al assessment. ESPEI's dataset loader preserves `DH`,
`source.reference_phase` (`FCC_A1`) and `source.reference_temperature_K`
(`298.15`) for both enabled records. A reference-aware consumer computes
the difference from two model evaluations. The stock ESPEI
fixed-configuration likelihood does not evaluate `DH`. The
same-phase unary trial reader can use the FCC branch with a matching
reference temperature; the liquid branch requires explicit cross-phase
evaluation against FCC Al.

For a solid check, use the candidate's solid enthalpy difference or
\(\int_{298.15\,\mathrm K}^T C_{p,\mathrm{FCC}}\,dT'\). For a liquid
constant-\(C_p\) trial with an explicit fusion anchor, the predicted increment
is the solid sensible heat to \(T_m\), plus \(\Delta H_\mathrm{fus}(T_m)\),
plus \(C_{p,\mathrm L}(T-T_m)\). A within-liquid difference cancels the solid
reference and fusion contribution and can check the slope; it reuses these
same drops and cannot be scored as a second independent series. Keep
Schmidt's separate measured fusion heat distinct and reserve Leitner as a
whole-source holdout. These are comparison conventions; no fit was run.

## Citation and overlap audit

| Ref. | Role and unresolved scope |
|---|---|
| 1–2 | Awbery (1938; `Awbery1938AlFusion`) remains an overlap lead. The [Awbery–Griffiths original](AwberyGriffiths-drop-calorimetry.md#aluminum-crosswalk) gives 92.4 cal/g, consistent with McDonald's 2493 cal/mol quotation, and prints 0.66 cal/(g·K) over 657–760 °C. The mean conflicts with the drops. McDonald's proposed 0.33 remains conjecture. |
| 3 | Evans–Jacobson–Munson–Wagman (1955), *J. Res. NBS* **55**, 83; alkali-metal heat-capacity analogy. No Al input or alkali observation is reproduced. |
| 4, 6, 11 | Giauque–Meads (`GiauqueMeads1941AlCu`), Griffiths–Griffiths (`GriffithsGriffiths1914LowTemperature`), and Maier–Anderson: older \(C_p\) and the single- to multicrystal adjustment reused in the smoothed solid branch. [Cu](future-sources/Cu.md) from Giauque–Meads and the [Pb](future-sources/Pb.md) measurements from Pochapsky are separate leads. |
| 5, 24, 27 | Glaser, Umino and Wüst–Meuthen–Durrer: older liquid calorimetry. Recover original drops and intervals before using the quoted mean heat capacities. The text calls Glaser “Glasser” once and mispoints to Umino as [14]; the bibliography and Table V identify Umino as [24]. |
| 7–9, 23 | Hultgren et al. (`HultgrenOrrAndersonKelley1963`), Kelley (`Kelley1960Bulletin584`), Kubaschewski et al. (`KubaschewskiEtAl1950Fusion`) and Stull–Sinke (`StullSinke1956Elements`): evaluated comparisons in Table V. Schmidt quotes the same Kubaschewski critical mean. Its Hultgren source is the 1969 supplement, distinct from the 1963 book; trace inputs before counting either evaluation as evidence. |
| 10, 18–19 | Laemmel, Pochapsky (`Pochapsky1953AlPb`) and Seekamp: earlier reports of the near-melt slope increase. These support source tracing; they are not observations added to Table III. |
| 12–13 | McDonald–Stull, `McDonaldStull1961AZ80` describes the drop apparatus; `McDonaldStull1961BN` is the older BN comparator. [Ditmars–Douglas](https://doi.org/10.6028/jres.075A.031) also cites both publications for prior alumina results; distinguish calibrant/comparison evidence from independent [Al–O](future-sources/Al-O.md) datasets. The alloy calorimetry is filed under [Al–Mg–Zn](future-sources/Al-Mg-Zn.md). |
| 14, 17, 25 | Mezaki–Tilleux–Barnes, Osment, and Walker–Ewing–Miller (`WalkerEwingMiller1957TiB2`): independent crucible comparators cited by the paper. [B–Ti](future-sources/B-Ti.md) tracks the thesis/proceedings crosswalk and the apparent report-number mismatch for Osment. |
| 15–16, 26 | Oelsen–Oelsen–Thiel, Oelsen–Rieskamp–Oelsen, and Wittig: quoted fusion determinations; recover each reduction and distinguish independent runs from reused inputs. |
| 20, 22 | Shomate (`Shomate1954ThermochemicalSmoothing`) describes the smoothing method; Stimson (`Stimson1961IPTS48`) defines the 1948 scale and secondary reference points. Neither adds a McDonald observation. |
| 21 | Speros–Woodhouse, [Nature communication](https://doi.org/10.1038/1971261a0) and [full DTA paper](https://doi.org/10.1021/j100804a047) (`SperosWoodhouse1963DTA`); check overlap before using the Table V quotation. |

The [Al checklist](future-sources/Al.md) tracks original sources and the
Gabriel workbook. Gabriel [36] and Leitner [33] cite McDonald; any
reproduced or subsampled McDonald observations retain this source lineage.

## Validation

Checked Tables I–V on the rendered pages and cross-checked all 286
tabulated temperatures, values, deviations and uncertainty cells with the
positioned PDF text, correcting text-extraction artifacts against the
rendered pages. Checked JSON row selections and all 99 converted values
against the transcriptions and verified the Table IV fusion difference.
The loader returns the two measured Al `DH` records by default and all
nine McDonald records with disabled records included. Both enabled records
retain their explicit reference fields. `espei --check-datasets datasets`
passes.
