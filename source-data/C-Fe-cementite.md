# Cementite (Fe₃C) source records

The stoichiometric endmember is `FE:C` with site ratios 3:1. The
thermochemical records store values per mole of atoms. Where 101325 Pa is
nominal, it does not imply a pressure correction.

## Default eligibility audit

This audit applies the [enable-by-default ingestion rule](../AGENTS.md#decide-eligibility-and-validate)
to the current repository, not to previous fits. Scope: the 48 binary
JSON records that name `CEMENTITE_D011` as a phase, the companion Smith
(1959) ferrite–austenite record, and the three Cr- and Mn-bearing
Umemoto records. Eight are currently enabled and 44 disabled. The
audit changes no dataset flags, historical selections, or fitted models.

### Recommended changes for a future default selection

| Evidence | Recommendation | Reason |
|---|---|---|
| Andes Table 10 `CPM`, 8 rows at 102.4–323.2 K | **Enable the existing record** for cementite Cp workflows. | Separate steel calorimetry with a documented composition extrapolation, not a replot of Seltz or direct pure-phase calorimetry. Holding it out in `cp-004` is a run decision, not a general exclusion. Keep the extrapolation caveat. |
| Undoped Umemoto Fig. 3(d) `CPM`, 20 rows at 335–650 K | **Enable a curated subset, not the existing whole file.** | This is a measured DSC trace. Keep the nine 675–865 K rows held because of possible decomposition. Link the subset to the full archive; treat the retained samples as one trace, not 20 independent replicate experiments. No alloyed trace or separate Curie estimate belongs in this binary Cp selection. |
| Meschel–Kleppa Table 2 `HM_FORM`, one row at 298 K | **Use in the next detached energy assessment; enable for default use once the supported 298 K workflow and bias treatment are explicit.** | Independent direct synthesis calorimetry. The approximately 5% free carbon and authors' likely-low caveat warrant sensitivity or a stated bias model, not exclusion for disagreeing with DFT. The reported SD is not a bound on that bias. Keep this 298 K observation and Hallstedt's static 0 K anchor separate; do not assume equal weights or treat the calorimetry as an entropy target. ESPEI's built-in non-equilibrium fitter drops the exact 298 K row. |
| Mazur–Zacharko Table V `CPM`, 19 rows at 2–20 K | **Select for a dedicated low-temperature Cp workflow, not the present general default.** | Useful, distinct steel-subtraction evidence where there are no other archived Cp data. The 19 totals are one author-derived grid, not independent observations. The built-in fitter drops the entire range; a low-T model and source-level weighting or a sensitivity are needed. The integrated `DH`, `GM`, and `SM` are not extra constraints. |
| Browning Table II `KP_FE3C_CH4_H2`, 15 runs | **Prioritize explicit use after gas-reference validation; keep the raw custom output disabled.** | Primary Gibbs-sensitive evidence. A matched methane/graphite/H₂ reference is required, and the raw quotient is not an ESPEI formation-Gibbs target. Preserve both 610.35 K runs and test run 73 separately. Do not enable Table III instead or pool it with the reduced runs. |

For a Cp workflow that reads absolute `CPM` at the supplied temperatures,
the first two recommendations would make **75 rows**: 28 Seltz, 19 Näser,
8 Andes, and 20 Umemoto, without adding Mazur by default. This is a
proposed input set, not a fit or a guarantee about what stock ESPEI
consumes. For example, ESPEI 0.9.1's non-equilibrium filter leaves only
two Andes temperatures above its 298.15 K threshold, and the standard
non-equilibrium likelihood does not select absolute `CPM` by itself.
Keep exact source temperatures. Replays of `cp-004` and `gibbs-001`
check input flags as well as values; use the bundles' frozen `sources/`
trees (or the recorded dataset revision) rather than the live dataset
tree after a future default change. Do not rewrite those bundles.

### Holds that still have a concrete reason

| Records | Continue to hold because |
|---|---|
| Barin `CPM` and `SM`; Chipman `CPM`, `HM_FORM`, and `SM_FORM`; Hallstedt evaluated `HM_FORM` and `SM` | Handbook or assessment outputs, not independent of the calorimetry or equilibria informing them. Hallstedt's **separate static DFT** record remains enabled for workflows that support 0 K. |
| Dick calculated `CPM` and six `FM_FORM` variants | One computed Cp curve with a shared Umemoto magnetic input; Helmholtz variants share calculations and differ in reference or zero-point convention. The printed shifted-diamond ZPE value is unresolved. Use matching variants for theory sensitivity, not as six extra anchors. |
| Mazur `DH`, `GM`, and `SM`; Darken–Gurry's nine cementite records; Browning Table III `GM_FORM` and `HM_FORM` | Integrated or evaluated functions with reused evidence. Darken–Gurry's calculated cementite solvus uses its assessed G and Smith's activity relation; its graphite-saturated FCC reference is not elemental formation. Browning's Table III is not direct calorimetry or a new set of Gibbs observations. |
| Smith (1959) appendix `ZPF` and `DH_SOLUTION`; Benz–Elliott six-row `ZPF` solvus | Zero-boron extrapolation with a flagged high point, derived dissolution slope with no single physical T, or an evaluated solvus relying on Smith. The one enabled Benz–Elliott eutectoid is a diagram benchmark, not independent calorimetry or a second set of solvus observations. |
| Roth `HM_FORM` and `UM_FORM`; Watasé `UM_COMB` and `UM_FORM` | Roth has no verified reference temperature and his recommendation reuses Watasé. Watasé's 293.15 K value is formation **internal energy** with shared Hess-cycle inputs, not a standard enthalpy anchor. |
| Undoped and Cr-bearing Umemoto `TC`; Cr- and Mn-bearing Umemoto `CPM` | `TC` is a custom observable with no independent transition determination to add to the DSC trace; alloyed Cp needs a supported mixed-metal cementite model, not a binary substitution. |

Keep the existing Seltz and secondary Näser `CPM` records eligible with
their provenance caveats. Keep the four enabled cementite `ZPF` records
and the companion Smith ferrite–austenite `ZPF`. In particular, Swartz
constrains solvus shape with a shared eutectoid calibration; it does not
independently establish the eutectoid composition. The retired duplicate
handbook records and the synthetic Frichtl `.bak` trial are not
candidates for enabling. Smith (1946) gas/solution records are a
separate BCC/FCC source audit; they do not directly observe cementite.

## Heat capacity and entropy

- **Seltz and Näser:** The default cementite `CPM` selection contains only
  these 47 rows. Seltz is derived from steel calorimetry; Näser is a set of
  secondary point estimates digitized from the diamonds in
  [Hallstedt et al., Fig. 1](https://ars.els-cdn.com/content/image/1-s2.0-S0364591610000052-gr1.jpg).
  The Näser record cites the figure's paper; the original 1934 citation
  remains in its source metadata. The disabled Andes values can be selected
  explicitly for a sensitivity comparison.
- **Mazur and Zacharko:** [Tables I–VI](Mazur1969-cementite.md) add derived
  2–20 K cementite heat capacities and the authors' integrated functions.
  Select the heat capacities explicitly for low-temperature review; do
  not treat all four properties as independent data.
- **Umemoto et al.:** [Fig. 3(d) and Curie-temperature text](Umemoto2001-cementite.md)
  add DSC traces for undoped, Cr-bearing, and Mn-bearing cementite. For
  the next Fe₃C Cp trial after source collection, explicitly add the
  **20 undoped samples at 335–650 K** to the 47 Seltz and Näser rows
  (67 rows from these three sources). Keep the nine 675–865 K samples
  out of the fit because of possible decomposition. Do not add the
  alloyed traces or the separate Curie estimates to this binary Cp trial.
  The current 47-row default and completed fits are unchanged.
- **Barin:** The `CPM` and `SM` `Barin1989` files transcribe the solid portion
  of the [1989 Fe₃C table, printed p. 544](https://archive.org/download/thermochemicalda0000bari/page/n647/mode/1up).
  Raw values are preserved in their source metadata; the stored quantities
  are the tabulated \(C_p\) and absolute \(S\), each divided by four.
  At 300 K the printed \(S\) is 105.255 J/(mol Fe₃C·K), not the neighboring
  \(-(G-H_{298})/T\) value of 104.602. At 400 K the printed \(S\) is 136.902
  J/(mol Fe₃C·K). Retain both sides of 485 K (`SOL-A`, then `SOL-B`)
  without averaging or drawing a continuous curve between them. They mark
  a transition in the evaluation, not a measurement of latent heat. The
  `LIQ` branch is not cementite data.
- **Retired records:** The old `CPM` files `Kubaschewski1979` and `Reed2020_2`
  contain the same table and a duplicate subset, respectively. The old `SM`
  files `Peczeli1978` and `Reed2020` were tagged `CPM`; the latter mixed
  columns. The four files are available in git history (`bd86097`), not in
  the dataset loader. Their comments attribute the numbers to Barin (1995),
  but that edition was not verified. The new comparison-only datasets cite
  the edition actually checked, at a source standard pressure of 1 bar.

## Chipman (1972), Table V

[Table V](https://doi.org/10.1007/BF02680585), printed p. 61 (PDF page 7),
gives evaluated \(C_p\), \(\Delta_\mathrm{f}H^\circ\), and
\(\Delta_\mathrm{f}S^\circ\) on a mole-of-Fe₃C basis. Multiply the printed
values by \(4.184\ \mathrm{J/cal}\) and divide by four atoms per formula
unit. The legacy Cp record already used this factor; the legacy H and S
records divided by four twice. At 298.15 K the printed 5985 cal/mol Fe₃C
and 4.07 cal/(mol Fe₃C·K) become 6260.31 J/mol atoms and
4.25722 J/(mol atoms·K), respectively. The source gives Cp, but no
formation values, at 480 K (marked as the Curie temperature).

The formation reference throughout Table V is \(3\,\alpha\text{-Fe}
+\mathrm{C(graphite)}\rightarrow\mathrm{Fe_3C}\), with all phases taken at
the tabulated temperature. The table does not switch to γ-Fe; the
γ-Fe expression in Eqs. 14 and 27 is separate and was not imported.
For all 11 formation rows the printed \(\Delta_\mathrm{f}G^\circ\) agrees
with \(\Delta_\mathrm{f}H^\circ-T\Delta_\mathrm{f}S^\circ\) to within
0.5 cal/mol Fe₃C. The table's absolute entropy column is distinct from
formation entropy and was not imported. At 950 K that column prints
57.24 cal/(mol Fe₃C·K), whereas the printed entropy increment (32.34)
plus the adopted 298.15 K entropy (25.00) gives 57.34; no correction to
that unused column is assumed.

The source uses earlier calorimetry and equilibrium data, chiefly
equilibria at 500–700 °C and solubility in α-Fe at 1000 K for the selected
thermodynamics. The three records remain disabled for default fitting:
they are comparison data from a single evaluation, not independent
calorimetry or independent formation anchors. The Frichtl `.bak` remains
an excluded synthetic trial.

## Roth (1929), §I(d) and summary table

[Roth's carbides source audit](Roth1929-carbides.md) distinguishes
the Roth–Doepke degassed-specimen result (**+4.0794 kJ/mol atoms**,
bomb-derived) from Roth's adopted constant-pressure value
(**+5.6484 kJ/mol atoms**, incorporating Watasé). Both use the sign
of the modern formation reaction and ordinary graphite as carbon
reference. They are not independent; the reference temperature is
unreported, so neither is a 0 K or room-temperature anchor. Roth
reports no Cp series for cementite. The next Cp trial is unchanged.

## Watasé (1930), recalculation of the 1928 combustion trials

[Source audit and Tables 1–3](Watase1930-cementite.md): the revised
formation energy from α-Fe and ordinary graphite is **+2.615 kJ/mol
atoms at 293.15 K**, on a bomb-calorimetry basis. It uses Roth's oxide
heats and the same eight trials as Watasé (1928); do not count either the
earlier reduction or Roth's combined recommendation as independent.
The two binder series differ appreciably, and the quoted combustion
precision is not a formation uncertainty. The formation and combustion
records are disabled comparisons, not Cp or standard-enthalpy targets.

See the [bomb-derived formation-energy review](carbide-formation-energy-review.md)
for a like-for-like \(\Delta_\mathrm f U\) comparison. Watasé can be
used as a labeled historical sensitivity at 293.15 K; the Roth
values with unknown temperatures cannot be used as model state points.

## Meschel and Kleppa (1997), Table 2

Direct synthesis calorimetry gives \(\Delta_\mathrm f H^\circ =
+4.7\pm1.1\ \mathrm{kJ/mol\ atoms}\) at 298 K relative to
α-Fe and crystalline graphite. The calorimeter was at 1473 ± 2 K;
the formation reaction is the difference of the two heat effects, not
an enthalpy measured at 1473 K. XRD showed about 5% free carbon and a
pattern close to the high-temperature disordered Fe₃C reference. The
authors warn the value is probably somewhat low. The nominal `FE:C`
record preserves the published result without correction and is
disabled by default for explicit calibration review. It supplies one
enthalpy anchor, not an entropy anchor. See the
[full carbide-source notes](Meschel1997-carbides.md).

## Hallstedt et al. (2010), Sections 3–5

[Hallstedt et al.](https://doi.org/10.1016/j.calphad.2010.01.004) report the
following cementite quantities. The two evaluated records remain disabled
by default. The DFT record is enabled as a unit-weight fitting target.

| Evidence | Temperature (K) | Reported per mol Fe₃C | Stored per mol atoms |
| --- | ---: | ---: | ---: |
| Evaluated absolute \(S^\circ\) | 298.15 | 104.8 J/K | 26.20 J/K |
| Evaluated \(\Delta_\mathrm f H^\circ\) | 0, 298.15 | +23.5, +27.0 kJ | +5875, +6750 J |
| Reference-corrected static DFT formation energy | 0 | ≈+8 kJ | ≈+2000 J |

The values are transcribed from the text, not calculated from Table 1 or
digitized from either figure. Both formation records use α-Fe and graphite
at the listed temperature. The source does not specify a pressure for
these values; 101325 Pa is nominal, with no pressure correction.

- The assessed entropy and enthalpies come from one evaluation. It uses
  Seltz, Näser, and Mazur–Zacharko heat capacities and preserves
  Gustafson's high-temperature metastable equilibria. The published
  entropy is not adjusted for the evaluation's small residual entropy
  at 0 K. Setting the entropy offset with this value would be an
  evaluation-informed sensitivity, not an independent calibration.
- The DFT result uses the calculated diamond energy and a calorimetric
  diamond-minus-graphite correction (2.4 kJ/mol C, after Berman and
  Simon), neglecting zero-point vibrations. The raw graphite- and
  diamond-referenced DFT results are method metadata only. Use the
  reported rounded corrected value, not a recomputation from rounded
  inputs. ESPEI's built-in thermochemical fitting filters out temperatures
  below 298.15 K even when a record is enabled. To fit this point, use a
  workflow that evaluates the formation enthalpy in the 0 K limit for
  cementite, α-Fe, and graphite. Do not shift the target temperature.
- Fig. 1 supplies the existing secondary Näser record; the Seltz and
  Andes series already have separate source records. Fig. 2 repeats
  the Meschel–Kleppa result; retain the primary paper's 298 K and
  direct-synthesis provenance. The paper's eutectoid and eutectic
  numbers are calculated predictions, not new `ZPF` observations.

No record was created from the aggregate range Hallstedt quotes for the
older combustion calorimetry.

## Dick et al. (2011), Fig. 3 and Table I

[Source audit](Dick2011-cementite.md): 38 samples of the calculated
zero-pressure total \(C_p\) curve and six variants of the theoretical
0 K formation Helmholtz energy are disabled. The Cp curve uses
Umemoto's Curie temperature and is not an independent experimental
series. The 0 K values must be distinguished by carbon reference
and zero-point treatment; the shifted static value is not an
independent constraint alongside Hallstedt's corrected static result.
The 200 K-aligned free-energy curves do not supply an absolute anchor.
See the [README source leads](../README.md#potential-future-sources-for-fe-c)
for unprocessed references.

## Darken and Gurry (1951), Tables I–IV and Fig. 5

The [source audit and raw tables](DarkenGurry1951-cementite.md) distinguish
the authors' evaluation from its underlying gas equilibria, calorimetry,
activities, and phase boundaries. The assessed formation enthalpy is
**+5.349 kJ/mol atoms at 0 K** and **+6.256 kJ/mol atoms at 298 K**;
the assessed formation Gibbs energies from α-Fe and graphite at
298, 600 and 800 K are **+4.979, +3.050 and +1.545 kJ/mol atoms**.
All are disabled comparisons, not independent formation anchors.
The separate graphite-solubility column samples a literature curve;
the cementite solvus and associated activities are calculated from that
curve, Smith's activity model, and the assessed cementite energetics.
Keep pure γ-Fe and graphite-saturated austenite references distinct.

## Browning, DeWitt and Emmett (1950), Tables II–III

[The primary-source audit](Browning1950-cementite.md) retains all 15
reported cementite/α-Fe/CH₄/H₂ equilibrium quotients, 593.65–741.15 K,
including opposite approaches at 610.35 K. The custom record is
disabled for default fitting; it requires a methane formation-Gibbs
reference on a consistent gas standard state. The printed experimental
pressures and suspected column errors are preserved separately from
the 1-atm standard. These are not BCC/FCC solution or binary gas-phase
measurements. The authors' Table III values from α-Fe and graphite
(at 298.16 K, **+4.645 kJ/mol atoms** for \(\Delta_\mathrm f G\)
and **+5.704 kJ/mol atoms** for \(\Delta_\mathrm f H\)) are derived
comparisons from the same experiments, not extra anchors. Do not
count them again through Darken–Gurry. The separate Fe₂C tables are
raw source evidence only, not cementite data.

## Smith (1946), ferrite and austenite activities

The [Smith (1946) audit](Smith1946-carbon-activities.md) archives
the original BCC/FCC gas-equilibrium quotients, graphite
calibrations, and associated BCC–FCC limits. Use these to
constrain dissolved carbon separately from cementite. The
authors' reduced activities and the later Darken–Gurry use
of those relations are not independent of the gas experiments.
The audit also flags legacy activity records that do not
reproduce the source; ingestion did not change their default status.

## Smith (1959), Table I and appendix

[Source audit and table transcription](Smith1959-cementite-solubility.md):
14 austenite–cementite and two austenite–ferrite boundary estimates from
Table I are enabled. Both series specify carbon in austenite only. The
two appendix zero-boron extrapolations and the derived mean dissolution
enthalpy are disabled comparisons. Do not count Smith's reported
eutectoid intersection or the Benz–Elliott evaluated solvus as
independent evidence alongside the Table I points.

## Mehl and Wells (1937), Tables 4 and 5

[The original paper](https://www.onemine.org/documents/papers-constitution-of-high-purity-iron-carbon-alloys-with-discussion-)
distinguishes the ferrite–austenite and austenite–cementite branches
(Fig. 43, printed p. 464). The legacy coordinates, available in git
history (`253a3b2`), have been replaced with two enabled table-based records:

- **\(A_3\), ferrite–austenite (`BCC_A2–FCC_A1`):** The 12 estimates in
  Table 4 (p. 457) are in the zero-rate column, not the individual
  heating or cooling columns. The authors extrapolated the dilatometric
  heating and cooling trends to their intersection on a log(rate) versus
  temperature plot (Fig. 32 and pp. 459–460). The 0.663 and 0.665 wt% C
  specimens are distinct and retained in printed order. For F39 use
  0.544 wt% C as printed in Table 4, not 0.543 in Table 2.
- **\(A_\mathrm{cm}\), austenite–cementite (`FCC_A1–CEMENTITE_D011`):**
  The eight estimates in Table 5 (p. 458) come from isothermal
  annealing, quenching, and microscopic checks for undissolved carbide
  (pp. 441–442). These are the authors' estimates within the reported
  temperature brackets, not finite-rate arrests or recomputed midpoints.
  The record preserves the brackets and holding times (10–100 h). The
  table gives probable accuracy of ±4 °C, assuming correct composition.
  It includes 0.84 wt% C at 739 °C, absent from the legacy set. The
  separate dilatometric estimate at 0.972 wt% C (Table 4, 796 °C) is not
  part of Table 5 and is not combined with it.

Both records assign the reported alloy composition to austenite at the
boundary, where the other phase first appears or disappears. No ferrite
or cementite composition is inferred; those endpoints stay `null`.
Temperatures are converted by adding 273.15, and the carbon mass fraction
\(w_C\) is converted to \(x_C=(w_C/M_C)/(w_C/M_C+(1-w_C)/M_\mathrm{Fe})\)
using \(M_C=12.011\) and \(M_\mathrm{Fe}=55.845\) g/mol. The experiments
used vacuum. The stored pressure of 101325 Pa remains nominal, not a
measurement pressure or a pressure correction.

## Swartz (1967), Table IV

[Table IV and Fig. 8](https://onemine.org/documents/part-i-papers-the-solubility-of-cementite-precipitates-in-alpha-iron)
(printed p. 72, PDF page 5) identify the legacy nine-row block as specimen
B1 (triangles) and the six-row block as B2 (circles). Both specimens were
prepared to grow stress-free cementite. Neither block is from the
self-stressed A specimens in Table III or line A of Fig. 9.

The enabled `BCC_A2–CEMENTITE_D011` record retains eight B1 and six B2
carbon Snoek peak measurements as the basis for ferrite solubility
estimates. Swartz excluded the final B1 treatment at 439.5 °C: the peak
was above the stress-free trend, likely due to new stressed carbides.
The JSON preserves that row as excluded source metadata along with the
two spheroidizing pretreatments, for which no peaks were reported.
Cementite composition was not measured and remains `null`.

Eq. 5 converts the measured dimensionless peak height \(Q_p^{-1}\) to
carbon wt% as \(c=k_B Q_p^{-1}\), with the published
\(k_B=1.20\ \mathrm{wt}\%\). Divide the Table IV peak column by \(10^4\)
before applying this equation, then convert wt% to mole fraction with
the Fe and C masses above. This replaces the legacy derived coordinates
with a consistent conversion from the printed peaks. The record
preserves the reported peak-height confidence limits and treatment times;
the limits do not include uncertainty in the shared calibration, and no
fit weights are derived from them here. The specimens equilibrated in
argon at an unreported pressure; 101325 Pa is nominal.

Swartz chose \(k_B\) so the extrapolated stress-free solubility agreed
with Smith's 0.0218 wt% C in ferrite at the 727 °C eutectoid. The 14
estimates therefore constrain the solvus relative to that calibration.
Do not count them as independent evidence of the eutectoid composition
or add the Smith anchor or Fig. 9 line B as extra Swartz observations.
The legacy 15-row record remains available in git history (`d9f034c`).

## Benz and Elliott (1961), Table V

The original Table V (printed p. 327, PDF page 5) verifies the
[revised diagram](https://www.ceesvandevelde.eu/ironcarbondiagrams/BenzElliott1961a.htm).
All six held `FCC_A1–CEMENTITE_D011` rows match the **Metastable
γ–Cementite** column:

| Temperature (°C) | Austenite carbon (wt%) |
| ---: | ---: |
| 1100 | 1.93 |
| 1000 | 1.55 |
| 911 | 1.26 |
| 900 | 1.22 |
| 800 | 0.94 |
| 738 | 0.79 |

These values come from the evaluated solvus in Fig. 8, based on
[R. P. Smith (1959)](Smith1959-cementite-solubility.md), reference 30,
and extrapolated by Benz and Elliott
to meet their austenite solidus at the cementite eutectic. The six rows
remain disabled for fitting: they are comparison values from the same
evaluated curve, not independent measurements. In particular, the
738 °C row is a point on the metastable solvus at the **stable
graphite** eutectoid temperature, not a second cementite eutectoid.

Table V also confirms the **727 °C metastable eutectoid**: 0.02 wt% C
in ferrite and 0.765 wt% C in austenite. Keep one enabled three-phase
`ZPF`, not the former three pairwise encodings. Neither record has a
reported cementite composition; that endpoint remains `null`. The
stored mole fractions in both files reproduce the printed compositions
with the legacy masses of 12.011 g/mol C and 55.847 g/mol Fe and are
unchanged. The stored pressure of 101325 Pa is nominal.

The authors' independent austenite solidus measurements are in Table IV
(19 accepted diffusion couples out of 21). They measured the austenite
side only; segregation on cooling prevented a reliable liquidus
measurement. Those data are distinct from these cementite records.
Table V lists an evaluated metastable eutectic at 1147 °C (2.14 wt% C
in austenite and 4.30 wt% C in liquid), but the authors state that the
liquid–cementite solubility curve away from the eutectic is unknown
and only sketched in Figs. 5 and 7. No liquid–cementite record was added.
