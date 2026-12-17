# Lafaye, Oishi, Bourdon & Harvey (2022): θ synthesis and substitution

[J. Alloys Compd. **920**, 165779](https://doi.org/10.1016/j.jallcom.2022.165779),
PII `S0925838822021703`, `LafayeEtAl2022AlFeTM`.
[PolyPublie accepted manuscript](https://publications.polymtl.ca/10365/),
SHA-256 `c057d6e8e6f377c0e7b33070be17682bfdc2e8aafa0ed6469a5e830c0cac45e8`.
Page numbers below are both printed and PDF pages. The manuscript has
damaged mathematical glyphs, particularly on pp. 8 and 24, and a clipped
Table 8. All tabulated numbers were checked on the rendered pages.

## Formation calorimetry

[Table 3, p. 24](Lafaye2022-table-3-dsc.csv) gives three runs at each
nominal \(x\) in \(\mathrm{Al}_{13}\mathrm{Fe}_{4-x}\mathrm{Co}_x\).
The [enabled binary HM_FORM](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL13FE4_MC102/AL-FE-HM_FORM-AL13FE4_MC102-Lafaye2022.json)
uses the three runs at \(x=0\) in order: **−26.71, −26.84, −26.73
kJ/mol atoms at 920 K**. The reported −26.76 mean, the rounded −26.8 in
§6 and [Lafaye 2023](Lafaye2023-Al-Fe-Mn.md#synthesis-enthalpy-and-structure)
and Fig. 2's endpoint share this experiment. They add no observations.
The reaction on a formula basis is

$$
13\,\mathrm{Al(fcc)}+4\,\mathrm{Fe(bcc)}\longrightarrow\mathrm{Al}_{13}\mathrm{Fe}_4 .
$$

The measured values are already per mole of atoms. Multiply by 1000 for
J/mol atoms. For model enthalpies per mole of atoms at the **same** T and P,

$$
\Delta_\mathrm f H=H_\theta-\frac{13 H_\mathrm{Al}^{\mathrm{fcc}}+4H_\mathrm{Fe}^{\mathrm{bcc}}}{17}.
$$

`AL13FE4_MC102`, `AL:FE` on 13:4 sites, denotes the nominal binary
control. It is not an occupancy refinement. The three runs share
preparation and calibration. The authors assume ±0.5 kJ/mol atoms for
formation and ±1 for mixing (§4.1.3), without a confidence level.
Neither interval is a reported standard deviation.

Sections 3.1 and 4.1 (pp. 6–7, 9–11): 3N powders, 20 ± 0.5 mg charge,
±0.1 mg balance, lidded alumina, Setaram Labsys Evo type E, 5N Ar at
atmospheric pressure (nominal 101325 Pa), 0.9 L/h, 5 K/min to 1073 K.
Temperature and flux calibration limits are <0.5 K and <1%; mass loss
<1 wt%. The synthesis peak spans about 909–931 K (bounds ±1 K);
920 ± 1 K is the assigned reaction temperature, not an isothermal
hold or a phase boundary. The estimated binary change of about
0.1 kJ/mol atoms over that window uses literature Cp. No new Cp was
measured in 2022.

Only **sample #2**, \(x=2/3\), had 2.9 wt% unreacted Al subtracted by
the authors. Use the tabulated result without a second correction.
Table 3 specifically prints **bcc Co**, also in Table 4 despite the SER
statement in §3.2. No transformation of the Co powder reference to
bcc is documented. The Al–Co and Al–Co–Fe records retain all 18
Co-bearing runs and six dependent means disabled. Resolve this reference,
the actual Co-rich endpoint (§3.1, [52]) and model coverage before
using them. A change of elemental reference would require adding the
Co atomic fraction times the enthalpy of the old reference minus that
of the new one at the same temperature. The Co ambiguity cancels at
\(x=0\).

**Workflow check.** ESPEI 0.9.1 `get_thermochemical_data` selected
exactly three `HM_FORM` rows with points `[1,0,0,1]` and finite
non-equilibrium thermochemical likelihood on [Rank 2019](https://orchid-project.org/data/databases/sgte-binary/AlFe-19Ran.tdb)
(SHA-256 `7b14112fd3ae4d9c28eeaf82bd014bac2dc7d01240864e033355e170ba74fb9e`).
Only the comparator's `AL13FE4` name was mapped in memory to
`AL13FE4_MC102`; its ratios and constituents match. For `AL,FE,VA`,
the `HMR` residuals plus observed values agreed within \(10^{-8}\)
J/mol atoms with independent pycalphad `calculate` calls using the
nominal configuration, pure `FCC_A1` Al and `BCC_A2` Fe (vacant
interstitials). This checks the reference and selection, not agreement
with experiments. No fit was performed.

## Post-synthesis structure

[Table 2, p. 24](Lafaye2022-table-2-xrd.csv) gives seven **nominal**
charges, not product assays. Room-temperature Cu Kα Rietveld refinements
give C2/m fractions 99.9, 97.1, 100, 100, 100, 100, 99.3 wt% in sample
order. The blanket “above 99” statement on p. 10 misses #2.
Figs. 18–21 (pp. 48–49) label the phase “Hollisterite, syn” and give
99.9(3), 97(2), 100.0 and 100.0%. The images overlay counts (nonlinear
ordinate), fitted patterns and phase contributions. Retain the refinements
rather than reconstructing raw counts. Figs. 22–24 have captions but no
patterns in this copy (pp. 50–51).

Parentheses on the lattice parameters are retained as printed. The
damaged angular heading and units are interpreted conventionally as
monoclinic \(\beta\) in degrees and lengths in Å. Derived conventional
cell volume \(abc\sin\beta\) decreases from 1486.900 to 1446.296 Å³;
this is a composition series, not thermal expansion. No elastic constants
or thermal expansion coefficients are reported.
[Table 1, p. 23](Lafaye2023-table-1-grin-coordinates.csv) reprints the
same 20 positions as in 2023; reuse the [held coordinate record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-FRACTIONAL_COORDINATES_REPRINT-table-1-Lafaye2023-held.json).
Pages 6 and 16 reverse the attribution of Al(2) occupancies 0.7 and
0.92 to Grin [21] and Black [29–30]. Check both against Popčević [32];
Yanson [33] studied a Ti-bearing crystal. No vacancy constraint follows
from these quotations.

## Ordered structures and model curves

[Tables 4–7, pp. 25–28](Lafaye2022-tables-4-7-dft.csv) contain 32 rows
each. The [all-Fe row](../datasets/2-binary/Al-Fe/evaluated/AL-FE-HM_FORM_DFT-table-4-Lafaye2023-held.json)
(−523.519 eV, −31.335 kJ/mol atoms) occurs four times and again in
2023. Reuse it once. The remaining 124 configurations consist of four
all-TM endpoints and 30 ternary rows per system. Ordered Fe(1)…Fe(5)
multiplicities are 4:4:4:4:8 plus 78 Al, six formula units per cell.
For \(n\) replaced Fe atoms, \(x=n/6\), and bulk Al, Fe, TM fractions
are \(13/17,(4-x)/17,x/17\). The structural phase label in disabled
records does not add these constituents to the binary phase.

Static 0 K VASP PAW/PBE, 600 eV, 6×11×7 mesh, spin polarization specified
for Co, Cr, Fe and Ni, relaxed cell and internal positions, forces below
1 meV/Å, tetrahedra with Blöchl corrections (§3.2). No zero-point term
or numerical pressure is reported. The authors report nonmagnetic
endmembers in §4.1.3. Keep total energies in eV as printed, formation
enthalpies in J/mol atoms against fcc Al, bcc Fe, and respectively bcc Co,
bcc Cr, fcc Ni or fcc Pt. No 0 K or five-group fitting path is selected.
Figs. 3, 7, 10 and 14 reduce the same rows using

$$
\Delta H_\mathrm{mix}(x)=\Delta H_\mathrm f(x)
 -(1-x/4)\Delta H_\mathrm f(0)-(x/4)\Delta H_\mathrm f(4).
$$

At fixed composition, total-energy differences scaled by 96485.33/102
J/mol atoms per eV agree with formation differences within 2 J/mol
atoms except for Table 6 `Fe:Ni:Fe:Ni:Fe`. Against `Ni:Fe:Ni:Fe:Fe`,
the former has **higher** total energy by 0.268 eV but **lower** printed
formation enthalpy by 39 J/mol atoms. Preserve both columns and hold
the Ni minimum pending correction. The other tabulated minima are Co
−0.904 at \(x=2\), Cr −0.980 and Pt −3.114 at \(x=4/3\) (kJ/mol atoms).

[Table 8, p. 47](Lafaye2022-table-8-visible-coefficients.csv) lists
32 assessed Co-section expressions on the 102-site basis. The right
edge cuts off the last factor after `-2.6045E-7*`. The visible coefficient
is retained without assigning a power or evaluating the function. The
authors tuned Cp against DFT and the 920 K heats without fitting the
earlier DSC Cp [39–42]. These are not independent Cp observations. The
2023 Table 5 is a separate description. Section 3.3 uses ideal mixing
within the five Fe groups; the predicted TM fractions and configurational
entropies are not experimental site assignments. The authors favor a
merged Fe pool for Co, Cr and Ni but separate Fe(1), Fe(3), Fe(4) and
combined Fe(2,5) for Pt. The Cr discussion misstates the multiplicity
ratio: 8 vs 16. Use the Co plot's 1300 K, not §5's 1373 K.

## Graphical evidence

Use `pdfimages -f 29 -l 49 -png` on the accepted PDF, image 000 =
Fig. 1, zero-based columns and rows from top left. All calibrations
are linear. These readouts sample visible strokes; they are not raw
instrument data or independent replicates.

- [Fig. 1](Lafaye2022-fig-1-dsc.csv): 151 heat-flow readouts, columns
  196/1072 at 400/1000 K, panel-specific 0/2400 mW rows in CSV. From
  eight pixels above zero, take centers of separate dark runs (red
  channel <105, columns 940–984) every six rows, and the topmost ink
  separately. Preserve both sides even when temperature reverses.
  Run IDs and time baselines for reintegration are unavailable.
- [Fig. 2](Lafaye2022-fig-2-mixing.csv): 19 dependent marker centers.
  Columns 234/1126 at 0/4, rows 116/834 at +5/−3 kJ/mol atoms. Purple,
  green, magenta are runs 1–3, blue squares centered between error-bar
  caps are means. Skip the obscured green point at 10/3 and the
  definitional zero endpoints. The compound references cancel a common
  linear Co reference shift. Do not pool with Table 3.
- [Model curves](Lafaye2022-model-traces.csv): 139 site and 49 entropy
  readouts. Sample separable stroke centers at the five interior ticks,
  plus \(x=0.1\) inside the narrow Pt shading. Skip labels, unresolved
  overlaps and missing dashes. Blue/red/green/black/magenta denote
  Fe(1)…Fe(5); entropy uses blue/red for low/high T (Cr red only)
  and dashed black for ideal. Shaded regions change RGB values. The
  table below gives columns at 0/4 and rows at zero/maximum; round to
  0.001 for storage. The largest discrepancy between labeled \(x\)
  and that reconstructed from complete site readouts is 0.014 or less.
  These are graphical approximations, not exact CEF inputs.

| Figures | Columns | Rows | Maximum |
|---|---|---|---|
| 4, 5 | 234/1126 | 835.5/116 | 1 |
| 6 | 234/1126 | 835.5/116 | 1.8 J/(mol atoms K) |
| 8, 11 | 234/1128 | 832/119 | 1 |
| 9, 17 | 234/1128 | 835.5/116 | 1.8 J/(mol atoms K) |
| 12 | 234/1128 | 835/117 | 1 |
| 13 | 255/1230 | 913/127 | 1.8 J/(mol atoms K) |
| 15, 16 | 255/1230 | 910/130 | 1 |

## Citation trail

Crossref metadata and pp. 18–22 were checked against `references.bib`.
See [Al–Fe](future-sources/Al-Fe.md) for structural work [21,25–32],
formation comparisons [4,34–38] and calorimetry [39–42]. Table 3
assigns −27.9 to [34] DRC at 933 K and −26.2 to [35] solution
calorimetry, while p. 9 calls [35] DRC. Verify the original sources
before using either. [37] is a Mössbauer study; [42] models [41].
Methods [19–20,23–24,53–60,73] are not alloy observations here.

Phase ranges, substitutions and assessments are tracked under
[Co](future-sources/Al-Co-Fe.md), [Cr](future-sources/Al-Cr-Fe.md),
[Ni](future-sources/Al-Fe-Ni.md), [Pt](future-sources/Al-Fe-Pt.md),
[Mn](future-sources/Al-Fe-Mn.md), [Cu](future-sources/Al-Cu-Fe.md),
[Ta](future-sources/Al-Fe-Ta.md), [Ti](future-sources/Al-Fe-Ti.md),
[Zn](future-sources/Al-Fe-Zn.md) and [Si](future-sources/Al-Fe-Si.md).
Shading [46,48,61] supplies no new equilibrium measurements. The
low-temperature competing assemblages quoted in §6 lack an explicit
evaluation temperature; [71] is incomplete and [72] is an Al–Cr–Ni
assessment. Verify the [Al–Pt](future-sources/Al-Pt.md) and
[Al–Ni](future-sources/Al-Ni.md) reductions before use. Check [52]
for the [Al–Co](future-sources/Al-Co.md) endpoint; the [Al–Cr](future-sources/Al-Cr.md)
endpoint is hypothetical.
