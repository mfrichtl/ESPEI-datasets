# Al — source checklist

## First FCC and liquid thermochemistry fit

The [unary assessment setup](https://github.com/mfrichtl/librecalphad-databases/blob/main/librecalphad_databases/LC-steels_validation/AL/README.md)
audits the original 42 disabled Al records. Downie–Martin adds primary
low-temperature FCC heat capacities. The remaining priorities are direct
FCC \(C_p\) above room temperature, independent FCC enthalpies, and liquid
enthalpy/fusion measurements. The evaluated and simulation references
below are leads for comparison or source tracing.

### Primary calorimetry and melting

- [x] [Downie–Martin (1980)](../DownieMartin1980-low-temperature-calorimetry.md) — Ditmars [21], Gabriel [27], and Takahashi [2]. 68 enabled Table 1 adiabatic FCC \(C_p\) points, 7.152–294.155 K on IPTS-68. Table 2 and the low-\(T\) regression are dependent; the conflicting 298.15 K entropy values are both disabled. Calibration deviations are archived separately for [Cu](Cu.md) and [Al–O](Al-O.md).
- [ ] [Takahashi–Azumi–Sekine (1989)](https://doi.org/10.1016/0040-6031(89)87016-9) — direct FCC \(C_p\), 80–880 K. Recover the observation table for the 99.999% sample and check whether it supersedes the earlier data cited as a private communication by Ditmars [3].
- [ ] [Ditmars–Plint–Shukla (1985)](https://doi.org/10.1007/BF00508893) — JANAF crystal evaluation and Kozyrev–Gordeev [21]. Primary SRM 44f drop enthalpy at 273–929 K on IPTS-68. The publisher exposes an abstract and references; the PDF requires subscription access. Separate Pt–Rh and quartz data and preserve reference temperature. Differentiated and spline-merged heat capacities are dependent.
- [ ] [McDonald (1967)](https://doi.org/10.1021/je60032a037) — Ditmars [26], Gabriel [36], Leitner [33]. Primary solid/liquid drop enthalpy, 366–1647 K, and a fusion reduction. Recover the original tables and identify the temperature scale, enthalpy zero, caloric unit and effect of the TiB₂ crucible reaction. Compare the linked Gabriel workbook against the original before separating independent observations from derived \(C_p\) and fusion.
- [ ] [Schmidt–Vollmer–Kohlhaas (1970)](https://doi.org/10.1515/zna-1970-8-914) — Gabriel [32], Leitner [34], and Stølen–Grønvold [167]. Primary high-temperature calorimetry spanning solid and liquid Al; compare liquid slope and fusion with McDonald. Trace calibration and distinguish measured and reduced data; audit the [W](W.md) series independently.
- [ ] [Leitner et al. (2017)](https://doi.org/10.1007/s11661-017-4053-6) — open full text, §III.C and Fig. 3. Primary pulse-heating enthalpy (filled circles, averaged replicates) at 2.3 bar N₂. Melting was used to calibrate the pyrometer; the solid branch is estimated and the smeared transition is extrapolated. Preserve the room-temperature zero and distinguish liquid observations from Tables I–II, calculated \(C_p\), and the derived jump. Figure 1 has separate pulse-heating and levitation density experiments (2.3 bar and 850 mbar respectively); crosswalk the two methods and reduce each observation to `VM` once in a separate volume assessment.
- [ ] [Leitner et al. erratum (2017)](https://doi.org/10.1007/s11661-017-4091-0) — publisher correction confirms Table II and corrects the sign of the Gathers enthalpy comparison. Apply when auditing the original; no additional observations.
- [ ] [Phillips (1959)](https://doi.org/10.1103/PhysRev.114.676) — Ditmars [23], Desai [2]. Primary sub-4 K calorimetry. Recover field and samples for normal and superconducting branches; any extracted electronic coefficient and reduced \(C_p\) share the same data.
- [ ] [Giauque–Meads (1941)](https://doi.org/10.1021/ja01852a027) — Ditmars [20], Gabriel [24], Downie–Martin [18] and Fig. 3, JANAF crystal evaluation. Primary 15–300 K calorimetry. Preserve measured \(C_p\) separately from the derived entropy and trace the [Cu](Cu.md) measurements separately. Fig. 3 is a deviation plot sharing the 1941 comparison series.
- [ ] [Berg (1968)](https://doi.org/10.1103/PhysRev.167.583) — [Downie–Martin [21]](../DownieMartin1980-low-temperature-calorimetry.md#citation-audit). Primary low-temperature calorimetry. Check the title's 2.7–20 K against the 1–22 K range cited by Downie–Martin, and distinguish observed \(C_p\), the electronic coefficient and the smoothed comparisons at 10 and 15 K.
- [ ] [Leadbetter (1968), Part I](https://doi.org/10.1088/0022-3719/1/6/304) — Downie–Martin [22] (start page 1481 rather than 1486), Ditmars [2]. Primary FCC Al calorimetry from about 300 to 773 K; recover measured points and separately trace the smoothed comparison at 300 K. Also covers [Al₂O₃](Al-O.md) and [Pb](Pb.md).
- [ ] [Gupta et al. (2017)](https://doi.org/10.1103/PhysRevB.95.094307) — independent low-temperature calorimetry and vibrational/electronic calculations. Recover only new bulk-Al markers or tables; distinguish the Phillips comparison and the [Al₃Sc](Al-Sc.md) measurements.
- [ ] [Stedman–Nilsson (1966)](https://doi.org/10.1103/PhysRev.145.492) — primary phonon dispersion at 80 and 300 K. Recover branches, wavevectors and conditions if using independent phonon constraints; dispersion data are not calorimetry.
- [ ] Brooks–Bingham (1968), *J. Phys. Chem. Solids* **29**, 1553–1560 — Ditmars [1]. Primary near-melting solid \(C_p\); recover as an independent high-temperature check and distinguish measured \(C_p\) from the vacancy/anharmonic subtraction.
- [ ] [Furukawa (1974)](https://doi.org/10.6028/jres.078A.031) — Ditmars [15]. Primary freezing plateau comparison of NBS specimens. Trace the SRM 44f batch and IPTS-68 convention separately from the [ITS-90 fixed-point definition](https://srdata.nist.gov/its90/tables/table_iii.html).
- [ ] [Preston-Thomas (1990), ITS-90](https://doi.org/10.1088/0026-1394/27/1/002) — Leitner [4]. Evaluated fixed point and scale definition. Archive the reference pressure and distinguish the conventional temperature from individual calorimeter calibrations.

### Source guides and model comparisons

- [ ] [Leadbetter (1968), Part II](https://doi.org/10.1088/0022-3719/1/6/305) — secondary analysis of Part I for Al and [Pb](Pb.md); trace which terms are inferred from the same calorimetry.
- [ ] Hultgren–Orr–Kelley (1970), *Supplement to Selected Values of Thermodynamic Properties of Metals and Alloys*, University of California, Berkeley — Downie–Martin [23], evaluated standard Al entropy. Verify this supplement and input lineage rather than substitute the 1963 or 1973 compilation.

- [ ] [Gabriel et al. (2021)](https://doi.org/10.1016/j.mtla.2021.101216) and [MDF workbook v1.1](https://doi.org/10.18126/to2p-lmot) — §2.2.1 and references [22]–[36] trace the calorimetry; the workbook landing page lists source-coded experimental, DFT and MD tabs. The paper subsampled observations and rescaled uncertainties. Verify workbook rows and any uncertainties against primary pages before use; the workbook is not a new experiment.
- [ ] [Desai (1987)](https://doi.org/10.1007/BF00503647) — Leitner [35], Gabriel [38], Kozyrev–Gordeev [11]. Evaluated \(C_p\), enthalpy, fusion, and vapor properties. Crosswalk the primary calorimetry, the selection and exclusions, and published recommendations.
- [ ] [Chase (1998), JANAF Al](https://janaf.nist.gov/tables/Al-index.html) — Kozyrev–Gordeev [13]. Al-002 (crystal) and Al-003 (liquid) are 1-bar evaluated tables. Trace the reuse of Giauque–Meads and Ditmars; keep the hypothetical liquid/glass entries below melting as model values.
- [ ] [Stølen–Grønvold (1999)](https://doi.org/10.1016/S0040-6031(98)00613-3) — fusion evaluation and source guide. Match original fusion determinations to the enthalpy data used to derive them, and distinguish narrow equilibrium brackets from pulse-heating extrapolations.
- [ ] [Buyco–Davis (1970)](https://doi.org/10.1021/je60047a035) — Leitner [37], Kozyrev–Gordeev [9]. Trace recommendations and any original data before using; the published liquid \(C_p\) is a recommended value and is not a new series of observations.
- [ ] [He et al. (2021)](https://doi.org/10.1016/j.calphad.2021.102250) — third-generation unary Al and [C](C.md) assessment in [Al–C](Al-C.md). Recover published phase definitions and parameter functions; compare with SGTE in compatible Gibbs references. The [ORCHID TDB listing](https://data.orchid-project.org/systems/AL-C.md#calculated-phase-diagrams) provides a candidate transcription to verify.
- [ ] [Kozyrev–Gordeev (2022)](https://doi.org/10.3390/met12081346) — secondary pressure/volume source guide and Tait EoS comparison. Section 3.1 largely uses evaluated thermochemistry; §3.3 lists primary liquid density sources. Keep modeled compression and the fitted melting curve separate from atmospheric calorimetry.

## Previously identified sources

- [ ] [Esser–Eusterbrock (1941)](https://doi.org/10.1002/srin.194101845) — [Onink](../Onink1993-lattice-volume.md#citation-leads) [10], primary Al dilatometry lead from the abstract. Verify specimen, calibration, temperature range and measured lengths separately from reported coefficients.

- [ ] [Forsblom–Sandberg–Grimvall (2004)](https://doi.org/10.1103/PhysRevB.69.165106) — [He 2022](../He2022-third-generation-iron.md#overlap-and-primary-source-leads) [73], primary calculations of Al anharmonic heat capacity and a method source for the electronic expression used for Fe. Verify which Al branches are calculated and how electronic and anharmonic terms are separated.

- [ ] [Nix–MacNair (1941)](https://doi.org/10.1103/PhysRev.60.597) — [Herlach ref. 16](../Herlach1977-positron-lifetimes-lineshape.md#citation-and-overlap-audit), primary Al linear expansion to roughly 400 °C per abstract. Verify specimen, units and reference length independently of the [Au](Au.md), [Ni](Ni.md), [Cu](Cu.md) and [Fe](Fe.md) measurements.

- [x] [Stott–West (1978)](../Stott1978-positron-temperature.md) — 100–300 K FCC rate changes and model inputs archived disabled. The McKee comparison may overlap Jamieson.
- [ ] [Jamieson–McKee–Stewart (1974)](https://doi.org/10.1007/BF00884157) — [Stott–West §4](../Stott1978-positron-temperature.md#citation-and-overlap-audit), primary Al lifetime changes and expansion model. Check lineage of the 100–300 K Table 3 comparison and separately audit [Cu](Cu.md), [Ag](Ag.md) and [Au](Au.md).
- [ ] [James–Brindley–Wood (1929)](https://doi.org/10.1098/rspa.1929.0176) — [Stott–West Table 1h](../Stott1978-positron-temperature.md#table-1), primary Al X-ray vibration evidence; recover the original temperatures and displacement reduction.
- [ ] *AIP Handbook* (1963), 2nd ed. — [Stott–West Table 1b](../Stott1978-positron-temperature.md#table-1), secondary guide to Al expansion, with table and underlying measurements unspecified.
- [ ] Pearson (1958), *Handbook of Lattice Spacings and Structures of Metals and Alloys* — [Stott–West §3.2](../Stott1978-positron-temperature.md#table-1), secondary guide to the reference Al spacing; crosswalk the underlying lattice data before combining with expansion inputs.
- [ ] [Yokoyama et al. (1977)](https://doi.org/10.1080/14786437708232642) — [Stott–West Table 1a](../Stott1978-positron-temperature.md#table-1), evaluated Al radius; trace the original liquid-alloy evidence behind the fitted radius.
- [ ] [Manninen et al. (1975)](https://doi.org/10.1103/PhysRevB.12.4012) — [Stott–West Table 3](../Stott1978-positron-temperature.md#table-3), source guide to the unmarked Al angular fraction. The total rate has explicit attribution to Fellows.

- [ ] [MacKenzie–Eady–Gingerich (1970)](https://doi.org/10.1016/0375-9601%2870%2990138-6) — [Campbell](../Campbell1977-positron-lineshapes.md#citation-and-overlap-audit) [2], primary dislocation response of an Al alloy and separate pure [Cu](Cu.md#thermal-vacancies). Recover the alloy composition before assigning a binary or higher-order system.
- [ ] [Seeger (1973), *J. Phys. F* **3**, 248–294](https://doi.org/10.1088/0305-4608/3/2/003) — [apparatus](../Schulte1976-positron-apparatus.md#citation-and-overlap-audit) [2] and [Herlach–Maier ref. 3](../HerlachMaier1976-integrated-source.md#citation-and-overlap-audit), secondary review behind the quoted Al enthalpy range. Trace the original positron and expansion data separately from the [Cu](Cu.md#thermal-vacancies) baseline.
- [ ] [Hall–Goland–Snead (1974)](https://doi.org/10.1103/PhysRevB.10.3062) — Herlach–Maier [8], primary welded-source Al lifetime data to 400 °C. Trace the temperature-dependent and constant trapping reductions and compare the independent dilation record; distinguish the [Au](Au.md) and [Al–Zn](Al-Zn.md) specimens.
- [ ] [Triftshäuser (1975)](https://doi.org/10.1103/PhysRevB.12.4634) — [Schulte](../Schulte1978-positron-annihilation.md#primary-and-secondary-leads) [8], primary angular-correlation calibrant in Eq. (5). Check linear expansion subtraction and solid/liquid separation; compare the [In](In.md) and [Pb](Pb.md) calibrants.
- [ ] Seeger, *Crystal Lattice Defects* **4**, p. 221 (1973) — Schulte [19], secondary guide to the Eq. (4) dilatometric formation energy. Audit the shared Simmons–Balluffi lineage and the unclear exception for the Al diffusion value in Table 1 note b.

- [ ] [Obaied et al. (2022)](../Obaied2022-vacancy-sources.md) — FCC Al assessment and extrapolation, Figs. 2, 4, 7b, 8a, and Tables S1–S2. Separate the fitted melting-point fraction from independent measurements at other temperatures.
- [ ] [Dinsdale (1991)](https://doi.org/10.1016/0364-5916(91)90030-N) — Obaied [44], SGTE reference used in Figs. 2 and 4. Trace high-temperature Cp measurements before using a vacancy-free extrapolation.
- [x] [Kraftmakher (1998)](../Kraftmakher1998-vacancies.md#archived-author-evaluations) — Obaied [6], evaluated entropy bound and high-temperature vacancy model archived disabled. Table 13 lacks a rowwise reduction crosswalk for Al.
- [ ] [Simmons–Balluffi (1960)](https://doi.org/10.1103/PhysRev.117.52) — Obaied [54], Kraftmakher [52] and [Maier ref. 3](../Maier1978-bcc-positron-annihilation.md#citation-and-overlap-audit), primary differential dilatometry. Check fraction and calibration separately from the authors' companion resistivity work [233].
- [ ] [Fourth positron annihilation conference, Helsingør (1976)](https://ui.adsabs.harvard.edu/abs/1977pafq.rept...23S/abstract) — Maier [4], secondary proceedings lead for the FCC equilibrium positron comparison. Identify the primary Al study and check overlap with the Hall work before claiming an independent observation.
- [ ] [Kramer–Nölting (1972)](https://doi.org/10.1016/0001-6160(72)90070-3) — Kraftmakher [69], primary calorimetry also covering [In](In.md), [Sn](Sn.md), [Pb](Pb.md), [Zn](Zn.md) and [Sb](Sb.md). Recover \(C_p\), the temperature interval and the reduction used for the vacancy values in Table 4.
- [ ] [Guarini–Schiavini (1966)](https://doi.org/10.1080/14786436608218987) — Kraftmakher [177], primary vacancy relaxation calorimetry. Recover the initial-response limitation behind the lower bound; the [Cu](Cu.md#thermal-vacancies) specimen was a method control.
- [ ] [Kraftmakher (1996)](https://doi.org/10.1080/01418619608243543) — [369], calorimetric reanalysis behind the review's temperature-dependent model. Check the Al combination against [69], Pochapsky [40] and Shukla et al. [166].
- [ ] [Glensk et al. (2014)](https://doi.org/10.1103/PhysRevX.4.011018) — Obaied [38], Al/Cu calculations and secondary experimental conversion. Crosswalk shared vacancy fractions before reusing inferred Gibbs energies.
- [ ] [Grabowski et al. (2009)](https://doi.org/10.1103/PhysRevB.79.134106) — Obaied [26, S6], primary calculations benchmarked in Fig. S2. Recover separate anharmonic and vacancy contributions and their reference conventions.

## Lu–Selleby–Sundman volume and pressure sources

- [x] [Lu et al. atmospheric assessment](../Lu2005-volume.md#recorded-evidence), Fig. 3: archived the verified parameter and/or selected comparison scope.
- [ ] [Remaining atmospheric figure evidence](../Lu2005-volume.md#figure-extraction-and-open-portions), Fig. 3: Resolve the printed Fig. 3(c) ordinate and recalculate lattice values from the original kX/Å conventions before any fit.
- [ ] A. Smakula, J. Kalnajs, Phys. Rev. 99 (1955) 1737. — Lu atmospheric [18], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] A.J.C. Wilson, Proc. Phys. Soc. (London) 54 (1942) 487. — Lu atmospheric [28], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] E.C. Ellwood, J.M. Silcock, J. Inst. Metals 74 (1948) 457. — Lu atmospheric [29], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] A. Kochanovska, Physica 15 (1949) 191. — Lu atmospheric [30], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] B.F. Figgins, G.O. Jones, D.P. Riley, Phil. Mag. 1 (1956) 747. — Lu atmospheric [31], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] V.V. Zubenko, M.M. Umansky, Kristallografija 1 (1956) 436. — Lu atmospheric [32], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] R. Feder, A.S. Nowick, Phys. Rev. 109 (1958) 1959. — Lu atmospheric [33], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] S. Nenno, J.W. Kauffman, J. Phys. Soc. Japan 15 (1960) 220. — Lu atmospheric [34], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] H.M. Otte, J. Appl. Phys. 32 (1961) 1536. — Lu atmospheric [35], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] A.S. Cooper, Acta. Cryst. 15 (1962) 578. — Lu atmospheric [36], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] B.W. Delf, Brit. J. Appl. Phys. 14 (1963) 345. — Lu atmospheric [37], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] H.M. Otte, W.G. Montague, D.O. Welch, J. Appl. Phys. 34 (1963) 3149. — Lu atmospheric [38], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] A.J. Cornish, J. Burke, J. Sci. Instrum. 42 (1965) 212. — Lu atmospheric [39], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] D. King, A.J. Cornish, J. Burke, J. Appl. Phys. 37 (1966) 4717. — Lu atmospheric [40], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] W. Witt, Z. Naturforsch. A 22 (1967) 92. — Lu atmospheric [41], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] J. Bandyopadhyay, K.P. Gupta, Cryogenics 18 (1978) 54. — Lu atmospheric [42], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] [Seshadri–Downie (1979)](https://doi.org/10.1179/030634579790434330) — Lu atmospheric [43], Fig. 3; Downie–Martin [6]. Primary [Al–Cu](Al-Cu.md) lattice parameters; verify whether the unary Al endpoint was measured in the same runs or adopted.
- [ ] R.O. Simmons, R.W. Balluffi, Phys. Rev. 117 (1960) 52. — Lu atmospheric [44], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] B. von Guerard, H. Peisl, R. Zitzmann, Appl. Phys. 3 (1974) 37. — Lu atmospheric [45], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] C.E. Birchenall, A.J. Harrison, S.N. Balart, Metall. Trans. A 11 (1980) 1213. — Lu atmospheric [46], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] P.M. Smith, J.W. Elmer, G.F. Gallegos, Scr. Mater. 40 (1999) 937. — Lu atmospheric [47], Fig. 3. Potential primary evidence; check specimen, units and overlap before use.
- [ ] K. Wang, R.R. Reeber, Phil. Mag. A 80 (2000) 1629. — Lu atmospheric [48], Fig. 3. Source guide or evaluated comparison; trace reused inputs.
- [ ] Y.S. Touloukian, R.K.Kirky, R.E.Taylor, T.Y.R.Lee(Eds.),Thermal Properties of Matter, Thermal Expansion of Metallic Elements and Alloys. TPRC, Data Books, vol. 12, Plenum Press, New York, 1975. — Lu atmospheric [10], Fig. 3. Source guide or evaluated comparison; trace reused inputs.
- [ ] D.E. Gray, American Institute of Physics Handbook, 3rd edition, McGraw-Hill, New York, 1972. — Lu atmospheric [11], Fig. 3. Source guide or evaluated comparison; trace reused inputs.
