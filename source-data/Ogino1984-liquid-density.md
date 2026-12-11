# Ogino, Nishiwaki and Hosotani (1984): liquid Fe–C density

*Density of Molten Fe–C Alloys*, *J. Japan Inst. Metals* **48**(10),
1004–1010, [DOI 10.2320/jinstmet1952.48.10_1004](https://doi.org/10.2320/jinstmet1952.48.10_1004).
BibTeX: `OginoNishiwakiHosotani1984FeCDensity`. The [J-STAGE PDF](https://www.jstage.jst.go.jp/article/jinstmet1952/48/10/48_10_1004/_pdf/-char/en)
and the reference copy had the same SHA-256,
`cc9d36703f120ed0467920eb1532d95203f9b63502b79e814589db6c40356495`.
Printed pp. 1004–1010 are PDF pages 1–7.

## Primary observations and conversion

Table 1 (p. 1004) reports eight alloy compositions. The alloys were prepared
from electrolytic iron and electrode graphite powder by vacuum induction
melting in alumina. The measurement is X-ray manometry, as in the
[companion pure-Fe paper, ref. 1](https://doi.org/10.2320/jinstmet1952.48.10_996)
(`OginoNishiwakiHosotani1984FeManometry`). The companion describes using
the change in liquid height versus the pressure difference between furnace
and tube; that pressure difference is part of the density measurement, not
a series of absolute state pressures. The companion lists purified Ar or
Ar–5% H₂; the alloy paper gives no run-to-gas assignments or absolute
measurement pressure. `P=101325` Pa is a nominal ambient index. No pressure
correction was made. The authors report that CO bubbles at the crucible or
tube wall limited the high-temperature range, with onset at lower
temperatures for higher C contents.

Figure 1 (p. 1005) gives the primary measured densities as markers; solid
lines are the authors' Table 2 least-squares reductions. The legend in the
0.08 mass% panel applies to the figure: run 1 filled circle, run 2 open
circle, run 3 open triangle. Each symbol center was read on a 325-dpi
`pdftoppm` render of PDF page 2 (2331 × 3287 px). The
[raw transcription](Ogino1984-fe-c-density.json) stores crop origins on
that render, local marker centers, and two tick intersections per axis
and panel (coordinates from the top left, increasing right and down).
Calibration uses the lower Kelvin axis and the ordinate in
\(10^3\ \mathrm{kg\,m^{-3}}\); the upper Celsius axis is a cross-check.
The digitizer resolves the two directions of the slightly skewed scan
using the stored tick vectors. Markers are in run order and then
left-to-right within each run; the figure does not give time order.
Temperatures and densities are rounded to the nearest K and kg/m³ for
storage. A few pixels of reading uncertainty correspond to roughly
2 K and 5 kg/m³; these are graphical resolution estimates, not
experimental error bars. Four markers touching the frames in the 2.95
and 4.10 mass% panels were left out because their centers cannot be
read cleanly. The extraction includes no sampled curves or inferred
measurements.

| Sample C (mass%) | C (at.% as printed) | Run 1 / 2 / 3 | Digitized \(T\) (K) | Table 2 \(\sigma\) (kg/m³) |
|---:|---:|---:|---:|---:|
| 0.08 | 0.37 | 5 / 4 / 2 | 1823–1933 | 27.5 |
| 0.29 | 1.33 | 4 / 3 / 9 | 1822–1924 | 14.8 |
| 0.68 | 3.01 | 3 / 4 / 5 | 1772–1923 | 18.4 |
| 1.05 | 4.70 | 5 / 3 / 5 | 1772–1922 | 24.3 |
| 1.55 | 6.82 | 7 / 5 / 6 | 1723–1867 | 21.1 |
| 2.00 | 8.67 | 5 / 2 / 5 | 1673–1812 | 20.7 |
| 2.95 | 12.38 | 4 / 3 / 5 | 1617–1788 | 23.0 |
| 4.10 | 16.58 | 5 / 5 / 2 | 1533–1712 | 21.9 |

Use the printed Table 1 atomic composition, \(x_C=(\mathrm{at.\%\ C})/100\).
The 0.68 mass% entry would give 3.085 at.% with the binary molar masses
below, compared with 3.01 at.% in the table. The discrepancy is unresolved;
both columns remain as printed. The O assay is transcribed under the printed
heading `10^-6 mass%` without reinterpreting it as ppm or adding O to the
binary model. No run-specific C/O assays or pointwise uncertainties are given.

At each plotted point, the conversion is
\[
V_m=\frac{(1-x_C)M_{\rm Fe}+x_CM_{\rm C}}{\rho},
\quad M_{\rm Fe}=0.055845,\quad M_{\rm C}=0.012011\ \mathrm{kg/mol}.
\]
With mass density \(\rho\) in kg/m³, \(V_m\) is the total volume per mole
of atoms in binary liquid Fe–C. `DENSITY` and `VM` carry the same
106 observations in eight pairs of files under
[`datasets/2-binary/C-Fe/volume`](../datasets/2-binary/C-Fe/volume);
only one representation of a marker should be used in an objective. All
are archived disabled: ESPEI does not fit mass density, and its native
volume step does not target the detached MQMQA Fe–C liquid. The `VM` files
can be selected explicitly for a detached volume assessment.

## Dependent quantities and reference conventions

- **Table 2 (p. 1005/PDF 2)** is archived in separate disabled binary and
  unary `DENSITY_MODEL_INTERCEPT` records. The published equation is
  \(\rho(T)=a+bT\), with \(a\) in kg/m³, \(b\) in kg/(m³ K), \(T\) in K,
  and \(\sigma\) in kg/m³. The printed ±σ is the series scatter, not a
  density term or a pointwise uncertainty. `T=0` indexes the regression
  intercept only; it is outside the liquid range and is not a prediction
  condition. The starred pure-iron row exactly repeats ref. 1 Eq. (2)
  (`9733 − 1.436 T ± 14.7`), so it contributes no new unary measurements.
- **Figs. 2 and 3 (p. 1005/PDF 2), Fig. 4 (p. 1006/PDF 3), and Fig. 8
  (p. 1009/PDF 6)** are withheld from the measurement records. Figure 2
  compares the authors' 1873 K density reduction against earlier series.
  Saitō–Sakuma is labeled 1973 K. Figure 3 converts to volume at 1873 K;
  the open-circle Lucas series has a separate pure-Fe intercept. For the
  high-C alloys even 1873 K is outside the digitized ranges. Figure 4 is the
  authors' 2023 K extrapolation (caption and §IV.2; the ordinate incorrectly
  retains 1873 K). Figure 8 is a thermal-expansivity comparison, dependent
  on the density temperature slopes, with Lucas and Olsson reductions.
  Its legend prints Olsson [6], but the text and Fig. 2 correctly point
  to [4]; [6] is Benedicks et al.
- **Ideal-volume reference (p. 1005, Eq. (1))** uses pure liquid Fe and
  an assumed liquid-carbon \(V_C=5.75\times10^{-6}\) m³/mol at 1873 K.
  The authors infer it from solid graphite expansion, starting at
  \(5.338\times10^{-6}\) m³/mol at 293 K, with an assumed 3% change on
  melting. It does not represent measured liquid C at ambient pressure.
  The abstract and conclusion put the \(V_m-V_\mathrm{id}\) sign change
  near 2.3 mol% C; the Fig. 3 discussion distinguishes about 3.5 mol% for
  their own series from about 2.3 mol% for Lucas. These are descriptions
  of reductions, with no extra observed composition or temperature.

**Table 3 (p. 1006/PDF 3)**: partial molar volumes in
units of \(10^{-6}\ \mathrm{m^3/mol}\). The 1873 K liquid entries use
\(\bar V_\mathrm{Fe}=V_m-x_C\,\partial V_m/\partial x_C\) and
\(\bar V_\mathrm{C}=V_m+(1-x_C)\,\partial V_m/\partial x_C\) from the
respective concentration curves. The boundaries label regimes, and the
range 8.8–10 is not an error bar. Solid values are references cited by
Ogino et al.; these are not new measurements of either phase.

| Source | Phase / regime | \(T\) (K) | \(\bar V_\mathrm{Fe}\) | \(\bar V_\mathrm{C}\) |
|---|---|---:|---:|---:|
| This work | Liquid, <2.3 mol% C | 1873 | 7.93 | 8.8–10 |
| This work | Liquid, 7–17 mol% C | 1873 | 7.94 | 3.65 |
| Reduced from Lucas [5] | Liquid, <2.3 mol% C | 1873 | 8.05 | 5.75 |
| Reduced from Lucas [5] | Liquid, 7–17 mol% C | 1873 | 8.10 | 2.75 |
| Trivedi–Pound [10] | α Fe | 298 | 7.092 | 6.390 |
| Trivedi–Pound [10] | γ Fe | 298 | 6.76 | 5.45 |
| Ridley–Stuart [11] | γ Fe | 298 | 6.871 | 3.91 |
| Ridley–Stuart [11] | γ Fe | 1000 | 7.203 | 3.76 |
| Hilliard [12] | γ Fe | 1000 | 7.17 | 4.47 |

**Regular-solution reduction (pp. 1006–1008/PDF 3–5, Figs. 5–7,
Table 4)**: \(G^\mathrm{ex}=x_\mathrm{Fe}x_M\Omega_{\mathrm{Fe}-M}\)
(Eq. (5)), and the volume deviation from the additive volume is
\(\Delta V=x_\mathrm{Fe}x_M\Phi_{\mathrm{Fe}-M}\) from Eq. (7), where
\(\Phi=(\partial\Omega/\partial P)_T\). Printed Eq. (8) uses \(\Omega\)
where the units and Eq. (7) require \(\Phi\). The Fe–C Gibbs comparison
in Fig. 6 uses both graphite and a hypothetical pure liquid-C reference.
The latter is a conversion using an adopted carbon fusion entropy of
28.5 J/(mol K) [19], not a measurement of a separate Fe–C Gibbs energy.
The roughly 52 kJ/mol magnitude read from Fig. 7 (negative on the plot)
is an estimate based on the cross-binary correlation, and the carbon
\(\Omega\) cell is blank in Table 4. Neither constrains a graphite-relative
BCC insertion term. Table 4's values (caption 1873 K; Fig. 5 and Fig. 7
label the Fe–Mn comparison 1823 K) are retained below as literature/model
reductions; there are no new non-Fe–C alloy measurements in this paper.
Both volume columns are in \(10^{-6}\ \mathrm{m^3/mol}\).

| System | \(\Omega\) (kJ/mol) | \(\Phi\) | \(V_M^\circ\) (as tabulated) | Volume sources |
|---|---:|---:|---:|---|
| Fe–Cu | 31 | 1.43 | 8.47 | [35], [36] |
| Fe–Mn | 44 | 0.78 | 9.81 | [37] |
| Fe–Al | −42 | −4.42 | 12.38 | [39] |
| Fe–Si | −105 | −3.77 | 11.37 | [5], [38] |
| Fe–C, >7 mol% C | — | −2.81 | 3.65 | This work, reuses the carbon partial volume from Table 3 |

## Citation and overlap audit

| Ogino ref. | Use in this paper and follow-up |
|---|---|
| [1] | The companion's primary pure-Fe manometer measurements and separate dilatometry are listed under [Fe](future-sources/Fe.md#liquid-density). The PDF inspected for the method and Eq. (2) has SHA-256 `67a204c021596587cf63abfa5697f4d24a8137bf42371b8cfcb00f9e4611403a`. Recover run and specimen assignments from that paper. |
| [2], [28] | Vertman–Filippov–Samarin (1964), same journal/page but issues 7 and 4 respectively. Figure 2 cites [2]; the viscosity/void discussion cites [28]. Resolve the conflicting issue before treating them as separate sources. The distinct graphite-saturation papers have different author lists. |
| [3] | Filippov–Samarin (1968), *Fiziko-Khimicheskie Osnovy Proizvodstva Stali*, Nauka, p. 3. Figure 2 secondary guide or compilation; check overlap with [2]. |
| [4] | A. Olsson, *Scand. J. Metall.* **10** (1981), 263–271. Recover the dilute Fe–C and unary Fe density controls and the thermal-expansion reduction before using the Figure 2/8 replots. The Lacaze review also identifies Fe–Si and Fe–Mo series. |
| [5] | Lucas (1964), *Mém. Sci. Rev. Métall.* **61**, 97–116. Underlies Figs. 2, 3, 5, 8 and Table 3; recover the pure-Fe, liquid Fe–C and Fe–Si series, check overlap with Lucas (1959), and keep the computed partial volumes separate. |
| [6–8] | Benedicks–Ericsson–Ericson (1930), Widawski–Sauerwald (1930) and Saitō–Sakuma (1968) are older density series in Fig. 2, also cited by Jimbo–Cramb. Verify author spelling and alloy assays; do not take these replot temperatures as run temperatures. |
| [9], [19] | `TouloukianEtAl1977NonmetallicExpansion`, p. 79, and Scheil (1943), *Z. Elektrochem.* **49**, 242, are [carbon](future-sources/C.md#molar-volume-and-thermal-expansion) reference inputs for the graphite expansion baseline and the graphite-to-liquid entropy conversion respectively. |
| [10–12] | Trivedi–Pound (1967), [Ridley–Stuart (1970)](Ridley1970-austenite-volume.md), and Hilliard (1963), the solid comparisons in Table 3. Ridley–Stuart's partial volumes are dependent on the lattice fit; their 298 K relation is an extrapolation. Verify the other primary evidence and reductions before choosing independent solid-volume constraints. |
| [13–17], [21–22] | Liquid structure and interpretation sources. Waseda–Tokuda–Ohtani (1975), Maier–Steeb (1973) and Vatolin et al. (1974) are diffraction leads. The citations to Popov et al., Samarin, Filippov–Grigorovich–Samarin and Filippov also need crosswalks to primary density or emissivity sources. [17] combines a 1972 *Steel in USSR* citation and a 1980 *Izv. VUZov Chern. Metall.* citation without specifying overlap. |
| [18], [20] | Hultgren's 1973 evaluated activities support Eq. (2) and Table 4. Ref. [18] prints the title matching `Hultgren1973` (elements), but the use is binary; verify the page and edition against `Hultgren1973SelectedVO`. Longuet-Higgins (1951), *Proc. Roy. Soc. A* **205**, 247, is a model guide for relating excess energy and volume, not Fe-alloy data. |
| [23–27], [29] | Kawai's *Tekko Binran* (1981), vol. 1, p. 38, is a secondary guide to the disputed density trend. Barfield–Kitchener, Ueda et al., Krieger–Trenkler and Kawai–Tsuji–Kanemoto are viscosity leads; Wanibe et al. (1980) reports liquid C interdiffusion. These observables do not supply density rows. |
| [30–34] | General viscosity models (Andrade, Chapman), Waseda–Ohtani (1975) and Fe–C viscosity calculations (Vishkarev et al.; Morita–Iida). The calculations use other inputs and are not observed volume or structure. |
| [35–39] | Fig. 5 and Table 4 source leads: Frohberg–Weber and Watanabe–Saitō (`WatanabeSaito1971LiquidCuAlloyDensity`) for [Cu–Fe](future-sources/Cu-Fe.md); Dzhemilev et al. for [Fe–Mn](future-sources/Fe-Mn.md); Gelid et al. and Lucas [5] for [Fe–Si](future-sources/Fe-Si.md); Ayushina et al. for [Al–Fe](future-sources/Al-Fe.md). Retrieve primary densities and pure-liquid references before comparing volume reductions. |

There is no known run overlap with the later
[Jimbo–Cramb (1993) sessile-drop series](Jimbo1993-liquid-density.md).
Its lowest alloy composition is 1.91 mass% C; Ogino's three most
dilute specimens extend the coverage to 0.08–0.68 mass% C. These are
liquid-volume observations, not peritectic tie lines or measurements
of compressibility.

## Regeneration and validation

Run `python source-data/generate_ogino1984.py datasets --check` from the
dataset repository. A marker overlay was checked against the rendered panels,
and the mean residual against the published \(\rho(T)\) lines is within
3.3 kg/m³ for every alloy. The scatter of the retained markers is not identical
to the published \(\sigma\) (notably 16.7 kg/m³ RMS for 0.08 mass% versus
27.5 reported); the extracted points were not adjusted to enforce the
regressions. The conversions, all 18 strict-JSON files, both loader modes
(0 enabled, 18 with disabled included), and `espei --check-datasets datasets`
were checked.
