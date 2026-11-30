# Bradley (1978): carburization, annealing, and precipitates in Ni alloys

D. J. Bradley, *The Thermodynamics of Carbon in Nickel-Based Multicomponent
Solid Solutions*, [ORNL/TM-6282](https://doi.org/10.2172/5004927),
`Bradley1978Thesis`. The inspected [full INIS scan](https://inis.iaea.org/records/ra0m7-bbt09/files/9401111.pdf?download=1)
has SHA-256 `48845fcd22e12e4cd9b5f8795eef1e48f8bd143b370ea2b68d078cfac6b8eaf8`.
This extraction covers Bradley's own alloy measurements. His separate
[CO–CO₂ reference and Fe–C literature comparison](Bradley1978-graphite-calibration.md)
were already archived. Neither is a new Fe–C measurement.

## Primary carburization records

The [run headers](Bradley1978-appendix-A-runs.csv) and
[assays](Bradley1978-appendix-A-assays.csv) retain **all 232 entries in 32
furnace runs**, Tables A.2–A.33 (printed pp. 223–242/PDF pp. 240–259).
`A.n:row` enumerates printed rows, including three extra standard entries
(two reanalyses and a second specimen in the opposed-direction run A.17).
There are 228 final assays, including 32 Fe standard entries. Four
additional A.33 rows lack a final assay and remain blank in the CSV; they
are not zeros or imputed values. Initial/final assays, signed weight
changes, SRM, `TP`, precipitate yield, Mo/Ti intensity ratio and spread,
lattice parameter and its reported uncertainty, quench, and water readings
are separate columns. Fe sample labels are normalized to `Fe E`. The
[alloy compositions](Bradley1978-alloy-compositions.csv) use Table A.1
(p. 222/PDF p. 239) and Table 5.3 (p. 58/PDF p. 87, including 7068).
For annealed alloy 449 retain the 0.2 wt% Fe noted in Table 5.2 footnote h
(p. 57/PDF p. 86); the records belong to the six-element system. The
two published Ti values (1.95 and 1.94 wt%) are preserved; the calculation
uses A.1.

Bradley used **CH₄–H₂** for the Ni experiments (§III.A, pp. 21–22).
He inferred the carbon activity from a co-carburized iron specimen
instead of measuring the gas quotient. Different alloys in a furnace run
share one activity reference, not independent activity errors. Operation
was atmospheric or slightly above (p. 64/PDF p. 93); `P=101325` Pa is a
nominal index, also used for the anneals with unreported pressure.
No pressure dependence or pressure correction was inferred. Furnace
uniformity was within 2 °C over the working zone; controllers held
within about ±2 °C or, later, better than ±1 °C (pp. 61–62).

### Activity and composition reductions

The [Table 6.1 transcription](Bradley1978-table-6.1.csv), pp. 89–90
(PDF pp. 118–119), preserves the **published** C–Ni reduction:
`X_C` = at.% C in Ni / 100 and `ACR_C` = printed dimensionless \(a_C\)
relative to graphite. `gamma_C_atom_fraction` is \(a_C/X_C\), not the activity.
The two A-7783-32 samples approach equilibrium from opposite directions:
Table 6.1 prints the same rounded coordinates, while Appendix A retains
both assays. The published path is used once, not pooled with a replay.
For example, Eq. (3.6) gives \(a_C\simeq0.289\) from the Appendix A.10 Fe
assay but Table 6.1 reports 0.295. This is within the thesis's 2.5%
calibration residual; neither value silently replaces the other.

For the direct multicomponent subset, follow Appendix A (pp. 219–221,
PDF pp. 236–238): multiply a `121B` carbon assay by **0.966** to put it
on SRM `19E` (including Fe); leave `19E` unchanged. Insert this final
carbon mass fraction \(w_C\) into the base metal composition, preserving
metal mass ratios \(W_i\):
\[
w_i=(1-w_C)\frac{W_i}{\sum_{j\ne C} W_j},\qquad
X_i=\frac{w_i/M_i}{\sum_j w_j/M_j}.
\]
The molar masses \(M_C,M_{\rm Cr},M_{\rm Fe},M_{\rm Mo},M_{\rm Ni},M_{\rm Ti}\)
are \(12.011,51.9961,55.845,95.95,58.6934,47.867\) g/mol. The bulk metal
ratios are not measured phase partitions. For the nickel and iron
standards the conversion treats the metal as pure Ni or Fe.

Bradley's Fe calibration is Eq. (3.6), p. 31/PDF p. 60:
\[
\log_{10}a_C=\frac{3981\ \mathrm K}{T}y_C-0.8108+
\frac{2212\ \mathrm K}{T}+\log_{10}y_C,\qquad y_C=n_C/n_{\mathrm{Fe}}.
\]
\(T\) is in kelvin, \(T[\mathrm K]=T[^\circ\mathrm C]+273.15\),
and \(a_C=\exp[(\mu_C^{\mathrm{FCC}}-G_C^{\rm graphite})/(RT)]\)
with energies per mole C at the same \(T,P\). In A.17 the two opposed
Fe assays are averaged on the mass basis before applying Eq. (3.6).
No other concentrations were averaged in the direct replay. The
calibration reuses Smith's 800, 1000 and 1200 °C CO–CO₂ work and
extends 15 °C past the highest Smith isotherm for the 1215 °C Ni runs,
as Bradley did. The coefficient sigmas are 109 K, 0.0133 and 16.9 K;
the quoted activity calibration residual is 2.5%. The approximately
5% accuracy concern for the analytical standards (Ch. IV, pp. 48–51)
is also shared, not a prescribed independent per-row uncertainty.
No covariance, fitting weights, or optimization were supplied here.

### Row disposition

| System | Enabled FCC activities | Disabled FCC activities | Disabled raw final assays |
| --- | ---: | ---: | ---: |
| [C–Ni](../datasets/2-binary/C-Ni/activity/FCC_A1/) | 25 | 1 | 9 |
| [C–Ni–Ti](../datasets/3-ternary/C-Ni-Ti/activity/FCC_A1/) | 0 | 22 | 13 |
| [C–Cr–Ni–Ti](../datasets/4-quaternary/C-Cr-Ni-Ti/) | 0 | 20 | 17 |
| [C–Mo–Ni–Ti](../datasets/4-quaternary/C-Mo-Ni-Ti/) | 0 | 9 | 28 |
| [C–Cr–Mo–Ni–Ti](../datasets/5-quinary/C-Cr-Mo-Ni-Ti/) | 0 | 0 | 52 |
| [C–Fe standards](../datasets/2-binary/C-Fe/non-equilibrium-thermochemical/Bradley1978/) | 0 | 0 | 32 |

- **A.33 / A-7783-136:** Appendix header says **990 °C**; Tables 6.1
  and 8.1 say **900 °C**. Preserve both labels, including the disabled
  binary activity at its published value and temperature; no A.33 row
  is used in the direct multicomponent reduction. A.33 footnote b flags
  7262, 7266–7268 and 7068 as not equilibrated.
- **A.7 / A-7603-123:** The appendix header prints **215 °C**; Tables
  8.1 and 9.3 independently locate that run at **1215 °C**. Archive
  the raw header; index the raw assays at 1215 °C. No iron standard
  was reported, so do not infer an absolute activity from the Ni assay.
  Table 8.1's printed 0.178 at.% C in Ni does not match A.7's 0.37 wt% C
  (1.782 at.%) or the printed percent increases. The printed summary
  is preserved, not used to replace the raw value.
- **Other exclusions:** A.2 and A.3 also have no Fe standard. A.5, A.6,
  A.15 and A.16 are the four small-aliquot runs whose Ni-alloy assays
  could not be repeated; Bradley used indirect Ni-based coefficients for
  these. A.4/7068, A.11/Ni and all of A.20 were rejected by Bradley.
  No `TP` or carbide-bearing bulk assay is taken as an FCC composition.
  The A.4 pure-Ni residue is a documented quench product (Chapter VII),
  not evidence of a second phase during equilibration.
- **Direct multicomponent subset:** For 7261 and 7068 use the paired
  one-phase material in [Table 8.1](Bradley1978-table-8.1.csv) after
  the holds above, plus A.11/7261: the rejected nickel specimen prevents
  a Table 8.1 **pair**, but it does not invalidate that alloy's Fe
  standard. For 7263/7265 use the unflagged compatible rows of the
  Chapter IX solid-solution series; for the Mo-bearing 7262/7264 require
  both the corrected bulk C and direct activity to be below Table 9.5's
  carbide limits. Do not infer a single-phase range for 7266–7268 (or the
  early melts 7071/7095) from blanks. The
  [Table 9.1 averages](Bradley1978-table-9.1.csv) have fewer independently
  Fe-standardized contributions than the printed \(n\) suggests:
  footnote f uses a Ni coefficient for 7262 at 1215 °C and for 7267/7268.
  That procedure does not supply new absolute activity observations.
- **Loading:** Enabled C–Ni rows are for a binary workflow evaluating
  graphite separately as a unary phase. The 51 C–Ni–Ti, C–Cr–Ni–Ti
  and C–Mo–Ni–Ti activity rows are disabled for stock ESPEI's unary
  graphite failure with alloy components present; see the
  [existing reference check](Lobo1976-austenite.md#disposition-of-table-i-rows).
  Raw final assays without an activity record use disabled
  `BULK_C_ASSAY_WT_PCT`; `X` describes overall composition on the
  as-printed analytical standard, and `phases: []` avoids assigning
  any of those assays to a phase. No new fitting weights or approved
  input selections are implied.

## Annealing, extraction, and diffraction

| Source | Archived content and limitation |
| --- | --- |
| [Table 5.4](Bradley1978-table-5.4.csv), p. 70/PDF p. 99 | Seven repeat extractions; cold-zone cooling. Reported spread is RMS (0.013 wt% for both groups). The rounded means overlap the A-7604 entries of Table 7.1; do not count the means again. |
| [Tables 5.5–5.6](Bradley1978-tables-5.5-5.6.csv), pp. 79–81/PDF pp. 108–110 | Ti colorimetry/Mo atomic absorption or Paschen–Runge emission and microprobe ratios on extracted material; intensity repeatability about 2%, chemistry about 5% or 10%, respectively. Preserve the apparently reversed Ti/Mo entries for 7266/A-7783-37 and 7266/A-7603-97 alongside their conflicting ratios; do not repair by swapping without primary confirmation. |
| [Tables 7.1](Bradley1978-table-7.1.csv) and [7.2](Bradley1978-table-7.2.csv), pp. 111, 113/PDF pp. 136, 138 | Post-anneal and post-quench extractions, including as-received control and repeats. Chapter VII identifies a quench-carbon contribution. Table 7.2's differences may be negative and its assays are not substituted for Appendix A. The table gives RMS 0.015 wt% for extraction and 0.019 wt% on the difference used to estimate remaining carbon; these are not in-situ single-phase compositions. |
| [Table 9.3](Bradley1978-table-9.3.csv), p. 158/PDF p. 177 | 21 precipitate analyses, including bulk yield and trace-element limits. `h` indicates mixed cubic MC plus unidentified phase. Precipitate C is inferred by mass balance (10% stated propagated uncertainty); the Mo/Ti-based absolute at.% estimates are not measured endpoints. Yield and lattice-parameter RMS are 0.015 wt% and 0.0001 nm, respectively; compare Appendix A for sample-specific spreads or discrepancies. |
| [Table 9.4](Bradley1978-table-9.4.csv), p. 164/PDF p. 183 | 21 annealing entries, disabled as `EXTRACTED_RESIDUE_WT_PCT`. Bulk C and residue RMS are 3% relative and 0.015 wt%, respectively. Some residues are free carbon (`d`), and inferred dissolved C assumes precipitate chemistry. For A and 449, \(w_C^\mathrm{dissolved}=w_C^\mathrm{bulk}-0.13 w_\mathrm{residue}\) in wt%; the 13% was inferred from the 760 °C treatment, not measured for each row. For C at 760 °C, Bradley allowed 0.07 wt% quench carbon residue and assumed the remaining precipitate was stoichiometric TiC. The B/B15 series overlaps Table 7.1. |
| [Table 9.5](Bradley1978-table-9.5.csv), p. 169/PDF p. 188 | 12 evaluated limits, disabled as `EVAL_C_SOLUBILITY_WT_PCT`. These are intersections of fitted branches, with \(a_C^\mathrm{sat}=\hat\gamma_C X_C^\mathrm{sat}\) and the 7266 \(\hat\gamma_C\) estimated from 7267/7268. They are not observations of either tie-line endpoint. |
| [Tables 9.6–9.7](Bradley1978-tables-9.6-9.7.csv), pp. 178–179/PDF pp. 195–196 | 39 tabulated \(2\theta\) positions (two blank intensities), Cu Kα scan at 0.25° \(2\theta\)/min. Table 9.6's run prints A-7783-97; the preceding text, Appendix A.2 and Fig. 9.8 point to A-7603-97. No phase assignment was made from these peaks. |

Tables 4.1–4.2 are combustion-analyzer and SRM calibration checks, not alloy
thermodynamic observations. Table 5.2's alternative assay/melt-charge
methods were not chosen as phase compositions; use the adopted values in
Table 5.3/A.1. Chapter XI reports unsuccessful quantitative thermomigration
experiments (no resolved gradient or partial decarburization); no thermal
diffusion coefficient was measured. Figures that replot these tables,
calibration curves, micrographs, and failed runs do not add fit targets.

## Citation and overlap

- **Fe calibration:** `Smith1946`, `JANAF1971`, `Banya1969`, `Banya1970`,
  and the older Fe comparisons are traced in the
  [separate calibration audit](Bradley1978-graphite-calibration.md).
  The 32 Fe values here are fresh **assays**, not independent Fe–C
  activities: their activities are calculated from the earlier Smith work.
- **C–Ni and C–Fe–Ni:** Smith (1960), *Trans. Metall. Soc. AIME* **218**,
  62; Wada, Wada, Elliott and Chipman (1971), *Metall. Trans.* **2**,
  2199; Dunn, McLellan and Oates (1968), *Trans. Metall. Soc. AIME* **242**,
  2129. Bradley's Ch. VI Tables 6.2–6.5 and Ch. X Tables 10.3–10.4
  compare or re-reduce literature values. The latter are not new
  C–Fe–Ni measurements. See the [C–Ni](future-sources/C-Ni.md) and
  [C–Fe–Ni](future-sources/C-Fe-Ni.md) source queues.
- **Ti and carbides:** Golovanenko–Tomilin–Konnova (1973),
  *Russian Metallurgy*, no. 2, p. 72, is an independent carburization
  lead; Stover–Wulff (1959), *Trans. Metall. Soc. AIME* **215**, 127,
  supplies the phase-diagram results behind Bradley's secondary Table
  8.4 (with JANAF TiC). Spear–Leitnaker (1969), *J. Am. Ceram. Soc.*
  **52**, 257, is a Ti–Mo carbide identification lead. Kaufman–Nesor
  (1975), *Treatise on Solid State Chemistry*, vol. 5, pp. 179–232,
  is a model/lattice-stability comparator, not observations. Bradley's
  Ch. X parameters and extrapolations were not transferred.
  Braski–Leitnaker, ORNL/TM-5697 (1977), documents alloy fabrication
  and potential heat overlap. The bibliography lists the
  Leitnaker–Potter–Bradley–Franklin–Laing methods paper as “in press”;
  publication details and sample reuse remain to be checked.

Run `python3 source-data/generate_bradley1978.py --check datasets` for the
record replay and `espei --check-datasets datasets` for repository schema
validation. Nothing was fitted, selected, exported, or installed.
