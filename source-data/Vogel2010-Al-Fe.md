# Vogel, Stein & Palm (2010) — ε diffraction temperature series

S. C. Vogel, F. Stein and M. Palm, *Applied Physics A* **99**,
607–611, [DOI 10.1007/s00339-010-5619-y](https://doi.org/10.1007/s00339-010-5619-y).
`VogelSteinPalm2010AlFe` identifies the supplied five-page version of
record, checked against Springer (online 1 April 2010). SHA-256:
`6c38b43a5fc4858d4e3b4c6607ede79294840b863132338e5a60e153ddf3b6d0`.
Page numbers below are printed/PDF. The source phase labels FeAl (B2),
FeAl₂ (ζ) and ε-Fe₅Al₈ map to `BCC_B2`, `AL2FE_AP19` and `CU5ZN8_D82`,
respectively. These IDs do not change the source cell settings or imply
an endmember configuration. `P = -1` and `X_AL = [-1]` index the
disabled records; they are not physical conditions.

## Shared HIPPO experiment

Section 1 explicitly sends the detailed structure determination to
[Stein et al. (2010)](Stein2010-Al-Fe.md) [8], whose §3.2 directs readers
to Vogel for the temperature dependence. Both describe a nominal
Fe–60 at.% Al levitation-melted ingot, cast into a 22 mm copper mould,
with a 7 mm high by 9 mm diameter as-cast cylinder for neutrons. Both
use the same 26 HIPPO panels, four orientations (0°, 45°, 67.5°, 90°),
and the 140° and 90° banks over 0.6–5 Å for GSAS refinements. The same
2.9136 Å B2 calibration at 100 °C fixes the time-of-flight scale for
both banks; Vogel specifies that the reference XRD was at 25 °C and
uses the adopted \(18.0\times10^{-6}\) K⁻¹ linear expansion.

Vogel's Fig. 1b shows both short (15 min/orientation) and long
(30 min/orientation) series at 1080, 1090, 1100, 1110 and 1120 °C, plus
the ∼30 min/orientation 100 °C run. The reported high-temperature
refinements use the long scans. Stein describes a repeated
descending sequence at the same five temperatures and specifies
30 min/orientation. Phase fractions at the three overlapping Table 1
temperatures match exactly, and the volume bases and values agree at
the reported precision (see the crosswalk below). Together these
identify a shared experiment for assessment purposes. Neither paper
gives a specimen/exposure ID or an original GSAS project, so exact
histogram reuse and refinement lineage remain unverified. Preserve
the vacuum bounds as printed: Vogel <10⁻⁵ Torr (about 0.00133 Pa),
Stein <10⁻⁵ mbar (<0.001 Pa).

Reuse the existing
[1090–1100 °C diffraction bracket](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DIFFRACTION_TRANSITION_BOUND_T-Stein2010-section-3-2.json).
Vogel observes B2 + ζ at 1090 °C and B2 + ε at 1100 °C; this is
phase detection, not a composition endpoint or an equilibrium
arrest. Fig. 1a reproduces [Stein–Palm (2007)](SteinPalm2007-Al-Fe.md)
[7]; the quoted 1095 °C eutectoid agrees with the existing DTA source,
and 1231 °C is the diagram's upper reaction, not the neutron specimen's
melting point. The 1102 °C value comes from [Kattner–Burton](KattnerBurton1993-Al-Fe.md)
[16]. No new DTA, EPMA, or `ZPF` observation is transcribed here.
Figs. 1b and 2 illustrate the shared patterns and refinements; the
vertically offset normalized traces and overlapping measured/fitted
marks do not supply the original count data, uncertainties by bin,
detector-bank data files, or refinement covariance.

## Cell volumes, phase fractions and expansion

[Table 1 volumes](../datasets/2-binary/Al-Fe/volume/AL-FE-CELL_VOLUME_A3-Vogel2010-table-1.json)
are 12 printed values in Å³ per conventional cell (609/3). Keep the
source counts of 2 atoms for B2, 52 for cubic ε, and 18 for the
historical ζ model used by Corby–Black [14]. Vogel reports 21 modeled
positions for ζ, including three shared Al/Fe sites; the phase ID
`AL2FE_AP19` does not replace the source's 18-atom normalization.
Fig. 3a replots the cubic lengths and 3b replots the derived atomic
volumes; use the table, with \(a=\sqrt[3]{V_\mathrm{cell}}\) for the
cubic cells and \(V_\mathrm{atom}=V_\mathrm{cell}/n\) on each stated
basis. The abstract and §5 give the alternate
[ε lattice length](../datasets/2-binary/Al-Fe/evaluated/AL-FE-LATTICE_LENGTH-Vogel2010-epsilon-1120C.json)
8.9756(2) Å at 1120 °C, consistent with 723.09(5) Å³ and
13.90558 Å³/atom. Stein reports 8.9757(2) Å and 13.906(1) Å³/atom.
Keep both reported versions; neither the length/volume pair nor the
between-paper difference supplies an independent observation.

The cell and weight results at 1090, 1100 and 1110 °C supplement
Stein's Table 1. For the three overlapping temperatures, reuse the
[Stein mass fractions](../datasets/2-binary/Al-Fe/evaluated/AL-FE-PHASE_MASS_FRACTION-Stein2010-table-1.json)
and compare the different printed forms below. Parenthetical digits
are as printed; blanks in Vogel's partner uncertainties are not zero.

| °C | Phases in order | Vogel wt.% | Stein wt.% | Vogel cell volumes divided by source atom count (Å³/atom) | Stein printed Å³/atom |
| ---: | --- | --- | --- | --- | --- |
| 100 | B2, ζ | 41.7(2), 58.3 | 41.7(2), 58.3(2) | 12.367, 14.58222 | 12.367, 14.582(1) |
| 1080 | B2, ζ | 49.6(3), 50.4 | 49.6(3), 50.4(3) | 13.074, 15.345 | 13.074(1), 15.345(1) |
| 1120 | B2, ε | 23.3(4), 76.7 | 23.3(4), 76.7(4) | 13.1245, 13.90558 | 13.124(1), 13.906(1) |

The six [additional mass fractions](../datasets/2-binary/Al-Fe/evaluated/AL-FE-PHASE_MASS_FRACTION-Vogel2010-table-1.json)
divide the printed wt.% by 100. Phase scale factors were tied across
the two banks, and each pair sums to one. The authors flag the 1110 °C
pair (39.3% B2 and 60.7% ε) and the displacement results there as
outliers that persist across refinement strategies. Retain them as
reported. The specimen loses Al under vacuum according to Stein; there
are no same-temperature phase assays in Vogel to separate composition
changes from true thermal expansion.

Section 4 (610/4) reports the dependent
[linear expansion coefficients](../datasets/2-binary/Al-Fe/volume/AL-FE-LINEAR_EXPANSION_COEFFICIENT-Vogel2010-section-4.json)
**31(2) × 10⁻⁶ K⁻¹ for B2 and 20(2) × 10⁻⁶ K⁻¹ for ε**,
referenced to 1100 °C (1373.15 K). The available lattice points span
1080–1120 °C for B2 and 1100–1120 °C for ε. This is the reported
lattice expansion (slope of \(a\) divided by the reference length),
from the same refinements, distinct from the adopted low-temperature
B2 calibration. Neither slope establishes a fixed-composition
volumetric expansivity or a pressure-dependent `V0`/`VA` model.
Porter–Maziasz [12] and Reddy–Deevi [13] are cited for B2 comparisons
near 24.3 × 10⁻⁶ K⁻¹ on other alloys; source ranges and assay
conventions need to be verified in those papers. No calorimetry or
elastic measurements are reported.

## Coordinates and displacements

[Table 2](../datasets/2-binary/Al-Fe/evaluated/AL-FE-FRACTIONAL_COORDINATE-Vogel2010-table-2.json)
(610/4) gives five ε coordinate parameters at each of 1100, 1110
and 1120 °C. Values and uncertainties divide by 10,000. Keep the
printed parameters without repeating symmetry-implied coordinates.
At 1120 °C, the five coordinates differ from
[Stein's Table 2](Stein2010-Al-Fe.md#epsilon-refinement); notably
Al2 `24g` has \(x=0.3140(5), z=0.0140(6)\) here and
\(x=0.3121(5), z=0.0156(6)\) in Stein. Shared inputs and differing
refinements preclude combining the formal errors as independent.

[Figure 4](../datasets/2-binary/Al-Fe/evaluated/AL-FE-ATOM_DISPLACEMENT_U-Vogel2010-fig4.json)
gives 33 digitized displacement parameters in Å², with plotted
error-bar half-widths. The 100 °C B2-Al and ζ-Al are tied in the
refinement description and have coincident error bars; the vector
marker centers differ by 0.002 SVG units. Keep both plotted symbols
but treat them as one constrained input at that temperature. The
higher-temperature plotted Al values differ; the paper does not fully
specify how constraints changed across those runs. Fig. 4b includes
diagonal Fe values only, and cannot resolve Stein's Fe1 off-diagonal
tensor issue. The large Fe displacements, diffuse scattering and
refinement sensitivity preclude interpreting these values as a
vibrational model or fixed site occupancies.

The [raw Fig. 4 coordinates](Vogel2010-fig4-vector.csv) use
`pdftocairo -f 4 -l 4 -svg input.pdf page4.svg` (untransformed SVG
path coordinates, increasing upward). Match legend colors/symbols
in each panel; read marker centers and centers of the top and
bottom caps of their error bars. The x ticks are categorical: the
six temperature labels in panel a and the three in panel b, in
left-to-right order. Both panels use linear y with
\(y_0=602.930048\) at 0 and \(y_1=735.106236\) at 0.12 Å². The scale
is \(s=0.12/(y_1-y_0)\), giving \(U=s(y-y_0)\) and bar half-width
\(s(y_\mathrm{high}-y_\mathrm{low})/2\). No curve sampling or
interpolation is used. The stored decimal places permit reproduction
of the digitization; they do not increase the reported precision or
establish the error bars' confidence level.

Vogel describes attempted ε occupancy refinements converging near full
occupation of a site by one element or to unphysical totals. The paper
does not tabulate the tested site constraints, fitted occupancies or
errors. This is evidence of refinement limitations, not a quantitative
zero-mixing result or an independent check of Stein's **5 ± 1% Fe on
`24g`** with the three competing occupancies fixed. The shared
experiment identifies cubic γ-brass ε and adds its temperature series;
single-phase patterns across ε composition, or better constrained
alternative refinements with competing sites freed, are still needed.

## Source leads and disposition

The [Al–Fe checklist](future-sources/Al-Fe.md) tracks the original
reports: Gwyer [1] (`Gwyer1908AlBinaryAlloys`), Osawa [2] (1933
volume/pages identified, original title and text still unverified),
Taylor–Jones [3] (`TaylorJones1958AlFe`), Porter–Maziasz [12]
(`PorterMaziasz1993AluminideExpansion`, cited as “Mazias” in §4),
Reddy–Deevi [13] (`ReddyDeevi2000AlFe`), and Corby–Black [14]
(`CorbyBlack1973AlFe`). The retained rhombohedral comparators are
listed under [Al–Cr–Fe](future-sources/Al-Cr-Fe.md) [4],
[Al–Fe–Ti](future-sources/Al-Fe-Ti.md) [5] and
[Al–Fe–Mo](future-sources/Al-Fe-Mo.md) [6]. Gourdon et al. [17]
(`GourdonEtAl2007CuZnGammaBrass`) is the γ-brass analogue already
tracked under [Cu–Zn](future-sources/Cu-Zn.md). The HIPPO and GSAS
method references [9–11, 15] (`WenkLutterottiVogel2003HIPPO`,
`VogelEtAl2004HIPPO`, `MatthiesEtAl2005HIPPO`, `LarsonVonDreele2004GSAS`)
guide reconstruction if the original histograms and project files
become available. None supplies additional Al–Fe observations here.

All six records (69 numeric entries) are disabled archival evidence:
cell metrics, phase fractions, dependent expansion, coordinates and
displacement parameters. The transcriptions, unit conversions, Fig. 4
vector extraction and shared phase fractions were verified. All six
records load with `include_disabled=True`, none loads by default, and
`espei --check-datasets datasets` passed.
