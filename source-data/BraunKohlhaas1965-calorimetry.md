# Braun–Kohlhaas Fe, Co, and Ni calorimetry

## Editions and transcriptions

Rendered source pages were checked for [Braun–Kohlhaas (1965)](https://doi.org/10.1002/pssb.19650120142),
*physica status solidi* **12**, 429–444 (supplied PDF, SHA-256
`164dc776dfd1ef017a32b63f8d5c6b4c0128da7cbf5be4a2edbb99aff7e33be2`),
the [1964 Co note](https://doi.org/10.1515/zna-1964-0527), *Z. Naturforsch. A*
**19**, 663–664, and [Vollmer–Kohlhaas–Braun (1966)](https://doi.org/10.1515/zna-1966-1-231),
*Z. Naturforsch. A* **21**, 181–182. The latter two scans come from the
[MPDL archive](https://doi.org/10.17617/3.GRUJYR), `Reihe_A.zip`, entries
`19/ZNA-1964-19a-0663_n.pdf` and `21/ZNA-1966-21a-0181_n.pdf`, SHA-256
`8231003fa737ae5d0f5e69c90e5440b67d4642e820a5956cdd1675803cc606d3`
and `ce82dc2a1c7f10d77791489c10f1f423187c12d35fce0b01c3799229bf62d3b0`.
The separate 1964 “Berichtigung” indexed at the same page corrects
Klingenberg's unrelated work; it does not revise the Co table.

[1965 text and transition values](BraunKohlhaas1965-transitions.csv),
[1964 Co Table 1](BraunKohlhaas1964-Co-table-1.csv), and
[1966 Table 1](Vollmer1966-table-1.csv) /
[Table 2](Vollmer1966-table-2.csv) retain printed temperatures, order,
side labels and reported uncertainties. Decimal commas become decimal
points. One gram-atom is one mole of atoms; `J/g-atom` and
`J/(g-atom grad)` are numerically J/mol and J/(mol K). Preserve the
printed Kelvin scale. For the Co transformation specified only in °C,
add 273.15 for the JSON temperature without inferring a scale correction.
The gas atmosphere is not an exact measurement pressure; the JSON uses
nominal 101325 Pa.

## Fe heat capacity and transformations

The 1965 paper identifies itself as an excerpt of Braun's 1964 Cologne
dissertation (p. 429 n. 1). The shield-gas continuous calorimeter was
quasi-adiabatic on heating and used a relative method on cooling
(p. 430); the method's mean total Cp error was ±2%. Table 1 (p. 430,
PDF p. 2) gives two Fe specimens, with 0.006 and 0.0027 wt% C and
0.001 and 0.064 wt% O, respectively. The authors found no Cp difference
between them within measurement accuracy. Specimen 2 was also used by
Kohlhaas–Richter [4] for resistivity and Kohlhaas [5] for susceptibility;
these are separate observables on shared material.

Fig. 1 (p. 430) is an overview of mean curves; Fig. 2 (p. 431, PDF p. 3)
uses the heavy solid “eigene Messung” line for the authors' Fe Cp.
The other curves are comparisons; the right panel shows latent-heat
comparisons and locally extrapolated differences from Eq. (1a), rather
than independent latent heat at every temperature. Page 432 (PDF p. 4)
gives the measured values directly:

| Event on heating | Reported T (K) | Heat absorbed (J/mol Fe) |
| --- | ---: | ---: |
| α → γ, A3 | 1184 | 910 ± 20 |
| γ → δ, A4 | 1664 | 850 ± 30 |
| δ → liquid, preliminary | 1808 | 14400 ± 300 |

The three archived primary-temperature records are disabled because the
same energies are active in legacy JSON at 1185, 1667 and 1811 K.
There is no basis to replace the primary temperatures with the legacy
ones or count both versions. The 1966 Fe fusion value is 14400 ± 200
J/mol at 1809 K, obtained with the modified apparatus. There is no
run-by-run bridge to the preliminary number, so the 1966 value is held
as related fusion evidence, distinct from its new liquid Cp plateau.

The 1965 paper does show measured δ Cp graphically. The 1966 authors
explicitly supply numerical means from the earlier solid work, giving
δ-side Cp of 39.8 at 1664 K, 40.2 at 1700 K, 41.3 at 1800 K, and
the stated solid-side limit 41.4 at 1809 K, in J/(mol Fe K).
The γ branch has a separate value of 36.7 at 1664 K. These solid
tabulations are held because the legacy digitizations are still active.
The new tables avoid ambiguity from crossings in Fig. 2 but do not
supply a pixel map or the scan/replicate assignment for the archival
points, particularly around the Curie peak. Desai cites the thesis for
its δ Cp comparison; that citation is compatible with the 1965 paper
being a thesis excerpt, but does not identify Desai's or the legacy
digitizer's precise inputs.

The paper explicitly describes the Anderson–Hultgren [6] curve in
Fig. 2 as own measurements up to 1433 K combined with Olette–Ferrier
[7] over 1193–1789 K. Do not count that curve as an independent δ
enthalpy source. Braun's Fig. 4 (p. 434) is a thermodynamic reconstruction
with Gibbs equality at A3 and A4 and metastable BCC in the γ range.
Its ordinate for the Cp difference reads \(C_p^\alpha-C_p^\gamma\);
§1.1 uses the opposite difference in writing Eq. (1). Neither
Fig. 4 nor integration of the mean Cp yields independent drop enthalpy.
Fig. 1's Cu line has no acquisition or primary source assigned in the
caption or text; no Cu measurements are attributed to this paper.

## Co and Ni solids and new liquid results

- **Co:** The 1965 text defers its two-specimen calorimetry to the 1964
  note [17]. The earlier Table 1 is preferable to sampling the 1965
  mean curve. It gives interpolated Cp, with paired entries ordered
  specimen 1 then 2; these are not error intervals. Specimen 1 contained
  99.5 wt% Co and 0.36 wt% Ni; specimen 2 was about 99.0 wt% Co.
  The common 750–1390 K series and two 1400–1600 K specimen series
  are enabled as nominal FCC Co. Below 750 K the history-dependent
  HCP/FCC partition is not established. Hold the 300–700 K Cp rows
  and the cycled 450 J/mol forward heat as comparisons. The note reports
  430 °C on heating after slow cooling from above 1200 °C, and on
  cooling at 2 K/min reports onset at 390 °C, center at 385 °C, and
  about 70% heat released by 360 °C. This does not establish equilibrium
  or complete prior conversion. The 1700 K Cp entry is retained in the
  raw tables, beyond the last stated 1410 °C (1683.15 K) own point.
  The 1966 Co solid column reproduces the 1964 single or first Cp
  entry where the tables overlap. Do not count it again.
- **Ni:** The 1965 Fig. 3 (p. 433, PDF p. 5) distinguishes the authors'
  open circles from the Krauss–Warncke squares and the Moser curve.
  The specimen is Hanau S-nickel; Table 1 gives 0.020 wt% C and
  0.010 wt% each Mn, Mg, and Si. The 1966 Table 2 gives the numerical
  means from 300 to 1700 K (including the 631 K Curie peak), enabled
  as FCC Ni. Leave the terminal solid-side entry at 1725 K in the raw
  table, as for Co at 1767 K: the exact trace supporting these limits
  beyond the original solid range is not identified.
- **Liquid Fe, Co, Ni:** Vollmer et al. quantify 42.0, 40.5 and
  39.0 J/(mol K), respectively, with reported ±3% uncertainty.
  Fig. 1 curves II, III and V and the liquid entries in Table 2
  describe one plateau per element; temperatures within a plateau are
  not independent replicates. The solid calibration is inherited from
  Braun's earlier results, and the ceramic addendum is extrapolated
  into the liquid with a contact-change check. The measurements used
  99.9993% Ar with slight overpressure, 2–3 K/min heating outside the
  transformation, and 150–180 g samples. The Co and Ni heats of fusion
  are new, enabled interphase observations; the other authors' Table 1
  entries are transcribed as citation checks, not added as primary data.
  The 1966 99.5% Co assay matches 1964 specimen 1 but is numbered
  specimen 2, and the 1966 Ni/Fe assays differ from the solid-work
  assays. The shared susceptibility citation does not resolve every
  specimen or replicate assignment.

## What this constrains physically

The 1965 analysis subtracts a harmonic Debye term, a lattice dilation
term \(c_D\alpha G T\) with volumetric expansion \(\alpha=3\alpha_L\),
and an electronic plus intrinsic anharmonic background (Eqs. 3–12).
The “nonmagnetic” expansion at high T is extrapolated in Fig. 6;
it is not directly measured there. In §4.1 at 1800 K, the Fe magnetic
term near \(0.7\) J/(mol K) is an assumed quantity, and the
\(10.1\) J/(mol K) remainder combines electronic and constant-volume
anharmonic heat capacity. Either a linear remainder or a linear plus
cubic electronic form with zero intrinsic anharmonic contribution
gives almost the same separated magnetic anomaly. Section 5 explicitly
says the data cannot resolve the high-temperature magnetic tail.
Fig. 8–9 components and Table 2 magnetic peaks/energies depend on these
assumptions or on cited theory; even the peak unit in Table 2 is printed
with `grad²`, inconsistent with the Cp axes. The approximate Fe
1800 K components are archived as disabled comparisons, and the Fe/Co/Ni
Curie markers have separate disabled records. The magnetic heat capacity
of the bulk is also distinct from the difference in magnetic free energy
caused by forming a vacancy. A physical Fe model needs independent
constraints on the occupied host terms and vacancy free energy; adding
a vacancy term to a Cp background that already absorbed it can count
the contribution twice.

## Citation and overlap audit

The existing bibliography keys `Anderson1962`, `Wallace1960`,
`dench_1963`, `dench1963adiabatic` and `Kaufman1963` cover [6], [10],
[8], [9] and [23], respectively. Fig. 2 prints shorthand years that
do not always match the bibliography (e.g. [8] and [24]); use the
full articles for quantitative provenance. The prose/figure comparisons
of other authors are not new data. See the system queues for the
highest-value pending checks: [Fe](future-sources/Fe.md#thermal-vacancies),
[Co](future-sources/Co.md), [Ni](future-sources/Ni.md),
[Cu](future-sources/Cu.md), [Fe–Mn](future-sources/Fe-Mn.md),
[Cr](future-sources/Cr.md), [Co–Ni](future-sources/Co-Ni.md),
[Cu–Ni](future-sources/Cu-Ni.md) and [Fe–Ni](future-sources/Fe-Ni.md).
Hultgren's **1963** *Selected Values of Thermodynamic Properties of
Metals and Alloys* (Vollmer [7], also used for the liquid comparison
curves) must not be matched to `Hultgren1973`. Likewise, Braun [26] is
the 1962 chromium paper, and [44] is the separate 1963 Ni/Ni–Cu paper.
Hofmann et al. [29], Ballensiefen–Wagner [35], and Wagner [36] share
magnetic-Cp models or reconstructed curves; Lytton [47] offers a
magnetoelastic correction. Treat them as comparison/lineage checks.
The original thesis tables and numeric expansion data remain needed
to replay the full historical decomposition; Fig. 6 replots sources
and includes (for Fe) an extrapolated magnetic-free background.
