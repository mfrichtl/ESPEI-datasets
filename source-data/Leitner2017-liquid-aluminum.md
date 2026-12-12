# Leitner et al. (2017): liquid aluminum enthalpy and density

M. Leitner, T. Leitner, A. Schmon, K. Aziz, and G. Pottlacher,
*Metallurgical and Materials Transactions A* **48**, 3036–3045,
[paper](https://doi.org/10.1007/s11661-017-4053-6) (`Leitner2017Al`),
[erratum](https://doi.org/10.1007/s11661-017-4091-0) (`Leitner2017AlErratum`).
PDF pages 1–10 map to printed pp. 3036–3045. The corrected publisher PDF
has SHA-256 `e8009f03dff15f91eff0ad495bbe02e02b6fc44e6a7d4b4d4b2bcb2b8fd43905`;
the erratum PDF (p. 3159) has SHA-256
`dd3b9144b9d55ee8f21ef90da9aa14f00473705768502811ba73b1acbeb1d174`.
The article is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
the figure coordinates were digitized and the table was transcribed below.
The erratum confirms the Table II cross-reference, changes the Gathers
enthalpy comparison to **+2.9%**, and corrects the closest surface-tension
measurement to \(1014\pm21\) K. It adds no observations.

## Enthalpy: whole-source holdout

Pulse-heating used 99.999 at.% Al wire (Advent AL501115, 0.5 mm diameter)
in nitrogen at **2.3 bar** (230000 Pa) (§II.A). Specific enthalpy is the
time integral of voltage times current divided by the estimated heated
mass (Eq. 5). The plotted trace averages six consecutive measurements.
The pyrometer was calibrated by assigning **933.47 K** to the melting
plateau and assumes constant spectral emissivity (effective wavelength
2315 nm). This temperature is a calibration input; the smeared transition
does not independently determine \(T_m\). The authors treat the solid
branch as an estimate because the emissivity assumption is less
reliable there.

- [Fig. 3 raw markers](Leitner2017-fig-3.csv), printed p. 3042 / PDF p. 7:
  227 filled black circles in the authors' trace. The plotted temperature
  of the stable-liquid selection is above 1100 K: this conservative cut
  leaves out the solid estimate and the visibly curved approach to the
  liquid branch, through the last starred enthalpy in Table II. It is a
  screening limit for this figure, not an estimate of the end of melting.
- [Unobscured `DH` record](../datasets/1-unary/Al/non-equilibrium-thermochemical/LIQUID/DH/AL-DH-LIQUID-Leitner2017-fig-3-pulse-heating.json):
  19 markers, 1102.0–1439.8 K. Eighteen are below 1165 K; the top
  marker alone does not establish a continuous high-temperature check.
  `DH` loads by default but is held out of the Al fit by source. All
  points come from one plotted trace, with no independent replicate IDs.
- [Fit-overprint `DH` subset](../datasets/1-unary/Al/evaluated/AL-DH-LIQUID-Leitner2017-fig-3-fit-overprint.json):
  86 disjoint author circles, 1166.6–1490.7 K, with recoverable vector
  centers crossed by the later red fit stroke. Disabled; use only for
  explicit sensitivity review of coverage, never as a second independent
  source. Nine other liquid markers have centers obscured by a literature
  symbol or error bar and stay out of both records.

Compare \(H_{\mathrm{LIQUID}}(T,P)-H_{\mathrm{FCC}}(T_\mathrm{room},P)\)
at \(P=230000\) Pa. Section III.C gives the zero as room temperature.
The exact starting wire temperature was not reported. `298.15 K` is a
**nominal** model comparison reference (the paper labels room temperature
as 25 °C in §II.A); the raw source convention stays explicit. This
requires cross-phase subtraction at a fixed reference temperature.
Generic ESPEI loading preserves the metadata; the stock fixed-configuration
likelihood does not score `DH`, and the same-phase trial reader cannot
apply this reference. Use the paper's Table III molar mass of 26.98 g/mol:
multiply plotted kJ/kg by 26.98 to obtain J/mol Al. No temperature or
pressure correction was applied. Table IV reports expanded uncertainty
of 3.3% for liquid \(H\), 12% for the latent heat, and 4% for liquid
\(C_p\), all with \(k=2\); these are source-level values, not rowwise
weights. The source uncertainty excludes unknown emissivity variation.

## Density: separate volume comparisons

[Fig. 1 raw markers](Leitner2017-fig-1.csv), printed p. 3041 / PDF p. 6,
retains 76 black pulse-heating circles and 197 blue electromagnetic
levitation (EML) triangles. Compare `VM = 0.02698 / D` in m³/mol Al,
where \(D\) is the plotted kg/m³. There is one `VM` conversion per
selected marker; the density itself and the fitted lines do not supply
extra weight.

| Series | Pressure | Selected markers |
|---|---:|---|
| [FCC pulse heating](../datasets/1-unary/Al/volume/AL-VM-FCC_A1-Leitner2017-fig-1-pulse-heating.json) | 230000 Pa | 43, 592.3–903.9 K |
| [Liquid pulse heating](../datasets/1-unary/Al/volume/AL-VM-LIQUID-Leitner2017-fig-1-pulse-heating.json) | 230000 Pa | 15, 997.5–1680.5 K |
| [Liquid EML](../datasets/1-unary/Al/volume/AL-VM-LIQUID-Leitner2017-fig-1-eml.json) | 85000 Pa | 166, 936.5–1494.7 K |

Pulse-heating density was a separate shadowgraph experiment with shorter
wire and no voltage knives. Eq. (2) uses \(D_0(d_0/d)^2\), assuming
inhibited axial expansion and \(D_0=2700\) kg/m³ at room temperature;
this \(D_0\) is a handbook input, not another measured point. Table IV
gives expanded density uncertainties of 3.3% solid and 3.8% liquid
(\(k=2\)) for pulse heating. Pulse markers between 905 and 980 K
straddle the transition and are left unassigned. The FCC temperature
caveat applies here too.

The EML experiment used 99.999 at.% Al cut from 5 mm rod (Advent
AL501907), 100–140 mg, in variable mixtures of Ar with 2.4 vol.% H₂
and He with 4 vol.% H₂. The paper reports seven density experiments
and a single-view volume reduction assuming axisymmetry; the authors
discuss a possible systematic volume overestimate from droplet
deformation. No correction was inferred. Points below or close to the
calibration line (below 936 K) stay in the raw file without equilibrium
assignment. The raw file also flags covered centers and a triangle
printed in the legend area. The three `VM` records are disabled for
default ESPEI use and available for explicit volume review. No 1-bar
rescaling, compression curve, or inference from the pressure difference
between methods is warranted.

## Figure calibration and selection

The axis labels, captions, symbols and draw order were checked against
rendered PDF pages. The raw CSV columns `x_pt`, `y_pt` are marker
centers in Cairo SVG page points, origin at the top left, \(y\) down.
To reproduce the vector pages, use `pdftocairo -f N -l N -svg PDF page-N.svg`
(Poppler 26.12.0). For each circle, use the midpoint of the horizontal
extrema and the ordinate at those extrema; for a right-pointing
triangle, average its three vertices. `svg_line` indexes the filled path
in that export. IDs follow the SVG drawing order; neighboring circles
with separately defined paths retain separate centers. The black
connecting strokes do not provide extra samples.

| Figure, PDF page | \(x\) anchors (pt → K) | \(y\) anchors (pt → printed ordinate) | SVG SHA-256 |
|---|---|---|---|
| Fig. 1, p. 6 | 117.464844 → 600; 293.433594 → 1800 | 217.875000 → 2000; 39.523438 → 2800 kg/m³ | `77d39e39cbc6296709190aa555cab62038f499159579458fa3a672cfc7517f46` |
| Fig. 3, p. 7 | 64.871094 → 600; 255.523438 → 1600 | 422.558594 → 400; 256.085938 → 1800 kJ/kg | `bc36a6d0620deeaf602efb7b6b5b8f17030da82bcde6d23e62a2378ac371ea14` |

For each axis use \(v=v_0+(v_1-v_0)(u-u_0)/(u_1-u_0)\).
Round the digitized source values to 0.1 in axis units before conversion;
this resolution is for reconstruction, not experimental precision.
Intermediate major ticks reproduce their labels within 0.2 axis units.
The dashed lines plot at about 932.9 K by the axes, within 0.7 K of the
933.47 K annotation. The digitization uses the numerical ticks, not a
shift to the dashed line. Exclude centers overprinted by later literature
symbols (conservative symbol bounding boxes plus half the stroke),
error-bar strokes, or the Fig. 1 legend. The red fit strokes are evaluated
separately for `fit_overprint`; no ordinate was sampled from a fit line.

## Published reductions and other properties

Table I (printed p. 3040 / PDF p. 5) fits \(y=a+bT+cT^2\), \(T\) in K.
For the archived enthalpy and density quantities the source functions are:

| Property and units | Table I equation | Reported interval (K) |
|---|---|---|
| Pulse solid \(D\), kg/m³ | \(2648+0.322T-4.99\times10^{-4}T^2\) | 592–933.47 |
| Pulse liquid \(D\), kg/m³ | \(2670-0.299T\) | 933.47–1680 |
| EML liquid \(D\), kg/m³ | \(2553-0.267T\) | 933.47–1495 |
| Pulse solid \(H\), kJ/kg | \(-379+1.199T\) | 712–933.47 |
| Pulse liquid \(H\), kJ/kg | \(48+1.127T\) | 933.47–1491 |

The source fitted these coefficients; no optimization was performed during
ingestion. [Table II](Leitner2017-table-II.csv) retains all 24 rows,
printed Celsius values, blanks, asterisks, and both 933.47 K branches.
These are evaluations of the source fits. Preserve the printed asterisks
also above melting and the extrapolated 1500 K enthalpy past the Table I
1491 K range. Table III's **This work** entries \(740,1100,360\) kJ/kg
and \(1.127\) kJ/(kg·K) are reductions of the same enthalpy trace:
[fusion gap](../datasets/1-unary/Al/evaluated/AL-DH-FCC_A1-LIQUID-Leitner2017-table-III.json)
\(9712.8\) J/mol Al and
[liquid slope](../datasets/1-unary/Al/evaluated/AL-CPM_SLOPE-LIQUID-Leitner2017-table-III.json)
\(30.40646\) J/(mol Al·K) are archived disabled. Neither is an
independent anchor or \(C_p\) observation.

Figure 2 has initial-geometry electrical resistivity and its
expansion-corrected reduction. Figures 4–5 estimate thermal conductivity
and diffusivity from resistivity, heat capacity and density. Figure 6
has separate EML surface-tension experiments on samples the authors
consider oxygen-saturated. These transport and interfacial data have no
target in this unary thermochemistry/volume workflow; the Table II
reductions are transcribed without digitizing these figures. The
viscosity equation is evaluated literature and the critical point is
extrapolated from pulse density, with no additional observations.

## Citation and overlap audit

| References | Role |
|---|---|
| [4–6, 8, 53–54] | ITS-90 fixed-point definition, shadowgraph method, room-temperature density input, and apparatus/uncertainty studies. The CRC density anchor [6] is an assumed normalization. |
| [22–24] | Fig. 1 Peng et al. and Schmitz et al. are points produced from reported fits; Assael et al. is an evaluated density/viscosity guide for Al and Fe. Trace primary Al, [Al–Au](future-sources/Al-Au.md), and [Al–Si](future-sources/Al-Si.md) data separately. |
| [25–27] | Mills, Touloukian and Smithells are evaluated handbook comparisons; trace their input overlap. |
| [28–29] | Drotning's gamma attenuation and Gathers's 0.3 GPa isobaric expansion are primary leads. Gathers appears in both Fig. 1 and Fig. 3; enthalpy, resistivity and specific volume share an apparatus, and the pressure differs from the ambient-pressure sources. See [Cu](future-sources/Cu.md), [Sn](future-sources/Sn.md) and [Pb](future-sources/Pb.md) for separate specimens in these papers. |
| [33–38] | Fig. 3 and Table III reuse McDonald, Schmidt, Desai, Marchidan–Ciopec, Buyco–Davis and Ditmars. Their compared enthalpy zeros, bases, pressure and reductions may differ from Leitner's. Use the original records; the replots and Table III do not independently verify them. |
| [30–32, 39–41, 43–45] | Transport and surface-tension comparators. Distinguish the original observations and evaluated materials from both the Leitner measurements and the Wiedemann–Franz estimates. |

See the [Al checklist](future-sources/Al.md) for unresolved sources. The
paper reports primary data for elemental Al only.

## Validation

Checked the 500 marker centers and axis conversions against the vector
paths, overlaid the selections on the rendered figures, and compared
all 216 Table II cells (including blanks and flags) with the rendered
and positioned PDF text. Verified all JSON conversions, pressure and
reference metadata, and disjoint selection by original marker. The loader
returns one of the seven records by default and all seven with disabled
records included. `espei --check-datasets datasets` passed.
