# Hasebe, Ohtani and Nishizawa (1985): diffusion-couple carbon solubility

*Metallurgical Transactions A* **16**(5), 913–921,
[DOI 10.1007/BF02814843](https://doi.org/10.1007/BF02814843),
`HasebeOhtaniNishizawa1985`. The supplied scan matches the Springer
volume, pagination and author list. The document metadata and publisher
search title show “fee”; the printed title is **fcc**. The scan's SHA-256
is `5ca20304cbb2bd7e6afc61e16a8648fe0e58e6386c93637f717d064be1ba483e`.

## Primary measurements and eligibility

| Source | System and role | Disposition |
| --- | --- | --- |
| [Table I](Hasebe1985-table-I.csv), p. 915 (PDF p. 3) | [C–Fe](../datasets/2-binary/C-Fe/zpf/), 4 ferrite/graphite and 7 ferrite/cementite solvus states | Enabled partial `ZPF`. Only the BCC carbon endpoint was assayed; graphite or cementite endpoint is `null`. The latter branch is metastable with graphite suppressed. |
| [Table II](Hasebe1985-table-II.csv), p. 915 (PDF p. 3) | C–Fe, 5 **paired** BCC/FCC tie lines, 740–850 °C | Enabled `ZPF`, both solution compositions measured at each reported equilibration temperature. |
| [Table III](Hasebe1985-table-III.csv), p. 916 (PDF p. 4) | FCC at graphite saturation, 800–1150 °C: 8 [C–Co](../datasets/2-binary/C-Co/zpf/), 8 [C–Ni](../datasets/2-binary/C-Ni/zpf/) and 32 [C–Co–Ni](../datasets/3-ternary/C-Co-Ni/zpf/) states | 47 enabled partial `ZPF`; 1 conflicting ternary row held. No gas activity was measured. |
| [Table IV](Hasebe1985-table-IV.csv), p. 918 (PDF p. 6) | 14 hypothetical BCC graphite-solubility results | Disabled: seven re-reduce Table I, five re-reduce Table II, and two use assessed peritectics. Not another graphite dataset. |

The CSVs retain the printed assay digits, blank cells, paired tabular atom
fractions, and equilibration times. No specimen IDs or individual
uncertainties are stated. The couple was quenched after equilibration and
chipped at about 0.5 mm spacing; carbon was analyzed by combustion
coulometry (p. 914). The authors give an instrument sensitivity of 0.1 μg
C (0.1 wt ppm per gram of sample), **not** a per-point uncertainty. Their
estimated possible grain-boundary contribution for pure Fe is about
1 wt ppm, not an applied correction. The general text says 2–20 days;
use the actual Table III durations of 1–4 days. Pressure is unreported;
`P=101325` Pa is a nominal index only.

For the ferrite–cementite solvus and α/γ tie lines, the authors used
carbon-enriched Fe and decarburized Fe diffusion couples. Fig. 3 shows
the initial ferrite profile (~5 wt ppm minimum) and the 700 °C/7 day
plateau (174 wt ppm), the same endpoint as Table I; do not count the
profile samples or initial minimum as other equilibria. The Fe/graphite
assembly used a Fe–3 wt% Si layer to buffer unit carbon activity and a
removable Ni coating to limit surface transfer. The estimated Si
penetration was <0.1 mm versus ~0.5 mm sampling spacing. No ternary Fe–Si–C
or Fe–Ni–C endpoint was measured in that assembly. Table III concerns
FCC carbon in the graphite-buffered equilibrated specimens, not the
initially carburized stock. The source does not report a second phase
assay for graphite.

## Composition and source discrepancies

Use the **measured wt% C** columns for Tables I–III. Set
\(w_C=c_{\mathrm{wt\%}}/100\), divide the mass fractions by the element
molar masses, and normalize exactly once:
\(X_i=(w_i/M_i)/\sum_j(w_j/M_j)\).
For Table III interpret the reported 0, 19.7, 39.2, 59.8, 81.1 and 100
wt% Ni column headings as the host-alloy mass ratios, not the nominal
0/20/40/60/80/100 preparation labels or direct phase partition assays.
With \(z\) the host Ni mass fraction, use
\(w_{\rm Ni}=(1-w_C)z\), \(w_{\rm Co}=(1-w_C)(1-z)\).
Atomic masses \(M_C,M_\mathrm{Fe},M_\mathrm{Co},M_\mathrm{Ni}\) are
12.011, 55.845, 58.933194, 58.6934 g/mol. `X_C` and `X_NI` are atomic
fractions in the alloy, not interstitial site fractions or host-metal
fractions. Convert \(T[\mathrm K]=t[{}^\circ\mathrm C]+273.15\).

- **Table II, 750 °C FCC:** the assay is 0.610 wt% and yields
  \(X_C=0.02774424\), while the printed conversion is 0.0270. Fig. 8 of
  the 1984 assessment corroborates the *column choice*
  (~0.61 wt%), but is shared evidence, not another experiment. The wt%
  assay is used, and the conflicting conversion stays in the raw table.
- **Table III, 39.2 wt% Ni at 1100 °C:** 0.229 wt% C is clear in print,
  but Fig. 10's filled Co–40Ni marker at \(10^4/T\simeq7.28\) is
  **above** the 1050 °C (0.260 wt%) marker on the same \(\log X_C\) scale.
  Hold the row with its printed assay rather than correcting it or
  inventing a plot-based substitute. The low **81.1 wt% Ni / 950 °C**
  assay (0.113 wt%) is also conspicuous, but Fig. 10 shows this low point
  on the Co–80Ni trace. It is retained enabled.
- **Table IV:** retain both printed representations; use the printed
  \(X_C\) column only in the disabled reproduction. In particular the
  775/800 °C values of 0.0361/0.0475 wt% imply about
  0.001676/0.002204, not the printed 0.00161/0.00212. The two peritectic
  extrapolations at 1495/1494 °C are from Chipman/Ohtani, respectively, not
  high-temperature measurements of graphite saturation in BCC. Preserve
  the printed order and both reference arms.

## Shared evidence and historical model

The 1985 tables supply the primary publication corresponding to the
[1984 assessment's ref. 42](Ohtani1984-C-Fe-Co-Ni.md#extracted-observations-and-calculated-comparisons).
All 36 previously digitized endpoints map to Table I–III temperatures
and branches (nearest 50 °C for graph-read Co/Ni temperatures).
Maximum deviations in carbon wt% are 0.0002 for Fe ferrite endpoints,
0.014 for Fe austenite, 0.021 for Co and 0.014 for Ni, consistent with
the coarse plots. The 1985 tables additionally resolve the 850 °C Ni
point and give the ternary Co–Ni alloy ratios. All six older ref. 42
files stay disabled, unchanged and superseded for numerical use, not
independent validation. The 1984 calculated phase diagrams used this
experimental evidence. Hasebe 1985 Figs. 4–5 and 7–10 also replot primary
tables or cited sources; no curves or other papers' marks were counted
as independent data. In Fig. 10, the legend's Smith “37” is ambiguous
for the pure Co comparison: ref. 37 is the Fe–Si–C extrapolation source
used in Fig. 7, whereas Fig. 5(a) cites Co data to Smith [28]. Recover the
original before assigning those symbols.

For Table IV, Eq. [7] uses
\(RT\ln X_C^{\alpha/\mathrm{gr}}\simeq
RT\ln X_C^{\alpha/\theta}-\Delta G_{\mathrm{Fe_3C}}^\alpha\).
Here \(\Delta G_{\mathrm{Fe_3C}}^\alpha=G^\theta-3G_{\mathrm{Fe}}^\alpha-G_C^{\rm gr}\)
is a J/mol **formula units** reaction with one mol C per reaction; if
using J/mol atoms, multiply by four for this chemical-potential
relation. Eq. [9] similarly uses
\(RT\ln X_C^{\alpha/\mathrm{gr}}\simeq RT\ln X_C^{\alpha/\gamma}
 -(\mu_C^\gamma-G_C^{\rm gr})\),
with Eq. [8]'s
\(\mu_C^\gamma-G_C^{\rm gr}=\Delta G_C^\gamma-2L_{CV}^\gamma X_C^\gamma/(1-X_C^\gamma)+RT\ln[X_C^\gamma/(1-2X_C^\gamma)]\).
Both use a dilute BCC approximation; the peritectic reduction and the
hypothetical large \(X_C\) are not evidence that it holds at those
compositions. The adopted \( \Delta G_C^\gamma \), \(L_{CV}^\gamma\)
and \(\Delta G_{\mathrm{Fe_3C}}^\gamma\) are the **same** 1984 assessed
functions, not new observations.

In Eq. [5], the historical BCC model writes
\(RT\ln(X_C^{\alpha/\mathrm{gr}}/3)=
-[\Delta G_C^\alpha]^{\rm para}
-([\Delta H_{\rm Fe}^\alpha]^{\rm ferro}/T_{C,0}^{\alpha})\Delta T_C^\alpha\).
The factor three is the number of interstitial sites per Fe atom,
approximating dilute site occupancy as \(X_C/3\); all carbon chemical
potentials are J/mol C. The magnetic enthalpy is per mol Fe,
\(T\) and \(T_{C,0}^{\alpha}\) are K and \(\Delta T_C^\alpha\) is K per unit
carbon atom fraction. The authors used Tables I and IV to evaluate
\(99750-33.6T\) J/mol C and \(-500\) K per unit carbon fraction.
Their \(-500\) K coefficient is not independently measured and is not
separable from the reference and model assumptions in those reductions.
For the paramagnetic comparison they set the magnetic contribution to
zero. For the cementite solvus Eq. [18] adds
\(\Delta G_{\mathrm{Fe_3C}}^\alpha\) to the right side, including the
\(-3[\Delta G_{\rm Fe}^\alpha]^{\rm ferro}\) term from Eq. [19].

For the dilute FCC Co–Ni model (Eq. [31]), the graphite saturation
satisfies
\[
RT\ln X_C^{\gamma/\mathrm{gr}}=
-A_{\rm Co}(T)X_{\rm Co}-A_{\rm Ni}(T)X_{\rm Ni}
-L(T)X_{\rm Co}X_{\rm Ni}
-\frac{\Delta H_{\rm Co}^{\rm ferro}(T^*)}{1367\ \mathrm K}\Delta T_C ,
\quad T^*=T\,\frac{1367\ \mathrm K}{1367X_{\rm Co}+631X_{\rm Ni}+470X_{\rm Co}X_{\rm Ni}},
\]
where the numerical Curie coefficients in the denominator are in K.
The metal \(X\)'s here are the paper's alloy atomic fractions in the
dilute model, not the table's wt% columns.
\(A_{\rm Co}=66650-16.8T\), \(A_{\rm Ni}=47200\) and
\(L=-25700+33.3T\) are in J/mol in the authors' carbon chemical-potential
basis, \(\Delta T_C=-1000\) K per unit carbon atom fraction, and the
magnetic enthalpy is J/mol Co. The paper uses the shape of pure Co's
magnetic \(C_p\) at rescaled \(T^*\) as an approximation for the alloy,
with the magnetic term omitted in the paramagnetic curves. Its fitted
range is the Table III graphite saturation range; the authors do not
report row weights. The [coefficient transcription](Hasebe1985-model-transcription.json)
records the new ternary terms and links the repeated 1984 terms rather
than duplicating them as measurements. No fitting, parameter transfer,
selection change or database installation was performed.

## Citation and overlap follow-ups

- **C–Fe:** [14] Smith **1962** (the 619 °C ferrite/graphite point and
  related solvi) is distinct from [23] `Smith1946` and the 1959 FCC
  cementite solvus. [15] Swartz **1967** is not [17] Swartz **1969**
  (the comparisons in Figs. 4, 7 and 8). Stanley [20], Dijkstra [24],
  Wert [25] and Lindstrand [26] are method/solvus checks; do not treat
  reprinted Fig. 4/8 points as new. Smith **1948** [37] contributes an
  extrapolation from Fe–Si–C, not a measured binary 1000 °C endpoint.
  Wada [16], Chipman [18] and Ågren [19] are historical comparators.
  Orr–Chipman [36] is the unary Fe reference behind Fig. 6 and the
  phase-change correction. Lee–Morris [22] is a segregation caveat,
  not an equilibrium adjustment to the table assays.
- **Co/Ni and ternary:** Rao–Nicholson [27] compare at 1000 °C; recover
  their Co/Ni end points and Co–Ni alloys together. Smith **1965** [28]
  concerns Fe–Co alloys, not the Ni experiments of Smith **1960** [31].
  Schenck–Frohberg–Jaspert [29], Dunn–McLellan–Oates [30] and Wada et al.
  [32] are separate experiments; distinguish gas activities, vapor
  transport and graphite solvi. Normanton [38] supplies pure-Co heat
  capacity for the authors' magnetic term; it is not a carbon-solubility
  observation. Gibala–Moser [39], cited in the note added in proof, is an
  independent 50% Co–Ni alloy series, not a Hasebe Table III composition.
- **Fig. 1:** The Be–Fe, Fe–P, Cu–Fe, Al–Co, Co–Ti, Co–Mo and Co–W
  panels are illustrative secondary plots, not new measurements by
  Hasebe et al. They share axes and mix cited symbols with selected
  curves and extrapolations. Trace Takayama et al. [8] and the named
  studies before extracting phase-specific primary observations; this
  paper provides neither raw tables nor sufficient phase and specimen
  metadata for those systems.

See the open [Fe–C](future-sources/C-Fe.md), [Co–C](future-sources/C-Co.md),
[Ni–C](future-sources/C-Ni.md) and [Co–Ni–C](future-sources/C-Co-Ni.md)
checklists. Validate with `python3 source-data/generate_hasebe1985.py --check datasets`
and `espei --check-datasets datasets`.
