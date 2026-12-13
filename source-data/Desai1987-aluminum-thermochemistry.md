# Desai (1987): evaluated thermochemistry of aluminum

[P. D. Desai, *Int. J. Thermophys.* **8**, 621–638](https://doi.org/10.1007/BF00503647),
`Desai1987Al`. The supplied article has SHA-256
`99c527f03059c5cbd7c480ffb5158c6aa57923c8b54769ec48d2ad6096b77877`.
Printed pp. 621–638 correspond to PDF pp. 1–18. The recommendations were
transcribed from the rendered pages. They concern unary Al; the
[source checklist](future-sources/Al.md) tracks the cited primary studies
and their wider scope.

All `*Desai1987*.json` records in
[`datasets/1-unary/Al/evaluated/`](../datasets/1-unary/Al/evaluated/) are
disabled comparison records. Values are per mole of Al atoms. The
standard state is 1 atm (101325 Pa, explicit in Table X), with no
pressure or temperature-scale corrections. Desai uses
\(R=8.31441\ \mathrm{J\,mol^{-1}\,K^{-1}}\) and says the source
measurements on IPTS-48 or IPTS-58 were not converted to IPTS-68.
The recommended melting temperature, 933.61 K, is the historical
IPTS-68 secondary reference point.

## Crystal and liquid calorimetry

- [Table IV](Desai1987-Al-table-IV.csv), p. 627: 43 normal-state \(C_p\)
  values from 2 to 298.15 K, plus separate five-point superconducting
  and field-induced normal branches from 0.1 to 1.16 K. The field is
  unspecified in the table. Phillips [2] supplies the superconducting
  basis and also informs the normal-state and electronic recommendations.
  The ordinary 4–298.15 K curve includes Downie–Martin [60] and
  Giauque–Meads [19], among others listed in §3.2. The 298.15 K \(C_p\)
  junction appears in both Tables IV and VII and is the same evaluation.
- Tables I–IV: the recommended superconducting \(T_c\) is
  \(1.160\pm0.01\) K and the crystal electronic coefficient is
  \(1.350\pm0.001\) mJ/(mol·K²), for the low-temperature
  \(C_{p,\mathrm{el}}=\gamma T\) term. This is a crystal coefficient.
  The 298.15 K enthalpy increments from each phase's own 0 K state are
  \(4543\pm10\) J/mol (crystal) and \(6919\pm0.07\) J/mol (gas).
  Table III prints \(S^\circ_\mathrm{FCC}(298.15)=28.246\) J/(mol·K),
  which Table IV rounds to \(28.25\pm0.01\) J/(mol·K).
- [Table VII](Desai1987-Al-table-VII.csv), pp. 630–631: 15 FCC and 21
  liquid rows, with separate condensed branches at exactly 933.61 K.
  Section 3.3 gives substantial weight to Ditmars–Plint–Shukla [26]
  in the solid enthalpy trend. Section 3.4 uses McDonald [34] and
  Awbery–Griffiths [35] for the liquid trend, describes the lower
  Umino, Wüst, and Schmidt values, and notes agreement with McDonald
  and [Kramer–Nölting Fig. 7](KramerNoelting1972-calorimetry.md#aluminum-liquid-crosswalk)
  [61] for the resulting constant liquid \(C_p\) of
  **31.757 J/(mol·K)**. The original Fig. 7 liquid markers span
  30.74–31.41 J/(mol·K) over 941–1009 K. Desai's liquid curve is the evaluated enthalpy
  slope through 2800 K, beyond the primary liquid calorimetry used to
  set it. Desai estimates \(C_p\) uncertainty at ±3% below 10 K,
  ±2% from 10 to 298.15 K, ±1.5% from 298.15 K to melting,
  and ±3% above melting. Figures 1–3 and the percentage deviations in
  Tables V–VI compare shared evidence; no additional points are inferred.

The Table VII `DH` reference for *both* condensed phases is FCC Al at
298.15 K. The gas uses \(H_\mathrm{GAS}(298.15\,\mathrm K)\).
Despite the printed \(S^\circ\) column labels, §3.3 and the zeros at
298.15 K identify these columns as entropy increments relative to
the same respective reference phases. To recover absolute entropy,
add the corresponding reference entropy. In particular the liquid
entropy increment already includes fusion. The positive tabulated
Gibbs energy function is

$$
\Phi(T)=-\frac{G^\circ(T)-H^\circ_\mathrm{ref}(T_r)}{T}
=S^\circ_\mathrm{ref}(T_r)+\Delta S^\circ(T)
-\frac{\Delta H^\circ(T)}{T},
\qquad T_r=298.15\ \mathrm K .
$$

Here \(\Delta H^\circ\) is in J/mol and \(\Phi\) and all entropy terms
are in J/(mol·K). All Table VII values satisfy this identity to within
0.0021 J/(mol·K) with the printed precision, except the **850 K FCC
enthalpy**. It prints **15,279 J/mol**, which gives \(\Phi=38.8287\)
instead of the printed **38.711 J/(mol·K)**. Inverting the latter
gives approximately 15,379 J/mol. This is a consistency reconstruction,
not a verified correction. Keep the printed row in the CSV and leave
850 K out of the FCC `DH` comparison; break that comparison curve
across the gap. At 933.61 K the two identical gas rows were preserved
in the CSV and represented once in each gas JSON.

## Fusion: recommendation and quotations

The Table VIII recommendation is **10,580 ± 150 J/mol** at **933.61 K**.
Desai extrapolates the solid and liquid enthalpy trends to that point:
Table VII gives **18,090** and **28,670 J/mol** relative to the same
FCC zero. The difference in the entropy increments, \(42.931-31.599\),
is **11.332 J/(mol·K)**, also obtained as \(\Delta H_\mathrm{fus}/T_\mathrm{fus}\).
The entropy uncertainty in the Table VII footer is ±0.16 J/(mol·K).
[He et al. (2021)](He2021-liquid-aluminum.md) adopt this evaluated
fusion enthalpy, and [Leitner et al. (2017)](Leitner2017-liquid-aluminum.md)
replot the evaluated branches. Neither supplies another Desai data set.

Table VIII p. 633 (PDF p. 13) quotes these literature values in J/mol.
The table does not give row-specific temperatures or establish common
measurement conditions. They are source leads and cross-checks, with
no temperature assigned and no additional fit records.

| Desai reference | Quoted \(\Delta H_\mathrm{fus}\) (J/mol) | Provenance |
|---|---:|---|
| McDonald [34] | 10,711 ± 210 | [Original](McDonald1967-aluminum-drop-calorimetry.md), Table V gap derived from the same drops as Table III. With the archived 4.184 J/cal conversion, the original gives 10711.04 ± 209.2 J/mol at 933 K. |
| Awbery–Griffiths [35] | 10,376 | `AwberyGriffithsFusion`; contributes to Desai's liquid enthalpy. The [original p. 390](AwberyGriffiths-drop-calorimetry.md#aluminum-crosswalk) gives 92.4 cal/g (10,431 J/mol under the documented conversion); Desai's quoted value is retained separately. |
| Schmidt et al. [36] | 10,710 ± 10 | Disagrees with the [primary Table 1](Schmidt1970-aluminum-tungsten-calorimetry.md): **10,700 ± 100 J/mol**. Use the original, with its own temperature convention. |
| Wüst et al. [37] | 10,627 | `WustMeuthenDurrer1918HeatContent`; quoted fusion and liquid calorimetry need an original-run crosswalk. |
| Speros–Woodhouse [43] | 10,736 | `SperosWoodhouse1963DTA`; verify overlap with the Nature communication. |
| Schürmann–Träger [44] | 10,753 | Bibliography prints 1961 with vol. 39, p. 397; year and original conditions unresolved. |
| Oelsen–Rieskamp–Oelsen [45] | 11,129 | Compare original with [46], especially specimen and calorimeter reuse. |
| Oelsen–Oelsen–Thiel [46] | 10,586 | Compare with [45]; keep separately quoted. |
| Wittig [47] | 10,460 | Original reduction unresolved. |
| Awbery [48] | 10,293 | `Awbery1938AlFusion`; check overlap with [35]. |
| Berthon et al. [62] | 10,544 | Same bibliographic locator cited for liquid Al–Si thermochemistry; verify how the unary value was obtained. |

Section 3.4 also quotes liquid \(C_p\) values of **26.778** for
Batalin et al. [49] and **26.078 J/(mol·K)** for Umino [41].
No interval is specified for these quotations in Desai. Verify the
intervals and reductions before treating them as constraints on a
liquid \(C_p\) curve.

## Neutral gas, sublimation and vapor pressure

Section 3.5 takes the ideal monatomic gas heat capacities and the
\(S^\circ(298.15\,\mathrm K)=164.444\) J/(mol·K) anchor from
Glushko et al. [51], not from an independent gas experiment.
Table IX recommends **329.70 ± 2.10 kJ/mol** for sublimation to atomic
gas at 298.15 K, giving considerable weight to the unpublished
Potter–Hildenbrand [53] result. Table X uses the identical anchor
as its first enthalpy row. The remaining Table IX entries on p. 634
(PDF p. 14) are reduced literature quotations at 298.15 K, with
the source temperature ranges listed separately below. They are not
vapor pressure observations.

| Desai reference | Source range (K) | Method | Quoted \(\Delta H^\circ_\mathrm{sub}(298.15\,\mathrm K)\) (kJ/mol) |
|---|---:|---|---:|
| Kulifeev–Ukhlinov [52] | 1383–1572 | Knudsen | 312.92 ± 1.58 |
| Potter–Hildenbrand [53] | 1476–1572 | Torsion effusion | 329.97 ± 0.47 |
| Priselkov et al. [54] | 1273–1473 | Knudsen | 314.91 ± 1.94 |
| Johnson et al. [55] | 1313–1370 | Mass spectrometer | 327.6 ± 1.7 |
| Porter et al. [56] | 1511–1723 | Mass spectrometer | 323.00 ± 8.0 |
| Brewer–Searcy [57] | 1410–1468 | Knudsen | 328.38 ± 2.66 (excludes temperature-dependent TaC-cell results) |
| Baur–Brunner [58] | 1734–2237 | Knudsen | 312.41 ± 3.73 |
| Farkas [59] | 1476 | Knudsen | 324.69 ± 4.0 |
| Bhogeswara Rao–Motzfeldt [63] | 1556 | Absorption spectroscopy | 333.00 |
| Bodrov–Nikolaev [64] | 1318–1548 | Knudsen | 318.64 ± 1.62 |

[Table X](Desai1987-Al-table-X.csv), p. 635, is the evaluation for
Al(s or l) → Al(g), assuming ideal gas up to boiling. Its vapor
pressures are the **equilibrium atomic Al pressures**, not the 1-atm
standard pressure used to tabulate its reaction Gibbs and enthalpy
changes. Using the Table VII phase functions and
\(L_\mathrm{sub}=329700\ \mathrm{J/mol}\) from Table IX, §3.6 and
Eqs. (9)–(10) give

$$
\begin{aligned}
\Delta G^\circ(T)
&=L_\mathrm{sub}+T\,[\Phi_\mathrm{cond}(T)-\Phi_\mathrm{gas}(T)],\\
\Delta H^\circ(T)
&=L_\mathrm{sub}+\Delta H^\circ_\mathrm{gas}(T)-\Delta H^\circ_\mathrm{cond}(T),\\
p_\mathrm{Al}(T)
&=p^\circ \exp[-\Delta G^\circ(T)/(RT)],\qquad p^\circ=101325\ \mathrm{Pa}.
\end{aligned}
$$

The enthalpy column is reproduced to the printed joule per mole by
this calculation. Vapor pressures match the printed Gibbs energies
within 0.32%, consistent with the reported precision. In particular,
the rendered 1900 K value is **\(2.33\times10^{-3}\) atm**, compared
with \(2.33014\times10^{-3}\) atm from 95,761 J/mol.
Both branches at 933.61 K have the same \(p\) and \(\Delta G^\circ\);
their \(\Delta H^\circ\) differs by the fusion enthalpy.

The rounded boiling row is **2793 K at 1 atm**, \( \Delta G^\circ=0\)
as printed, versus 5.271 J/mol from the rounded Table VII functions
at 2793 K. It is not the 1-bar JANAF boiling point. The separately
printed boiling entropy, **105.26 ± 0.8 J/(mol·K)**, agrees with
293995 J/mol divided by 2793 K. The separately printed zero-K
enthalpy of sublimation is **327.346 ± 2.1 kJ/mol**; combining the
Table IX anchor and the two Table IV enthalpy increments instead
gives 327.324 kJ/mol. The 22 J/mol difference is retained without
reconciling the two estimates. The inverse pressure-to-temperature
column in Table X is derived from the same calculation:

| \(p\) (atm) | \(10^{-10}\) | \(10^{-9}\) | \(10^{-8}\) | \(10^{-7}\) | \(10^{-6}\) | \(10^{-5}\) | \(10^{-4}\) | \(10^{-3}\) | \(10^{-2}\) | \(10^{-1}\) | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(T\) (K) | 1018 | 1086 | 1164 | 1253 | 1358 | 1483 | 1634 | 1820 | 2056 | 2366 | 2793 |

## Citation and validation notes

Reuse `Phillips1959Al` [2], `Hopkins1962Al` [6],
`KokKeesom1937Al` [10], `GiauqueMeads1941AlCu` [19],
`GriffithsGriffiths1914LowTemperature` [20], `MaierAnderson1934WorkEnergy`
[23], `DitmarsPlintShukla1985Al` [26], `McDonald1967Al` [34],
`AwberyGriffithsFusion` [35], `SchmidtVollmerKohlhaas1970AlW` [36],
`WustMeuthenDurrer1918HeatContent` [37], `EastmanWilliamsYoung1924` [39],
`Pochapsky1953AlPb` [42], `SperosWoodhouse1963DTA` [43],
`DoschWendlandt1970Deltatherm` [50], `DownieMartin1980Al` [60] and
`Hultgren1973` [66]. Desai [30] cites the 1977 Takahashi proceedings,
not the 1989 definitive table. Desai [32] cites Leadbetter at
vol. 2, p. 1281 (1968); this locator does not match the verified Part I
citation (vol. 1, p. 1481). Confirm the intended article before using
the comparison in Table VI.
The recovered citation metadata are `PorterSchisselInghram1955AlOxide`
[56] (Desai misprints the journal as *J. Phys. Chem.*),
`BrewerSearcy1951AlOxide` [57], `KramerNoelting1972HeatCapacity` [61],
and `RaoEtAl1970AlOxideEffusion` [63]. The latter resolves to an
effusion paper with more authors than Desai lists; the reported
absorption-spectroscopy value still needs to be traced in the original.
The 1985 Chase communication [65] and 1981 Glushko vol. III [51]
need the exact editions or original sheets. Desai's [53] remains
an unpublished citation. Neither a later evaluation nor a bibliographic
match substitutes for the original vapor-pressure observations.

Validation covers row order, printed branch and reference assignments,
SI pressure conversion, the identities above, the existing bibliography
key, and ESPEI structure/loading with and without disabled records.
The records are available for explicit comparisons outside the fit
objective; they do not change the existing calorimetry selection.
