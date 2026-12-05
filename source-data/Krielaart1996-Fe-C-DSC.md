# Krielaart–Brakman–van der Zwaag (1996): Fe–C transformation calorimetry

[*Journal of Materials Science* **31**(6), 1501–1508](https://doi.org/10.1007/BF00357859),
published 1 March 1996. The eight-page supplied scan matches the publisher's
edition; PDF page 1 is printed p. 1501. SHA-256 of the inspected scan:
`290a11db548aa81c168db6e67d7cbefc367f63db838437dedc38801a75a391ec`.
The rendered plots, captions, tables and footnote were checked directly.

## Specimens and experiment

[Table I](Krielaart1996-table-I.csv), p. 1504 (PDF p. 4), gives
post-hot-rolling bulk assays by ICP-OES or atomic absorption. `Fe` in Fig. 1
contains 0.01 mass % C; it is a near-pure Fe control, not a unary assay.
The 0.17, 0.36 and 0.57 mass % C alloys have P `<0.001` mass %, whereas
the 0.80 mass % C alloy has **0.038 mass % P**, and has a different slice
preparation. Archive the latter under [C–Fe–P](future-sources/C-Fe-P.md)
as a ternary projection, with all reported traces and limits preserved.
No experiment independently varies S, Cr, Mn, Ni, Cu, Mo or Sn, or measures
their partition. The paper gives no post-DSC bulk assays.

Arc melting with graphite in Ar and the 1273 K/15 min treatment precede
rolling. In the DSC run, the Netzsch 404 first heated to 870 K at a
programmed 100 K/min and equilibrated for 3 min. It then heated to
1270 K at 20 K/min, held 5 min, and cooled at 20 K/min. It used S-type
thermocouples, lidded Pt crucibles, Ar at 50 mL/min, an empty-pan baseline,
and a sapphire reference. The Eq. (9) reduction is
\(C_{p,\mathrm{sample}}=(m_{\mathrm{ref}}/m_{\mathrm{sample}})
(\Delta U_{\mathrm{sample}}/\Delta U_{\mathrm{ref}})C_{p,\mathrm{ref}}\)
for baseline-subtracted signals \(\Delta U\). Pressure is unreported;
101325 Pa is nominal. Temperatures are used as printed; the ITS-90 footnote
discusses how to check lag, and does not specify a correction to these scans.
The stated 0.3 K calibration-point reproducibility and approximately 4 K
upper estimate for instrumental lag near the Fe transformation are not
per-point uncertainty estimates. The article does not tabulate DSC errors
or the underlying sample, empty-pan or sapphire signals.

## Disposition

| Source | What the archive contains | Use and limitations |
| --- | --- | --- |
| Fig. 1 and §2.2.2, p. 1503 (PDF p. 3) | Two direction-resolved magnetic DSC traces (short dashed: cooling; longer dash: heating), magnetic peak temperatures **1023 K cooling** and **approximately 1052 K heating**, and the separate solid \(\Delta H\) curve. | The scans differ at 20 K/min; a second instrument (Perkin Elmer DTA-7) corroborated the observation but no second trace is given. These are disabled near-Fe comparisons, not \(T_C\) anchors. The signed \(H_\alpha-H_\gamma\) curve integrates the heat-capacity difference on the authors' mass scale and uses **Orr–Chipman at 630 K** as integration reference. It is derived, not a separate heat measurement. |
| Fig. 2(a–c), p. 1505 (PDF p. 5) | Three enabled binary `FCC_A1` `CPM` records at **1140, 1150, 1160, 1170, 1180 and 1190 K**, all on the observed fully austenitic baseline. Separate disabled apparent-\(C_p\) records cover the rest of the plotted traces, including the transformation peaks. | Enable the conservative common single-phase window above the transformation shoulders; record nominal binary projections, with measured bulk C and trace assays attached. Values are samples from three continuous cooling curves sharing the same calibration, not 18 replicates. No linear extrapolation into the transformation region. |
| Fig. 2(d), p. 1505; Eq. (10), p. 1506 | Apparent-\(C_p\) cooling trace and the authors' completed-product equation \(C_p^\mathrm{p}=-0.948+1.923\times10^{-3}T\) with \(T\) in K and \(C_p^\mathrm{p}\) in J/(g K). | Disabled C–Fe–P comparisons. The one P-bearing alloy and binary companion alloys do not isolate ternary \(C_p\) contributions or establish a post-treatment ternary single-phase configuration. Eq. (10) is derived for the completed ferrite–cementite microstructure; no numerical applicability interval is printed. Store coefficients without generating a grid or labeling it cementite \(C_p\). |
| Figs. 3–5, p. 1506 (PDF p. 6) | Author-calculated rate traces (0.17 and 0.36 mass % C), pro-eutectoid ferrite and pearlite fractions (Fig. 4), and the 0.57 mass % C austenite fraction (Fig. 5). | All disabled. They reuse Fig. 2 and the model's heat capacities, enthalpy inputs and endpoint constraints. Fig. 3 is labeled \(dx^{\alpha,\mathrm{pro}}/dT\) but plots positive formation rates on cooling; archive its plotted ordinate without a sign change. In Fig. 5 the authors approximate overlapping reactions as one effective process using ferrite/austenite input functions. Their statement that the computed fraction drops from 1 to 0 “within 2% accuracy” describes endpoint closure, not per-point uncertainty. |
| [Table II](Krielaart1996-table-II.csv), p. 1506 (PDF p. 6) | Positive as-printed pearlite heat estimates **64, 83, 85, 85 J/g** and \(C_p^\mathrm{p}/C_p^\mathrm{p}(0.8\%\mathrm C)\) ratios **0.32, 0.55, 0.94, 1**. The last specimen is filed under C–Fe–P. | Estimates from the same cooling data, constrained to complete transformation. The final ratio is the reference by definition. Table II prints heat and ratio for 0.57 mass % C although the text treats it as a single effective process; no independent separation is established. The reference is austenite transforming to a ferrite–cementite microstructure (pearlite), not elemental Fe/graphite forming Fe₃C. The reactant/product local compositions and one evaluation temperature are not given; preserve the specific values and direction with no signed molar formation conversion. The disabled `298.15 K` is only an archive index. |
| [Table III](Krielaart1996-table-III.csv) and Fig. 6, p. 1507 (PDF p. 7) | Distinct diagram fractions at 1000 K, DSC-reduced mass fractions at 910 K, and measured image area fractions at 960 and 910 K on separate dilatometer specimens quenched to room temperature. Fig. 6 shows ferrite, pearlite and martensite after an interrupted 0.57 mass % C run quenched from 940 K. | All fractions are disabled. Preserve missing cells and the area/mass distinction. Pro-eutectoid ferrite excludes ferrite inside pearlite; neither method returns total equilibrium BCC fraction. The 960 K rows are partial-transformation snapshots. Fig. 6 supplies phase identification but no additional quantified fraction or phase composition. |

The alloy transformation heats and the ferrite magnetic anomaly overlap in
these cooling scans. The paper does not report A3/A1 equilibrium endpoints,
individual numerical onset determinations, peritectic/δ evidence, liquid
mixing enthalpy, liquid \(C_p\), or a liquid–cementite equilibrium. None
of the traces measures the stable/metastable *eutectic* separation.

For enabled FCC data, with \(w=w_C\) as a **mass fraction** and using
\(M_\mathrm{C}=12.011\) and \(M_\mathrm{Fe}=55.845\) g/mol,
\(x_C=(w/M_\mathrm{C})/[(w/M_\mathrm{C})+(1-w)/M_\mathrm{Fe}]\).
Multiply the digitized J/(g K) by
\((1-x_C)M_\mathrm{Fe}+x_C M_\mathrm{C}\) to get J/(mol atoms K).
The manual `(FE)₁:(C,VA)₁` configuration uses
\(y_C=x_C/(1-x_C)\), \(y_\mathrm{VA}=1-y_C\); bulk \(x_C\) is not a
sublattice site fraction. For the disabled ternary indexing, use
the printed C and P, Fe by difference, and \(M_\mathrm{P}=30.974\) g/mol.
The enabled records store absolute fixed-configuration `CPM` for explicit
selection and evaluation. ESPEI 0.9.1 parameter generation expects `CPM_FORM`
or `CPM_MIX`; its fixed-configuration MCMC query may match `CPM` by substring
and treat it as one of those properties. Select these records explicitly for
absolute \(C_p\) and exclude them from that default likelihood. No reference
subtraction or fit weight was applied.

## Digitization

[Raw figure coordinates](Krielaart1996-figures.csv) use crop-local pixel
centers, origin upper left. The full pages were rasterized with
`pdftoppm -r 156 -png` to 1296 × 1827 px. Crop boxes below follow PIL's
`(left, upper, right, lower)` convention; the listed entries are on a
1327-pixel-wide reference and are multiplied by `1296/1327` and rounded
before cropping. Use independent linear maps for the two axes, for example
\(T=T_1+(u-u_1)(T_2-T_1)/(u_2-u_1)\). `1cp` and `1h` share the x axis
but use different vertical axes. One-based data-row IDs in JSON exclude
the CSV header.

| Panel | Box on reference | \((u_1,T_1),(u_2,T_2)\) | \((v_1,z_1),(v_2,z_2)\) |
| --- | --- | --- | --- |
| 1cp | (125, 80, 550, 385) | (155.5, 950), (350.0, 1100) | (249.8, 0), (17.2, 1.5) |
| 1h | same as 1cp | same as 1cp | (247.2, −100), (14.8, 0) |
| 2a | (205, 78, 1095, 820) | (153.7, 950), (393.2, 1150) | (316.1, 0), (22.0, 6) |
| 2b | same as 2a | (546.6, 950), (787.9, 1150) | (316.1, 0), (22.1, 6) |
| 2c | same as 2a | (155.8, 950), (396.0, 1150) | (658.4, 0), (365.8, 6) |
| 2d | same as 2a | (548.7, 950), (788.9, 1150) | (658.3, 0), (365.8, 6) |
| 3 | (125, 76, 667, 415) | (219.0, 950), (434.4, 1100) | (226.6, 0), (26.1, 0.02) |
| 4 | (126, 532, 672, 893) | (163.0, 950), (397.0, 1100) | (317.0, 0), (86.6, 1) |
| 5 | (670, 78, 1177, 424) | (91.0, 900), (472.8, 1050) | (250.7, 0), (53.5, 1) |

For Figs. 2 and 5, use the center of an unambiguous continuous dark
stroke at the sampled column. Fig. 2 uses a 5 K grid through most of the
kinetic region, denser samples on the main peak slopes, and the six 10 K
samples on the common high-temperature baseline. Skip multiple strokes,
axis/tick interference and the Fig. 2(d) apex against the upper border.
Figs. 1 and 3 use selectively sampled identifiable branches; do not fill
the merged low-temperature part of Fig. 1 or draw through ambiguous
intersections. Fig. 4 uses identifiable markers and several distinct
centers on the distinct 0.80% C trace; converging small-fraction curves near
the axis are too close for attribution. Fig. 5 samples at 5 K. Round digitized
temperatures to whole K; the graphical \(C_p\) resolution is roughly
0.02 J/(g K) per pixel on Fig. 2 and less precise on steep slopes. Coordinate
and conversion digits are kept for reproduction, not measurement precision.

## Citation and overlap audit

- **[1, 2, 3, 8] Methods.** [Hemminger–Cammenga (1989)](https://doi.org/10.1007/978-3-642-70175-7)
  and Speyer (1994, pp. 75, 79) describe analysis and heat-flux reduction;
  [Borchardt–Daniels (1957)](https://doi.org/10.1021/ja01558a009)
  motivates the transformation-rate term (the paper prints “Borchard”).
  These are method references, with no Fe or Fe–C numbers transcribed from
  them.
- **[4, 5] Unary reference.** `Bendick1982` is a literature Fe comparator;
  the ferrite DSC curves are the authors' own. `Orr_1967_thermody_functio_iron`
  supplies the shared 630 K anchor to Fig. 1. Use the existing [Fe checklist](future-sources/Fe.md)
  to verify the alpha/gamma reference and the published-versus-preprint reduction.
- **[6, 7] Calibration.** `HoehneEtAl1990DSCTemperatureCalibration` is a
  method precedent, not their instrument's calibration curve.
  `IUPAC1974ReferenceMaterials` (Cox, enthalpy section) has the α-alumina
  material on pp. 403–404, rather than p. 419 as cited. The sapphire run
  adopts a reference function and is not a new [Al–O](future-sources/Al-O.md)
  heat-capacity series. The reference's original calorimetry and any
  subsequent calibration changes need their own audit.
- **[9, 10] Comparisons.** `BarinKnacke1973`, p. 301, is the cited
  secondary cementite Cp basis for a qualitative comparison; distinguish
  this edition from `Barin1989`. Porter–Easterling (1981, p. 320) is a
  morphology/kinetics guide for Widmanstätten ferrite and supplies no
  numerical target here.
- **Related primary leads.** Compare the [1995 thesis](https://resolver.tudelft.nl/uuid:d1745687-d7b5-415f-83bc-d6d9852176d8),
  [1994 isothermal study](https://doi.org/10.1515/ijmr-1994-851103),
  and [1997 interface-kinetics paper](https://doi.org/10.1016/S0921-5093(97)00365-1)
  for raw runs, distinct methods and possible reuse. Do not pool until
  the specimen and cooling-program crosswalk is established.
