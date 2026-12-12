# Takahashi, Azumi and Sekine (1989): aluminum calorimetry

Y. Takahashi, T. Azumi and Y. Sekine, “Heat capacity of aluminum from 80 to
880 K,” *Thermochimica Acta* **139**, 133–137,
[DOI 10.1016/0040-6031(89)87016-9](https://doi.org/10.1016/0040-6031(89)87016-9).
The inspected five-page PDF has SHA-256
`809facd8c293b6e61f50a871642307d2d2c634d6461e46e3f88dde9a45800579`.
Printed page = PDF page + 132.

## Specimen, calibration and conditions

All five series used one 99.999% Sumitomo Al disc, about 10 mm in diameter
and 2 mm thick, weighing 0.6081 g. It was annealed for 4 h at 880 K in
vacuum. The reported impurity mass fractions are 2 ppm Mg and 1 ppm each
Fe, Si, Cu and Na; the authors made no impurity correction. They first
determined the heat capacity at room temperature against α-alumina, using
a 0.0230 g glassy-carbon absorbing disc and less than 0.002 g Apiezon-N
grease. The authors corrected for these addenda, together less than 3% of
the gross heat capacity at calibration. For the temperature series they
coated the front surface of the same Al specimen with Dry Graphite Film.
See p. 134 (PDF p. 2).

The reported ±1.5% reproducibility across series is not a pointwise
uncertainty. All five series share the specimen and room-temperature
calibration. The separate method test on alumina [8] is not a pointwise Al
uncertainty either. Measurement pressure and the temperature scale are
not named; `P: 101325` is nominal and no temperature or pressure
conversion was applied. Vacuum annealing describes specimen preparation.
The unannealed specimen gave higher values above 260 K (about 1% near
300 K); the paper does not tabulate those values.

## FCC Al records

[Table 1](Takahashi1989-table-1.csv), printed pp. 135–136 (PDF pp. 3–4),
contains 189 experimental `CPM` rows. Read each column pair top to bottom,
then left to right. The CSV retains printed and PDF pages, column pair,
series label, and every reading in order. Each enabled JSON preserves
its series exactly, without sorting across series or averaging repeated
measurements in overlapping temperature ranges. The printed units are
J/(mol Al·K), using 26.981539 g/mol Al; no additional scaling is needed
for the 1:1 `FCC_A1` configuration `AL:VA`, with an empty second sublattice.

| Series | Rows | Observed range (K) | Printed page and column pairs |
|---|---:|---:|---|
| I | 83 | 81.49–259.69 | 135: 1–2 |
| II | 23 | 220.83–343.29 | 135: 2–3 |
| III | 15 | 334.55–660.02 | 135: 3 |
| IV | 35 | 310.99–602.13 | 135: 3; 136: 1–2 |
| V | 33 | 504.61–874.04 | 136: 2–3 |

On p. 136, the first column and the first three rows of the second
column continue Series IV. The supplied page image confirms the last
of these is 602.13 K / 27.53 J/(mol Al·K); Series V starts at 504.61 K /
26.45 J/(mol Al·K) immediately below its heading. Series V then continues
at the top of column pair 3. Fig. 1 on that page contains no new Al rows.

[Table 2](Takahashi1989-table-2.csv), printed p. 137 (PDF p. 5), has 18
smoothed values between 80 and 880 K and is disabled. On p. 134 the authors
fit Eq. (1) from 80 to 350 K. With \(x=T/(1000\,\mathrm K)\), in J/(mol Al·K),

\[
C_p = 21.18+24.45x-30.17x^2-0.1791x^{-2}+0.007654x^{-3}.
\]

Above 350 K the smoothing was graphical. Preserve the printed values
even where they differ from Eq. (1): 13.11 versus 13.06730 at 100 K and
24.05 versus 24.06187 at 298.15 K. Table 2 and Eq. (1) share Table 1 and
supply neither independent Cp nor enthalpy or entropy anchors. The
reported 24.05 at 298.15 K is the smoothed value, not an extra experiment.
Use the enabled source rows in the direct libreCalphad Cp fit at their
reported temperatures; verify coverage against that fit's inputs.

## Fig. 1 and evidence overlap

| Symbol or line on p. 136 (PDF p. 4) | Attribution | Use |
|---|---|---|
| Open circles | Present work | Replot of Table 1. The 1% scale marker is not a rowwise error bar. |
| Filled circles | Leadbetter [11] | Literature replot; recover the original Al data. |
| Long-dashed line | Brooks–Bingham [12] | Literature curve; trace observations and reductions in the original. |
| Crossed circles | Schmidt et al. [13] | Literature replot; use the [verified Table 2 Al series](Schmidt1970-aluminum-tungsten-calorimetry.md#tables-and-selection). W is separate, in Schmidt Table 3. |
| Short-dashed line | Ditmars et al. [3] and Chase et al. [4] | Shared curve attribution; use original Ditmars drop enthalpy for an independent check. Neither differentiated Cp nor the evaluated JANAF curve adds primary observations. |
| Open triangles | Desai [5] | Evaluated comparison. |

The authors say Chase (1985) and Desai used their earlier laser-flash
results. The two preliminary reports [6–7] and Takahashi's private
communication cited by Ditmars are possible duplicates of Table 1.
The [Ditmars crosswalk](DitmarsPlintShukla1985-aluminum-drop-calorimetry.md#citation-and-overlap-audit)
finds that both the 1981 communication and this Table 1 have exactly
107 measurements above 250 K. Row identity is unresolved; do not count
the preliminary series separately. Downie–Martin's adiabatic data are a separate
experiment; the 24.21 J/(mol Al·K) quoted from their work is a comparison,
not a new datum. No other Al, alumina, W or carbon observation series
appears in this paper.

## Citation audit

| Ref. | Bibliography or printed locator | Follow-up |
|---|---|---|
| 1 | `BrooksStansbury1974HeatCapacity` | [Reviewed Al and alumina crosswalk](BrooksStansbury1974-calorimetry-crosswalk.md); no primary rows in its replot. |
| 2 | `DownieMartin1980Al` | [Archived primary FCC calorimetry](DownieMartin1980-low-temperature-calorimetry.md); retain independent source lineage. |
| 3 | `DitmarsPlintShukla1985Al` | [Verified Table II drops](DitmarsPlintShukla1985-aluminum-drop-calorimetry.md#table-ii--independent-fcc-holdout); Table AI's derived Cp remains dependent. |
| 4 | `ChaseEtAl1985JANAF` | Third edition, Al entry p. 62 as cited; keep separate from the 1998 edition. |
| 5 | `Desai1987Al` | Evaluated; trace the inputs and distinguish recommendations from observations. |
| 6 | Takahashi, Azumi, Kadokura, Sekine, Yokokawa and Kamimoto, in H. Chihara (ed.), *Thermal Analysis*, Kagaku Gijutsu-sha, Tokyo (1977), p. 152 | Preliminary Al results; chapter title and exact overlap unverified. |
| 7 | Takahashi and Nakamura, “Laser-Flash Calorimetry and the Evaluation of Heat-Capacity Data on Metals at Ambient Temperature,” in Y. A. Chang and J. F. Smith (eds.), *Calculation of Phase Diagrams and Thermochemistry of Alloy Phases*, TMS-AIME (1979), p. 229 | Title cross-checked against the [Th–V bibliography](https://doi.org/10.1007/BF02880526). Original chapter and row overlap still unverified. |
| 8 | `TakahashiEtAl1979Alumina` | Method and α-Al₂O₃ calibration; trace the reference specimen, adopted baseline and primary test results. |
| 9 | `TakahashiWestrum1970GlassyCarbon` | The matching glassy-carbon paper is from 1970, not 1979 as printed. It supplies addenda data, not graphite Cp. |
| 10 | `KadokuraYokokawaTakahashi1977Greases` | Published in *Netsu Sokutei* **4**, 52–54. Check Apiezon-N separately from Apiezon-T and silicone grease. |
| 11 | `Leadbetter1968Calorimetry` | Primary Al, alumina and Pb; no new Pb data in the Takahashi replot. |
| 12 | `BrooksBingham1968Al` | Primary near-melting FCC Al; separate measured Cp from vacancy and anharmonic reductions. |
| 13 | `SchmidtVollmerKohlhaas1970AlW` | Primary high-temperature Al and W calorimetry; separate the fusion reduction from its parent data. |

See the [Al](future-sources/Al.md), [Al–O](future-sources/Al-O.md),
[C](future-sources/C.md) and [W](future-sources/W.md) checklists.
