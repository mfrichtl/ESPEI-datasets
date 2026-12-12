# Gerlich–Fisher (1969): high-temperature FCC Al elasticity

[Gerlich and Fisher, *J. Phys. Chem. Solids* **30**(5), 1197–1205](https://doi.org/10.1016/0022-3697%2869%2990377-1),
`GerlichFisher1969AlElasticity`. The inspected PDF has SHA-256
`40245b0a59fe2983d9027d1884457592e5056760e4d93b5ca8d5779a850418d8`.

## Table 2 and archived values

[As-printed transcription](GerlichFisher1969-table-2.csv), verified against
rendered p. 1200 (PDF p. 4). Table 2 gives **27 rows, 293–925 K**. The
abstract's 300–930 K experiment description does not define the tabulation
endpoints. Preserve the 293 K anchor and the printed 925 K endpoint.
The original modulus unit is \(10^{11}\,\mathrm{dyn/cm^2}=10^{10}\,\mathrm{Pa}\).

| Column | Pa record (pure FCC `AL:VA`, 1:1) |
|---|---|
| \(c_{11}\) | [Adiabatic cubic stiffness](../datasets/1-unary/Al/elasticity/AL-ELASTIC_C11_ADIABATIC-FCC_A1-GerlichFisher1969-table-2.json) |
| \(c_{12}\) | [Adiabatic cubic stiffness](../datasets/1-unary/Al/elasticity/AL-ELASTIC_C12_ADIABATIC-FCC_A1-GerlichFisher1969-table-2.json) |
| \(c_{44}\) | [Adiabatic cubic stiffness](../datasets/1-unary/Al/elasticity/AL-ELASTIC_C44_ADIABATIC-FCC_A1-GerlichFisher1969-table-2.json) |
| \(B\) | [Printed adiabatic bulk modulus](../datasets/1-unary/Al/elasticity/AL-BULK_MODULUS_ADIABATIC-FCC_A1-GerlichFisher1969-table-2.json) |

All four records are disabled for ESPEI, which does not fit these elastic
observables. They come from one measurement and reduction lineage. The
printed \(B\) is \(B_S\) by the ultrasonic method; the discussion on
pp. 1200–1201 (PDF pp. 4–5) separately denotes the **isothermal** modulus by
\(B^T\) in Eq. (6). Over all 27 rows the maximum difference between the
printed \(B\) and \((c_{11}+2c_{12})/3\) is \(0.000333\ldots\) in table units
(3.33 MPa), below the displayed increment of 10 MPa. Use the printed \(B\)
once for bulk-modulus work; the recomputed column is a rounding check.

## Specimens, reduction, and overlap

- Pp. 1197–1198 (PDF pp. 1–2): Bridgman-grown single crystals from at least
  99.999% Al stock, with \((110)\) and \((100)\) faces. The phase-comparison
  setup used a fused-silica buffer rod and quartz transducers, 48–54 MHz
  longitudinal and 18–22 MHz shear. Temperature was monitored by a
  chromel–alumel thermocouple. The apparatus was evacuated in a bell
  jar; no numeric pressure is reported. The JSON `P=101325` Pa is a nominal
  near-ambient index, with no applied pressure correction.
- Pp. 1198–1199 (PDF pp. 2–3), Eq. (2), Figs. 1–3 and Table 1: the three
  stiffnesses are a least-squares reduction of five ultrasonic modes,
  from smoothed resonance-frequency ratios, a 293 K stiffness anchor,
  the assumed 293 K density of 2.697 g/cm³, and Touloukian expansion
  [8]. These are reduced values, without rowwise uncertainties in Table 2.
  Fig. 4 checks consistency of alternative reductions of those same modes.
- Figs. 5–7 show the authors' own curves with earlier experiments; the
  replots add no new observations. Eq. (6) uses separately sourced \(C_v\)
  and expansion data from [8] to derive a Grüneisen value. The athermal
  extrapolations, model terms, and Table 7 temperature coefficients are
  reductions, calculations, or literature comparisons. In particular,
  Table 7 adds no primary [Cu](future-sources/Cu.md),
  [Ag](future-sources/Ag.md), or [Au](future-sources/Au.md) measurements.
- The [NIST workbook listing](https://materialsdata.nist.gov/handle/11256/83)
  points to an alternate copy of this study's data. The workbook download
  returned HTTP 404; no crosswalk was used for the verified transcription.

## Citation leads

The [Al checklist](future-sources/Al.md#volume-elasticity-and-vacancy-leads-from-bigdeli)
tracks Sutton [1] with the erratum, Kamm–Alers [2], and Vallin et al. [3]
as independent adiabatic comparisons; the two latter studies are leads for
cryogenic coverage. Schmunk–Smith [5] is the pressure-derivative input and
room-temperature comparison, with separate [Mg](future-sources/Mg.md) data.
Touloukian [8] is the 1967 *Thermophysical Properties of High Temperature
Solid Materials*, vol. 1, distinct from the 1975 thermal-expansion volume
used by Lu et al. Their primary expansion lineage has not been crosswalked.
Thomas [11] with the erratum and Lazarus [16] are independent
stress/pressure leads; Lazarus also covers [Cu](future-sources/Cu.md) and
[Cu–Zn](future-sources/Cu-Zn.md). Phillips [14] is the previously identified
low-temperature calorimetry lead. Overton–Gaffney [17] and Neighbours–Alers
[18] are the primary ultrasonic leads behind the noble-metal comparisons.
Leigh [4], Huntington [15] and Bernstein [20] are theory or interpretation
guides rather than independent Al heat-capacity or modulus observations.
The remaining references concern apparatus, dislocation background, or
electronic structure; none provides a new Table 2 measurement.
