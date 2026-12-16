# Stein et al. (2010) — in-situ ε-Fe₅Al₈ diffraction

F. Stein, S. C. Vogel, M. Eumann and M. Palm, *Intermetallics* **18**,
150–156, [DOI 10.1016/j.intermet.2009.07.006](https://doi.org/10.1016/j.intermet.2009.07.006).
`SteinVogelEumannPalm2010AlFe` identifies the supplied seven-page
version of record (SHA-256 `6f5a2d9d443480fffa95a2d7f1bac22b8827be0071f12aee5ab27cbd861bd867`).
Page numbers below are printed/PDF. The phase crosswalk is FeAl (B2)
→ `BCC_B2`, FeAl₂ (ζ) → `AL2FE_AP19` and Fe₅Al₈ (ε) → `CU5ZN8_D82`.
These IDs identify phases across sources; they do not impose CEF site
fractions or replace the authors' crystallographic settings.
`X_AL = -1` and `P = -1` are loader indices in these disabled records;
neither is a physical state. `T = -1` marks unquantified temperatures.

## Specimens and thermal evidence

The starting alloy was nominal Fe–60 at.% Al, levitation-melted and
drop-cast into a copper mould. The HIPPO specimen came from the as-cast
ingot; the separate EPMA/XRD characterization used material held for
100 h at 1150 °C in Ar-backfilled quartz and quenched in iced brine.
Its [three EPMA results](../datasets/2-binary/Al-Fe/evaluated/AL-FE-QUENCHED_EPMA_X_AL-Stein2010-section-3-1.json)
are 52.9 ± 0.2 at.% Al in B2, 64.5 ± 0.2 in ζ and 60.9 ± 0.1 for
the lamellar average (5 µm beam). XRD found no retained ε. The broad
beam sampled decomposed material, not the ε composition at 1120 °C.
[Li et al.](Li2016-Al-Fe.md) also infer a 60.9 at.% Al eutectoid from
lamellae; that is a separate specimen-level inference, not a direct
high-temperature phase assay.

Stein's Fig. 1 reprints [Stein–Palm (2007)](SteinPalm2007-Al-Fe.md) [2].
Section 3.1 and Fig. 3 give the same 1095, 1197 and 1225 °C events as
the 60.0 at.% Al row (data row 50) in
[Stein–Palm Table 2](SteinPalm2007-table-2.csv). Use the existing
[eutectoid-event](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DTA_EVENT_T-SteinPalm2007-held.json),
[solidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-SteinPalm2007-table-2-solidus.json)
and [liquidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-SteinPalm2007-table-2-liquidus.json)
records. The citation, composition and exact temperatures warrant
counting them once; the raw DTA run IDs are unavailable. The DTA and
vacuum-neutron specimen histories must not be combined into a tie line.

For neutrons, the authors used a vanadium holder at <10⁻⁵ mbar
(<0.001 Pa). After an initial 100 °C measurement, they heated at
20 °C/min to 1120 °C and acquired data at 1120, 1110, 1100, 1090 and
1080 °C; the five-temperature sequence was repeated. Two type-K
thermocouples were about 3 cm above the specimen. The diffraction
[appearance bracket](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DIFFRACTION_TRANSITION_BOUND_T-Stein2010-section-3-2.json)
spans 1090–1100 °C (1363.15–1373.15 K); below it the patterns are
B2 + ζ. At 1120 °C all ζ peaks disappear and some B2 remains.
The peaks are reversible on repeated heating and cooling. This bracket
identifies a change in phase assemblage; it gives neither an exact
equilibrium arrest nor evidence of a pure ε specimen.

## Cell metrics and phase fractions

Table 1 (153/4) gives
[14 lattice lengths](../datasets/2-binary/Al-Fe/evaluated/AL-FE-LATTICE_LENGTH-Stein2010-table-1.json),
[nine triclinic angles](../datasets/2-binary/Al-Fe/evaluated/AL-FE-LATTICE_ANGLE-Stein2010-table-1.json),
[eight cell-derived atomic volumes](../datasets/2-binary/Al-Fe/evaluated/AL-FE-VOLUME_PER_ATOM-Stein2010-table-1.json)
and [six refined phase mass fractions](../datasets/2-binary/Al-Fe/evaluated/AL-FE-PHASE_MASS_FRACTION-Stein2010-table-1.json).
At 1120 °C (1393.15 K), ε has \(a=8.9757(2)\) Å and
13.906(1) Å³/atom, about 8.3744 cm³/mol atoms. The cubic conversion is
\(V_\mathrm{atom}=a^3/52\); 52 is the conventional-cell atom count.
For B2 the denominator is 2; for ζ the source used its triclinic volume
and 18 atoms. Keep the printed ζ volume basis until the occupancy and
cell convention are reconciled with the later aP19 refinement. None
of these values defines a pressure derivative, `V0` or `VA`.

The RT lengths are from Co Kα₁ XRD; the exact measurement temperature
is absent. At 100 °C the B2 length 2.9136 Å is extrapolated from RT
with the adopted linear coefficient \(18.0\times10^{-6}\) K⁻¹ from
[17–18], then used to calibrate HIPPO sample position. It and its volume
are dependent calibration evidence. GSAS uncertainties are retained as
printed; §3.2 warns that lattice systematic errors may be more than
an order of magnitude larger. The sole tabulated ε temperature does
not determine its thermal expansion. The paper supplies no new elastic
constants or calorimetric values.

Refined ε and B2 mass fractions at 1120 °C are 76.7 ± 0.4 and
23.3 ± 0.4 wt.%, respectively. The authors attribute some Al loss
to evaporation under vacuum. Combining those mass fractions with the
reported phase compositions and dividing mass by each phase's mean
molar mass per mole of atoms reproduces about 58.0 at.% Al overall.
That estimate is neither a post-run chemical assay nor the nominal
60 at.% Al starting composition.

## Epsilon refinement

The 1120 °C refinement (153–155/4–6) identifies cubic Cu₅Zn₈-type
γ₁ brass, \(I\bar{4}3m\) (No. 217), cI52, D8₂, \(Z=4\).
The authors integrated four sample orientations (30 min each) and
refined the 140° and 90° TOF banks over 0.6–5 Å, excluding the
lower-resolution 40° bank. The 67-parameter refinement reports
\(R_\mathrm{wp}=0.0091\), \(R_\mathrm{p}=0.0071\), \(R_{F^2}=0.1848\)
and \(\chi^2=0.944\). The resulting structure has four distinct
orbits; their occupancies were constrained as follows:

| Site | Cell multiplicity | Sites per Fe₅Al₈ formula | Fe / Al | Occupancy treatment |
| --- | ---: | ---: | --- | --- |
| Fe1 `8c` | 8 | 2 | 1 / 0 | Fixed |
| Al1 `8c` | 8 | 2 | 0 / 1 | Fixed |
| Fe2 `12e` | 12 | 3 | 1 / 0 | Fixed |
| Al2 `24g` | 24 | 6 | 0.05(1) / 0.95(1) | Refined with unit total occupancy |

[Table 2 occupancies](../datasets/2-binary/Al-Fe/evaluated/AL-FE-SITE_OCCUPANCY_FE-Stein2010-table-2.json)
are crystallographic site fractions. The authors used the Cu–Zn
analogue [27] to decide which occupancy to free; no alternative
site-distribution fit is reported. The [reported ε phase composition](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DIFFRACTION_ESTIMATE_X_AL-Stein2010-section-5-1.json)
of 59.4 ± 0.6 at.% Al is dependent on that refinement. The rounded
Table 2 occupancies imply \(100(8+24\times0.95)/52=59.23\) at.% Al;
retain the reported composition and uncertainty separately without
assuming an unreported covariance or exact rounding rule. The
approximate 53 at.% Al in B2 is not an in-situ assay. Keep the inferred
Fe-rich ε boundary as a conditional comparison, separate from
[Han's 1150 °C reconstructed 59.4 at.% Al endpoint](Han2016-Al-Fe.md#anneals-and-diffusion-couple).

The [12 coordinate entries](../datasets/2-binary/Al-Fe/evaluated/AL-FE-FRACTIONAL_COORDINATE-Stein2010-table-2.json)
and [seven displacement components](../datasets/2-binary/Al-Fe/evaluated/AL-FE-ATOM_DISPLACEMENT_U-Stein2010-table-2.json)
preserve Table 2 including symmetry equalities and the anisotropic
Fe terms in notes a and b. Fe1's printed equal off-diagonals 0.081 Å²
exceed its equal diagonals 0.047 Å²; this tensor is not positive
definite under the printed convention. Preserve it pending the GSAS
file or a corrected table. The [18 Table 3 distances](../datasets/2-binary/Al-Fe/evaluated/AL-FE-INTERATOMIC_DISTANCE-Stein2010-table-3.json)
are derived from the same refinement. The [11 Table 4 observed spacings](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DIFFRACTION_D_SPACING-Stein2010-table-4.json)
preserve the calculated comparison and both indexings as metadata,
including the incomplete-looking `741/54` as printed. The alternative
reduced cP10 lattice matches spacings but fails to match intensities;
its 5.1821 Å and 139.2 Å³ are derived for that rejected model.
Figures 5–7 illustrate the patterns, fit and unit cell; the full TOF
histograms, covariance and per-cycle refinements are unavailable.

The nominal Fe sites sum to five and the nominal Al sites to eight,
supporting the current `5:8` control's endmember assignment. For a
future site-resolved comparison, the data motivate allowing Fe on
`24g` separately from `12e`. They do not establish exclusive occupation
of `24g` by excess Fe, the Al-rich substitution site, or vacancy
concentrations. Compare alternatives on the same ε boundaries and
composition-specific Cp observations; a site-resolved model can also
be checked against the conditional occupancy off-objective. Independent
patterns across composition, ideally in single-phase ε, or reliable
refinements that release competing occupancies are needed to choose
among site assignments. The Hume–Rothery electron-count argument is
a hypothesis, not a measured valence or electronic contribution.

## Companion paper and source leads

[Vogel, Stein & Palm (2010)](Vogel2010-Al-Fe.md) is the follow-up
anticipated in §3.2 [23]. The full text identifies the shared HIPPO
experiment through the explicit cross-citation, specimen geometry,
calibration, scan sequence and matching phase fractions. Its additional
temperature-dependent metrics are archived alongside the Stein records.
The two 1120 °C refinements are dependent, including 8.9756(2) Å versus
8.9757(2) Å here. Exact histogram and refinement IDs remain unavailable.

The [Al–Fe checklist](future-sources/Al-Fe.md) links the historical
arrests and discarded structure assignments [1–8], expansion
calibration sources [17–18] and the aligned eutectoid orientation study
[28]. More recent [Scherf et al.](https://doi.org/10.1107/S1600576716000911)
compare the historical ζ setting with Chumak's cell. References
[9–11] are leads for [Al–Cr–Fe](future-sources/Al-Cr-Fe.md),
[Al–Fe–Mo](future-sources/Al-Fe-Mo.md) and
[Al–Fe–Ti](future-sources/Al-Fe-Ti.md), where retained rhombohedral
material must be distinguished from binary in-situ cubic ε. No primary
ternary observations are reported in Stein's binary paper.
References [12, 29–35] guide [Al–Cr](future-sources/Al-Cr.md) and
[Al–V](future-sources/Al-V.md) γ-brass comparisons; [36–38, 40]
guide [Al–Mn](future-sources/Al-Mn.md). References [25, 27] guide
[Cu–Zn](future-sources/Cu-Zn.md), with [25] also covering
[Cd–Cu](future-sources/Cd-Cu.md) and [Fe–Zn](future-sources/Fe-Zn.md).
Those systems inform hypotheses, not binary Fe–Al occupancies.

All 12 records (97 numeric entries) are disabled archives: structural
quantities, dependent estimates, quenched assays or a diffraction
bracket. The PDF transcriptions, units, source links and DTA crosswalk
were checked. All records load with `include_disabled=True` and none
loads by default; `espei --check-datasets datasets` passed. No new
equilibrium, thermochemistry or independent DTA rows are enabled.
