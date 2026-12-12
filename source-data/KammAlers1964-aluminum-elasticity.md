# Kamm–Alers (1964): low-temperature FCC Al elasticity

[Kamm and Alers, *J. Appl. Phys.* **35**(2), 327–330](https://doi.org/10.1063/1.1713309),
`KammAlers1964AlElasticity`. The inspected PDF has SHA-256
`939121aaf77a97f8835b354de706536b0a167f59adba7191a32b1aa5a153a6c3`.

## Table I and archived values

The [raw transcription](KammAlers1964-table-I.csv) preserves all five
modulus columns and 16 rows from the rendered Table I, p. 329 (PDF p. 4).
The experiment spans **4.2–300 K**. The authors read the **20–300 K** rows
from smooth curves at 20 K intervals. The **0 K row is an extrapolation**;
there is no table row at 4.2 K. The original modulus unit is
\(10^{11}\,\mathrm{dyn/cm^2}=10^{10}\,\mathrm{Pa}\).

| Column | Pa record (pure FCC `AL:VA`, 1:1) |
|---|---|
| \(c_{11}\) | [Mean of directly measured and inferred values from the two crystals](../datasets/1-unary/Al/elasticity/AL-ELASTIC_C11_ADIABATIC-FCC_A1-KammAlers1964-table-I.json) |
| \(C'=(c_{11}-c_{12})/2\) | [Tetragonal shear stiffness from a measured mode](../datasets/1-unary/Al/elasticity/AL-ELASTIC_TETRAGONAL_SHEAR_ADIABATIC-FCC_A1-KammAlers1964-table-I.json) |
| \(c_{44}\) | [Shear stiffness from a measured mode](../datasets/1-unary/Al/elasticity/AL-ELASTIC_C44_ADIABATIC-FCC_A1-KammAlers1964-table-I.json) |
| \(c_{12}\) | [Dependent stiffness, reconstructed at 40 K](../datasets/1-unary/Al/elasticity/AL-ELASTIC_C12_ADIABATIC-FCC_A1-KammAlers1964-table-I.json) |
| \(B_S\) | [Dependent adiabatic bulk modulus, reconstructed at 40 and 180 K](../datasets/1-unary/Al/elasticity/AL-BULK_MODULUS_ADIABATIC-FCC_A1-KammAlers1964-table-I.json) |

These are one study and one reduction lineage. The records are disabled
because the elastic observables are unsupported in ESPEI. The trailing
digits show the authors' smoothness and internal consistency; they do
not represent independent statistical weights.

### Arithmetic corrections

The source describes \(c_{12}\) and \(B_S\) as calculated columns.
In the JSON reconstruction, retain the printed originating columns:
\(c_{12}=c_{11}-2C'\), then \(B_S=(c_{11}+2c_{12})/3\). The raw CSV
retains the printing; JSON stores each changed value with the original
value and the reconstruction basis. Values below are in table units;
round reconstructed \(B_S\) to the printed 0.001 increment (10 MPa).

| \(T\) (K) | Column | Printed | Reconstructed | Basis |
|---:|---|---:|---:|---|
| 40 | \(c_{12}\) | 6.197 | 6.192 | \(11.420-2(2.614)=6.192\) |
| 40 | \(B_S\) | 7.938 | 7.935 | \((11.420+2(6.192))/3=7.934666\ldots\) |
| 180 | \(B_S\) | 7.800 | 7.797 | The printed \(c_{12}=6.142\) agrees with \(11.108-2(2.483)\); the resulting \(B_S\) is \(7.797333\ldots\). |

These edits are arithmetic reconstructions, with no source erratum or
original unrounded measurements used. No other row disagrees beyond the
combined rounding of the printed columns. Use the bulk column once in
bulk-modulus work. The recalculated values do not add observations.

## Measurement conditions and other evidence

- Pp. 327–328 (PDF pp. 2–3): 10 MHz quartz pulse-echo on a \(\{100\}\)
  Bridgman crystal (99.999% Al stock) and a \(\{110\}\) Czochralski
  crystal (99.9999%). Crystal 1 gave \(c_{11}\) directly. Crystal 2
  supplied \((c_{11}+c_{12}+2c_{44})/2\), \(c_{44}\), and \(C'\);
  its inferred \(c_{11}\) differed by at most 0.16% from the direct value.
  The authors used 2.69946 g/cm³ derived from the lattice constant
  of 4.0490 Å at 293 K, and the Corruccini–Gniewek expansion compilation
  for low-temperature corrections to sample thickness.
- The upper cryostat (77–300 K) used copper resistance thermometry.
  The lower cryostat (4.2 to about 120 K) used a constant-volume gas
  thermometer. A transverse field of a few thousand gauss below 50 K
  reduced acoustic attenuation. Numerical sample pressure is unreported;
  the JSON's 101325 Pa is indexing only, with no pressure correction.
  The authors report reproducibility usually better than 0.1%, and
  discuss absolute accuracy at the 0.5% scale for directly measured
  constants and 1.5% for calculated constants. No rowwise uncertainties
  are given.
- Figs. 1–3 visualize the same experiments behind the tabulation and
  were not digitized as additional points. Table II is a nominal 25 °C
  cross-check, with the authors' room-temperature reduction and earlier
  results; it is not pooled with Table I. The 430.3 K Debye temperature
  is calculated from extrapolated 0 K moduli. Fig. 4 replots Phillips
  calorimetry; its caption says Ref. 12, but the discussion and bibliography
  identify Phillips as Ref. 14. Neither supplies new calorimetry here.

## Citation leads

The [Al checklist](future-sources/Al.md#kammalers-elasticity-and-reduction-inputs)
tracks the [Corruccini–Gniewek expansion compilation (NBS Monograph 29)](https://doi.org/10.6028/NBS.MONO.29)
[10] as an input to the elasticity reduction. The previously identified
Sutton [2, 13], Schmunk–Smith and Lazarus (Table II), and Phillips [14]
remain separate primary-source leads. Table II also cites the resonant-bar
measurements of Goens–Weerts (1936). Alers–Neighbours [8] is a method
citation with distinct primary [Zn](future-sources/Zn.md) elasticity;
[12] is a separate guide to elastic versus calorimetric Debye temperatures.
Forgacs [7], Eros–Reitz [9], and Dauphinee–Preston-Thomas [11] document
instrumentation, pulse-echo method, and thermometry. The remaining Al
citations concern the Fermi surface or dislocation interpretation.
