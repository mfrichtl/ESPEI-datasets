# Onink et al. (1993): in-situ austenite and ferrite lattice parameters

[Scripta Metallurgica et Materialia **29**(8), 1011–1016](https://doi.org/10.1016/0956-716X%2893%2990169-S)
([TU Delft copy](https://resolver.tudelft.nl/uuid:2c2306e8-8159-40a3-aeac-077b283f6510)).
The supplied six-page scan has SHA-256
`7e4d800e20a00ce4e05a840e8b57ff76b0fe244de6bb46a5c1bc7aaecef997cb`.
The [transcription](Onink1993-fe-c-lattice.json) retains Tables 1–3,
Eqs. [1]–[3], and the Figure 2 and 6 calibration ticks and marker coordinates.
Printed pages are PDF page + 1010.

## Specimens and measurement conditions

Five arc-melted, hot-rolled Fe–C alloys were assayed by ICP optical emission
and atomic absorption. Table 1 reports 0.03 mass% uncertainty in C and
gives impurity limits individually. The Fe–0.8 C specimen contains
0.038 mass% P; its ferrite points were omitted from the authors' pooled
regression. It was included in their FCC regression. Its enabled FCC
rows preserve that specimen flag and use the same binary projection as
the lower-carbon specimens; it cannot isolate a P contribution.

Without prior normalizing heat treatment, the specimens were heated to
about 1250 K, held for 20 min, and cooled in nominal 20 K steps over the
experiment's 863–1253 K range.
Two diffraction patterns were collected per step, but individual pattern
results cannot be separated in the plots. Chromel–alumel thermocouples
indicated axial differences within 2–3 K; temperature was within 2 K of
the setpoint. The typical furnace vacuum \(3\times10^{-8}\) bar is
stored as **0.003 Pa** for all rows. Individual pressures are unreported.
No correction to 1 atm was applied. There is no measured pressure series.

The wavelength from the alumina standard was \(0.170597\pm0.000005\) nm.
Each lattice parameter is the mean over the observed reflections. The
standard deviation across reflections was typically 0.00005 nm and
ranged from 0.00001 to 0.0002 nm; the paper gives no table of individual
errors. Visible caps for the five near-pure Fe ferrite markers are kept
as image coordinates, without assigning them a confidence level.

## Digitized observations and volume basis

Marker centers were read from the 2480 × 3504 embedded page images.
Interpolating between ticks on opposite sides handles scan skew and
unequal horizontal tick spacing. Temperatures were rounded to 1 K and
lattice constants to 0.00001 nm. These digits describe digitization;
they do not supersede the measurement uncertainty. Only identifiable
markers were used. Overlap with adjacent series, error bars and the heavy
dashed calculated curve limits extraction, especially in the low-temperature
region of Figure 2 and the dense low-temperature region of Figure 6.

| Specimen | Bulk C (mass%) | Table 2 C (at.%) | Table 2 FCC fit range (K) | Enabled FCC `VM` (range, K) | Held FCC markers | Held BCC markers |
|---|---:|---:|---|---|---:|---:|
| Fe | 0.01 | 0.05 | 1180–1250 | 4 (1188–1245) | 0 | 5 |
| Fe–0.3 C | 0.28 | 1.30 | 1080–1250 | 9 (1098–1255) | 2 | 0 |
| Fe–0.4 C | 0.38 | 1.75 | 1060–1250 | 10 (1080–1253) | 0 | 0 |
| Fe–0.6 C | 0.57 | 2.60 | 1030–1250 | 11 (1038–1231) | 1 | 0 |
| Fe–0.8 C | 0.80 | 3.65 | 1000–1250 | 13 (1021–1249) | 1 | 7 |

**FCC.** The 47 enabled rows use the Table 2 bulk atomic percentages
as the compositions of single-phase austenite. The separately printed
C/100 Fe ratios are retained in provenance; the solver ratio is computed
from \(x_{\rm C}\), so the configuration and atom basis use the same
composition. The Fe label denotes a 0.05 at.% C specimen, not an exact
unary endmember. Single-phase selection requires the digitized \(T\) to
exceed the Table 2 lower limit by more than 3 K, allowing for digitization
and reported temperature control near that limit. The experimental upper
end is 1253 K; plotted values up to 1255 K are retained within the 2 K
temperature-control tolerance. Two Fe–0.3 C markers below the fit range,
one Fe–0.8 C marker at its lower boundary, and the Fe–0.6 C marker
digitized at 1257 K are held separately. The 1257 K marker is preserved
as plotted; its discrepancy with the text is unresolved.

Below \(A_3\), local FCC carbon is neither the bulk assay nor an established
equilibrium solvus composition. The authors explicitly report incomplete
carbon enrichment. The thick dashed curve is calculated from Eq. [2a]
and the handbook boundary [8]; no tie lines or new equilibrium endpoints
are derived from it.

**BCC.** Figure 6 yields five resolvable near-pure Fe branch markers
(1093–1173 K) and seven distinguishable Fe–0.8 C circles (872–985 K).
For the other specimens overlapping glyphs and bars preclude sufficiently
reliable assignments. The authors assumed dissolved carbon in ferrite
was negligible; no phase-local C was measured for either extracted
series. The Fe–0.8 C discrepancy was not explained by P in the paper:
the expected P effect from [11] has the opposite sign. These are α-ferrite
observations only; they supply neither a binary BCC volume slope, a
δ-ferrite volume series, nor evidence for `VBBS` or the 1-atm peritectic.

For a lattice parameter \(a\) in metres, \(V_{\rm sites}=N_A a^3/n\),
where \(N_A=6.02214076\times10^{23}\ {\rm mol}^{-1}\) and \(n=4\) for FCC
or 2 for BCC. This is in m³/mol metal sites. For the known-composition
FCC rows, \(V_m=(1-x_{\rm C})V_{\rm sites}\) is per mole of atoms and the
carbon site fraction on `(FE)₁:(C,VA)₁` is \(y_{\rm C}=x_{\rm C}/(1-x_{\rm C})\).
All 16 held rows retain geometry per mole of metal sites, with no
phase atom normalization inferred. `X_C=-1` and `X_FE=-1` are disabled
archive indices where local composition is unassigned.

Each marker has a paired lattice and volume record; count it once. The five
enabled records were checked through opt-in ESPEI `StepLogVA` on the
hash-verified detached `joint-011-pressure/Fe-C.xml` (SHA-256
`527fc2585b2695e3bd280ed50be8029e6f8d786335ca434af88064bcdb8e3908`).
The FCC interaction selection retained all 47 rows; responses were finite
and matched \(\ln(V_m/V_0^{\rm atom})-VA\), evaluated at each supplied
composition, temperature and pressure with positive seed `Model.V0`.
The independent evaluation agreed within \(4\times10^{-16}\) in dimensionless
log volume. This checks the input basis and evaluation path; no optimization
was performed. The data can independently check a [Ridley–Stuart](Ridley1970-austenite-volume.md)
FCC fit, or be selected explicitly in a detached joint-source volume fit.

## Published reductions and overlap

The authors used \(a_\gamma=a_{1000}[1+\alpha(T-1000)]\) [1], with \(a\)
in nm, \(T\) in K and \(\alpha\) in K⁻¹. Their Table 2 fits use the
specimen-specific intervals above. Table 3 gives literature fits plus a
repeat of the Fe fit: the reported uncertainty subscript on its \(24.7\)
coefficient differs between Tables 2 and 3. Figure 2's caption labels
the solid fits Eq. [2a]; the text and Table 2 specify Eq. [1] for
individual specimens. The plotted lines were excluded from ingestion.

For Eqs. [2a,b] the published model is
\(a_\gamma=(a_0+a_1q)\{1+10^{-6}(b_0-b_1q)(T-1000)\}\). The two
reported coefficient sets are below; parentheses represent uncertainty
in units of the final digit rather than extra significant figures.
Here \(a_0\) and \(a_1 q\) are in nm and \(10^{-6}(b_0-b_1q)\) is in K⁻¹.
These are regressions to the single-phase evidence, not independent
isothermal composition scans. Figures 4–5 are derived composition
comparisons; a single-phase range should be determined by the underlying
specimen ranges rather than extrapolating to the entire rectangle.

| Eq. | \(q\) | \(a_0\) | \(a_1\) | \(b_0\) | \(b_1\) |
|---|---|---:|---:|---:|---:|
| [2a] | C atoms per 100 Fe atoms | 0.36308(6) | 0.00075(2) | 24.9(2) | 0.6(1) |
| [2b] | atomic percent C | 0.36306(7) | 0.00078(3) | 24.9(2) | 0.5(1) |

The pooled ferrite fit [3] is
\(a_\alpha=0.28863_{4}[1+17.5_{5}\times10^{-6}(T-800)]\) nm, with the
printed range 800–1200 K and with Fe–0.8 C excluded. None of the
published coefficients were optimized or sampled as new observations here.
Figures 3 and 7 reuse the near-pure readings and literature. Figure 7
labels Goldschmidt “1972” while the text points to ref. [2] (1962);
no additional edition or series was inferred. Lu Fig. 11(a,d) already
contains [FCC](../datasets/1-unary/Fe/volume/FE-VM-FCC_A1-Lu2005-atmospheric-a11a-onink1993.json)
and [BCC](../datasets/1-unary/Fe/volume/FE-VM-BCC_A2-Lu2005-atmospheric-a11d-onink1993.json)
Onink-derived replots. Keep them separate from the primary observations.

[Krielaart et al. (1996), Table I](Krielaart1996-table-I.csv) gives
closely matching Fe, 0.57 and 0.80 mass% C assays (including 0.038 mass%
P in the last alloy). Mo differs for the Fe and 0.57 mass% C assays,
and Mo and S differ in print for the 0.80 mass% C alloy. Treat this as
possible shared heats, not a verified batch match or duplicated diffraction
measurements. Keep each paper's as-printed assays. No separate P-dependent
volume series can be recovered.

## Citation leads

| Ref. | Role and remaining source work |
|---|---|
| [1–2] | `BasinskiHumeRotherySutton1955` and `Goldschmidt1962`: recover primary Fe lattice rows and historical units; the present Table 3 and Figs. 3, 7 are reductions/replots, also overlapping Ridley–Stuart or Lu. [1] misplaces the F.R.S. title among the authors. |
| [3] | `Kohlhaas1967Lattice`: primary Fe, Co and Ni XRD lead. Recover each metal separately, temperatures and magnetic-transition coverage; the Onink figures and Lu's reductions are dependent. |
| [4] | `Gorton1965Expansion`: primary Fe and Fe–O diffraction lead, including the effect of magnetic ordering. Recover alloy/oxide states and independent lattice rows rather than using Table 3. |
| [5–6] | `Cheng1990Lattice` (Fe–C and Fe–N) and `RidleyStuartZwell1969` (Fe–C) are composition-lattice comparators. Recover original quench/retained-austenite and martensite data separately from extrapolations and earlier reused evidence. |
| [7] | `SwansonIsaacsEvans1960Diffraction`: calibration source, NBS Circular 539 **9**, p. 3, issued in 1960 (cited as 1959). Recover the exact reference specimen and temperature used to calibrate the neutron instrument; Onink reports no new alumina lattice parameters. |
| [8–9] | `Kubaschewski1982FeC` supplies the equilibrium diagram for the calculated curve and the argument for negligible ferrite C. J. W. Christian, *The Theory of Transformations in Metals and Alloys*, Part I, cited as 2nd ed., p. 198 (1978), is the Vegard-law source guide; verify printing and assumptions separately. |
| [10] | `EsserEusterbrock1941Expansion`: independent dilatometry, verified as **14**(7), 341–355 (Onink cites vol. 7). Recover actual specimens and heating/cooling and separate measured length changes from diagram reductions. The abstract also lists nonferrous metals. |
| [11] | H. Hattendorf, A. R. Buchner, G. Inden, *Steel Research* **59** (1988), 279–280, as cited. Original identification and P-in-ferrite lattice convention remain open; do not infer a P correction from Onink's discussion. |

Regenerate or verify in `ESPEI-datasets` with
`python source-data/generate_onink1993.py datasets [--check]`.
See the [Fe–C volume checklist](future-sources/C-Fe.md#carbide-and-fe-c-solution-volumes)
and [unary Fe checklist](future-sources/Fe.md).
