# Popčević et al. (2010): θ-Al₁₃Fe₄ structure, calorimetry and anisotropy

[Physical Review B **81**, 184203](https://doi.org/10.1103/PhysRevB.81.184203),
`PopcevicEtAl2010AlFeNi`. The 12-page publisher PDF has SHA-256
`a9e6c1dbb60be82b87e956f4c1337f773f02f8162b32320c7c560d9b0f5ce1b2`.
Below, p. *n* is both PDF page *n* and printed page 184203-*n*.

## Specimens and refinement

The binary and ternary Czochralski single crystals have separate
provenance. The physical-property bars were cut from untwinned regions
of the binary material; Fig. 1 shows (010) twinning in a separate
micrograph. The axes are stacking \(b=[010]\), \(c=[001]\), and \(a^*\)
normal to \(b,c\). The binary XRD piece averaged 50 µm in size. The Ni
specimen is reported as Al₇₆.₅Fe₂₁.₃Ni₂.₂ at.%; the paper gives no
site partition or separate ternary refinement. The binary calorimetric
composition is the Fig. 6 reduction basis; the precise bulk assay of
the binary XRD crystal and of the individual transport bars is unreported.

| Source | Data and interpretation |
|---|---|
| §II, Table I (pp. 2–3), [transcription](Popcevic2010-table-1.csv) | Binary C2/m, mC102, `AL13FE4_MC102`. \(a=15.488(1), b=8.0866(5), c=12.4769(8)\) Å, \(\beta=107.669(4)^\circ\), \(V=1489.0(3)\) Å³ per conventional cell. Density 3.842 g/cm³ is calculated from the same refinement. XRD temperature and pressure are unreported. Table I uses Ag Kα for the new refinement and cites Guinier powder cell metrics separately for Grin [18]. The printed reflection-to-parameter ratios 104 and 9 do not follow directly from the listed counts 13,788/137 and 1,127/137 (about 100.6 and 8.2). Use the table counts as printed; the alternate counting convention is unknown. [Fang Table 1](Fang2019-Al-Fe.md) quotes \(c=12.4766\) Å; retain the primary \(12.4769(8)\) Å. |
| Table II (p. 4), [transcription](Popcevic2010-table-2.csv) | 15 Al sites (78 positions) and five Fe sites (24 positions). Preserve Wyckoff multiplicities, fractional coordinates and parenthetical e.s.d.s separately from the final full-occupancy model. \(B_\mathrm{eq}\) has the heading Å⁻² as printed; no reinterpretation or thermal-expansion inference is made. The anisotropic displacement tensor is available from the authors and is unprinted. |
| §II (pp. 2–3) | Popčević **Al(15)** (4i) is Grin **Al(2)**. Popčević reports a trial consistent with 1 within one e.s.d.; the exact trial estimate, e.s.d., and occupancy/displacement constraints are unprinted. The final model is fully occupied. Grin’s \(0.92\pm0.02\) is a quotation archived separately. These results alone give no vacancy solvus, temperature dependence, numerical bound on site vacancies, or evidence for a new CEF sublattice. Compare defect labels with the original Grin numbering before matching any Fang trial to this table. |

The cell volume corresponds to \(1489.0\times10^{-30}N_\mathrm A/102
\simeq8.791\times10^{-6}\) m³/mol atoms (six Al₁₃Fe₄ formula units in
the conventional cell). This is a normalization check, not a fitted
reference volume. There is no separate volume–temperature or pressure
series and no elasticity measurement in the paper.

## Heat capacity

[Binary CPM record](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL13FE4_MC102/AL-FE-CPM-AL13FE4_MC102-fig-6-Popcevic2010.json):
43 resolved Fig. 6 PPMS marker readouts (22 from the main panel and 21
from the inset). The source measured 2–300 K by thermal relaxation.
The selected markers span about 3.32–9.84 K and 107.52–296.85 K. The
first main-panel markers overlap and the inset markers coalesce at lower
temperatures; only identifiable centers are selected. The inset's
unresolved binary band is archived as disabled descriptive evidence.
The two temperature blocks come from one calorimetry series. The raw
instrument files, point uncertainties, and thermometry calibration are
unprinted; the recorded precision locates the digitized markers.

The [calibration](Popcevic2010-figure-calibration.csv) and
[readouts](Popcevic2010-figure-readouts.csv) use zero-based coordinates
on the embedded 700 × 594 JPEG (PDF p. 7, image object 85). With
calibrated plot axes \(u=T^2\) and \(v=C/T\), the main-panel conversion
and the inset scale are:

$$
T=\sqrt{u},\qquad C_p=10^{-3}v\,T\quad\text{(main panel)};
\qquad 10^3\,\mathrm{mJ} = 1\,\mathrm{J}\quad\text{(inset)}.
$$

The binary caption specifies a mole of Al₀.₇₆₅Fe₀.₂₃₅ (one mole of atoms).
The nominal `AL:FE` 13:4 solver configuration is an endmember index; no
rescaling or temperature shift was applied. Pressure is unreported and
indexed at nominal 101325 Pa. All 43 temperatures, including all those
below 298.15 K, reach the direct libreCalphad Cp input unchanged. The
source is eligible for future selection; existing objective lists are unchanged.

For the ternary, the printed reduction formula `Al0.765Fe0.235Ni0.022`
sums to 1.022 and conflicts with the §II specimen assay. Ternary markers
retain the ordinate per printed mole without atom normalization and are
held pending confirmation of the actual mass/mole conversion. The text
also reports a 99.998%-pure Al control without its Cp curve. The
published reductions are archived separately:

| Specimen | \(\gamma\) as printed, mJ/(mol K²) | \(\Theta_\mathrm D\), K | Inferred DOS ratio to Al |
|---|---:|---:|---:|
| θ binary | 1.51 | 544 | 0.99 |
| θ Ni-bearing | 0.98 | 564 | 0.64 |
| Pure Al control | 1.53 | 410 | — |

The plotted low-temperature straight lines and these reductions share
the measurements, with \(R\) on the source's molar basis and \(\alpha\)
in energy/(mol K⁴):

$$
\frac{C}{T}=\gamma+\alpha T^2,\qquad
\Theta_\mathrm D=\left(\frac{12\pi^4 R}{5\alpha}\right)^{1/3}.
$$

This is the authors' low-temperature approximation (about below 10 K).
The DOS ratios are inferred from \(\gamma\), not separate spectroscopic
measurements. No fit, full-temperature Debye extrapolation, or magnetic
Cp anomaly is inferred here.

## Other physical properties

The [vector readouts](Popcevic2010-figure-readouts.csv) use Poppler
`pdftocairo -f <page> -l <page> -svg` coordinates: raw path coordinates
before the common display transform, increasing upward in \(y\).
Calibrate each axis affinely from the two tabulated ticks. For markers,
read the center of circular and quadrilateral outlines or the triangle
vertex centroid. Preserve vector order, repeated abscissae, and six
separate Hall combinations. NMR and smooth calculated lines are sampled
vector traces. Values are readouts, including where plotted transport
extends slightly outside the nominal textual range; uncertainties for
readout positions are not measurement uncertainties. Records are held
because the selected thermodynamic model does not represent these
observables. For unreported state fields a `-1` archive index is not
an evaluation condition.

| Paper locations | Archived evidence and caveats |
|---|---|
| Fig. 2, §III.A (pp. 3–4) | Frequency-swept \(^{27}\)Al NMR at 80 K, 9.39 T, three field directions; sharp multiplets vs a broadened ternary spectrum. Intensity in arbitrary units and offsets in unlabelled figure units relative to aqueous AlCl₃ at 104.223 MHz. No line assignments, occupancies, linewidth table, or absolute offset units are inferred. |
| Figs. 3–4, §III.B (pp. 5–6) | All three SQUID directions in 1 kOe; warming and cooling sweeps in vector order, turning point recorded near 300 K. Caption identifies the separated lower branch as ZFC and upper branch as FC below about 40 K; the plots overlap at higher temperatures. Fig. 4 field-sweep symbols at 5 K, plus the binary \(a^*\) inset retained as a dependent zoom and separate Eq. (1) fit traces. \(M=M_0[\coth(x)-1/x]+kH\), \(x=\mu H/(k_\mathrm BT)\). The authors call the effective Langevin moment unphysical. The small hysteretic fraction is a dependent estimate conditional on the quoted magnetite moment (1.33 \(\mu_\mathrm B\)/Fe) and the hypothesis of surface oxide. The reported ratios of emu/mol to \(\mu_\mathrm B\) per Fe or Fe+Ni are consistent with formula-unit moles, but the fitted \(k\) and axis molar/field convention are kept as printed. No bulk θ Curie temperature is measured. Selwood-based ionic core susceptibility is an estimate, separate from measured susceptibility. |
| Fig. 5, §III.C (pp. 6–7) | Four-terminal resistivity and separate exact text readouts at 2 K and binary 300 K (same series). The ternary 300 K resistivities are plotted; this source does not print three exact ternary 300 K values in the prose. |
| Fig. 7, §III.E (p. 8) | Thermoelectric power along each direction, raw signs retained. The printed crossover and slope-change descriptions refer to these traces. |
| Fig. 8, §III.F (pp. 8–9) | Six Hall experiment traces per specimen with paper's marker/field assignments and reported uncertainty ±0.1 × 10⁻¹⁰ m³/C. The binary near-350 K sign change is on the **\(b\)**-field branch in Fig. 8(i); the prose says \(c\). [Popčević’s thesis](https://ifs.hr/wp-content/uploads/documents/phd-disertations/2010-popcevic.pdf) repeats these data in Fig. 3.15 (pp. 47–48) and explicitly assigns the sign change to \(b\). In the same passage it retains the 100 K ternary text value −4.6 × 10⁻⁹ m³/C for \(b\), despite both plots giving roughly −4.6 × 10⁻¹⁰. Keep the exact quoted text and plotted values separate. |
| Figs. 9–10, §III.G (pp. 9–10) | Absolute steady-state total thermal conductivity and same-source 300 K text anchors. From measured \(\rho\), the authors estimate \(\kappa_\mathrm{el}=\pi^2 k_\mathrm B^2 T/(3e^2\rho)\), and \(\kappa_\mathrm{ph}=\kappa-\kappa_\mathrm{el}\). These share Figs. 5 and 9. The whole-window separation is stated only for the Ni crystal; the binary reduction is reported at 300 K. Approximate peak and anisotropy descriptions are not extra points. |
| Fig. 11, §IV (pp. 10–11) | Binary LDA/ABINIT Fermi surface (six crossing bands), using the new refinement, 220 eV cutoff and 168 full-zone k-points. No numerical bands, velocities, or transport predictions are provided. Geometry alone supplies no thermodynamic coefficient. |

## Citation and overlap audit

Numbered references were matched to the publisher bibliography, with
the following checks for the evidence in this paper. Background
electronic-structure citations [1–11] concern other quasicrystals and
models, not independent θ data; method citations [28, 36–41] identify
the software, functional or pseudopotentials, not materials measurements.

| References | Relevance and dependency |
|---|---|
| [12–14, 19–21] | Related [Al–Co–Ni](future-sources/Al-Co-Ni.md) transport, structure, and Hall modeling; [Al–Co](future-sources/Al-Co.md) orthorhombic diffraction and transport. `HuddTaylor1962AlCo` is reused. Check monoclinic vs orthorhombic phases and shared Y-phase inputs. |
| [15–17] | [Al–Cr–Fe](future-sources/Al-Cr-Fe.md) anisotropic properties versus primary approximant structure. Both transport reports may reuse specimens. |
| [18, 25, 26] | `GrinEtAl1994AlFe` (primary binary structure), `GilleBauer2008AlCoFe` (single-crystal growth and likely specimen lineage) and `ZhangEtAl2008AlFeNi` (quoted 8.9 at.% maximum Ni solubility; Popčević gives no solvus temperature or conjugate composition). Do not count quotations as independent. |
| [22–24] | Primary comparison structures in [Al–Os](future-sources/Al-Os.md), [Al–Ru](future-sources/Al-Ru.md), and [Al–Rh](future-sources/Al-Rh.md)/[Al–Cu–Rh](future-sources/Al-Cu-Rh.md). The 1964 and 1965 Edshammar papers have additional coauthors absent from Popčević’s citations. |
| [29, 32, 35] | `Selwood1956Magnetochemistry`, p. 78, for ionic core susceptibility; `Mizutani2001ElectronTheory`, p. 43, for the pure-Al comparison and p. 299 for the Wiedemann–Franz domain. [32] and [35] cite the same book. The magnetite moment in §III.B has no explicit primary citation. |
| [30–31, 33–34] | External magnetic/thermopower comparisons, not θ data. [30] omits Sunada from the publisher byline. [33] gives **77**, 1222, which resolves to a different paper; the Lin–Li–Zhang thermopower article is [**77**, 1998–2001](https://doi.org/10.1103/PhysRevLett.77.1998). Al₇₃Ni₁₇Co₁₀ in its title also differs from the composition stated in Popčević's text. [34] is an amorphous-metal comparison; no transfer to θ. |
| [42] | `VolkovPoon1995AlCoFe`, oriented crystal bundles. The 20,000 µΩ cm binary resistivity and cited Al–Co bundle values reflect different sample morphology; check primary results and geometry before comparison. |
| Related 2010 reports | `Popcevic2010Thesis` reuses the Hall series; check for separate underlying records and axis conventions. `IvkovEtAl2010AlFeNiHall` (Figs. 2–3, [PDF](https://hrcak.srce.hr/file/79877)) and the [binary companion](https://hrcak.srce.hr/file/79876) are likely overlapping, not independent transport blocks. Ivkov Table 1 gives binary/ternary \(b\)-direction values of 81/116 µΩ cm at room temperature and 2/88 µΩ cm at 2 K; compare 88 at 300 K for binary and 2.5/81 at 2 K in Popčević. Ivkov’s 100 K ternary \(a^*\) Hall quote has a further exponent discrepancy. No values from those alternate publications are substituted. |

The comparison snapshots for the Hall checks were the thesis
(`8762fe6cc147e446fa5631129d3d795c53bd325a95370245482acf925d07c4b5`)
and Ivkov et al.
(`c28ca45160159d4a33f882f47b14e0d4476c0eca4c4a67eb1a641140389ecc8c`).

See the [Al–Fe](future-sources/Al-Fe.md),
[Al–Fe–Ni](future-sources/Al-Fe-Ni.md), and [Al](future-sources/Al.md)
checklists. Important open items are the Grin refinement details,
the Griger primary data (currently unavailable), the exact Ni-PPMS
reduction basis and scan exports, and the unprinted Al(15) trial
parameters. Saâdi remains an independent, unavailable calorimetry lead.
