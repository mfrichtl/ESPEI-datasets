# Kramer–Nölting (1972): calorimetry and inferred disorder

W. Kramer and J. Nölting, [“Anomale spezifische Wärmen und Fehlordnung
der Metalle Indium, Zinn, Blei, Zink, Antimon und Aluminium”](https://doi.org/10.1016/0001-6160%2872%2990070-3),
*Acta Metallurgica* **20**(12), 1353–1359, `KramerNoelting1972HeatCapacity`.
The supplied PDF starts on printed p. 1353 (PDF p. 1) and has SHA-256
`4b1dc29819f6043cc7699169a3898f38f3b2a3abfc2496942302fecae9fefc4c`.

## Measured heat capacities

Section 3 and Fig. 1 describe continuously heated adiabatic calorimetry,
with approximately constant heating power, a platinum resistance
thermometer, active tracking by the shield, and a separate empty-holder
run. All specimens came from HEK, Lübeck (purities as stated by the
authors; no impurity breakdown). The paper reports better than 0.2%
reproducibility for an individual series and agreement within 0.3%
with NBS alumina calorimetry over 200–950 K. These are instrument
checks, not individual metal observation uncertainties. The 1% bars
shown on several panels are scale bars. The temperature scale is
unspecified. The authors state 1 atm for the thermodynamic reduction
path in §2(c); the stored calorimetry pressure is nominal 101325 Pa,
with no pressure correction.

The [marker transcription](KramerNoelting1972-figure-markers.csv) and
[axis calibration](KramerNoelting1972-figure-calibration.csv) preserve
centers and calibration ticks in the native **2280 × 3150 px** scans
extracted with `pdfimages -png`. Coordinates start at the upper left
of each page image, x increasing rightward and y downward. For each
axis, regress the tick values on the saved pixel coordinate with an
intercept. The unlabeled 100 K intermediate ticks in Fig. 7 lie
midway between its printed 200 K labels. Use the resulting linear
map on each selected marker center. Maximum tick residuals are 1.9 K and
0.020 J/(mol·K) after conversion. This characterizes calibration
scatter, not measurement accuracy; moving a center by three pixels
changes the Al reading by about 2.4 K horizontally or 0.05 J/(mol·K)
vertically. Values are stored to 0.1 K and 0.01 J/(mol·K) to retain
the extraction without claiming that precision.

Open circles were identified by the enclosed white region or by matching
the ring outline and checking the centers against the rendered plots.
The one separately resolved Sb symbol without a usable automated center
was placed from its visible outline. Only identifiable centers were
retained; clipped or unresolved overlaps were skipped, especially at the
Sn, Zn and Sb melting boundaries. Solid lines, linear backgrounds,
axis arrows, and endpoints inferred from the melting labels were not
sampled. No original numerical \(C_p\) table or run-by-run identifiers
appear in this paper. The points on a panel are samples of a continuous
calorimetric series and should share a source weight.

Figures 2 and 6 use the left molar ordinate (a gram-atom is one mole
of atoms; the Celsius degree in Fig. 2 is a temperature interval).
Figures 3–5 and 7 use \(C_p/R\), multiplied by
\(R=8.31446261815324\ \mathrm{J\,mol^{-1}\,K^{-1}}\). Fig. 2 and
Fig. 6 also have right axes in \(C_p/(3R)\); the right axes are not
additional measurements. Figure 7 shows a distinct lower branch of
open circles to the right of the 933 K melting line, supporting the
liquid assignment. There is no point at exactly 933 K, no undercooled
branch, and no separate liquid series resolved for the other metals.

| Figure (printed/PDF page) | Element and phase | HEK purity (%) | Plotted melt marker (K) | Selected markers | Extracted range (K) |
| --- | --- | ---: | ---: | ---: | --- |
| 2 (1356/4) | Sn, `BCT_A5` (white tin) | 99.999 | 505 | 55 | 182.5–502.4 |
| 3 (1356/4) | In, `TETRAGONAL_A6` | 99.998 | 429.8 | 44 | 184.7–426.7 |
| 4 (1356/4) | Pb, `FCC_A1` | 99.995 | 600.6 | 72 | 179.8–598.2 |
| 5 (1356/4) | Zn, `HCP_A3` | 99.999 | 693 | 48 | 328.1–686.2 |
| 6 (1357/5) | Sb, `RHOMBOHEDRAL_A7` | 99.9999 | 904 | 59 | 331.4–892.5 |
| 7 (1357/5) | Al, `FCC_A1` | 99.999 | 933 | 91 | 326.2–928.7 |
| 7 (1357/5) | Al, `LIQUID` | 99.999 | 933 | 10 | 941.0–1008.7 |

Seven enabled `CPM` records contain the 379 selected markers, including
the original sub-298.15 K coverage for Sn, In, and Pb. For Al the
records match the existing ordered `AL:VA` FCC and unary `AL` liquid
configurations. The other phase labels identify nominally pure phases
without assuming a database-specific sublattice model. Direct fitting
must explicitly select these rows; adding the records does not change
the established Al fit or the role of its holdouts.

## Aluminum liquid crosswalk

The ten liquid markers give **30.74–31.41 J/(mol·K)**. The first
and last resolved points are **31.41 at 941.0 K** and
**30.85 at 1008.7 K**, with small reversals within the series.
[Schmidt et al., Table 2](Schmidt1970-aluminum-tungsten-calorimetry.md)
report **29.9 J/(mol·K)** at both 950 and 1000 K. Nearby
Kramer–Nölting markers are **31.30 at 953.2 K** and
**30.74 at 1001.2 K**, respectively. The
[Desai evaluated liquid value](Desai1987-aluminum-thermochemistry.md#crystal-and-liquid-calorimetry)
is **31.757 J/(mol·K)**; his statement of agreement with [61] does
not make his recommendation an observation from this paper. The
primary figure is broadly intermediate between Schmidt and Desai
in their short shared interval. It supplies no evidence above
1009 K and cannot determine the slope of high-temperature liquid
enthalpy from [McDonald](McDonald1967-aluminum-drop-calorimetry.md).
Schmidt's Fig. 1 labels a Nölting private communication; any overlap
with the Kramer–Nölting FCC series remains unresolved. Do not count
the Schmidt or [Bigdeli](Bigdeli2019-fcc-aluminum.md#evidence-and-citation-crosswalk)
replots as additional observations.

## Disorder reductions and shared evidence

The [table transcription](KramerNoelting1972-disorder-tables.csv)
preserves Tables 1–2 on printed p. 1358 (PDF p. 6), including the
printed uncertainties, rounded eV equivalents, and literature
self-diffusion comparison column. Table 1 uses the excess over an
extrapolated low-temperature linear \(C_p\) background. With
temperature \(T\) in K, \(E_f\) a temperature-independent molar
disorder energy, and \(\gamma_0\) a dimensionless prefactor, the
paper's dilute-disorder assumptions (Eqs. 10–12) give

$$
\gamma(T)=\gamma_0\exp[-E_f/(RT)],\qquad
\Delta C_p=\frac{E_f^2\gamma_0}{RT^2}\exp[-E_f/(RT)].
$$

The authors obtain \(E_f\) from the slope of the log excess times
\(T^2\) versus reciprocal temperature, and the melt fraction from
the total anomalous heat divided by \(E_f\). The activation energies
in the last column are diffusion comparators, not \(E_f\). The
quoted energies in Zn and Sb have two entries each; the second
of each pair is unreferenced in the table. Ref. 9 is printed twice
in the bibliography (Nachtrieb–Handler and Frenzel, both Pb).

Figure 11 shows the measured Al \(C_p\) again as curve I. Curves II
and III are **derived** from the same heat capacity and elastic/
expansion inputs, with a fixed lattice parameter (II, \(C_v^R\))
and fixed macroscopic volume (III, \(C_v^M\)), respectively. The
paper gives the reduction along the 1-atm path (Eqs. 1 and 3):

$$
C_p-C_v=\frac{TV\alpha^2}{\kappa_T},\qquad
\kappa_T^R\simeq \kappa_T^M\frac{C_v^M}{C_v^R}.
$$

Here \(V\) is molar volume, \(\alpha\) denotes the expansion term
and \(\kappa_T\) the isothermal compressibility; \(R\) and \(M\)
as superscripts refer to lattice and macroscopic reductions.
The source calls \(\alpha\) linear in the prose below Eq. 1,
whereas the usual molar relation uses volumetric expansivity
(three times linear for cubic Al). The bracket in printed Eq. 2
is also \(R-M\) in the expansion terms, whereas subtraction of
Eq. 1 for \(C_v^R-C_v^M\) gives the opposite bracket. Neither
ambiguity is silently corrected to generate new data. The authors
report only 0.041 J/(mol·K) difference near melting between the
path result and their isochore through the volume at 600 K. They
interpret the difference of the two Al reductions as vacancy heat
capacity; that interpretation depends on their expansion and
compressibility assumptions. No fitted coefficients or extra
calorimetric points are extracted from Fig. 11 or the dependent
Arrhenius plots (Figs. 8–10 and 12).

The Al formation energy prints as **18.2 kcal/mol** in both
tables; the inferred melt fraction changes from **0.0022** in
Table 1 to **0.00103** in Table 2. The latter table quotes
Simmons–Balluffi's **0.00094** for comparison. The two fractions
from this work are alternative reductions of the same calorimetry.
The 14 author-derived records are disabled. Energies use
4184 J/kcal and fractions use the printed \(\gamma\cdot10^3\)
divided by 1000. The Simmons–Balluffi and diffusion quotations
remain separate in the transcription. The
[Kraftmakher Table 4 entries under ref. 69](Kraftmakher1998-vacancies.md#secondary-tables-and-shared-evidence)
restate Table 1, including Al's **22** in \(10^{-4}\) units,
and do not supply a second source of vacancy targets.

## Citation and overlap audit

| Kramer–Nölting reference | Scope and follow-up |
| --- | --- |
| 1–3 | Jost (*Forsch. Fortschr.* **26**, 3, 1950), Christy–Lawson (*J. Chem. Phys.* **19**, 517, 1951), Seeger and Kraftmakher–Strelkov (Jülich vacancy proceedings, 1970), and `Noelting1970DisorderReview` are method or review leads. Check their reduction assumptions and possible precursor reporting before using any tabulated values. |
| 4–5 | `SimmonsBalluffi1960AlVacancies` and `GerlichFisher1969AlElasticity` supply Al expansion/elasticity inputs; the former is also the quoted Table 2 comparator. See the [Gerlich–Fisher source audit](GerlichFisher1969-aluminum-elasticity.md). |
| 6 | `Noelting1963AdiabaticCalorimeter` is the apparatus precursor. Identify the heater and thermometry conventions and distinguish its original configuration from the modified 1972 holder. |
| 7–12 | Table 1 diffusion leads: `EckertDrickamer1952InDiffusion`, Lazarus (*Solid State Phys.* **10**, 116, 1960; Sn secondary locator), `NachtriebHandler1955PbDiffusion`, `Frenzel1966PbDiffusion`, `ShirnWajdaHuntington1953ZnDiffusion`, Huntington–Ghate–Rosolowski (*J. Appl. Phys.* **35**, 3027, 1964; Sb, names misprinted), and `StoebeEtAl1965AlDiffusion`. Trace the temperature intervals, orientations, and barriers in the originals. Verify the printed Al 32–34 kcal/mol attribution against the pure-metal and alloy NMR reductions. |
| 13–14 | Gopal, *Specific Heats at Low Temperatures* (1966), p. 63, is the Al electronic-slope comparison; Eshelby, *Acta Metall.* **3**, 487 (1955), is an elastic point-defect framework. These do not supply new calorimetry. |
