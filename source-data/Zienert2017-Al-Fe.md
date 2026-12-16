# Zienert, Leineweber & Fabrichnaya (2017) — Al–Fe heat capacities

T. Zienert, A. Leineweber and O. Fabrichnaya, “Heat capacity of Fe-Al
intermetallics: B2-FeAl, FeAl₂, Fe₂Al₅ and Fe₄Al₁₃,” *Journal of
Alloys and Compounds* **725**, 848–859,
[DOI](https://doi.org/10.1016/j.jallcom.2017.07.199).
BibTeX: `ZienertLeineweberFabrichnaya2017AlFe`.
The supplied, paginated version of record has SHA-256
`903fe03c4f0907aae1c725b44771618ed9110ac0c2517e7c7ddd90203859f3bf`.
Page locators below are printed/PDF page numbers.

## Measurement and transcription

[Tables A.2–A.7](Zienert2017-tables-A2-A7.csv) preserve all 309 printed
temperature/Cp pairs, their precision, and the original six column
pairs, including trailing blanks. Read each column pair down before
moving right to obtain the temperature order used in the JSON.
The values are point-temperature DSC averages of at least four runs
(§2.2, 849/2), in J/(mol atoms·K). No formula-unit conversion,
interpolation, shifts, or extra rows were applied. In particular, the
115 K and 1670 K entries are retained despite the approximate
120–1620 K measurement window in the methods. The stated 0.1% error
applies to linear interpolation of omitted tabular values, and the
3–5% estimate through 1400 K is general (§3.2, 852/5). Neither
specifies row uncertainties or weights.

The low-temperature DSC used Ar or He; the high-temperature DSC used
Ar. 101325 Pa is a nominal comparison condition; total pressure was
not reported. Bcc samples were arc-melted, annealed at 1273 K for seven
days and furnace-cooled; the Al-rich compounds were levitation-melted and
cast in a cold copper mould. The high-temperature DSC procedure included
a 2 h hold at 1273 K before measuring Cp on heating at 5 or 10 K/min.
Thin surface oxide was found on all specimens, and no bulk oxides were
seen after polishing. The authors assume negligible oxidation
contribution. Figures A.8 and A.9 show individual traces and averages
without a run-by-row numerical table. The plotted means and other
overlays are not additional measurements.

## Dataset disposition

Compositions below are bulk specimen labels, not phase assays or
sublattice occupancies. In the held bulk-specimen records, `X_AL` is
the reported nominal at.% Al divided by 100, and `CPM_SPECIMEN` has no
single-phase solver configuration.

| Table (page) | Specimen Al (at.%) | Printed T range (K) | Rows | Dataset |
|---|---:|---:|---:|---|
| A.2 (855/8) | 35.0 | 120–1670 | 63 | [Held bcc](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SPECIMEN-Zienert2017-A2-BCC35-held.json) |
| A.3 (855/8) | 40.0 | 115–1620 | 67 | [Held bcc](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SPECIMEN-Zienert2017-A3-BCC40-held.json) |
| A.4 (856/9) | 45.0 | 665–1470 | 36 | [Held bcc](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SPECIMEN-Zienert2017-A4-BCC45-held.json) |
| A.5 (857/10) | 67.1 | 120–1410 | 69 | [Held ζ-rich specimen](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SPECIMEN-Zienert2017-A5-zeta-held.json) |
| A.6 (857/10) | 71.7 | 645–1070 | 8 | [Held HT-η overlap](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL5FE2_OC24/AL-FE-CPM-AL5FE2_OC24-Zienert2017-A6-overlap-held.json) |
| A.6 (857/10) | 71.7 | 1080–1390 | 15 | [Enabled HT-η extension](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL5FE2_OC24/AL-FE-CPM-AL5FE2_OC24-Zienert2017-A6-extension.json) |
| A.7 (857/10) | 74.5 | 120–1390 | 51 | [Held θ-rich specimen](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SPECIMEN-Zienert2017-A7-theta-held.json) |

### Bcc ordering

Retain the 166 bulk Cp averages for a future comparison at the reported
compositions with a coupled `BCC_A2`/`BCC_B2`/`BCC_D03` model. The
appendix labels these specimens B2, but A.2–A.3 span the B2/A2 anomaly;
the low-temperature state is not fully resolved, especially at 35.0 at.%
Al. Compare the two branches with a model that allows chemical order to
relax at fixed bulk composition. Do not infer a site configuration,
magnetic contribution, or presence of D0₃ from the table headings.
The table points bracketing the low/high scan gaps are 300 and 690 K
(A.2) and 440 and 675 K (A.3). Keep separate the branches before and
after the Cp maxima (1453/1470 K and 1552/1560 K bracket the breaks in
Fig. A.8). For A.4 the authors note distorted Cp around 900–1100 K due
to exotherms and do not establish a B2/A2 transition temperature.

The [held DSC record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DSC_EVENT_T-Zienert2017-figs-2-3-held.json)
stores six signal temperatures and their row-aligned nominal
compositions in `source` (`conditions.X_AL = [-1]` is a loader index).
In Fig. 2 (850/3) the B2→A2 heating
signals are 1456 and 1555 K at 35 and 40 at.% Al; the tabulated Cp
maxima are 54.73 at 1453 K and 86.27 J/(mol atoms·K) at 1552 K. Use the
respective signal definitions and account for their shared specimens.
Fig. 3 (851/4) shows weak heating exotherms at 556 K (35 at.% Al), 519 K
(40 at.% Al), and 837 and 1028 K (45 at.% Al). The authors discuss
possible carbide or metastable B2/D0₃ effects for the first two
(D0₃ only plausible for the 35 at.% specimen in their interpretation)
and defect relaxation for the latter two. They found no distinct
endotherm confirming the proposed B2 subfields. The signals do not
supply measured equilibrium phase compositions.

### Al-rich compounds

- **ζ (`AL2FE_AP19`):** Fig. 5(a) and §3.3 (853/6, 852/5) report
  9.6 vol.% η after calorimetry, from grey-value analysis. The paper
  reports this as 13.3 at.% of the atoms. The printed density and
  molar mass pairs — (4.41 g/cm³, 36.72 g/mol atoms) for ζ and
  (4.21 g/cm³, 34.58 g/mol atoms) for η — give 9.72% by the conversion
  below. The authors estimated and accounted for an η contribution to
  their fit; Table A.5 reports measured bulk Cp. No separate corrected
  observations or scan-resolved phase fractions are provided.
- **θ (`AL13FE4_MC102`):** Fig. 5(c) shows 1.7 vol.% η after annealing at
  918 K (1.8 atomic % reported; the same conversion gives 1.81%).
  Combining that fraction with the literature compositions used in the
  density/mass calculation (76.4 at.% Al for θ, 73.68 at.% for η) gives
  about 76.35 at.% Al overall, versus the 74.5 at.% Al specimen label.
  The literature values are not local assays of this sample. Neither
  the EBSD fractions nor those compositions establish the phase
  fractions during the Cp measurements. Reconcile the bulk label,
  phase assays and annealing history before assigning a θ Cp correction.
- **η (`AL5FE2_OC24`):** Fig. 5(b) and §3.3 report a single-phase
  specimen. Table A.6 is labeled HT-η and starts at 645 K, above the
  ordering anomaly discussed in the two Zienert studies. Sections 3.3–3.4
  link the specimen and measurements through 1073 K to the
  [2016 η paper](Zienert2016-Al-Fe.md#crosswalk-to-2017-table-a6).
  The nominal composition and preparation match S3, one of the specimens
  in the 2016 pooled series. The five exact-temperature pairs differ in
  Cp, and the full papers do not identify which scans were reused or
  re-averaged. The eight overlapping-temperature values remain held.
  The 15 extension points are eligible in the mol-atom basis for direct
  parent-η Cp review at the nominal `AL:FE` endmember with site ratios
  `[5, 2]` (71.43 at.% Al). The specimen label is 71.7 at.% Al.
  The extension is additional temperature coverage on shared
  specimen lineage. Fig. A.9(b) also plots low-temperature data not
  tabulated in A.6. The 2016 original now provides tabulated continuous
  DSC averages of ordered η; match the specimen, DSC method, and order
  state before extracting further points from the 2017 figure.

For the specimen check, the atomic fraction of atoms in η,
\(f_\eta\), follows from the volume fraction \(v_\eta\) and the two
phases' atomic molar densities:

$$
f_\eta = \frac{v_\eta\,\rho_\eta/M_\eta}
{v_\eta\,\rho_\eta/M_\eta + (1-v_\eta)\,\rho_{\rm matrix}/M_{\rm matrix}},
\qquad
x_{\rm Al,bulk} = f_\eta x_{\rm Al,\eta} + (1-f_\eta)x_{\rm Al,matrix}.
$$

Here \(\rho_i\) is in g/cm³, \(M_i\) in g/mol atoms, and \(x_{\rm Al,i}\)
is elemental Al atomic fraction. The θ density and molar mass are 3.85
g/cm³ and 33.79 g/mol atoms. These checks use the printed inputs without
changing the original fractions or Cp. An actual mixture comparison
would need phase compositions and fractions appropriate to the scans;
post-treatment microscopy does not establish them.

## Derived quantities and citation lineage

Table 1 and Figs. 6–7 use Debye, Maier–Kelley and high-temperature
vacancy fits to the calorimetry, plus an elemental Neumann–Kopp
comparison from `Dinsdale1991` [13]. The Debye temperatures, integrated
entropies, vacancy formation enthalpies, asymptotic fit errors and
predicted vacancy fractions are dependent quantities. No model curves
or parameters are used as observations here. The high-temperature
upturn is measured; attribution to vacancies needs independent
evidence, such as paired diffraction and bulk expansion.

- [3–4, 8–11] Kattner–Burton, Sundman et al., [Li et al.](Li2016-Al-Fe.md),
  [Han et al.](Han2016-Al-Fe.md), Jacobs–Schmid-Fetzer and
  [Gąsior et al.](Gasior2012-Al-Fe.md) supply phase-diagram, model and
  formation context. The compound melting temperatures used to compute
  vacancy fractions come from Li [8]. The matching B2/A2 signals quoted
  from [Stein–Palm](SteinPalm2007-Al-Fe.md) [21] are literature values,
  distinct from the new DSC signals.
- [5–7, 12, 33–35] The 2016 η study, Okamoto et al., Balanetskyy et al.
  and Chi et al. inform ordering, structure and low-temperature Cp.
  Chumak, Burkhardt and Grin supply the room-temperature structure
  references for converting the microscopy fractions; their
  compositions are not assays of the Cp specimens.
- [14–20, 22, 27–28, 32] The [Al–Fe checklist](future-sources/Al-Fe.md)
  tracks the proposed B2 subfields, Inden–Pepperhoff's composition-
  specific adiabatic Cp (35.5 and 45.0 at.% Al), Reddy–Deevi's
  40 at.% Al measurements, and the separate point-defect and magnetic
  model leads (`IndenPepperhoff1990AlFe` and `ReddyDeevi2000AlFe` for
  the Cp overlays). Wolff et al. [20] and Kerl et al. [28] also cover
  [Fe–Si](future-sources/Fe-Si.md). The
  [Kraftmakher review](Kraftmakher1998-vacancies.md) [22] and the
  [tungsten study](future-sources/W.md) [26] are sources of the vacancy
  interpretation, with no vacancy measurement on these specimens.
- [1–2, 36] Taylor’s survey and the τ₄ DFT study inform
  [Al–Fe–Si](future-sources/Al-Fe-Si.md). Ref. [2] prints “A365,”
  but the cited title and page range resolve to **A356**; follow up in
  [Al–Fe–Mg–Si](future-sources/Al-Fe-Mg-Si.md). The 2017 article
  supplies no new thermochemical measurements outside Al–Fe.
- [23–25, 29–31] The Della Gatta et al. standard
  (`DellaGattaEtAl2006DSCStandards`), Maier–Kelley and Debye are method
  sources. Moriya–Navrotsky and Beneš et al. are high-temperature
  calorimetry precedents with primary leads under [O–Zr](future-sources/O-Zr.md)
  and [O–P–Pu](future-sources/O-P-Pu.md).
  [Jacob–Schlesinger](https://scholarsmine.mst.edu/matsci_eng_facwork/1221)
  is a DSC accuracy guide; the cited page range still needs the original.

[Rank et al. (2018)](Rank2018-Al-Fe.md) report separately prepared
specimens; their Table 6 is independent calorimetry and their overlays
reuse Zienert. Compare ζ and θ with the full specimen caveats, and
separate the corresponding η temperatures and ordering windows before
using whole-source holdouts. The 2018 assessment (`ZienertFabrichnaya2018AlFe`)
draws on this calorimetry and cannot independently validate a fit to it.

## Validation

Checked each printed pair against the rendered appendix and the JSON
against the transcription. The default loader selects one 15-row
`CPM` record; inclusive loading recovers the other 294 Cp rows and six
DSC signal temperatures. `espei --check-datasets datasets` passed. The
libreCalphad direct-fit preparation returned the 15 enabled
temperature/Cp pairs exactly, with no synthetic rows. No fit,
ESPEI parameter selection, or thermodynamic model evaluation was run.
