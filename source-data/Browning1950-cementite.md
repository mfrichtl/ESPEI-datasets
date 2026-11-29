# Browning, DeWitt and Emmett (1950): carbide–gas equilibria

L. C. Browning, T. W. DeWitt and P. H. Emmett, “Equilibria in the Systems
Fe₂C–Fe–CH₄–H₂ and Fe₃C–Fe–CH₄–H₂,” *J. Am. Chem. Soc.* **72**(9),
4211–4217 (September 1950), [DOI: 10.1021/ja01165a108](https://doi.org/10.1021/ja01165a108).
Seven-page PDF SHA-256:
`5915710e8f24a70a512b24f66502529c38f39681e9fc7eb0ac60b7863a375d92`.
The original print date and the ACS digital publication date identify the
same article. Tables were checked on the rendered pages, including an
enlarged view of Table II; no points were digitized from the figures.

## Table II: primary Fe₃C equilibrium constants

[Raw Table II](Browning1950-table-II-Fe3C.csv), printed p. 4214 (PDF 4),
preserves all **15** final runs, 320.5–468.0 °C (593.65–741.15 K), in
printed order. Runs 70 and 71 are separate measurements at 337.2 °C,
approached from opposite sides. These are equilibria with α-Fe and
cementite (their historical “β” label for the range above 190 °C),
not Fe₂C and not an FCC carbon-activity series. The label does not
require a separate cementite phase model. The experimental pressure,
not the standard-state pressure, varies by run. The raw gas
percentages and pressures are retained even where they disagree.

The authors report an estimated total temperature uncertainty of
**±1 °C**, furnace stability within ±0.25 °C in a run, and a 0.1 mmHg
manometer reading increment. These are not row-level standard
deviations for \(K_p\). They report agreement between the H₂-rich
(reduction) and CH₄-rich (carbiding) approaches. X-ray diffraction
showed the disappearance of Fe₂C lines and appearance of Fe₃C
after conversion. A small amount of free carbon was present; the
authors judged it kinetically too slow to control the final values.
Do not assign \(a_\mathrm C=1\) in these runs based on that impurity.

Samples from Table II's footnote, with the original starting samples
from Table I:

| Runs | Sample | Origin and pretreatment | Reported carbidic C (%) |
|---|---|---|---:|
| 68–73 | G | From butane-carburized F; reduced at 300 °C, heated 3 h at 500 °C | 4.2 |
| 77–78 | I | From butane-carburized H; heated 3 h at 500 °C | 6.2 |
| 80 | J | From butane-carburized J; heated 3 h at 500 °C | 4.6 |
| 85–88 | E | CO at 235 °C; heated 3 h at 500 °C | 4.7 |
| 89–90 | L | CO at 235 °C; heated 5 h at 460 °C | 4.4 |

For run 80 the footnote points to “Sample J (Table II)”; the original
butane treatment for J is listed under run 79 in **Table I**. The
discussion groups E and L as the six CO-origin experiments, but the
footnote gives distinct heat treatments; use the footnote for
run-level conditions. Carbidic C here describes the sample, not a
measured cementite phase composition.

### Internal checks on the printed data

The archival `KP_FE3C_CH4_H2` record retains **the published K column**.
The two independent arithmetic checks on printing are
\(p_{\mathrm H_2}^2/p_{\mathrm{CH_4}}\) and
\((y_{\mathrm H_2}^2/y_{\mathrm{CH_4}})P_\mathrm{tot}\), with equilibrium
gas fractions from percentages divided by 100. These are redundant
reductions of the same observation, not independent measurements.

| Run | As-printed issue and consequence |
|---|---|
| 69 | The gas percentages and total imply \(p_{\mathrm H_2}\approx0.0307\) atm and support the reported 0.00196. The printed 0.0301 atm gives about 0.00189. Hold the discordant partial pressure, not the independently corroborated printed quotient. |
| 71 | The partials sum to 0.4710 atm, versus the printed 0.4706. Both reductions support the printed \(K_p/\mathrm{atm}=0.00142\) at the table's precision. |
| 73 | The equilibrium percentages sum to 101%, and the printed \(p_{\mathrm{CH_4}}\), 0.4625 atm, exceeds the printed total, 0.4455 atm. Swapping these two and reading the equilibrium CH₄ percentage as 96.32 would agree with the printed 0.00065, but that is a conjecture, not a replacement transcription. Keep this row identifiable for a hold or sensitivity in any later reduction. |
| 78 | The initial percentages sum to 100.59%; the equilibrium partial pressures reproduce the printed quotient. Do not silently renormalize the initial gas. |
| 89 | The partial pressures sum to 0.4680 atm, versus the printed total of 0.4880. The partial pressures reproduce the published 0.0425. Hold the disputed total rather than overwriting it. |

Smaller rounding differences are not new uncertainties. No fields
were changed, no repeated temperatures were averaged, and no fit
weights were inferred. Fig. 4 replots Table II alongside Watasé;
Fig. 5 replots Tables I and II. Neither adds observations. Fig. 2's
preliminary runs include uncertain carbide identity, possible free
carbon or grease contamination, or other author exclusions, so are
not pooled with these final rows.

### Standard-state reduction for a later cementite fit

The measured reaction (2) is
\(\mathrm{CH_4}(g)+3\mathrm{Fe}(\alpha)
\rightleftharpoons\mathrm{Fe_3C}+2\mathrm H_2(g)\). In the paper's
ideal-gas pressure convention with unit solid activities,
\(K^\circ=(p_{\mathrm H_2}/p^\circ)^2/(p_{\mathrm{CH_4}}/p^\circ)=
K_p/p^\circ\), \(p^\circ=1\,\mathrm{atm}=101325\,\mathrm{Pa}\).
Thus the printed numerical \(K_p/\mathrm{atm}\) is already the
numerical dimensionless \(K^\circ\) on that standard. The custom
archive uses `conditions.P` for this **known standard pressure**,
not as a nominal experimental pressure. It stores the measured
total pressures as row-aligned metadata, separately from the
standard-state constant; partial pressures remain in atm in the CSV.

At the same \(T\) and standard pressure, add reaction (7),
\(\mathrm C(\mathrm{graphite})+2\mathrm H_2(g)\to\mathrm{CH_4}(g)\):

\[
\Delta_\mathrm f G^\circ_{\mathrm{Fe_3C,\,per\,atom}}(T)
=\frac{\Delta_\mathrm f G^\circ_{\mathrm{CH_4}}(T)
      -RT\ln K^\circ(T)}{4}.
\]

Here energies on the right before division are in J/mol of
methane/reaction, \(R\) in J/(mol·K), and the result is in J/mol atoms.
Do not divide \(K^\circ\) by four. A different gas standard pressure
requires a consistent transformation of **both** gas legs. Use a
validated methane formation-Gibbs reference relative to graphite
and H₂ at the run temperatures; do not use Fe or monatomic C
`GAS` as the methane reference. The input data do not require
adding CH₄, H₂ or Fe–C interactions to the binary database. No
fugacity or condensed-phase pressure correction is assumed here.

These primary runs can constrain cementite's Gibbs energy before
the FCC assessment because the solid Fe reference is α-Fe. Their
temperature span gives sensitivity to both affine offsets at fixed
Cp, but the separate intercept and slope still depend on the
restricted range, shared samples, the methane reference, and the
frozen thermal model. Prefer an explicit reduced run-level analysis
to fitting both published formation curves. No methane values or new
run-level formation energies were generated as part of ingestion.

## Table III: authors' derived formation thermochemistry

Raw values, printed p. 4215 (PDF 5), in **kcal/mol Fe₃C**. At 298.16 K
the print shows **positive 4.661** in the Watasé column; the OCR minus
is not in the scan.

| T (K) | ΔF°f Watasé | ΔF°f present data | ΔH°f Watasé | ΔH°f present data |
|---:|---:|---:|---:|---:|
| 298.16 | 4.661 | 4.441 | 5.756 | 5.453 |
| 400 | 4.174 | 4.000 | 6.428 | 6.028 |
| 500 | 3.542 | 3.447 | 6.742 | 6.341 |
| 600 | 2.93 | 2.85 | 6.839 | 6.446 |
| 700 | 2.32 | 2.25 | 6.781 | 6.380 |
| 800 | 1.72 | 1.68 | 6.514 | 6.122 |

Only the “present data” columns are in the separate disabled
`GM_FORM` and `HM_FORM` records. Keep the historical 298.16 K
as printed. \(F\) is the isobaric Gibbs energy; for both functions
the formation reference is \(3\mathrm{Fe}(\alpha)+
\mathrm C(\mathrm{graphite})\to\mathrm{Fe_3C}\) at the listed \(T\).
The conversion is \(4184/4=1046\) J/mol atoms per kcal/mol Fe₃C;
at 298.16 K this gives \(+4.645286\) kJ/mol atoms for \(G\) and
\(+5.703838\) for \(H\). At 600 and 700 K the Gibbs values are
\(+2.9811\) and \(+2.3535\) kJ/mol atoms. These are the authors'
**evaluated values**, not point calorimetry or primary measurements
of formation. Temperatures 298.16, 400, 500 and 800 K lie outside
the authors' Table II interval.

For the gas reaction, the authors used Kelley's
\(\Delta_r C_p=21.13-26.26\,10^{-3}T+1.118\,10^6 T^{-2}\) in
cal/(mol reaction·K) (Eq. 3), adjusted an enthalpy constant and
term linear in \(T\) using Table II (footnote 13a), and report
in cal/mol reaction (Eqs. 4–5):

```text
ΔrH° = 18584 + 21.13 T − 13.13e−3 T² − 1.118e6/T
ΔrG° = 18584 − 48.66 T log10(T) + 13.13e−3 T² − 0.559e6/T + 110.40 T
```

\(T\) is the numerical temperature in K. These formulas pertain to
reaction (2), not formation from graphite. The \(T^{-1}\) terms also
make the formulas unsuitable for a 0 K limit. For Table III the
authors added Rossini's methane formation contribution. Their
reported deviations from Eq. (5) describe that fit, not independent
observation errors. The Watasé columns are their separate reduction
of the **1933 gas-equilibrium** paper, not the 1928/1930 combustion
reduction and not new rows from the original gas experiments.

The Darken–Gurry Table III Browning row repeats the present-data
values at 298/600/800 K with rounded temperature labeling and a
related entropy reduction. Their own assessed Gibbs/enthalpy also
reuse this evidence, as do later comparisons. Do not pool Table II,
Browning Table III, and Darken–Gurry as separate constraints.

## Other carbide: do not map Table I to cementite

[Raw Table I](Browning1950-table-I-Fe2C.csv), printed p. 4213 (PDF 3),
contains **23** runs on the authors' approximately Fe₂C carbide, with
α-Fe, CH₄ and H₂. Use the printed 296.3–359.1 °C range, not the rounded
295–350 °C in the summary. Several columns do not close as printed
(for example, runs 44, 47, 56, and 63); no values were repaired. The
authors track preparation batches D, F, H, J and K and distinguish
this carbide from hexagonal Fe₂C on p. 4217. Do not assign a modern
phase or model stoichiometry based on the historical formula alone.

Table IV (p. 4215/PDF 5) reports derived \(\Delta_f F\) from α-Fe and
graphite: at **450, 500, 550, 600, 650 K** the values are **3.757,
3.613, 3.570, 3.360, 3.230 kcal per mole of nominal Fe₂C**. The
reduction assumes that reaction (1) has the same \(\Delta_r C_p\)
as reaction (2), not experimentally determined Fe₂C heat capacity.
Table I and IV stay in the raw source archive pending phase identity
and reference audit. Tables V–VI are derived hydrocarbon equilibria,
not Fe–C targets, and were not transcribed.

## Citation audit

- Refs. 1 and 12 are a contribution note and Podgurski's private
  communication, respectively; neither is a separate data source.
  Refs. 2(a,b), 3 and 4 (Bahr–Jesson, Hägg, Jack and Hofer) are
  historical carbide identity/preparation leads. Ref. 18
  (Hofer–Cohn–Peebles, *JACS* **71**, 189, 1949) concerns distinct
  carbide forms; verify before assigning a CALPHAD phase.
- Refs. 5–7 are Fischer–Tropsch/Bahr mechanism context. Refs. 9–11
  (Porter–Bardwell–Lind, Brunauer–Emmett–Teller and Benedict)
  support apparatus/characterization, not Fe–C equilibrium rows.
- Ref. 8 is Kelley, Bureau of Mines Bulletin 407 (1937),
  the heat-capacity input and earlier equilibrium assessment;
  distinguish from Bulletin 476 (1949) cited by Darken–Gurry.
  Ref. 13a is Browning et al.'s fit explanation, not another paper.
- Ref. 12a is Watasé, *J. Chem. Soc. Japan* **54**, p. 110 (1933).
  Ref. 13 is `Schenck1927`, *Z. Anorg. Allg. Chem.* **164**, 145–185
  ([DOI](https://doi.org/10.1002/zaac.19271640111)). Browning reports
  disagreement with Schenck; audit original reaction direction,
  phase assignments and pressure units before attributing a cause.
- Ref. 14 is `Rossini1947`, *Selected Values of Properties of
  Hydrocarbons*, NBS Circular 461
  ([DOI](https://doi.org/10.6028/NBS.CIRC.461)). The paper cites methane
  formation functions, not a binary gas model. The
  [methane reference audit](methane-formation-gibbs.md) verifies the
  relevant Table 1x rows and compares the 1-atm and 1-bar conventions.
- Ref. 15 is Kummer–Browning–Emmett, *J. Chem. Phys.* **16**, 739
  (1948), a prior Fe₂C reduction overlapping the present series;
  do not count it as an independent run set. Refs. 16–17 (Schuman;
  Kummer–DeWitt–Emmett) concern mechanism/tracer interpretation,
  not new cementite equilibria.
