# Cementite (Fe₃C) source records

The stoichiometric endmember is `FE:C` with site ratios 3:1. The
thermochemical records store values per mole of atoms. Where 101325 Pa is
nominal, it does not imply a pressure correction.

## Heat capacity and entropy

- **Seltz and Näser:** The default cementite `CPM` selection contains only
  these 47 rows. Seltz is derived from steel calorimetry; Näser is a set of
  secondary point estimates digitized from the diamonds in
  [Hallstedt et al., Fig. 1](https://ars.els-cdn.com/content/image/1-s2.0-S0364591610000052-gr1.jpg).
  The Näser record cites the figure's paper; the original 1934 citation
  remains in its source metadata. The disabled Andes values can be selected
  explicitly for a sensitivity comparison.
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

## Checks needed before using held phase-boundary records

- **[Swartz (1967)](https://onemine.org/documents/part-i-papers-the-solubility-of-cementite-precipitates-in-alpha-iron):**
  Check the original figure/table and legend to map the 15 rows to specimen
  and stress state. The 9- and 6-row blocks have not been identified as
  stress-free spheroidized or self-stressed quench-aged results.
- **[Benz and Elliott (1961)](https://www.ceesvandevelde.eu/ironcarbondiagrams/BenzElliott1961a.htm):**
  The reproduced revised diagram identifies the 727 °C metastable
  eutectoid. One three-phase `ZPF` record now replaces its three pairwise
  encodings, with the original compositions and unknown cementite endpoint
  preserved. It is diagram-derived, not a diffusion-couple observation.
  Verify the source series and coordinates of the six held
  austenite–cementite rows before including them in a fit; they are not
  the authors' austenite solidus measurements.
