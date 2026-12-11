# Darken–Ryba (1979): ferrite carbon uptake and Fe–Cr–C calculations

[EPRI-AF-1176](https://www.osti.gov/biblio/5775692), Research Project 838-1,
September 1979 interim report for December 1977–November 1978. L. S. Darken
and E. R. Ryba, with M. Small, Pennsylvania State University for the
Electric Power Research Institute. DOI `10.2172/5775692`, BibTeX
`DarkenRyba1979`. The [42-page OSTI scan](https://www.osti.gov/servlets/purl/5775692)
has SHA-256 `938eb6ff0c192a78253bc91741cba7b37f0be99063e664bcfc507d31c3b84e90`.
PDF page numbers below are one-based.

## Report inventory

| Printed pages (PDF) | Evidence and disposition |
| --- | --- |
| Front matter and pp. S-1–S-2, 1-1 (1–15) | Scope, qualitative observations and summary of the same experiments. No additional quantitative series or Nelson diagram reproduced. |
| §§2.1–2.3 and Figs. 1–3, pp. 2-1–2-6 (16–21) | Equipment, specimen preparation and measurement/assay procedures. Fig. 3 is 600× metallography of the four reduced pellet types; no calibrated length bar, quantitative porosity or post-carburization phase inventory. The roughly 10 h reduction time describes preparation, without a paired reduction series. |
| §3 and Figs. 4–5, pp. 3-1–3-4 (22–25) | 65 balance readings and eight separate LECO assays. Two Chipman symbols and six drawn line endpoints/knees are separate comparisons. |
| §4, pp. 4-1–4-6 (26–31) | Fig. 6 replots a partial Woodhead–Quarrell section. Table 1 reproduces 30 separated-constituent assays. Exchange and Gibbs–Duhem calculations use those same assays. |
| §4, pp. 4-7–4-16 (32–41) | Table 2 gives 30 derived rows and one missing carbon activity. Figs. 7–12 are dependent plots, including the two calculated methane-pressure plots and the Cr–Fe regular-solution projection. |
| §5, p. 5-1 (42) | Seven bibliography entries. Citations [8–9] in §4 are absent from the printed bibliography. |

## Figs. 4 and 5: experimental markers

The specimens were porous pellets made from Fe₂O₃ or mixtures of Fe₂O₃
and Cr₂O₃ targeting 1, 2 and 3 wt% Cr. They were partially sintered in air
at 1300 °C and reduced in H₂ at 1000 °C. The nominally pure control and
alloy Cr contents are preparation labels; pellet-specific purity and Cr
analyses are absent. The report gives a furnace zone uniform to about
±1 °C and control within ±2 °C. It identifies two balances, without
assigning them to markers. The reduced pellets were held in purified H₂
at test temperature until the balance reading stopped changing; the
authors regarded the pellets as then essentially free of C, N and O.
Gas flow was momentarily stopped for each balance reading to remove
dynamic buoyancy, and a static buoyancy correction was applied.
Neither a residual-carbon blank at that zero nor the run-level pellet
masses, equilibration times and buoyancy corrections are tabulated.

- **Fig. 4, 700 °C (973.15 K):** the filled circles track pure Fe, open
  circles 1 wt% Cr, filled squares 2 wt% Cr, and open squares 3 wt% Cr.
  Assignment follows the labelled series, including symbols partly
  crossed by the drawn lines. The prose says that both carburization
  and decarburization are included; there is no symbol key or specimen
  sequence identifying which direction applies to each point. The
  low-gain branch has 12, 14, 13 and 7 markers, respectively. Another
  2, 1, 2 and 1 are in the high-gain region beside the vertical
  branches, where §3 calls the onset of carbide formation likely
  supersaturated. The four drawn knees are readable, but are not
  measured onsets or ferrite solvi. Two Cr-bearing symbols immediately
  before the knees (4-Cr1-14, 4-Cr2-13) remain on the low-gain side by
  plot position; their equilibrium status close to the rise is
  unverified. The nominally pure Fe series approaches unit activity
  from below (largest low-branch point approximately 0.94 and
  152 ppm balance gain). There was no direct graphite-buffered
  endpoint.
- **Fig. 5, 600 °C (873.15 K):** four balance markers for pure Fe and
  nine for 1 wt% Cr, all carburization. The four open circles in each
  composition series are carbon assays of separately treated pellets
  held for 30 h and then crushed and assayed in several portions on a
  LECO carbon–sulfur analyzer. Their ordinate is total carbon in mass
  ppm read on the shared gain scale. The individual portions, assay
  blank, and evidence of equilibration at 30 h are unreported. The
  two standards were 0.002 and 0.0042 wt% C (20 and 42 mass ppm).
  All four pure-Fe assays and the lowest Cr-bearing assay are below
  the lower reported standard. The shared figure legend symbol is
  excluded. No precipitation branch is assigned to Fig. 5; the
  narrative says no carbide formation was observed in this series.
- The `+` symbols labelled **Chipman (α-Fe)** at roughly unit activity
  are reproduced as labelled (about 170 and 25 ppm at 700 and 600 °C).
  The exact Chipman equation or reasoning for plotting each symbol is
  not specified. These markers are distinct from the separate
  Chipman-derived integration anchor on p. 4-6. The fitted lines are
  represented by the drawn origin and line endpoints or knees, with no
  synthetic observations or new least-squares estimate. Section 3
  describes a linear least-squares comparison and quotes the cluster
  model \(w_C=w_C^0[1+2(k-1)N_{\rm Cr}]\) at fixed carbon activity,
  with \(w_C,w_C^0\) the alloy/Fe carbon amounts on a common mass
  basis, \(N_{\rm Cr}\) the host Cr mole fraction and \(k\) a ratio of
  interstitial occupancies near Cr and Fe. The report gives no numerical
  \(k\) or per-series fitted coefficients.

The [pixel transcription](DarkenRyba1979-figures-4-5.csv) uses just one
center per visible marker, preserving the symbol, nominal composition and
branch separately from the drawn lines. The shared origin is where the
lines meet, with no resolvable observation; the arrows and line ends
above the knees are not read as markers. IDs are in composition and
left-to-right series order, not experimental order. A symbol might hide a
coincident result; no replicate multiplicity is implied. Graphical
resolution is about 0.005 activity and 1–2 ppm, distinct from measurement
uncertainty. A row ID shared by the CSV and JSON identifies the same
point.

### Activity reference and eligibility

The experimental section specifies \(C+2H_2=CH_4\) and gas mixtures made
with volume–time calibrated capillaries. The manometers in Fig. 1 control
feed pressure heads. Fig. 2 and §2.1 show a reaction tube venting through
an exhaust shared with the balance He chamber. Neither supplies the
absolute pressure at the specimen. The graphite convention is suggested
by the comparator near unit activity and is explicit in §4 for the
*calculations*. The paper does not give the per-run gas flows or assayed
gas compositions, the standard pressure, or the methane equilibrium
constant used to set the Fig. 4–5 scale.

For a graphite-referenced reduction, \(a_C=(f_{\rm CH4}/p^\circ)/
[K_p(T)(f_{\rm H2}/p^\circ)^2]\), with \(K_p\) for the formation
reaction as written and fugacities in the same units as \(p^\circ\).
The 1 atm **hydrogen** pressure used for the Fig. 8 calculation is not
the total pressure of the Fig. 4–5 experiments. The 1980 Small follow-up
confirms use of known methane-to-hydrogen mixtures in the programme and
discusses the reaction, but does not identify the Fig. 4–5 run settings
or give their calibration. The 1976 [programme summary
FP-274-SR](https://doi.org/10.2172/7228072) is a project-description
source, distinct from the November 1976 RP838-1 work cited as [2].

The balance ordinate is \(q=10^6\Delta m/m_0\) in ppm of initial reduced
alloy. If the full gain were dissolved C and the initial carbon mass
fraction \(w_{C,0}\) were known, the final mass fraction would be
\(w_C=(w_{C,0}+10^{-6}q)/(1+10^{-6}q)\). A LECO reading in mass ppm
would instead give \(w_C=10^{-6}q\) for total carbon. Convert to atomic
fractions by \(X_i=(w_i/M_i)/\sum_j(w_j/M_j)\), with \(M_C=12.011\),
\(M_{\rm Cr}=51.9961\), \(M_{\rm Fe}=55.845\) g/mol. A gas-buffered
single-phase comparison also requires establishing that the assay or
gain represents dissolved carbon in ferrite alone. These conversions
are not used to populate an absolute ferrite \(X_C\) for Figs. 4–5;
the JSONs retain only the nominal carbon-free Fe/Cr host fractions as
indexing. ESPEI does not natively fit the mass-gain observable.

### Conditional pure-Fe comparison at 700 °C

Use the 12 [Fig. 4 low-gain pure-Fe markers](../datasets/2-binary/C-Fe/activity/BCC_A2/C-FE-WEIGHT_GAIN_PPM-DarkenRyba1979-fig-4-low-gain.json)
as a gas-buffered comparison on the reported \(a_C\) scale. The Chipman
α-Fe marker near \(a_C=1\) supports treating the scale as graphite-relative.
Use `AC_C_PLOT` as digitized, without a gas recalibration. The absence of
run gas records limits verification of the scale and its uncertainty.

At \(T=973.15\,\mathrm{K}\) and **nominal model pressure** \(P=101325\,\mathrm{Pa}\),
solve for carbon on the dilute single-phase `BCC_A2` branch at each
reported \(a_C\), with
\(\mu_C^{\rm BCC}-\mu_C^{\rm graphite}=RT\ln a_C\) and pure graphite at
the same \(T,P\). The chemical potentials are per mole of carbon and
\(R\) is the molar gas constant. For predicted atomic fraction \(X_C\), use
\(w_C=X_C M_C/[X_C M_C+(1-X_C)M_{\rm Fe}]\). Assuming negligible starting
carbon at the hydrogen-treatment plateau and that all gain is dissolved C,
compare the predicted \(q=10^6w_C/(1-w_C)\) in ppm of initial pellet mass
with `WEIGHT_GAIN_PPM`. The experimental pressure remains unknown (`P=-1`
in the source record); the nominal model pressure does not imply a
pressure correction or a pressure assignment to the runs.

Use only these 12 measured markers for this comparison. The precipitation
branch, Chipman comparators, drawn lines, and [600 °C LECO assays](../datasets/2-binary/C-Fe/activity/BCC_A2/C-FE-LECO_C_PPM-DarkenRyba1979-fig-5.json)
are separate records. The LECO assays report total carbon in different
pellets and all four pure-Fe values are below the lowest reported standard.
The Fig. 4 comparison supplies no direct graphite-solvus observation and
stays disabled for ESPEI fitting.

## Fig. 6 and Tables 1–2: inherited data and reductions

- **Fig. 6:** the [segment transcription](DarkenRyba1979-figure-6.csv)
  preserves graph geometry at 700 °C. The C-axis basis is inferred as
  atomic from the heights of the stoichiometric carbide loci; the axes
  do not say so. Geometry is preserved as drawn, without snapping the
  lines to nominal carbide stoichiometry or interpreting a drawn zero
  on the Fe–Cr edge as an assayed ferrite carbon endpoint. The `σ`
  label lies on the base between two boundaries. Darken–Ryba question
  boundary locations; no measured endpoint symbols or independently
  verified original coordinates are available from this replot.
- **Table 1:** [30 rows in printed order](DarkenRyba1979-table-1.csv):
  five Kuo M₃C, eleven Jellinghaus–Keller M₇C₃, twelve
  Jellinghaus–Keller M₂₃C₆ and two Kuo M₂₃C₆. Each carries bulk C/Cr,
  anneal duration, ferrite Cr and carbide C/Cr. The authors say
  ferrite and carbide were separated and assayed after anneal at
  700 °C. Keep the individual durations (including the printed
  250 h in IIIa-05, despite the 260 h lower bound in the narrative).
  The JSON uses atomic fractions from the bulk and carbide assays
  with Fe by balance. Ferrite C is missing; no atomic-fraction
  ferrite endpoint or ZPF is fabricated. IIIa-01 has 3.72 wt% bulk Cr
  below both the ferrite and carbide Cr contents, inconsistent with
  mass balance for only those two listed phases. Preserve the
  printed number pending verification in the original.
- **Table 2:** [all columns and the blank](DarkenRyba1979-table-2.csv)
  match Table 1 in group/row order, including II-08 and II-09 being out
  of Cr order. II-09 prints occupancies 0.769 and 0.331 (sum 1.100);
  IIIb-01 has \(a_C=0.17\) despite lying beyond the 0.04 integration
  anchor in \(a_{\rm Cr}\); IIIb-02 leaves \(a_C\) blank beyond the
  stated upper integration limit. I-04 and I-05 give different \(a_C\)
  at the same printed \(N_{\rm Cr},a_{\rm Cr}\). The first tabulated
  \(a_{\rm Cr}\) in both the M₇C₃ and M₂₃C₆ groups falls below the
  corresponding stated lower integration limit. No values were
  repaired or extrapolated. Bulk conditions in the archived table
  identify the underlying specimens; the Cr mole fractions and
  carbide metal-site occupancies in Table 2 are different quantities.

The report uses \(\mathrm{Cr(bcc)}+\mathrm{Fe}C_x=
\mathrm{Fe(\alpha)}+\mathrm{Cr}C_x\), with \(x=1/3,3/7,6/23\)
carbon atoms per metal atom and pure carbide ends for carbide
activities. In its approximation,
\(a_{\rm Fe}=N_{\rm Fe}\), \(a_{\rm Cr}=\gamma_{\rm Cr}N_{\rm Cr}\),
\(\ln\gamma_{\rm Cr}=\alpha N_{\rm Fe}^2\),
\(N_{\rm Fe}=1-N_{\rm Cr}\) on the carbon-free host, and carbide
activities equal metal-site fractions \(\theta_i\). The quoted
\(\alpha=2\) at 560 °C and the Table 2 coefficients are consistent
with \(\alpha(T)=2(833.15\ {\rm K})/T\) at 973.15 K. Then
\(K_{\rm ex}=N_{\rm Fe}\theta_{\rm Cr}/
(a_{\rm Cr}\theta_{\rm Fe})\) and the report integrates
\[
\frac{d\ln a_C}{da_{\rm Cr}}=
-\frac{\theta_{\rm Cr}/N_{\rm Cr}-1}
       {x\,N_{\rm Fe}\gamma_{\rm Cr}}.
\]
All activities, occupancies, integrands and constants here are
dimensionless. The reported \(a_{\rm Cr}\) intervals and starting
\(a_C\) are 0–0.038 / 1.253 (M₃C, Chipman anchor), 0.059–0.249 /
0.549 (M₇C₃), and 0.30–0.60 / 0.04 (M₂₃C₆). The M₃C integrand is
treated as roughly constant; the other two use \(b_1+b_2/a_{\rm Cr}
+b_3/a_{\rm Cr}^2\), with numerical coefficients and fit weights not
reported. The integration and graphical evidence were archived as
published, without refitting. The report also cites the JANAF
Cr₇C₃ formation free energy without printing its numerical value.

## Figs. 7–12: graphical comparisons

[Marker and line-end transcription](DarkenRyba1979-figures-7-12.csv):

| Fig. (PDF page) | Scope |
| --- | --- |
| 7 (36) | The selected calculated carbon activities and the rounded graph of \(a_C\) vs ferrite Cr at 973.15 K. Includes the zero-Cr anchor; the plot is not a complete replot of Table 2. |
| 8 (37), 9 (38) | Calculated methane pressure vs ferrite Cr at \(p_{\rm H2}=1\) atm and vs external \(p_{\rm H2}\) at 1 wt% Cr in ferrite, respectively. The Fig. 9 caption calls it an alloy; p. 4-7 specifies ferrite composition. Under the calculation's ideal pressure approximation \(p_{\rm CH4}/p^\circ=K_p\,a_C(p_{\rm H2}/p^\circ)^2\); no gas nonideality correction was applied. The Fig. 8 zero-Cr intercept and Fig. 7/Table 2 anchor imply \(K_p\) near 0.14 if the gas standard is 1 atm. This is a graphical inference about the calculation, not verification of the experiment's gas settings or calibration. Fig. 9 low pressures are especially sensitive to line and origin placement. |
| 10 (39), 11 (40) | Model diagnostics \(a_{\rm CrC_x}/K=a_{\rm Cr}a_C^x\) against \(\theta_{\rm Cr}\) for M₇C₃ and M₂₃C₆. \(K\) is for \(\mathrm{Cr(bcc)}+x\,\mathrm{C(graphite)}=\mathrm{Cr}C_x\); it differs from Table 2's \(K_{\rm ex}\). Under the diagnostic's ideal assumption \(a_{\rm CrC_x}=\theta_{\rm Cr}\). The line at unit occupancy reads about 0.082 for M₇C₃ and 0.18 for M₂₃C₆; these are extrapolations, not pure-carbide measurements or JANAF values. Only distinct apparent marker centers are picked; there are close/merged symbols near \(\theta_{\rm Cr}\approx0.78\) in both figures. No exact marker-to-table crosswalk is claimed. |
| 12 (41) | The Cr activity model projected onto binary Cr–Fe, including the Raoult line \(a_{\rm Cr}=N_{\rm Cr}\) and the visible end of the regular-solution line. The plotted values are dependent on the same model used in Table 2; they are not binary activities measured in an Fe–Cr experiment. |

### Reproduce the graphical readings

Use `pdftoppm -r 160 -png` on the cited snapshot, keeping the rendered
page orientation and pixel coordinates (origin top left). The two
end ticks or vertices below define axis vectors from the origin.
Solve the two-dimensional affine coordinate system using those vectors
scaled to the listed axis values. The axes are linear. For the Fig. 6
triangle, the vectors directly return \(X_{\rm Cr},X_C\). For points drawn
on an edge, set its missing component to zero and close the fractions
after rounding. In Figs. 10–11, assign the ideal lines' end readings to
zero and unit occupancy; the sketched ends differ from those ticks by
a few pixels. Lines and plotted calculated markers remain distinguishable
by the CSV `kind` column.

| Fig. | Origin px | Positive x axis px → value | Positive y axis px → value |
| --- | --- | --- | --- |
| 4 | (416, 931) | (1462, 926) → 1.2 activity | (417, 225) → 240 ppm |
| 5 | (422, 802) | (1310, 799) → 1.0 activity | (422, 496) → 100 ppm |
| 6 | (221, 1114) | (1133, 1114) → Cr vertex | (668, 356) → C vertex |
| 7 | (320, 985) | (1464, 987) → 5 wt% Cr in ferrite | (321, 177) → 1.4 activity |
| 8 | (371, 955) | (1455, 950) → 5 wt% Cr in ferrite | (371, 307) → 0.18 atm CH₄ |
| 9 | (463, 919) | (1469, 909) → 200 atm H₂ | (457, 220) → 2400 atm CH₄ |
| 10 | (416, 1037) | (997, 1038) → unit Cr occupancy | (414, 465) → 0.10 activity/K |
| 11 | (393, 1146) | (970, 1146) → unit Cr occupancy | (390, 459) → 0.24 activity/K |
| 12 | (333, 1077) | (1486, 1076) → 0.24 Cr mole fraction | (335, 209) → 0.6 activity |

## Citation and overlap audit

| Report ref. | Identification and remaining work |
| --- | --- |
| [1] | `McKewan1960` supplied the oxide reduction procedure. Primary Fe-oxide reduction kinetics lead, not a carbon alloy measurement. |
| [2] | November 1976 EPRI RP838-1 report. Cited for the cluster model; exact edition/scan still needed. Later report `Small1980Clusters` cites February, May, August and November 1979 project reports and includes model reductions of Cr and Mo experiments with a pure-Fe control. Check overlapping campaigns rather than counting the later estimates again. |
| [3] | `WoodheadQuarrell1965`, the Climax Molybdenum monograph. Recover its original Fig. 6 counterpart and basis; trace any overlaps with its carbide studies and the sources of the reproduced section. |
| [4] | Existing `Chipman1972`. [Table V](C-Fe-cementite.md#chipman-1972-table-v) already archives the evaluated Fe₃C thermochemistry. Check the exact selection and graphical comparator in the original; do not count the two `+` symbols or \(a_C=1.253\) as new experiments. |
| [5] | Existing `JANAF1971`, second edition. Trace the Cr₇C₃ calculation and uncertainty to the 1971 sheet; the separately revised [NIST Cr₇C₃ page](https://janaf.nist.gov/tables/C-140.html) is not a substitute for that edition. |
| [6] | `Kuo1953Carbides`, the seven rows copied here. The primary paper may also supply Mo/W carbide data; those are not in Darken–Ryba. Verify before assigning additional systems or counting new rows. |
| [7] | `JellinghausKeller1972Carbides` supplies 23 rows copied here. Verify source alloy IDs, ferrite assay mass balance and phase tests against the original. |
| [8] | Williams (unlisted), Fe–Cr miscibility-gap input. Williams–Paxton (1957), *J. Iron Steel Inst.* **185**, 358–374, and Williams (1958), *Trans. TMS-AIME* **212**, 497–502, are plausible leads; the exact cited document is unresolved. |
| [9] | Richardson (unlisted), ideal (Fe,Mn)₃C occupancy analogy. Likely `Richardson1953Carbides`, distinct from `Richardson1953` (Richardson–Dennis liquid activity measurements). |

Records are under [C–Fe](../datasets/2-binary/C-Fe),
[C–Cr–Fe](../datasets/3-ternary/C-Cr-Fe),
[C–Cr–Fe–H](../datasets/4-quaternary/C-Cr-Fe-H) and
[Cr–Fe](../datasets/2-binary/Cr-Fe). All are disabled with the source
or applicability reason recorded. Custom outputs describe the
reported quantities; none substitutes for an enabled `ACR_C`, `ZPF`
or formation thermochemistry record. `P=-1` is an archival index for
unknown/inapplicable total pressure. See the system checklists for
[C–Fe](future-sources/C-Fe.md#ferrite-and-gas-reference-checks),
[C–Cr–Fe](future-sources/C-Cr-Fe.md),
[C–Cr–Fe–H](future-sources/C-Cr-Fe-H.md),
[Cr–Fe](future-sources/Cr-Fe.md), and [C–Cr](future-sources/C-Cr.md).
