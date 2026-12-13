# Schmidt–Vollmer–Kohlhaas (1970): Al and W calorimetry

U. Schmidt, O. Vollmer and R. Kohlhaas, “Thermodynamische Analyse
kalorimetrischer Messungen an Aluminium und Wolfram im Bereich hoher
Temperaturen,” *Z. Naturforsch. A* **25**, 1258–1264,
[DOI 10.1515/zna-1970-8-914](https://doi.org/10.1515/zna-1970-8-914),
`SchmidtVollmerKohlhaas1970AlW`.

The 2013 digitization was inspected as rendered pages from
`25/ZNA-1970-25a-1258.pdf` in `Reihe_A.zip` ([Edmond archive,
file 200989](https://doi.org/10.17617/3.GRUJYR)). The extracted member was
checked against the ZIP size and CRC. PDF SHA-256:
`389318515a863738eb1e9f19b480390239664b77ac1139b824e1e8fce7366206`.
The article starts in the lower half of PDF page 1.

## Specimens, method and basis

Section 2 (pp. 1258–1259, PDF pp. 1–2) describes continuous quasi-adiabatic
high-temperature calorimetry. Several nominal 99.99% polycrystalline Al
samples came from one Vereinigte Aluminium-Werke stock (wt ppm: Cu 7,
Mn 1.5, Mg 8.5, Si 10, Fe 8.5, Zn <6, Ti <10). A single nominal 99.9%
polycrystalline W specimen came from Metallwerke Plansee (wt ppm: Mo 640,
Si 54, O₂ 19, H₂ 5.0, N₂ 2.7, C 13, Fe 23, Ni 1.2, Zn <0.1, Cu <0.1,
Co <0.2; gas labels as printed). Each specimen was about 1.7 g-atom.
They were annealed for several hours at about 800 K (Al) or 1300 K (W) at
\(10^{-5}\) Torr and cooled slowly to room temperature. The measurement
heating rate away from transitions was about 5 K/min. Al melting lasted
about 45 min over 10 K. The authors report no visible tarnish or detectable
mass loss; solidified Al could not be removed from its alumina crucibles.

The pressure above is for annealing. The 1970 paper does not report the
measurement pressure, atmosphere, thermometry or temperature scale.
Related apparatus work on Fe, Co and Ni used argon slightly above ambient pressure
and treated changing crucible addenda at melting; those run conditions and
corrections cannot be assigned to Al or W. The 1968 apparatus paper [1]
was identified bibliographically but its full text was not recovered.
The JSON uses nominal 101325 Pa and keeps the source temperatures,
including its 933.25 K melting label, with no scale or pressure correction.

The authors give mean total errors of ±2% (solid \(C_p\)), ±3% (liquid
\(C_p\)) and ±1% (Al fusion). These are series-level statements; there are
no individual run assignments, covariance estimates or rowwise errors.
One g-atom of the element is one mole of atoms, and `grad` is a kelvin
interval, so J/g-atom and J/(g-atom·grad) map numerically to J/mol and
J/(mol·K), respectively. `AL:VA` (1:1) and `W:VA` (1:3) are the
repository's interstitial-sublattice conventions for FCC and BCC; neither
subtracts thermal vacancies from the bulk measurements. The source liquid
is a single-sublattice pure-Al endpoint; it assigns no live SUBG model.

## Tables and selection

| Source | Archived quantities | Disposition |
|---|---|---|
| [Table 1](Schmidt1970-table-1.csv), p. 1259/PDF p. 2 | 10,700 ± 100 J/mol Al (authors' calorimetry); 10,790 ± 125 and 10,460 ± 125 J/mol Al (Hultgren and Kubaschewski critical means) | Three separate `DH-FCC_A1-LIQUID` records, disabled for generic fitting. The first is measured fusion evidence for a future explicit reaction check. The latter two are evaluated quotations whose primary inputs and exact reference conditions still need tracing. |
| [Table 2](Schmidt1970-table-2.csv), p. 1260/PDF p. 3 | 14 solid \(C_p\) values at 300–933.25 K and 17 liquid values at 933.25–1300 K | Two enabled bulk `CPM` series in printed order. At 933.25 K both phase-side values are printed (33.4 solid, 29.9 liquid); they are limits from the reported branches, and their reduction is unspecified. |
| Table 2 | 14 solid and 9 liquid \(H,S\) increments per property; 14 solid rows in each of four \(C_v\) columns | Eight disabled derived/comparison records. Empty cells remain empty in the transcription. |
| [Table 3](Schmidt1970-table-3.csv), p. 1260/PDF p. 3 | 33 solid W \(C_p\) values at 300–1900 K in 50 K steps | One enabled bulk `CPM` series. |
| Table 3 | 17 W rows per \(H,S\) increment and each of three \(C_v\) columns | Five disabled derived/comparison records. The alternate-row dashes remain missing, separate from printed zeros. |

The 1225 K label spans two printed liquid values (29.5 and 28.4, in that
order). Keep both and preserve the 1045 and 1135 K labels. Treat these
as features of the reported continuous calorimetry, without splitting
`LIQUID` or inferring equilibrium transitions or independent replicates.
Figure 1 shows the same Al measurement series; Figure 2 does the same for
W. Figures 3–5 reuse the tables or their reductions. Do not add digitized
copies of those curves, residual symbols or fitted lines to the objective.

Section 3 defines \(\Delta H_p(T)=H_p(T)-H_p(300\,\mathrm K)\) and
\(\Delta S_p(T)=S_p(T)-S_p(300\,\mathrm K)\), calculated using
\(dH_p=C_p\,dT\) and \(dS_p=C_p\,dT/T\). The liquid rows retain **solid**
Al at 300 K as their reference and contain the same fusion step as Table 1.
At 933.25 K the tabulated differences across the branches are
28,130 − 17,430 = 10,700 J/mol and 41.78 − 30.29 = 11.49 J/(mol·K);
the latter is close to, but differs from, the 11.47 J/(mol·K) obtained by
dividing the fusion heat by the source melting temperature. Both printed
entropy entries are retained. Table 1 gives no temperature: 933.25 K in the measured
reaction record comes from the branch label in Table 2. In the evaluated
records it is only an indexing placeholder. The integration zeros are
conventions and the increments are neither absolute reference anchors nor
independent drop enthalpies. Compare a model with the archived increments
only for consistency with the same-source reductions.

## Constant-volume reductions

The authors use \(C_v^\mathrm{exp}=C_p^\mathrm{exp}
-[3\alpha(T)]^2 V_m(T)T/\kappa_T(T)\) (Eq. 1), where \(\alpha\) is
linear expansivity, \(V_m\) is molar volume and \(\kappa_T\) is isothermal
compressibility. Their Al \(C_{vM}^\mathrm{exp}\) uses macroscopic expansion
(interpreted as removing the vacancy contribution), and the Al
\(C_{vR}^\mathrm{exp}\) uses lattice expansion (retaining it). W has
one reduction using mainly the AIP handbook expansion. The authors'
statement that no W X-ray expansion was available should not be taken
as a source inventory: the [W checklist](future-sources/W.md) already
includes Dutta–Dayal (1963).

The baseline column is harmonic Debye \(C_v\) plus \(C_E=\gamma T\)
(Eqs. 3–4, \(\Theta_D=405\) K for Al and 390 K for W;
\(\gamma=1.36\times10^{-3}\) and \(0.9\times10^{-3}\) J/(mol·K²),
respectively). Section 5 subtracts that baseline from the macro-expansion
reduction for Al and the sole W reduction to estimate the anharmonic
residual. The paper describes it with \(-2.8\times10^{-3}(T-140\,\mathrm K)\)
for Al over 450–850 K and \(+1.9\times10^{-3}(T-1050\,\mathrm K)\)
for W over 1050–1900 K, in J/(mol·K) with \(T\) in K. These are
descriptions of the authors' reductions. No new optimization was performed.
The Al vacancy inference shares the same macro/lattice expansion
inputs as Simmons–Balluffi; it is not an independent vacancy constraint.

## Citation and overlap audit

| Schmidt ref. / locator | Source and disposition |
|---|---|
| [1], §2 | `BraunKohlhaasVollmer1968Calorimeter`, *Z. Angew. Phys.* **25**, 365–372, apparatus publication. Recover temperature scale/thermocouple calibration, working atmosphere and addenda; check whether any Al/W trials were published there. The earlier `VollmerKohlhaasBraun1966` documents the related Fe/Co/Ni liquid apparatus, not these specimens. |
| [2], Table 1 and Figs. 1–2 | `HultgrenOrrKelley1969Supplement`. Critical means and evaluated \(C_p\), including liquid Al based on heat content. Trace source sheets; distinguish the 1969 citation from the 1963 monograph and the 1970 supplement citation in Downie–Martin. |
| [3], Table 1 | `KubaschewskiEtAl1950Fusion`; Schmidt names the lead author. The source reports new work as well as a critical evaluation; the quotation here is the critical mean. Recover the primary Al reduction separately. |
| [4–6], Fig. 1 | `BrooksBingham1968Al` and `Leadbetter1968Calorimetry` are distinct primary Al sources. Nölting [6] is a private communication; overlap with the [archived Kramer–Nölting (1972) markers](KramerNoelting1972-calorimetry.md) remains unresolved. |
| [7], §2.1 | `LihlSchwaiger1967Al`, oscillating-crucible viscosity. Schmidt links the reported 1048 and 1128 K viscosity features to the nearby calorimetric features. This is a different observable and does not independently measure a \(C_p\) jump. |
| [8], Fig. 2 | `KirillinSheindlinChekhovskoi1962W` is a W enthalpy experiment with a derived \(C_p\) representation. Recover tabulated heat content and pressure assignments from the original; do not fit the Schmidt replot as independent points. |
| [11–14], Eq. 1 | Al: Gerlich–Fisher (the authors' selected input) and Sutton (comparison, with a later erratum). W: Bernstein and Lowrie–Gonas. These are elastic sources, not direct isothermal compression observations; verify the adiabatic-to-isothermal conversion. |
| [15–22], Eq. 1 | Al: `SimmonsBalluffi1960AlVacancies`, Bianchi et al., and `NixMacNair1941Expansion`. The Simmons–Balluffi expansion uses the Nix–MacNair room-temperature anchor. W: AIP Handbook, 2nd ed. (as cited 1963), p. 4-66; cross-checked against Kraftmakher–Cheremisina, Smithells and V'yugov–Gumenyuk. Schramm supplied the room-temperature molar-volume basis for both elements. |
| [24–28], [30–31], §4 | Gschneidner, `Berg1968Al` and Phillips support the Al electronic input; “Philips” in the paper identifies Phillips. Heiniger–Bucher–Müller supplies the W electronic and Debye inputs; Katsuki–Shimizu is a W electronic calculation. Landolt–Börnstein supplies the Debye function and Herbstein the Al Debye input. These are inputs or source guides for the reduction, not new high-temperature observations. |
| [9–10], [23], [29], [32–36], §§4–5 | Background methods and interpretation. Leadbetter [35] is Part II, an analysis of [5]. The Kraftmakher [36] marker on p. 1264 has no matching printed footnote in this scan; leave the exact publication unresolved. |
| Later replots | Takahashi [13]/Fig. 1 shares the Schmidt Al \(C_p\) lineage. Leitner [34]/Fig. 3 diamonds and Table III reuse Schmidt's integrated enthalpies and measured fusion; keep Leitner's own filled circles distinct. Gabriel [32] names Schmidt; verify which rows its workbook reused when the bytes are available. |

See the [Al](future-sources/Al.md) and [W](future-sources/W.md) checklists for
the follow-up sources. No alumina measurement was made here; the alumina
crucible is apparatus context.

## Validation

Checked Tables 1–3 on the rendered pages and cross-checked all 321 numeric
cells with the PDF text. Verified each JSON value against its transcription
row, with branch assignments, shapes, units and bibliography keys checked
separately. The dataset loader returns 3 of the 19 Schmidt records by
default and all 19 with disabled records included;
`espei --check-datasets datasets` passes.

LibreCalphad's direct \(C_p\) input preparation retained each selected
temperature/value pair (including duplicate temperatures): 271 FCC Al
rows including the earlier Downie–Martin and Takahashi series, 17 liquid
Al rows, and 33 Schmidt W rows. Of the FCC rows, 164 are below 298.15 K.
This check used no melting cutoff, synthetic targets or optimization; a
future model-specific selection still needs its own coverage check.
