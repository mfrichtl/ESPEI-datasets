# Esser and Müller (1933): in-situ lattice expansion of Fe and Fe–C steels

[Archiv für das Eisenhüttenwesen **7**(4), 265–268](https://doi.org/10.1002/srin.193300047),
October 1933, Werkstoffausschuss report 234. The inspected four-page scan
has SHA-256 `1871c66e79063fcce3c5fdd0ead0ca89152ca3d397a7195a781a10d36965631f`.
The [transcription](Esser1933-fe-c-lattice.json) follows the rendered
Tables 1–4, including blank cells, repeated temperatures, and footnotes.
Printed pp. 267–268 are PDF pp. 3–4.

## Method and calibration

Powder diffraction used hollow cylindrical specimens in an evacuated
camera, with predominantly Co radiation and some Fe exposures (p. 265).
The paper does not identify the radiation used for individual table entries.
A platinum–gold thermocouple junction was welded to the specimen, on the
side shielded from the beam by the specimen. The actual residual pressure,
thermocouple calibration scale and pointwise measurement errors are not
reported. Kelvin values use \(T=t+273.15\), where \(t\) is the printed °C
value; no historical thermometry correction was applied. The records use
101325 Pa as a nominal index, with no pressure correction.

One room-temperature exposure calibrated each film. The authors applied
angle-dependent film corrections and extrapolated the corrected lattice
parameters to \(\theta=90^\circ\) or \(\cos^2\theta=0\). They explicitly
report a remaining temperature-dependent systematic effect (p. 266).
The tables label lengths Å. The paper does not give the wavelength
values or the provenance of the adopted 2.8611 Å reference, so an
absolute modern Å versus historical kX crosswalk remains unresolved. The
archive uses the printed scale directly; applying a scale factor \(s\)
to lengths would multiply the inferred volumes by \(s^3\).

## Near-pure Fe: Table 1 and footnotes

| Specimen | Material | Bulk C (mass%) | BCC entries | FCC entries |
|---|---|---:|---:|---:|
| Probe 1 | Vacuum-remelted electrolytic Fe | 0.004 | 20 | 5 |
| Probe 2 | Vacuum-remelted electrolytic Fe | 0.01 | 17 | 4 |
| Probe 3 | Sintered carbonyl Fe | Traces | 26 | 6 |

The **78 entries** include three 20 °C calibration values. The probe 2
value (2.8611 Å) is assumed. Probe 1 (2.8611 ± 0.00008 Å from eight
exposures) and probe 3 (2.8617 ± 0.00009 Å from fourteen) are means on
that assumed scale; the paper does not specify the statistical meaning
of the ± values. They do not supply three independent absolute anchors.
Table 1 footnotes add readings at 50 and 775 °C for probe 3 and 875 °C for
probe 1. Footnote 4 adds **both BCC and FCC at 880 °C** for probe 3; the
table's 870 °C BCC value is separate. This is phase identification by
diffraction without equilibrium phase analyses. The historical α and β
names are both assigned to `BCC_A2`; the reported changes near the Curie
region are not treated as distinct crystal structures or transition
data. The source gives no full impurity assays for these specimens.

The disabled unary `VM` records use the near-pure projection
\(V_m \simeq N_A a^3/n\), with \(a=10^{-10}a_{\rm printed}\) m,
\(N_A=6.02214076\times10^{23}\) mol⁻¹, and \(n=2\) for BCC or 4 for FCC.
The projection neglects impurities and interstitial C. The corresponding
manual configurations are `(FE)₁:(VA)₃` and `(FE)₁:(VA)₁`. The unresolved
absolute calibration precludes use as fit anchors. The six
`MEAN_LINEAR_EXPANSION` records separately preserve all **64 derived
interval coefficients** from Table 2, in K⁻¹ (\(10^{-6}\) times the
printed numbers). Both endpoints are preserved. Its 20–900 °C intervals
belong to the BCC reduction, while its 900 °C-starting intervals belong
to the FCC reduction. Neither Table 2 nor Fig. 4 supplies new
dilatometric data. The reported linear regressions, room-temperature
FCC extrapolations and the estimated 900 °C transformation contractions
are retained as dependent reductions in the transcription. Fig. 3
replots Table 1 along with literature points and derived slopes.

## Fe–C: Table 3 bulk assays and Table 4 FCC diffraction

| Steel | Bulk C (mass%) | FCC entries | Range (°C) |
|---|---:|---:|---:|
| PD 1 | 0.10 | 6 | 720–1100 |
| PD 3 | 0.33 | 7 | 720–1100 |
| PD 6 | 0.57 | 7 | 720–1100 |
| PD 9 | 0.82 | 7 | 720–1100 |
| PD 12 | 1.16 | 4 | 720–1100 |
| PD 15 | 1.52 | 7 | 720–1100 |

All **38 FCC readings** use the same adopted room-temperature reference
(2.8611 Å). Separate entries at 720 °C and 900 °C are preserved in
printed order; no run IDs or individual errors are given. For example,
PD 1's two 900 °C readings differ by 0.0031 on the printed Å scale.
Table 3 records minor Si, Mn, P and S in five steels, and Ni and Cr in
PD 6. Dashes for PD 15 are not zeros. These are bulk assays without
separate FCC carbon measurements. For the 720 °C measurements the
specimens were heated to 900 °C, slowly cooled to 720 °C, and then
photographed. The authors explicitly note that the lattice parameters
did not behave as expected for the phase diagram they adopted. Neither
bulk C nor a common eutectoid C value is assigned to those FCC readings.

Fig. 5 plots measurements against the authors' interpretation of
**dissolved** carbon, Fig. 6 against **bulk** carbon, and Fig. 7 embeds the
lattice measurements in a hypothetical diagram assuming 0.0032 Å per
0.1 mass% C. The figures do not provide independent local carbon assays,
tie lines, or solidus observations. Their plotted curves and Table 4
replots were not ingested as additional measurements.

The disabled alloy records index the unknown FCC composition with
`X_C=-1`; this is not a material condition, and no binary sublattice
occupancy is inferred. Each lattice reading has a matching geometric
volume \(V_{\rm sites}=N_Aa^3/4\) in m³ per mole of substitutional sites.
For a binary FCC interstitial solution, the atom-basis molar volume would
be \(V_m=(1-x_{\rm C}^{\gamma})V_{\rm sites}\) if \(x_{\rm C}^{\gamma}\)
were independently known. `VOLUME_PER_MOL_METAL_SITES` therefore remains
a comparison rather than a native `VM` target. Select only one
representation of each reading. No data in this paper directly
constrain `VBBS`, compression, or the δ/γ/liquid peritectic.

## Citation and overlap audit

| Locator | Role and remaining source work |
|---|---|
| [1], Fig. 3 | `WestgrenPhragmen1922IronII`, *Z. Phys. Chem.* **102**, 1–25; early Fe and steel diffraction. Crosswalk the *JISI* **105** and **109** versions and *Stahl und Eisen* notices before adding original points, including the early cementite measurement. The p. 265 *JISI* **105** pagination differs from later citations of 241–273. |
| [2] | F. Wever, *Mitt. Kaiser-Wilhelm-Inst. Eisenforsch.* **3**, Heft 1, 45–56 and **6**, 1–6; early β-Fe diffraction. Check samples and units in the original, and resolve the *Stahl und Eisen* notices before pooling. |
| [3–4], Fig. 3 | `Bach1929IronDiffraction` and W. Schmidt (1933), Bd. 3, 194–201, primary Fe diffraction comparators; check Bach's sample purity/optical thermometry and Schmidt's thermometry below the beam before comparing. Fig. 3's literature points were not extracted. |
| [5] | Wever–Lohrmann, *Mitt. Kaiser-Wilhelm-Inst. Eisenforsch.* **14** (1932), 137–150, and Menzer, *Fortschr. Mineral. Kristallogr.* **16** (1932), II, 162–207, leads for diffraction corrections and historical wavelength conventions. The *Stahl und Eisen* **52**, 1076–1077 notice is cited with Wever–Lohrmann. |
| [6–7] | `Kettmann1929DebyeScherrer` and `BradleyJay1932LatticeSpacing`: diffraction extrapolation methods. Check their wavelength standards if reconstructing the film corrections. |
| [8], p. 267 | Driesen, *Ferrum* **11** (1913/14), 129–138 and 161–169, and H. Esser, *Stahl und Eisen* **47** (1927), 337–344. Recover independent dilatometric results and the specimen/reference bases for expansion and the quoted contraction. |
| Later reuse | [Wells (1938), p. 339, ref. 56](Wells1938-graphitization.md#citation-audit-and-overlap) cites this same edition. His 900 °C lattice baseline and dilatometric reconstruction are dependent comparisons. [Ridley–Stuart (1970), ref. 2](Ridley1970-austenite-volume.md#citation-and-overlap-audit) have separate primary alloy measurements. Hilliard's earlier FCC partial volumes were reduced from Esser–Müller according to Ridley–Stuart; the Hilliard primary paper remains needed to verify his input subset, length scale and differentiation. |

Regenerate or verify the records with
`python source-data/generate_esser1933.py datasets [--check]`. See the
[Fe](future-sources/Fe.md) and
[Fe–C](future-sources/C-Fe.md#carbide-and-fe-c-solution-volumes) checklists
for the open sources.
