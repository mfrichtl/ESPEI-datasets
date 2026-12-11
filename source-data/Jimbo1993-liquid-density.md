# Jimbo and Cramb (1993): liquid Fe and Fe–C density and molar volume

*Metallurgical Transactions B* **24**(1), 5–10 (February 1993),
[DOI 10.1007/BF02657866](https://doi.org/10.1007/BF02657866), `JimboCramb1993`.
Supplied scan SHA-256:
`9b747731320b123fabd43a17f1af2f5d9670c60f35fca20d0dcf3d186fd71bfb`.

## Table II observations

[Table II](Jimbo1993-table-II.csv), p. 6 (PDF p. 2), gives seven
**condition-level** densities: row 1 for pure Fe, rows 2–3 for 1.91 wt% C,
and rows 4–7 for 3.91 wt% C. The conditions are not a full temperature–
composition grid. The authors report at least four runs per condition
and repeated imaging of each drop, but no run-level values or dispersion.
The density is obtained from sample mass and a Young–Laplace volume
reduction of the X-rayed sessile-drop profile. The authors estimate error
within 1.8% of absolute density, including the experimental and digitizing
steps; the digitizing step alone is below 0.17%. Neither number is a
reported row-level standard deviation. No statistical weights are assigned.

The tabulated carbon contents refer to LECO assays of the **mother
alloys**, not reported post-run drop assays. Experiments used alumina
in a dehydrated CO/Ar atmosphere; the authors report weight loss within
0.2% and no visible reaction or bubbles. Absolute pressure and the
run-specific gas ratio are unreported. `P=101325` is a nominal ambient
index, with no pressure correction or series from which to infer
compressibility. Table I (same page) reports feed impurities in ppm as
printed: Si 5, Mn 27, Cu 16, O 14, H 2, N 26, P 11, S 6. These
characterize the feed, without paired assays or density measurements
for other systems.

Set \(T=t_{^\circ\mathrm C}+273.15\), \(w=c/100\) for printed carbon
content \(c\) in wt%, and \(\rho=1000\rho_\mathrm{printed}\) in
\(\mathrm{kg/m^3}\). With \(M_{\rm C}=0.012011\) and
\(M_{\rm Fe}=0.055845\) in kg/mol, the atom-basis conversions are

\[
x_{\rm C}=\frac{w/M_{\rm C}}{w/M_{\rm C}+(1-w)/M_{\rm Fe}},
\qquad
V_m=\frac{1}{\rho\,[w/M_{\rm C}+(1-w)/M_{\rm Fe}]}.
\]

The alloy compositions are 0.083018 and 0.159093 mol C/mol atoms
(rounded). `VM` is in \(\mathrm{m^3/mol\ atoms}\), with no formula-unit
or site-ratio multiplier. Each `VM` value and its `DENSITY` source
represent **one** observation. The unary `VM` is enabled as an additional
anchor for ESPEI's opt-in `StepLogVA` workflow with supplied positive `V0`,
or as a check against the reviewed Lu liquid-Fe volume; the single point
does not determine thermal expansion. Raw densities have no ESPEI fitting
step. The binary `VM` records retain bulk `X_C` and are disabled because
the detached MQMQA liquid has no native volume-fitting path for them.
They can be selected explicitly in a future detached fit of
reference-pressure \(V_m(T,x_{\rm C})\) with the Lu pure-Fe limit fixed.
The lowest measured alloy concentration is above the peritectic liquid
compositions, so the measurements do not directly determine the dilute
composition derivative.

## Published correlation and comparisons

Eq. (5), p. 9 (PDF p. 5), is archived as a disabled model record:

\[
\rho_{\rm fit}=(7.10-0.0732c)-(8.28-0.874c)10^{-4}(T-1823)
\qquad[\mathrm{g/cm^3}].
\]

Here \(c\) is the numeric carbon content in wt% and \(T\) is in K.
Preserve the printed 1823 K pivot. The paper's nominal range is 0–4 wt% C
and 1250–1550 °C in the liquid field. Eq. (4) is the 1550 °C composition
regression; Eq. (3) smooths the density temperature coefficients using
the alloy data and Steinberg's published pure-Fe average. These are
dependent on Table II and the evaluated unary slope. Fig. 8 is computed
from Eq. (5), and its phase boundaries are background for the plot.
Table III repeats row 1 and compares it with other authors. Tables IV–VI
are reductions of other sources and, in V–VI, of the same Table II
alloys. Figs. 4–6 replot present and literature measurements; Fig. 1
compares prior studies, including Saito–Sakuma at 1700 °C, and Fig. 7
compares temperature coefficients. None adds a new independent
observation from this work. The published formula at the Table II
conditions differs from those measurements by at most 0.65% using the
printed coefficients; no fit was performed in this ingestion.

## Source overlap and follow-up

- [1–6] are earlier liquid-alloy evidence. Lucas [3] and Widawski–Sauerwald
  [2] are the main comparisons used in the conclusion. Prefer the original
  compositions and conditions to the nominal 2 and 4 wt% grouping in
  Tables V–VI. The spelling of the coauthors of Benedicks [1] varies
  across sources; check the original by volume and page. Track the
  series in the [Fe–C volume checklist](future-sources/C-Fe.md#carbide-and-fe-c-solution-volumes).
- [7] is an earlier conference paper, with run-level overlap unresolved.
  [8], `JimboCramb1992Interfacial`, uses the same apparatus, also studies
  Fe–C drops, and reports **7.127 g/cm³** for pure Fe at 1550 °C
  (§4.2/Table 4), versus **7.124** here. The two papers do not supply a
  run crosswalk. Do not pool these values as independent replicates.
  [9–11] give substrate-reaction context; [12–17] concern
  capillarity and profile processing.
- [18–31] are pure-Fe comparisons or inputs to reported linear
  reductions. Lucas [18] is the 1960 unary paper, separate from the 1964
  alloy paper [3]. The apparent maximum-bubble-pressure method for
  Lucas [18] in the 1993 Table III conflicts with the Archimedean
  assignment in the 1992 Table 4; verify against the original.
  Saito–Sakuma [5] and [31] are separate conference citations, and
  Vertman [4] and [22] have different author lists. Check overlap before
  combining sources. [32] `Steinberg1974LiquidDensity` is the slope
  compilation behind Eq. (3); [33] `Crawley1974LiquidDensity` and [34]
  Iida–Guthrie are secondary guides. See the [liquid Fe checklist](future-sources/Fe.md#liquid-density).

## Validation

`python3 source-data/generate_jimbo1993.py datasets --check` reproduces
all seven JSON files. `espei --check-datasets datasets` passes; the
default loader returns one Jimbo–Cramb record and including disabled
records returns seven. The independent composition and volume checks
use the mole-fraction-weighted molar mass. The opt-in ESPEI 0.9.1 volume
step selects the unary liquid Fe configuration and gives the expected
finite \(\ln(V_m/V_0)\) response in an isolated model with positive,
fixed \(V_0\). No database was fitted or updated.
