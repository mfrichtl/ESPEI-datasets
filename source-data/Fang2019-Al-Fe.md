# Fang et al. (2019): θ-Al₁₃Fe₄ defects, structure and magnetism

C. M. Fang, A. Dinsdale, Z. P. Que and Z. Fan, “Intrinsic defects in and
electronic properties of θ-Al₁₃Fe₄: an ab initio DFT study,” *J. Phys. Mater.*
**2**, 015004, published 11 January 2019. [Version of record](https://doi.org/10.1088/2515-7639/aaf5d7),
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), `FangEtAl2019AlFe`.
The supplied 11-page publisher PDF has a cover, so printed page \(n\) is
PDF page \(n+1\). SHA-256:
`60400ddbd31aa37a9bc33a9a2c8e5ad6eccd111e8c1d984ccc2213ed18f01dc4`.

## Source records

All 29 `*Fang2019-held.json` records are disabled: 24 under
[Al–Fe](../datasets/2-binary/Al-Fe/evaluated/), two under
[Al](../datasets/1-unary/Al/evaluated/) and three under
[Fe](../datasets/1-unary/Fe/evaluated/). This paper contributes static
calculations, dependent estimates and literature quotations. It has no
new experimental Cp, formation calorimetry, solvus, elastic modulus or
thermal expansion data. No selected fitting workflow uses the static
electronic energies or resolves the reported crystallographic sites.
`T=0` for static DFT; `T=-1` or `P=-1` are indexing sentinels only where
no single temperature or pressure is established. For secondary θ
quotations, the nominal \(X_\mathrm{Fe}=24/102\) indexes the records
without assigning a measured composition to any cited specimen.

| Evidence (printed pages) | Raw transcription and treatment |
| --- | --- |
| Table 1 (p. 3), stoichiometric θ | [Table 1](Fang2019-table-1.csv): original PBE lattice and formation energy separate from the cited experiments, assessments and atomistic calculations. Blanks in the source are left blank, including the EAM monoclinic angle and the PBEsol citation. |
| §3.2 (pp. 4–6), 7 named configurations | [Defect energies](Fang2019-defect-energies.csv): exact counts of Fe on Al9, Al7 and Al5 and energies relative to perfect θ and elemental reservoirs. The Al7+Al5 arrangement is reported as ferrimagnetic (FRM) for Case I; Fig. 2(b) calls the red series “AFR.” Both labels are retained in context. |
| Table 2 (p. 6) | [Table 2](Fang2019-table-2.csv): 11 local Fe moments (radius 1.01 Å), eight Fe–Fe distances and three whole-cell moments. The tabulated local spheres are a subset and need not sum to the cell moments. `Fe_23 (Fe)` is retained as printed, without inferring the missing orbit number. |
| Figs. 2 and 5 (pp. 5, 8) | [Marker readouts](Fang2019-figure-markers.csv): 40 energy, 23 moment and 31 lattice/volume values in JSON after preferring printed values. The CSV also retains replot/overlap positions; see the calibration below. |
| §§3.1, 3.3–4.1 (pp. 3–4, 6–9) | Element lattice controls, DFT+U moment range, an Al9 spin-polarization energy, Fermi-level projected DOS values, the Fe10 local moment, and the authors’ configurational and magnetic estimates. These estimates are dependent on assumed multiplicities and, for magnetism, Table 2 and the BCC Fe scaling reference. |

The structure is monoclinic \(C2/m\) with 78 Al and 24 Fe sites per
conventional cell. The calculations use fully relaxed spin-polarized
PAW/PBE-GGA in VASP, with 550/700 eV plane/augmentation cutoffs and a
\(4\times8\times6\) k mesh. The reported convergence test (\(<1\)
meV/atom) is not a defect-energy uncertainty. No zero-point or
finite-temperature vibrational correction is reported. DFT+U
(\(U=2.91\) eV) predicts larger moments for stoichiometric θ and is held
separately from the nonmagnetic PBE ground state.

### Energy and volume bases

With \(E_{m,n}\) the static energy in eV of one relaxed conventional θ
cell containing \(m\) Al and \(n\) Fe atoms, and \(e_\mathrm{Al}\) and
\(e_\mathrm{Fe}\) the calculated energies in eV/atom of fcc Al and bcc
Fe, Eq. (1) gives

$$
\Delta E_\mathrm{f}^\mathrm{perfect}
= \frac{E_{78,24} - 78 e_\mathrm{Al} - 24 e_\mathrm{Fe}}{102}.
$$

The result is −0.330 eV/atom (about −31.84 kJ/mol atoms). This is a
static electronic energy on a different reference/temperature basis
from the [Lafaye (2022) DSC runs](Lafaye2022-Al-Fe-TM.md#formation-calorimetry).
The [Lafaye DFT calculations](Lafaye2023-Al-Fe-Mn.md) are a separate
calculation series with different settings. For Eq. (2), \(k>0\)
denotes net Fe-for-Al substitutions, and \(k<0\) the reverse. For
Eqs. (3–4), \(i,j\) are nonnegative counts of Al and Fe atoms removed or
added, respectively:

$$
\begin{aligned}
\Delta E_\mathrm{sub}(k) &= E_{78-k,24+k} - E_{78,24} + k e_\mathrm{Al} - k e_\mathrm{Fe},\\
\Delta E_\mathrm{vac}(i,j) &= E_{78-i,24-j} - E_{78,24} + i e_\mathrm{Al} + j e_\mathrm{Fe},\\
\Delta E_\mathrm{int}(i,j) &= E_{78+i,24+j} - E_{78,24} - i e_\mathrm{Al} - j e_\mathrm{Fe}.
\end{aligned}
$$

These differences are in eV/cell. To derive an absolute elemental
formation energy, first add \(102\Delta E_\mathrm{f}^\mathrm{perfect}\)
and then divide by the *defective* cell's atom count. A single Fe-for-Al
substitution costs 0.156, 0.181 or 0.188 eV/cell on Al9, Al7 or Al5
respectively. The stated vacancy costs (>1 eV/cell) and interstitial costs
(>2 eV/cell for the trials on nominally empty sites such as 2a/2b) are
inequalities; no exact interstitial values or sites by species are given.
For two substitutions, the text identifies the two-Al5 and two-Al7
arrangements as especially stable, without exact energies. It identifies
the lowest-energy four-substitution arrangement as two Al7 plus two Al5;
two Al7 plus one each of Al5 and Al9 is also FRM, while two Al7 plus two
Al9 is FM at higher energy. There is no unique plot-to-configuration
assignment for those groups.

For the perfect cell the volume is derived from the four Table 1 metrics:

$$
V_\mathrm{cell}=abc\sin\beta,\qquad
V_\mathrm{m}=\frac{N_\mathrm{A}\,10^{-30}\,V_\mathrm{cell}}{102}.
$$

Here the lengths are in Å, the angle is converted from degrees for the
sine, and the results are 1464.94 Å³/cell and about \(8.65\times10^{-6}\)
m³/mol atoms. In the historical comparison with Black, §1 quotes
\(b=8.0831\) Å while Table 1 rounds it to 8.083 Å. The factor
\(10^{-30}\) converts Å³ to m³ and \(N_\mathrm{A}\)
is the Avogadro constant in mol⁻¹. Fig. 5's composition dependence is at
static relaxed conditions; it gives neither a pressure derivative nor a
thermal expansion coefficient. The plotted points are not labeled with
configuration IDs, so matching two points across panels by composition
or rank would invent a configuration. No β values are plotted for the
defective cells.

### Figure calibration and coverage

Use `pdfimages -j` on the cited snapshot to extract the native
680×1060 Fig. 2 and 680×679 Fig. 5 rasters. Pixel coordinates in the CSV
use the top left of the extracted image as the origin. Read visible
marker centers on linear axes, without interpolating the dotted guides.
The horizontal anchors are `(94, 0.20)` and `(658, 0.36)` for Fig. 2 and
`(111.5, 0.23)` and `(657.5, 0.29)` for Fig. 5. Fig. 2's horizontal
label says `at.%`, but the stoichiometric marker is at \(24/102\), so the
tick values are fractions. The archive identifies the integer cell
composition from the marker column and legend (e.g. \(24/101\) after
one Al vacancy, \(23/101\) after one Fe vacancy, \(25/102\) after one
Fe-for-Al). The vertical anchors are:

| Panel | First (pixel, value) | Second (pixel, value) |
| --- | --- | --- |
| 2(a), eV/cell | (433.5, 0) | (10.5, 4) |
| 2(b), μB/cell | (982, 0) | (560, 45) |
| 5(a), Å | (91, 15.44) | (32, 15.48) |
| 5(b), Å | (279.5, 7.96) | (164, 8.04) |
| 5(c), Å | (411, 12.36) | (333.5, 12.44) |
| 5(d), Å³/cell | (586, 1450) | (470, 1465) |

The plotted marker strokes are several pixels wide; the rounding of the
digitized values is for storage and does not establish error bars.
Where overlapping symbols have no distinct centers, no separate
configuration is inferred. The perfect reference in Fig. 2 is defined
by the equations and nonmagnetic state. Fig. 5’s perfect-cell markers
and Fig. 2(b)’s single-defect moments reuse the printed values. The
0.156–0.188 eV cluster, near-minimum three-defect markers and five-defect
minimum use the exact text readings where identifiable. Figs. 2(a/b)
are dependent on the same DFT runs; unlabeled markers at the same
composition cannot be paired. Figs. 1 and 3 are structure/spin-density
illustrations (Fig. 3 is an isosurface at 0.007 e/Å³). Fig. 4's
energy-resolved curves are not tabulated and the grayscale traces use
panel-dependent scales. The archive retains the text's five projected
Fermi-level values without reconstructing a numerical DOS for
integration or an electronic Cp coefficient.

## Model-selection relevance

Fang’s site-resolved candidate is `(AL)68(FE)24(AL,FE)4(AL,FE)2(AL,FE)4`
in the order Al9, Al7, Al5 for the last three sites. The authors also
propose pooling them to `(AL)68(FE)24(AL,FE)10`. Both retain the
Al₁₃Fe₄ stoichiometric endpoint and extend toward Fe-rich compositions
by substitution; neither represents an Al-rich extension. All-Fe
occupation of the pool is a formal limit (34/102), not a measured
boundary. The sites with one substituted Fe are dilute configurations,
not fully occupied CEF endmembers. The paired magnetic arrangements
show why an isolated-defect penalty should not simply be multiplied by
the site count to assign an endmember energy.

Before preferring a defect model over the 13:4 `AL13FE4_MC102` control,
compare a pooled antisite candidate and a vacancy-bearing candidate
against measured binary solvi and composition-resolved diffraction.
Keep the three distinct sites as a sensitivity case until there is
evidence to distinguish their occupations. No finite-temperature
magnetic transition temperature for θ was calculated or measured in
this paper. The authors’ Fe-scaled enthalpy estimates do not justify
assigning the BCC Fe Curie point to θ or adding a magnetic heat-capacity
term to the stoichiometric Cp fit.

## Citation and overlap audit

| Fang refs. | Role and follow-up |
| --- | --- |
| [1–4, 9–14, 24, 39] | Structural and electronic sources: `Black1955FeAl3II`, `GrinEtAl1994AlFe`, `GilleBauer2008AlCoFe` (crystal growth), `CabreraTrujilloEtAl1993AlFe` (publisher indexes 1993 vs 1992 printed), `Black1955FeAl3I`, `HuddTaylor1962AlCo`, `YansonEtAl1995AlFeTi`, Bachmetew's vol. 88 paper, `PopcevicEtAl2010AlFeNi`, unpublished Que, `GrigerEtAl1986AlFe` and `AlbedahEtAl2015AlFe`. Table 1 cites Biltz [36] and Kubaschewski–Dench [37] for two XRD rows alongside other sources; verify the original assignments. Fang §1 says Grin had 92% occupancy on Al(2), and Popčević observed no vacancy defect. Verify assays, occupancy constraints and uncertainty in the primary sources; Lafaye (2022) reverses a Black/Grin attribution in its text. |
| [5–8, 21–23] | Iron-removal review (`ZhangEtAl2012IronRemoval`), Que et al. Proceedings, Bäckerud et al. handbook, `ArmbruesterEtAl2012AlFe`, two surface studies (`LedieuEtAl2013AlFeSurface`, `MatilainenEtAl2015AlFeSurface`) and an electronic-structure review (`TramblyDeLaissardiereEtAl2005Aluminides`). Separate processing, bulk phases and surface stoichiometry. |
| [15–20, 34, 38, 40] | `KattnerBurton1993AlFe`, `SundmanEtAl2009AlFe`, `MihalkovicWidom2012AlFe`, `LiScherfHeilmaierStein2016AlFe`, `ZienertFabrichnaya2018AlFe`, `KlaverEtAl2012AlFeZn`, Zhang et al.'s EAM, `Zheng2017AlCFe`, and `VanDerKraanBuschow1986Fe`. Three assessed energies sit in Table 1's “Experiment” section but are kept separate from measured heats. Ref. [40] is labeled DFT by Fang; the original method behind the quoted −0.320 eV/atom remains unverified. The uncited PBEsol line may be a continuation of [20]; the archive does not assign the citation. |
| [33, 35–37] | Arblaster's unary extrapolations and historical formation calorimetry. Check attribution of Oelsen–Middel, Biltz and `KubaschewskiDench1955` in the original reports and against the differing Lafaye discussions. None of these quotations is a new anchor. |
| [25–32, 41–45] | Computational methods (VASP, PBE, PAW, k grids, related Fe calculations), and magnetic context (Chuang et al., Fe-surface calculations, Wolverton, Inden, Fang et al.). These citations do not provide θ measurements. |
| [46] | Chen et al. (2014): assessed [Al–Fe–Si](future-sources/Al-Fe-Si.md), [Al–Mn–Si](future-sources/Al-Mn-Si.md), and [Al–Fe–Mn–Si](future-sources/Al-Fe-Mn-Si.md). Fang cites it as rationale for ternary homogeneity; verify the underlying binary/ternary input before using the assessment for that purpose. This Fang paper has no new Mn or Si calculations. |

The companion [Dinsdale et al. (2019)](https://doi.org/10.1007/s11837-019-03380-4)
explicitly cites Fang [40] for the same binary defects in its Fig. 4,
so keep those datasets under Fang. The companion's separate Fe/Mn
substitution and lattice results in Fig. 3 remain a source lead for
[Al–Fe–Mn](future-sources/Al-Fe-Mn.md). See also the
[binary checklist](future-sources/Al-Fe.md).
