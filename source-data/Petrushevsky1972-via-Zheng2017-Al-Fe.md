# Petrushevsky (1972) liquid Al–Fe calorimetry, from Zheng Fig. 3

[Zheng et al. (2017)](https://doi.org/10.1016/j.calphad.2017.05.003) cite
M. S. Petrushevsky, Yu. O. Esin, P. V. Gel'd and V. M. Sandakov,
“Concentration dependence of the enthalpy of formation of liquid
iron-aluminium alloys,” *Russian Metallurgy*, 1972, no. 6, pp. 149–153,
as reference [15]. The original paper remains unavailable.
[Mahata et al. (2022)](https://par.nsf.gov/servlets/purl/10324339#page=26),
Fig. 6(c) and ref. [129], also replot the integral series and give the
Russian-edition locator *Izv. Akad. Nauk SSSR, Metally*, no. 6, pp. 193–197.
Zheng's
[publisher Fig. 3 image](https://ars.els-cdn.com/content/image/1-s2.0-S0364591617300482-gr3_lrg.jpg)
is the numerical source (3000 × 2825 pixels, SHA-256
`ee78b29f054eb92d00732330b420030f9a11f268c5583725de47c045fad510e0`).
The standalone image has no printed page number. The
[2018 thesis](https://kth.diva-portal.org/smash/get/diva2:1209708/FULLTEXT01.pdf)
(pp. 27 and 70, PDF pp. 39 and 82, refs. [91] and [92], SHA-256
`2ae8fc587b2c00cb77ab65bafa2333fe6d8093f3dd333cb63cf861e997798372`)
confirms which two calorimetry sources Zheng used for the liquid revision.

## Calibration and conditions

[Phan et al. (2014), Fig. 1](https://ars.els-cdn.com/content/image/1-s2.0-S1359645414005102-gr1_lrg.jpg)
(SHA-256 `85c25dcf16c300e2e16369dc93ddd99dcd5da502628e548d9087faa0d2468f95`)
identifies the same source as ref. [40], labels both panels **1600 °C**,
and explicitly labels Al and Fe on the partial-molar branches.
[Paek et al. (2015), Fig. 5](https://link.springer.com/article/10.1007/s11663-015-0369-z/figures/5)
also labels the partials at 1873 K (1600 °C) and cites Petrushevsky as ref. [36].
Use 1873.15 K as the conversion of 1600 °C. Pressure, experimental
uncertainties, specimen identities and the primary integral reduction were
not verified. Desai §4.3 describes Petrushevsky's method as high-temperature
isothermal calorimetry. The JSONs use nominal 101325 Pa without a pressure
correction.

Read the centers of identifiable diamonds in the native JPEG, using visible
edges and vertices where another symbol crosses the outline. The
[transcription](Zheng2017-fig-3-Petrushevsky.csv) lists the pixel centers
from the upper-left corner, the bulk mole fraction of Al rounded to 0.001,
and the enthalpy rounded to 0.1 kJ/mol and multiplied by 1000 for the JSONs.
These increments describe digitization, not experimental uncertainties.
The linear scales are:

| Panel | Composition calibration | Enthalpy calibration |
| --- | --- | --- |
| 3(a) | \(x_\mathrm{Al}=(u-284)/1174\) | \(h=-25(v-34.5)/1195.5\) kJ/mol atoms |
| 3(b) | \(x_\mathrm{Al}=(u-1740)/1208\) | \(\bar h_i=-100(v-34.5)/1195.5\) kJ/mol component \(i\) |

The printed reference states are pure liquid Al and Fe at the measurement
temperature. An integral value is the homogeneous liquid molar enthalpy
minus the mole-fraction-weighted pure-liquid enthalpies. A partial value
subtracts only the corresponding pure liquid from the component's partial
molar enthalpy. The finite dilute-solute limits at the axes in panel 3(b)
are recorded at \(x_\mathrm{Al}=0\) (Al in Fe) and \(x_\mathrm{Al}=1\) (Fe in
Al), consistent with the branch labels and endpoints in Phan Fig. 1(a).
The pure-solvent marks near zero are reference limits and were omitted.

## Selection and overlap

- **14 enabled `LIQUID/HM_MIX` points** from 3(a), \(x_\mathrm{Al}=0.055\)–0.905.
  Near \(x_\mathrm{Al}=0.10,0.20,0.30,0.35\), diamond vertices are visible
  outside Woolley–Elliott circles. Phan Fig. 1(b) separately identifies the
  Petrushevsky markers in all four regions. Keep the existing primary
  Woolley–Elliott Table VI records; these similar values have different
  source attributions. No Woolley–Elliott points were transcribed again.
- **30 archived partial points** from 3(b) (14 Al, 16 Fe). The Al branch
  rises toward the pure-Al zero and the Fe branch falls toward that edge,
  as independently labeled in Phan and Paek. The close Al-drop cluster
  near \(x_\mathrm{Al}=0.25\)–0.30 does not resolve Petrushevsky diamonds
  in Zheng. No missing points were inferred from a curve or substituted
  from Phan. The custom partial outputs are disabled: the stock
  likelihood does not score them and their lineage is shared with the
  integral values. Do not select both reductions as independent targets.
- Panel 3(a) also shows Desai (1987) evaluated values and values labeled
  calculated by Kattner–Burton and Phan. Phan Fig. 1(b) identifies separate
  Woolley–Elliott reductions made by Kattner–Burton and Phan. These, the
  model curves in all panels, and alternate replots are not additional
  observations. [Desai §4.3 and Table 7](https://srd.nist.gov/jpcrdreprint/1.555788.pdf#page=7)
  explicitly combine Woolley–Elliott and Petrushevsky. Its ref. [41] has
  the year and a surname misspelled; Zheng and Phan corroborate 1972.
- Fig. 3(c) is a chemical-potential overlay, separate from the calorimetry.
  It does not give per-series temperatures on the image. The
  [Al–Fe checklist](future-sources/Al-Fe.md) tracks the underlying activity
  studies; recover the original temperatures, any reduction to a common
  temperature, and the elemental references before converting these
  markers to activities. The Al–Fe phase-boundary overlay in Zheng Fig. 4
  also reuses literature, including Li, Han and Stein–Palm. The remaining
  [Al–C–Fe assessment](future-sources/Al-C-Fe.md) is a separate source audit.

## Validation

`espei --check-datasets datasets` passes. Verified row order, calibration,
SI conversion and unique bibliography keys against the CSV. The default
loader selects the integral JSON; loading with disabled data includes the
two partial JSONs. All 14 `HM_MIX` residuals are finite on the unchanged
[Zienert–Fabrichnaya liquid comparator](https://data.orchid-project.org/databases/sgte-binary/AlFe-18Zie.tdb)
(`AlFe-18Zie.tdb`, SHA-256
`7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`).
Each condition has one liquid composition set. Explicit subtraction of
the same-temperature pure liquids reproduces ESPEI's predicted mixing
enthalpy to within \(3\times10^{-6}\) J/mol atoms. This checks the output
and reference basis; no parameters were fitted.
