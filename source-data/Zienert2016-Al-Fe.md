# Zienert et al. (2016) — heat capacity of the Al–Fe η family

T. Zienert, L. Amirkhanyan, J. Seidel, R. Wirnata, T. Weissbach,
T. Gruber, O. Fabrichnaya and J. Kortus, “Heat capacity of η-AlFe
(Fe₂Al₅),” *Intermetallics* **77**, 14–22,
[DOI](https://doi.org/10.1016/j.intermet.2016.07.002),
`ZienertEtAl2016AlFe`. Supplied nine-page version of record, SHA-256
`f3d9fbe79991b28e83cc82777c0f00d6c7cf46ccb9ac7e8ff68150f12fb11d6f`.
Locators below give printed/PDF pages.

## Calorimetry and phase assignment

[Table 4](Zienert2016-table-4.csv) (21/8) reports 82 pooled experimental
Cp values at point temperatures. The authors use a mole of atoms (§2.4,
15/2), so the numerical values transfer unchanged to J/(mol atoms·K).
No absolute pressure is specified; 101325 Pa is nominal. Table 4 does
not report row uncertainties, specimen weights or scan IDs. The general
±3% calorimetry estimate (§4.2.3) is not a row uncertainty. Keep 225 and
230 K, even though the methods and Table 3 start at 235 K. Preserve the
printed gaps at 325, 435 and 750 K and the last point at 1070 K.

| Table 4 branch | Rows | LC-steels disposition |
| --- | ---: | --- |
| Ordered, 225–450 K | 44 | [Held specimen averages](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SPECIMEN-Zienert2016-table-4-ordered-held.json). The low-temperature structure is not resolved to an individual ordered η variant. |
| Labeled disordered, 580–610 K | 4 | [Held](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL5FE2_OC24/AL-FE-CPM-AL5FE2_OC24-Zienert2016-table-4-anomaly-held.json). Fig. 9 extends the Cp anomaly to approximately 610 K, beyond the 590 K limit in §4.2.2. |
| Disordered, 620–1070 K | 34 | [Enabled for direct Cp](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL5FE2_OC24/AL-FE-CPM-AL5FE2_OC24-Zienert2016-table-4.json). Pooled parent η at the nominal `AL:FE` target of `AL5FE2_OC24` (`[5, 2]`, 71.43 at.% Al). This mapping does not establish a fixed bulk assay, site fractions or composition-dependent Cp. |

The PerkinElmer DSC 8000 used continuous scans at 10 K/min (235–823 K);
the Netzsch DSC 404C used continuous scans at 2, 5 or 10 K/min
(293–1073 K). Both used sapphire references. The separate S2-I
Micro-DSC II used 1 K steps at 293–353 K (stated error 0.5%). Its
points were systematically lower and explicitly excluded from the
ordered mean. Fig. 11 overlays that step series, the continuous mean
and Chi et al.'s PPMS results. The Micro-DSC points and individual
continuous scans shown in Figs. 9 and 12 are not tabulated, and the
continuous scans are represented by the Table 4 means. The prose calls
S4 the low-Cp extreme, while the markers labeled S3 sit lowest at the
high-temperature end of Fig. 12. Verify individual trace assignments
before use; the pooled values do not require that choice.

The authors' Table 3 parameters describe regressions on those same scans:

$$
C_p(T) = a + bT + \frac{c}{T^2}.
$$

\(T\) is in K, and \(a\), \(b\) and \(c\) are respectively in
J/(mol atoms·K), J/(mol atoms·K²) and J·K/mol atoms. The published
validity ranges are 235–450 K for the ordered regression, 580–1073 K
for the two disordered extremes, and 600–1073 K for the disordered
mean. Their 235–1073 K recommended regression bridges the transition
and combines both order states. Neither its evaluations, the
Neumann–Kopp estimate nor the DFT curves add experimental rows.

## Specimens, thermal events and ordering

[Table 2](Zienert2016-table-2.csv) (18/5) covers five samples at four
nominal compositions. S1, S2 and S4 are arc-melted; only S3 (71.7 at.%
Al) is levitation-melted and cast into a cold copper mold. The
methods describe annealing for seven days at 1273 K and furnace
cooling; the as-cast S3 measurement discussed in §4.2.2 is a distinct
thermal history. The [EDX record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-X_AL_EDX-Zienert2016-table-2-held.json)
preserves all four specimen assays and their printed plus/minus
values; S3 has no assay in the table. The authors' pooled
71.3 ± 0.7 at.% Al is neither a single sample assay nor a phase endpoint.

- The [DTA record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DTA_EVENT_T-Zienert2016-table-2-held.json)
  preserves five extrapolated solidus onsets (1417–1425 K) and the
  1365 K onset on S2-I. A separate S2-I sample annealed for 21 h at
  1393 K and water-quenched showed η + θ by SEM/EBSD (Fig. 6).
  This supports the authors' solid–solid assignment, but gives no
  phase assays. The authors could not distinguish η + θ → L + η from
  η → η + L for the melting onsets. S3 was supplied by F. Stein and
  the preparation cites [Li et al. (2016)](Li2016-Al-Fe.md) [23].
  Do not count the S3 onset as an independent θ peritectic constraint
  or assume it is the Li run of the same nominal composition.
- The [DSC record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DSC_EVENT_T-Zienert2016-figs-8-9-held.json)
  separates the 345.5 K first-heating exotherm of as-cast S3 from the
  540/560/600 K Cp anomaly markers of S4/S2-I/S1, respectively. The
  paper separately reports disordered-to-ordered transformation on the
  first heating of as-cast S3 and a 523–553 K ordered-to-disordered
  heat-flow range (Fig. 8), with the sharp S2-I signal discussed after
  48 h annealing at 473 K. These events depend on specimen history and
  do not measure equilibrium tie lines or a transition enthalpy.
- Fig. 10 (20/7) compares water-quenched S2 material after holds at
  1273 K and 523 K. The former matches the orthorhombic parent
  refinement. The latter gives extra reflections at 33–43° in
  \(2\theta\), which do not match the ordered \(C2/m\) DFT
  approximant. Neither that approximant nor the agreement of computed
  and measured low-temperature Cp identifies the measured variant.
  The paper supports distinguishing ordered specimens from disordered
  parent η; it does not determine parent channel occupancies or choose
  between the `5:2` and `8:4:3` CEF descriptions.

## Elasticity, thermal expansion and calculated heat capacity

Sections 3–4.1 describe a nonmagnetic, fully occupied monoclinic
\(C2/m\) approximant at ordered Fe₂Al₅ composition. The authors used
PBE/GGA with PAW in Quantum ESPRESSO, Phonopy finite displacements, and
the quasi-harmonic approximation (QHA) over nine volumes spanning
−1% to +5% of the relaxed volume. The linear-elastic tensor uses
stress response to small strains. The Fig. 2–4 calculations share the
same structure and thermophysical model. They give no disordered-parent
or variant-specific property model, and continue above the paper's
approximately 1431 K melting temperature. No numerical calculation
pressure is specified. Keep these records disabled; there is no
identified ordered-phase mapping or approved fitting use.

| Source (printed/PDF) | Archived evidence |
| --- | --- |
| §3.1, Table 1 (16/3) | [Relaxed cell](../datasets/2-binary/Al-Fe/volume/AL-FE-CELL_LENGTHS-Zienert2016-table-1-DFT.json): lengths, printed angle, and all three Wyckoff entries, with [reported volume](../datasets/2-binary/Al-Fe/volume/AL-FE-CELL_VOLUME_A3-Zienert2016-sec-3-1-DFT.json) of 200.92 Å³ per conventional cell (two Fe₂Al₅ formula units). The prose labels the angle \(\alpha\) while Table 1 specifies unique axis \(b\); preserve both as printed rather than standardizing the cell or rotating the tensor. |
| Eq. (8), §4.1.2 (17/4) | [Full 6×6 Voigt stiffness tensor](../datasets/2-binary/Al-Fe/elasticity/AL-FE-ELASTIC_STIFFNESS_TENSOR-Zienert2016-eq-8-DFT.json) at 0 K, including all 13 independent components, from the [GPa transcription](Zienert2016-eq-8-GPa.csv). The Pa dataset follows printed Voigt order. |
| §4.1.2 (17/4) | Reported [Voigt bulk modulus](../datasets/2-binary/Al-Fe/elasticity/AL-FE-BULK_MODULUS_VOIGT-Zienert2016-DFT.json) 125.7 GPa and [Voigt shear modulus](../datasets/2-binary/Al-Fe/elasticity/AL-FE-SHEAR_MODULUS_VOIGT-Zienert2016-DFT.json) 85.0 GPa at 0 K. They are reductions of Eq. (8), not independent evidence. |
| Fig. 2 left (17/4) | Calculated [fixed-volume \(C_V\)](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CVM_DFT-Zienert2016-fig-2-fixed-volume.json), [phonon-only \(C_p\)](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_DFT-Zienert2016-fig-2-phonons.json) and [phonon-plus-electron \(C_p\)](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_DFT-Zienert2016-fig-2-phonons-electrons.json) in J/(mol atoms·K). Fig. 2 right and Fig. 13 replot the total curve. |
| Figs. 3–4 (18/5) | [Volumetric expansion](../datasets/2-binary/Al-Fe/volume/AL-FE-VOLUMETRIC_THERMAL_EXPANSION-Zienert2016-fig-3-DFT.json) in K⁻¹ and [isothermal bulk modulus](../datasets/2-binary/Al-Fe/elasticity/AL-FE-BULK_MODULUS_ISOTHERMAL-Zienert2016-fig-4-DFT.json) in Pa. The negative low-temperature expansion is visible on the published path. |
| §4.2.2, Fig. 10 (19–20/6–7) | [Measured orthorhombic cell lengths](../datasets/2-binary/Al-Fe/volume/AL-FE-CELL_LENGTHS-AL5FE2_OC24-Zienert2016-fig-10-XRD.json) match the parent structure after quenching from 1273 K. The diffraction measurement temperature was not reported, so 1273 K appears only as preparation metadata. This measured cell and the DFT cell are separate records. |

The authors calculate volumetric expansivity and isothermal bulk modulus
from the equilibrium volume \(V_{\min}(T)\) and Helmholtz free energy \(F\):

$$
\alpha_V(T)=\frac{1}{V_{\min}(T)}
\left(\frac{\partial V_{\min}}{\partial T}\right)_P,
\qquad
B_T(T)=V_{\min}(T)
\left.\left(\frac{\partial^2 F}{\partial V^2}\right)_T\right|_{V=V_{\min}(T)}.
$$

\(T\) is temperature in K, \(P\) is the calculation pressure, and \(F\)
and \(V\) use the same cell basis. No factor of three is needed for
\(\alpha_V\). The Fig. 4 curvature modulus near 2 K is about 123.98 GPa,
distinct from the 125.7 GPa Voigt average at 0 K. Do not replace one
with the other or infer a pressure derivative.

### Reproducing the digitization

[Curve samples and raw coordinates](Zienert2016-figs-2-4-DFT.csv)
come from the PDF vector strokes (`pdftocairo -f N -l N -svg` at PDF
pages 4 and 5). The CSV stores SVG page points with positive \(x\)
to the right and positive \(y\) down, after applying the path transforms.
For Fig. 2 left only, use the long-dashed, dotted and solid black
paths respectively for \(C_V\), phonon \(C_p\) and total \(C_p\).
For each panel use affine calibration between these tick centers:

| Panel | \(x\) at 0 / 2000 K (pt) | \(y\) at labeled ordinate values (pt) |
| --- | --- | --- |
| Fig. 2 left | 132.269500 / 285.675714 | 687.328125 / 558.203125 at 0 / 30 J/(mol atoms·K) |
| Fig. 3 | 88.374979 / 249.437442 | 227.503906 / 69.597656 at 0 / 50 in \(10^{-6}\ \mathrm{K^{-1}}\) |
| Fig. 4 | 90.624979 / 249.542911 | 461.593750 / 302.683594 at 80 / 130 GPa |

Interpolate linearly along each stroke at the 33 sampled temperatures
in the CSV. At 2 K, take the initial endpoint of Fig. 4: its calibrated
temperature is about 2.016 K. The other paths start just below 2 K.
The lower bound of the plotted temperature axis is 0 K; the strokes
do not supply an exact 0 K value. The last samples are at the 2000 K
axis boundary. These are plotted-curve values rounded to two decimals
in the plot's units, not author-supplied numerical grids or uncertainty
estimates. Convert GPa to Pa by \(10^9\) and the plotted expansion to
K⁻¹ by \(10^{-6}\). No fit was performed.

## Crosswalk to 2017 Table A.6

[Zienert et al. (2017)](Zienert2017-Al-Fe.md), §§2.1 and 3.3–3.4,
describe a single-phase 71.7 at.% Al HT-η specimen with the same
levitation-melting and cold-copper-mold preparation as S3. They
refer to the 2016 measurements through 1073 K. This links the likely
specimen lineage, but does not identify an identical disc or individual
runs. The 2016 Table 4 pools multiple specimens; the 2017 table reports
averages for one specimen, with at least four measurements in the general
2017 averaging procedure. All five shared tabulated temperatures have
different Cp values:

| T (K) | 2016 Table 4 | 2017 Table A.6 |
| ---: | ---: | ---: |
| 770 | 28.00 | 28.04 |
| 790 | 28.08 | 28.13 |
| 900 | 28.84 | 28.87 |
| 1020 | 29.55 | 29.59 |
| 1070 | 29.84 | 29.90 |

The other three 2017 overlap temperatures (645, 695, 1050 K) are
not Table 4 entries. Numerical differences rule out verbatim
republication of the pooled values at those five temperatures, but
cannot establish scan independence. Keep all eight 2017 overlap rows
held and keep the 15 rows at 1080–1390 K as additional temperature
coverage on related specimen lineage. Treat [Rank et al. (2018)](Rank2018-Al-Fe.md)
as a separate experimental source, with its own ordered-state and
cycle caveats.

## Related sources

- [Chi et al. (2010)](https://doi.org/10.1103/PhysRevB.82.174419)
  [7], `ChiEtAl2010AlFe`: recover the primary PPMS data and assay.
  The 2016 overlays reuse them. [Jagličić et al. (2011)](https://doi.org/10.1103/PhysRevB.83.224427)
  [20], `JaglicicEtAl2011AlFe`: primary magnetic measurements on
  ζ and η; verify sample states and the low-temperature susceptibility
  before interpreting magnetic terms. The quoted moments and
  Curie–Weiss temperature are interpretations of that earlier work.
- Burkhardt et al. [5] (`BurkhardtGrinEllnerPeters1994AlFe`) and
  Schubert et al. [28] (`SchubertEtAl1953AlFeStructure`) supply the
  earlier structural inputs. Grin et al. [16] (`GrinEtAl1994AlFe`)
  supply θ indexing; the publisher record gives Fe₄Al₁₃ and includes
  K. Peters, where the paper's citation prints Fe₂Al₁₃ and omits Peters.
  Mihalkovič & Widom [24]
  (`MihalkovicWidom2012AlFe`) supply calculated η/ζ comparisons.
  Table 1 and Figs. 2–4 of the 2016 source are calculations
  for its own nonmagnetic monoclinic approximant, not refinements or
  measurements of the ordered specimens.
- Della Gatta et al. [12] (`DellaGattaEtAl2006DSCStandards`) describe
  the calibration method; Dinsdale [8] (`Dinsdale1991`) supplies
  the pure-element functions. Jacobs & Schmid-Fetzer [19]
  (`JacobsSchmidFetzer2009AlFe`) and Sundman et al. [30]
  (`SundmanEtAl2009AlFe`) are model comparisons. Kattner–Burton [21],
  Gąsior [17], Han [18] and Li [23] are already tracked in the
  [Al–Fe checklist](future-sources/Al-Fe.md).
- [Amirkhanyan et al. (2014)](https://doi.org/10.1016/j.jallcom.2014.01.234)
  [1] and [Lechermann et al. (2005)](https://doi.org/10.1016/j.intermet.2005.02.009)
  [22] provide calculated comparisons for [Al–Fe–Si](future-sources/Al-Fe-Si.md)
  and [Al–Fe–Ni](future-sources/Al-Fe-Ni.md). There are no ternary
  observations in the supplied paper.

## Validation

Checked all 82 Cp pairs and the Table 2 entries against the PDF and
verified the JSON split, mol-atom basis, nominal endmember mapping,
and five exact-temperature pairs shared with 2017. The default loader
returns only the parent Cp record; including disabled data returned all
six original records. `espei --check-datasets datasets` passed. All 34
enabled temperature and Cp values reached libreCalphad's direct-fit
preparation unchanged. No fit was run.

For the property archive, checked every Eq. (8) entry against the PDF
and recomputed the two Voigt reductions (125.744 and 84.987 GPa, which
round to the reported values). Checked both cell records and the relaxed
cell volume against the source, and reproduced all 165 digitized values
from the five PDF vector paths. The inclusive loader returns 17 records;
the default selection still contains only the original 34 parent-η Cp
values.
