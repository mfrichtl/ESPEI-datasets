# Rank et al. (2018) — Al–Fe compound heat capacities

M. Rank, P. Gotcu, P. Franke and H. J. Seifert, “Thermodynamic investigations
in the Al–Fe system: Heat capacity measurements of three intermetallic phases,”
*Intermetallics* **94** (2018), 73–82, [publisher DOI](https://doi.org/10.1016/j.intermet.2017.12.015),
[KITopen record](https://publikationen.bibliothek.kit.edu/en/1000079474).
BibTeX: `RankEtAl2018AlFe`. The supplied PDF is the paginated version of record;
SHA-256 `28ef21456fad7427a381f1919fc74eed78b8f62f7e5e81f25dfc285c95589875`.
Pages below give printed/PDF page numbers.

## What was measured

[Table 6](Rank2018-table-6.csv) (81/9) gives 59 averages per phase.
The authors linearly interpolated the available DSC scans to each listed
temperature before averaging them (§3.2.4, 80/8). These are calorimetric
averages at point temperatures, not Cp averaged over temperature intervals.
Temperatures run from 223 to 1363 K in 20 K steps, followed by 1370 K.
The CSV preserves the three printed instrument labels where they appear.
The instruments have overlapping ranges (§2.3 and Fig. 1); a heading is not
a run ID or proof that all following rows came from that device alone.

The samples were arc-melted, then annealed for 168 h at 1173 K (#1) or
1273 K (#2–#6) and furnace cooled. [Table 3](Rank2018-table-3.csv) (76/4)
preserves nominal compositions and bulk ICP-OES and carrier gas hot extraction
assays, including detection limits. The six annealed alloys were measured with
a continuous, quasi-isothermal three-step heat-flux DSC method under flowing
Ar. The scans used 10 K/min at lower temperatures; the supplementary scans
above 973 K used a 20 K/min ramp and an oxygen trap. The reported 46 DSC
measurements cover two alloys per phase. The averaging does not specify
which runs, cycle numbers, or fractions of each specimen enter each row.
Measurement pressure is unreported; 101325 Pa is a nominal condition.

The table's `mol` denotes a mole of atoms. The ICP-OES-based molar masses
in Table 3 are 33.86–36.91 g/mol atoms, consistent with the atomic-fraction
weighted Al/Fe masses. In Fig. 9 (80/8), paired molar and mass-specific
curves differ by this mass scale, about 34–37 g/mol, rather than by the
mass of a formula unit. The tabulated values and expanded uncertainties
therefore transfer unchanged in J/(mol atoms·K). Absolute Cp needs no
enthalpy or entropy reference offset.

The binary assay columns alone do not sum to 100 at.% for every specimen.
Using the printed Al and Fe percentages directly reproduces the authors'
molar-mass scale to within 0.01 g/mol. No assay was renormalized and the
published Cp does not require recalculation from the individual masses.

The Table 6 footnote and §3.2 specify expanded uncertainty \(U=k u\),
with coverage factor \(k=2\) and standard uncertainty \(u\). Table 6 leaves
four ζ uncertainties blank (1323 K to 1370 K) and six each for η and θ
(1283 K to 1370 K). The JSON preserves those as `null`; neither device-level
maximum uncertainties nor Table 5 fit bands fill the blanks. The uncertainty
arrays are source metadata; no weights or independence between nearby
averages were inferred.

## Phase mapping and eligibility

| Rank Table 6 label | LC-steels phase | Nominal CEF sites | Alloys | Direct Cp scope |
| --- | --- | --- | --- | --- |
| Al₂Fe (ζ) | `AL2FE_AP19` | `AL:FE`, 2:1 | #1, #2 | [59 enabled](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL2FE_AP19/AL-FE-CPM-AL2FE_AP19-Rank2018-table-6.json), 223–1370 K |
| Al₅Fe₂ (η) | `AL5FE2_OC24` | `AL:FE`, 5:2 | #3, #4 | [38 enabled](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL5FE2_OC24/AL-FE-CPM-AL5FE2_OC24-Rank2018-table-6.json), 643–1370 K; [21 held](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL5FE2_OC24/AL-FE-CPM-AL5FE2_OC24-Rank2018-table-6-held.json), 223–623 K |
| Al₁₃Fe₄ (θ) | `AL13FE4_MC102` | `AL:FE`, 13:4 | #5, #6 | [59 enabled](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL13FE4_MC102/AL-FE-CPM-AL13FE4_MC102-Rank2018-table-6.json), 223–1370 K |

The manual solver fields identify the nominal LC-steels comparison
endmembers, checked against the ordered site ratios and constituent lists
in `phase_models.json`. They do not encode measured site fractions or a
single representative bulk assay. The two alloys within each pooled
series have different bulk compositions; these records are for direct
phase-wise Cp, and do not constrain composition-dependent Cp or establish
individual CEF endmember properties.

- **ζ:** Alloy #1 measurement M4 was excluded by the authors before averaging.
  Near 710 K, the heat-flow slope changes without a sharp peak (§3.2.1 and
  Fig. 5, 78/6). Rank notes a similar feature in Zienert [26]. Retain the
  tabulated points; diffraction does not assign a separate ζ modification.
- **η:** Weak room-temperature reflections occur in furnace-cooled #3 and
  #4 (Fig. 4, 78/6). The first-cycle peaks marked in Fig. 7 (80/8) are
  594 K for #3 and 582 K for #4; the peaks weaken or disappear on later
  cycles, so the pooled scans do not establish a common phase state
  across cycles. Hold all six rows at 523–623 K
  inclusive, the window omitted from the authors' fit (Fig. 6(b), 79/7).
  Also hold the 15 rows below 523 K because partial order in the furnace-cooled
  starting specimens is plausible and Table 6 cannot separate the ordered and
  disordered contributions. Above the window, use the disordered parent.
  Neither the held Cp nor the marked peak temperatures are phase-specific
  equilibrium data for an individual ordered variant.
- **θ:** Table 3 reports #5 increasing from 0.021 to 0.156 at.% O and from
  0.0024 to 0.0104 at.% N after annealing. No extra intermetallic, oxide or
  nitride peaks were identified by powder XRD (§3.1 and Fig. 3). Keep the
  pooled θ series eligible with this caveat. Seek independent θ Cp or
  specimen-specific scans before interpreting differences as intrinsic.

## Individual plotted DSC series

The [Cp CSV](Rank2018-plotted-cp.csv) separates the plotted series by alloy,
DSC device, and measurement label (M1, M2, etc.). Join its alloy numbers
to the specimen assays in [Table 3](Rank2018-table-3.csv). M labels restart
by device and specimen. They do not imply a match to the heating-cycle
numbers in Fig. 7.

| Figure (printed/PDF page) | Digitized coverage | Held archive |
| --- | --- | --- |
| 5 (78/6), ζ | All 19 labeled series, 1,437 markers. Includes 50 markers from alloy #1 DSC 204 F1 M4, explicitly excluded by Rank before averaging and fitting. | [ζ Cp](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_PLOT_TRACE-AL2FE_AP19-Rank2018-fig-5-held.json) |
| 6(a) (79/7), η | All 14 labeled series, 1,199 markers. Includes the order–disorder anomaly; no reassignment of ordered phase or cycle. | [η Cp](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_PLOT_TRACE-AL5FE2_OC24-Rank2018-fig-6a-held.json) |
| 8 (80/8), θ | 40 isolated high-temperature markers from two DSC 404 C M3 series: #5 (17, about 983–1235 K) and #6 (23, about 987–1369 K). Dense overlapping marks and the other 12 legend series were not assigned. | [θ Cp](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_PLOT_TRACE-AL13FE4_MC102-Rank2018-fig-8-held.json) |
| 7 (80/8), η | [DSC-signal CSV](Rank2018-plotted-dsc.csv): 380 samples from cycles 1 and 2 for each of alloys #3 and #4 on the DSC 404 F1. This is the plotted voltage in µV, with exothermic down, not Cp or calibrated heat flow. | [η signal](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DSC_SIGNAL_TRACE-AL5FE2_OC24-Rank2018-fig-7-held.json) |

For Figs. 5 and 6(a), the PDF retains separate vector markers even when
they overlap on screen. The extraction cross-checks contiguous path
blocks against the legend color, shape, and fill. It reads crossbars,
triangle centers, and circle centers individually. The axes are linear:
223/1323 K and 18/36 J/(mol atoms·K) at their labeled major ticks. For
Fig. 8 the corresponding native image coordinates are x = 113/990 and
y = 744/43 pixels, measured from the top left. This panel is rasterized;
retain only markers with identifiable centers and allow about 1–2 pixels
of reading error (roughly 1–3 K and 0.03–0.05 J/(mol atoms·K)),
separate from calorimetric uncertainty. In Fig. 7, calibrate each panel
separately using 480/660 K and 215/270 µV and sample each vector stroke's
center every 2 K within the chart. The first-cycle local maxima land
at the annotated 594 K (#3) and 582 K (#4); cycle 2 lacks these local
maxima. The sampling grid does not imply an original acquisition interval.

The CSVs preserve the readout coordinates (SVG points or native image
pixels), SVG path indices when applicable, plotted labels and units.
The [extractor](generate_rank2018_scans.py) checks the PDF hash and
reproduces the CSVs and archival JSON with Poppler 26.12.0 (`pdftocairo`
and `pdfimages`):

```sh
python source-data/generate_rank2018_scans.py /path/to/Rank2018.pdf
```

These are **figure readouts**. Rank reports an original export interval
of at most 0.6 K; the Cp plots use a much sparser set of markers and
cannot reconstruct the raw files. Use the publisher workbook below for
the numerical inputs to the Table 6 averages.
The plotted points have no per-marker experimental uncertainty. Do not
transfer Table 6 uncertainties to individual runs, fill gaps, use the
signal voltage to infer transition enthalpy, or count the Cp readouts
alongside Table 6. All four records are disabled. They preserve the
related measurements for run-to-run review; the Table 6 selection is
unchanged. The fit, uncertainty bands, Neumann–Kopp and literature
overlays were not digitized here.

## Appendix A individual run values

The [publisher workbook](https://ars.els-cdn.com/content/image/1-s2.0-S0966979517308774-mmc1.xlsx)
has SHA-256 `047ddf18d3f4b55c7189f4cb75dc22cc1c2026c28420b867bbddded49b365344`.
It gives 116 temperature rows per sheet (223–1363 K in 10 K steps,
then 1370 K) with one column per specimen/device/M label. The
[transcription](Rank2018-appendix-a-cp.csv) preserves the cell addresses
and values, including the literal `--` at `Al5Fe2!M77` (alloy #4, DSC
404 C M1, 973 K), which is absent from the numerical record. Empty cells
remain absent. Use [Table 3](Rank2018-table-3.csv) for the bulk assays.

| Worksheet | Labeled runs | Numeric Cp cells | Held archive |
| --- | ---: | ---: | --- |
| `Al2Fe` | 18 | 679 | [ζ Cp](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_INTERPOLATED_RUN-AL2FE_AP19-Rank2018-appendix-a-held.json) |
| `Al5Fe2` | 14 | 558 | [η Cp](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_INTERPOLATED_RUN-AL5FE2_OC24-Rank2018-appendix-a-held.json) |
| `Al13Fe4` | 14 | 559 | [θ Cp](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_INTERPOLATED_RUN-AL13FE4_MC102-Rank2018-appendix-a-held.json) |

At the 59 Table 6 temperatures per phase, the unweighted mean of all
numeric run values at that temperature reproduces every printed Cp
to its 0.01 J/(mol atoms·K) precision. Twice the sample standard
deviation of the same values reproduces all 161 printed expanded
uncertainties. The 16 blanks are exactly the single-run rows. No
published uncertainty was assigned to individual cells. The authors’
excluded ζ alloy #1 DSC 204 F1 M4 does not appear in the workbook and
remains in the Fig. 5 archive only.

Both θ DSC 404 C M3 columns cover the published 10 K grid from 803 K,
through 1263 K for alloy #5 and through 1370 K for #6 (47 and 58
values). The other 12 θ run columns are also present. At 1003 K,
the #5 and #6 values differ by 0.64 J/(mol atoms·K); at 1203 K
they differ by 0.12. Only #6 contributes above 1263 K. These contrasts
can guide specimen/device review but cannot by themselves isolate the
effect of alloy #5's elevated O and N.

These are the **interpolated run values**, not the original exports at
intervals of at most 0.6 K mentioned in §3.2.4. The workbook adds neither
scan time nor the Fig. 7 cycle mapping, and its η rows do not resolve
the sample state through the ordering region. Keep the workbook and
figure archives disabled alongside the unchanged Table 6 selection.
To replay the workbook extraction:

```sh
python source-data/generate_al_fe_cp_supplements.py --rank /path/to/mmc1.xlsx
```

## Overlap and follow-up

Table 5 and Fig. 9 are regressions of the same scans, and the Neumann–Kopp
curves use elemental SGTE functions (`Dinsdale1991`, [22]).
Rank, Franke & Seifert (2019) use these measurements in their assessment,
so that model can be a comparison but cannot independently validate a fit
to Rank's Cp. The original instrument files and their time/cycle
metadata remain unrecovered.

The [Al–Fe checklist](future-sources/Al-Fe.md) tracks:

- Table 2 and Figs. 5–8: [Zienert et al. (2017)](Zienert2017-Al-Fe.md) [26]
  now has verified appendix averages. Compare ζ and θ as independent
  specimen curves with η inclusions; the full paper does not tabulate
  individual scans. For η, 15 extension points above 1073 K are enabled
  and eight lower points are held because the
  [2016 source](Zienert2016-Al-Fe.md#crosswalk-to-2017-table-a6) [29]
  links the specimen lineage without resolving scan reuse. Rank’s
  overlays reuse those sources.
- `ChiEtAl2010AlFe` [28] has low-temperature PPMS and magnetic data.
  `TobitaEtAl2015AlFe` [27] is a thermoelectric comparison: verify the
  Cp method in the original Japanese paper and check the related English
  edition before assigning direct-calorimetry status. Illeková, Gachon &
  Kuntz [32] is the step-DSC θ lead; the [Joubert workbook audit](Joubert2023-Illekova2002-cp.md)
  recovers the readout behind the same `[Ill02]` overlay and documents
  the unresolved binary series assignment.
- `SaadiHarmelinLegendre1993AlCuFe` [53] is the possible independent
  θ enthalpy-increment check discussed in §§3.2.3–3.2.4. Recover the
  original drop and solution-calorimetry rows, basis and reference before
  using an increment or formation anchor. The ternary observations belong
  under [Al–Cu–Fe](future-sources/Al-Cu-Fe.md).
- The diffraction references are Chumak et al. [23],
  `BurkhardtGrinEllnerPeters1994AlFe` [24], Grin et al. [25],
  `OkamotoOkumuraHigashiInui2017AlFe` [30] and
  `BeckerAmirkhanyanKortusLeineweber2017AlFe` [31]. Rank Table 4 combines
  new and literature lattice parameters; do not treat the reprinted
  values as new measurements. `MatysikJozwiakCzujko2015AlFe` [43]
  is a specimen-state reference for the as-cast microstructures.
- `DellaGattaEtAl2006DSCStandards` [36] and Gotcu-Freis et al. [40]
  document the DSC procedure, not new Al–Fe measurements. The ternary
  context in [1–4] is tracked under [Al–Fe–Mn](future-sources/Al-Fe-Mn.md),
  [Al–Fe–Nb](future-sources/Al-Fe-Nb.md),
  [Al–Fe–Mo](future-sources/Al-Fe-Mo.md) and
  [Al–Fe–Zr](future-sources/Al-Fe-Zr.md).

## Validation

Checked the transcription against the PDF table and confirmed that the
four dataset files account for each of the 177 Table 6 cells once, with
aligned uncertainty and temperature columns. The default loader returns
the three active records (156 observations); the inclusive loader also
returns the held η series, the four figure archives, and the three
Appendix A archives.
`espei --check-datasets datasets` is a structure check. For each active
phase, the libreCalphad direct-fit preparation
returned the exact selected JSON temperature and Cp arrays, with all eight
eligible sub-298.15 K values at their reported temperatures and no
synthetic points. No fit or ESPEI parameter selection was run.
