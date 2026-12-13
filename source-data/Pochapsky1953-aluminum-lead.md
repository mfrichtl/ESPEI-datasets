# Pochapsky (1953): heat capacity and resistance of Al and Pb wires

T. E. Pochapsky, [“Heat capacity and resistance measurements for aluminum
and lead wires”](https://doi.org/10.1016/0001-6160%2853%2990034-0),
*Acta Metallurgica* **1**(6), 747–751, `Pochapsky1953AlPb`. The five
supplied pages start at printed p. 747. SHA-256 of the inspected PDF:
`a7327bede395653d22e1aef153a5a725f6e0219caec4d027f5ef2a6346e4cbdf`.

## Specimens and measurement

Approximately 5-mil wires on quartz supports were tested on heating and
cooling in a vacuum furnace. Numerical pressure is not reported; the
datasets for Pochapsky's experiment use 0 Pa as a vacuum-limit convention
without pressure correction. Temperatures use the printed historical
Celsius scale plus 273.15, with no scale adjustment or snapping to melting.
The reported post-test Al purity is 99.9%, chiefly 0.05% Si and 0.03% B;
the author questions B because it was found in only one of three assayed
wires. A film thought to be carbon was found after testing, with no
progressive contamination noticed during measurements. Pb is reported as
99.99% pure with Al, Ag and Si in the remainder. Both remain nominal unary
solids; no impurity correction was applied.

The wire forms one arm of a Wheatstone bridge. Two opposite current pulses
are used with a ballistic galvanometer, a calibrated Pt/Pt–10% Rh
thermocouple, and a Pt calibration wire. Equation (1) relates the
mass-specific heat capacity of the specimen to the Pt standard:

$$
c_{p,\mathrm{spec}}=
\left(\frac{R R'}{mG_0}\right)_{\mathrm{spec}}
\left(\frac{mG_0}{R R'}\right)_{\mathrm{Pt}}
c_{p,\mathrm{Pt}}+\Delta .
$$

Here the two ratios multiply \(c_{p,\mathrm{Pt}}\); \(R\) is wire
resistance, \(R'=dR/dT\), \(m\) is wire mass, \(G_0\) is the deflection
extrapolated to zero pulse separation, and \(\Delta\) is the approximate
within-pulse correction (error reported below 1%). The individual
determinations use a smoothed resistance slope. Thermometry is reported
to ±1 °C, variation for a given wire approximately ±1%, and the maximum
absolute \(C_p\) error under 5%. The usual near-melt double pulse raised
the temperature by about 5 °C in Al and 2 °C in Pb. The paper flags a
possible Pt calibration bias for Pb. A **separate** stronger pulse
test on Pb a few degrees below melting produced anomalous deflections
and eventually a permanent increase in resistance, interpreted as
partial melting. It has no tabulated state-resolved \(C_p\) or resistance
values. Pt and Na supply calibration/cooling context only; Na was not
measured calorimetrically and no numerical Na resistance series is shown.

## Heat capacity

The [marker coordinates](Pochapsky1953-figure-markers.csv) and
[axis calibration](Pochapsky1953-figure-calibration.csv) are on PDF p. 3
(printed p. 749), rendered with `pdftoppm -f 3 -l 3 -r 300 -gray -png`
to 2400 × 3150 px. Coordinates increase rightward and downward from the
page's upper left. Locate isolated markers by their outlines and crosses
by their intersections, checking shapes against the plotted smoothing.
Fit each displayed tick value as a linear function of x or y with an
intercept. The ordinate break is below the labeled scale; the lowest Pb
circle is still above the break and uses that same scale. The worst
labeled-tick deviations are 1.24 K in x and 0.03 J/(mol·K) in y on
conversion. This does not include small image skew, uncertainty in
marker placement where the line touches the symbol, or experimental
uncertainty. The 0.1 K and 0.01 J/(mol·K) output rounding retains the
extraction, not claimed accuracy.

For a figure reading \(c_{p,\mathrm{fig}}\) in cal/(g·degree) and a
table value \(C_{\phi,\mathrm{tab}}\) in cal/(mol·degree) for
\(\phi=p\) or \(V\), the molar values in J/(mol·K) are

$$
C_{p,\mathrm{mol}}=c_{p,\mathrm{fig}}\,M_E(4.184\ \mathrm{J/cal}),
\qquad
C_{\phi,\mathrm{mol}}=C_{\phi,\mathrm{tab}}(4.184\ \mathrm{J/cal}).
$$

\(M_E\) is the nominal elemental molar mass in g/mol:
[26.9815384 for Al](Al-energy-reference-inputs.md) and
[207.2 for Pb](https://ciaaw.org/abridged-atomic-weights.htm). The source
does not specify a calorie convention; the conversion assumes the
thermochemical calorie. A Celsius degree interval equals one kelvin.

| Figure | Element | Open circles | Crosses | Extracted span (K) | Series identity |
| --- | --- | ---: | ---: | --- | --- |
| 1 | Pb, `FCC_A1` | 11 | 11 | 288.7–586.9 | Two specimens; wire identifiers not given by symbol. |
| 2 | Al, `FCC_A1` | 11 | 6 | 294.8–921.3 | Two runs on one wire; chronology not given by symbol. |

Four enabled `CPM` records preserve the 39 identifiable observations
(four below 298.15 K on the stored digitized temperatures), with a
common lineage per element. A possible
cross obscured by the curve near the low-temperature end of Fig. 2
and one unassigned filled dot were recorded as graphical locators only.
Figs. 3–4 reuse the author's smooth curves and show other authors'
results; neither set adds observations. No liquid or melt-point Cp
was inferred.

| Element | Figure \(C_p\) (enabled) | Tables I–II (disabled) |
| --- | --- | --- |
| Al | [Fig. 2 circles](../datasets/1-unary/Al/non-equilibrium-thermochemical/FCC_A1/CPM/AL-CPM-FCC_A1-Pochapsky1953-fig-2-open-circle.json), [crosses](../datasets/1-unary/Al/non-equilibrium-thermochemical/FCC_A1/CPM/AL-CPM-FCC_A1-Pochapsky1953-fig-2-cross.json) | [\(C_p\)](../datasets/1-unary/Al/evaluated/AL-CPM-FCC_A1-Pochapsky1953-table-i.json), [\(C_v\)](../datasets/1-unary/Al/evaluated/AL-CVM-FCC_A1-Pochapsky1953-table-i.json), [ratio](../datasets/1-unary/Al/evaluated/AL-ELECTRICAL_RESISTANCE_RATIO-FCC_A1-Pochapsky1953-table-i.json), [slope](../datasets/1-unary/Al/evaluated/AL-ELECTRICAL_RESISTANCE_NORMALIZED_SLOPE-FCC_A1-Pochapsky1953-table-i.json), [Holborn](../datasets/1-unary/Al/evaluated/AL-ELECTRICAL_RESISTANCE_RATIO-FCC_A1-Pochapsky1953-table-i-holborn.json) |
| Pb | [Fig. 1 circles](../datasets/1-unary/Pb/non-equilibrium-thermochemical/FCC_A1/CPM/PB-CPM-FCC_A1-Pochapsky1953-fig-1-open-circle.json), [crosses](../datasets/1-unary/Pb/non-equilibrium-thermochemical/FCC_A1/CPM/PB-CPM-FCC_A1-Pochapsky1953-fig-1-cross.json) | [\(C_p\)](../datasets/1-unary/Pb/evaluated/PB-CPM-FCC_A1-Pochapsky1953-table-ii.json), [\(C_v\)](../datasets/1-unary/Pb/evaluated/PB-CVM-FCC_A1-Pochapsky1953-table-ii.json), [ratio](../datasets/1-unary/Pb/evaluated/PB-ELECTRICAL_RESISTANCE_RATIO-FCC_A1-Pochapsky1953-table-ii.json), [slope](../datasets/1-unary/Pb/evaluated/PB-ELECTRICAL_RESISTANCE_NORMALIZED_SLOPE-FCC_A1-Pochapsky1953-table-ii.json), [Holborn](../datasets/1-unary/Pb/evaluated/PB-ELECTRICAL_RESISTANCE_RATIO-FCC_A1-Pochapsky1953-table-ii-holborn.json) |

[Tables I–II](Pochapsky1953-Al-Pb-tables.csv), p. 751 (PDF p. 5),
give **smoothed** \(C_p\) and resistance, and derived \(C_v\). All
tabulated thermal values are archived in separate disabled comparisons.
The author reduces \(C_p\) to \(C_v\) under a temperature-independent
Grüneisen assumption:

$$
C_p/C_v=1+\alpha A T .
$$

\(\alpha\) is the thermal expansion coefficient from the cited sources;
the constant \(A\) is anchored using the thermodynamic relation at
room temperature, and \(T\) is absolute temperature. The table is the
source for the archived \(C_v\); no new reduction was performed.
At 650 °C (923.15 K) Table I gives 8.23 cal/(mol·degree), or
34.43432 J/(mol·K); the hottest identifiable Al figure point is
34.65 J/(mol·K) at approximately 921.3 K. The two are shared evidence.
Table II ends its thermal columns at 315 °C: both cells at 325 °C
are blank in print and no \(C_p\) or \(C_v\) is filled there.

## Electrical resistance datasets

Tables I and II each give ten Pochapsky rows for the resistance ratio
and ten for its temperature slope. The reported observables are

$$
r(T)=R(T)/R_0,\qquad
s(T)=\frac{1}{R_0}\frac{dR}{dT}
     =10^{-3}\,s_{\mathrm{printed}}\ \mathrm{K^{-1}},
\qquad R_0=R(0\,^\circ\mathrm C).
$$

`ELECTRICAL_RESISTANCE_RATIO` is dimensionless.
`ELECTRICAL_RESISTANCE_NORMALIZED_SLOPE` is per kelvin with a **fixed**
denominator, not the local coefficient \((dR/dT)/R(T)\). For each ratio
series the printed 1.000 at 0 °C is kept as a normalization row; it
does not independently constrain a curve. The printed slopes are stored
separately and were not recomputed by differencing the rounded ratios.
In Pb the final 325 °C row (598.15 K) contains **2.502** and
**0.00550 K⁻¹** even though there is no thermal value. The paper gives
no absolute \(R_0\) or specimen geometry calibration sufficient to turn
these ratios into specific resistivity. The author estimates resistance
accuracy to a fraction of 1% and temperature coefficients within
about 2%; individual readings and error bars are not tabulated.

The four Holborn values in each table are separate secondary quote
records. The footnote names Landolt–Börnstein but no edition or original
experiment. All six electrical records are disabled for thermochemical
fitting and remain available for transport comparisons. The slopes are
part of the calorimetry reduction; their similar upturn is not independent
confirmation of the \(C_p\) curve. The activated-process discussion
quotes 27,000/11,000 cal/mol for the Al/Pb heat-capacity excess,
18,000/15,000 cal/mol for their resistance-slope excess, and an order-of-
magnitude fraction of about \(2\times10^{-3}\) per atom at melting.
These are model-dependent interpretations of shared evidence, not
measured vacancy formation energies or concentrations.

## Citations and follow-up

| Locator | Evidence and follow-up |
| --- | --- |
| [1] | `BornBrody1921SpecificHeat` gives high-temperature lattice theory, not new observations. |
| [2] | `GinningsDouglasBall1950Na` is the [NBS sodium drop study](https://doi.org/10.6028/jres.045.003). Pochapsky's sodium activation example is a secondary reduction of it, not his vacuum-wire measurements. |
| [3–4] | `KurrelmeyerMaisGreen1943FineWires` is the pulse-calorimetry precursor. `Pochapsky1954PulseHeating` matches the submitted apparatus paper. Trace the Pt standards, time extrapolation and possible reuse of runs before treating it as independent. |
| [5–6] | `Uffelmann1930MetalExpansion` (printed “Uffelman”) is the Pb macroscopic expansion lead; verify the specimens and ranges. `StokesWilson1941PbExpansion` is separate Pb lattice expansion, 0–320 °C. |
| [7–8] | `Wilson1941AlExpansion` (Al lattice expansion to 650 °C) and `Hidnert1925AlExpansion` (NBS S497, bulk Al/Al alloy dilatometry). Distinguish lattice from bulk and the individual alloy specimens; neither is a new \(C_p\) series. |
| [9], Figs. 3–4 | Pb: `Klinkhardt1927SpecificHeats` (series 4 vol. 84, cited p. 182 within the article) and `GriffithsGriffiths1913Temperature`. Al: Seekamp and `WustMeuthenDurrer1918HeatContent`. Both: `Schubel1914HeatCapacity`, Awbery–Griffiths, [A. Magnus (1910)](https://doi.org/10.1002/andp.19103360308) and the `Kelley1949` evaluation. Trace original measurements before assigning any symbols to data records. See the [Awbery–Griffiths audit](AwberyGriffiths-drop-calorimetry.md) for already archived drops. |
| [10] | `NachtriebWeilCatalanoLawson1952Sodium` identifies sodium self-diffusion under pressure, not a direct Al or Pb vacancy measurement. |
| [11–12] | `CarpenterHarleSteward1938Alkalis` is the source cited for contextual comparisons including Hg, Bi and iodine; check what is primary versus quoted. `KauffmanKoehler1952AuVacancies` is a distinct Au quench/resistance precedent. |
| Tables I–II | Holborn via *Landolt–Börnstein*; trace edition, original wire, temperature scale and normalization before any joint transport use. Do not assume the repository's 1912 edition is the one quoted. |
| Later citations | [Bigdeli](Bigdeli2019-fcc-aluminum.md#evidence-and-citation-crosswalk) [13], [Desai](Desai1987-aluminum-thermochemistry.md#crystal-and-liquid-calorimetry) [42], [McDonald](McDonald1967-aluminum-drop-calorimetry.md#citation-and-overlap-audit) [18] and [Brooks–Stansbury](BrooksStansbury1974-calorimetry-crosswalk.md#aluminum-fig-1) reuse or discuss the earlier source. The Brooks–Stansbury preprint has an inconsistent bibliography locator. |
