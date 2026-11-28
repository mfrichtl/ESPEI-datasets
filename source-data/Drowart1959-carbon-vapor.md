# Drowart et al. (1959) — carbon vapor over graphite

[J. Chem. Phys. **31**, 1131–1132](https://doi.org/10.1063/1.1730519).
Source PDF SHA-256: `043f3e10bb46f1122642108a7016f497c728d516987cc9a88aca727a87f3433f`.
The experiment used high-purity graphite in graphite liners in tungsten or
tantalum cells. The effusing to geometric vaporizing area ratio was less than
\(10^{-5}\). The measured signals are ion intensities; the authors attribute
them to direct ionization of the corresponding neutral vapor species.

## Atomic carbon

The authors **adopted**, rather than measured here, \(\Delta_\mathrm{f}H^\circ(0)\)
of 169.58 kcal per gram-atom for graphite to neutral atomic C(g), citing work
reviewed by Kern (1956). They held it fixed in the analysis to reduce sensitivity
to temperature uncertainty. The disabled `GAS/HM_FORM` record preserves that
reference value (709522.72 J/mol C), not a second atomization anchor. Figure 1
shows the atomic-carbon pressure reference as a line, without a distinct set of
atomic-carbon observations. Its caption says the pressure scale applies directly
only to C(g), but no ordinate pressure unit is printed. No absolute C(g)
partial-pressure series, Cp, or entropy was imported.

## Figure 1 (p. 1131) and vapor composition

[Marker centers](Drowart1959-fig1-markers.csv) are a conservative subset of
resolvable Fig. 1 points. The sharpest identifiable open markers near the
labeled C2 and C3 traces and identifiable filled C4 and open C5 markers are
included. Ambiguous or overlapping markers, straight calculation lines, and the
two points marked `f` (earlier filament results, cited as ref. 3) are excluded.
No hidden repeats were reconstructed or visible points averaged.

Reproduce the pixel coordinates (origin top left) with Poppler, using the PDF
page that contains printed p. 1131:

```sh
pdftoppm -f 2 -l 2 -singlefile -scale-to 2450 -x 920 -y 1090 -W 760 -H 1155 \
  -png source.pdf drowart1959-fig1
```

The horizontal scale is \(10^4/T\) (x = 84.5 and 728.0 at 3.6 and 5.6).
The printed logarithmic ordinate is calibrated at y = 45.5 and 957.8 for
\(10^{-5}\) and \(10^{-12}\), using the left axis. JSON values are the
base-10 log coordinates on this scale, rounded to 0.01, with reciprocal
temperatures converted to K and rounded to 1 K. These are digitization steps,
not experimental uncertainties.

The four `FIG1_LOG10_ORDINATE` files retain these **as-plotted positions** at
17 eV. They do not treat the cluster markers as absolute partial pressures
or as raw \(I(\mathrm{C}_n^+)/I(\mathrm{C}^+)\) ratios. The paper gives
divisors of 2.30, 3.66, 4.96, and 6.30 (C2–C5) for converting intensity ratios
to **relative** neutral partial pressures. The \(I(\mathrm{C}_6^+)/I(\mathrm{C}^+)\)
and \(I(\mathrm{C}_7^+)/I(\mathrm{C}^+)\) limits are each **less than**
\(5\times10^{-4}\) at 2500 K, not detections. Reported appearance potentials
for C through C5 are 11.3 ± 0.2, 12.0 ± 0.6, 12.6 ± 0.6, 12.6, and 12.5 ± 1 eV;
they are not thermochemical values.

The paper calculates a 4100 K graphite sublimation point and C:C2:C3:C4:C5
ratios of 1:2.8:4.5:0.35:0.5 there. These are extrapolations for a mixed
vapor. The 3800 K carbon-arc result cited for comparison is a brightness
temperature, not the equilibrium temperature. None is a ZPF anchor.

### Derived reaction Gibbs energies

The four `DG_REACTION` files are derived from the same 50 markers. Based on
the Fig. 1 caption and the relative-intensity analysis on p. 1132, interpret the
cluster marker's vertical offset from the atomic line at the same \(1/T\)
as \(\log_{10}[I(\mathrm{C}_n^+)/I(\mathrm{C}^+)]\). No absolute pressure
unit is needed: the common pressure scale cancels. The atomic line is
digitized at seven positions and fitted as a straight line in pixel coordinates;
its samples are calibration points, not observations. All converted markers
are within the sampled line. From top-origin pixel coordinates \(y\), and
with \(d_n\) the paper's divisor for the cluster,

\[
\log_{10}\frac{p_{\mathrm{C}_n}}{p_{\mathrm C}}
  = \frac{y_{\mathrm C}-y_{\mathrm{C}_n}}{(957.8-45.5)/7}
    -\log_{10}d_n.
\]

For ideal neutral vapor in equilibrium with pure graphite, the ratio is
the equilibrium constant for
\(\mathrm{C(g)}+(n-1)\mathrm{C(graphite)}\rightleftharpoons
\mathrm{C}_n\mathrm{(g)}\). The two gas standard-pressure factors cancel
and graphite has unit activity. Store
\(\Delta_rG^\circ=-RT\ln(p_{\mathrm{C}_n}/p_{\mathrm C})\) in J per mole
of reaction as written, **not** \(\Delta_fG^\circ\) of the cluster or a
per-mole-C value. The JSON gives the reaction stoichiometry, both log ratios,
the line coordinates, the factor, and the value of `pycalphad.variables.R`.
Temperatures are carried over from the marker records, and Gibbs energies
are rounded to 100 J/mol of reaction. Rounding does not establish precision.

As a consistency check on the plot interpretation, reading the printed
straight cluster lines at 2500 K (x = 213.2; y ≈ 311, 169, 541, 500 for C2–C5)
and applying the divisors gives approximately \(+30,-13,+130,+120\) kJ/mol of
reaction. Reconstructing from
Table I's third-law enthalpies and free-energy functions, the adopted atomic
enthalpy, and the 0 K-referenced thermal functions from [JANAF C-003] and
[C-002] gives approximately \(+30,-11,+127,+119\) to \(+120\) kJ/mol.
The agreement at 2500 K supports the normalization, but is not independent
validation: Table I used the same signals. The 4100 K
mixed-vapor extrapolation is outside the figure and was not used to calibrate
or derive dataset values. Do not count these records as new observations
alongside the marker data or Table I.

[JANAF C-003]: https://janaf.nist.gov/tables/C-003.html
[C-002]: https://janaf.nist.gov/tables/C-002.html

## Table I (p. 1132)

The [transcription](Drowart1959-table-I.csv) preserves original units, reported
plus/minus values, both free-energy-function rows for C4 and C5, and the
inequalities for C6 and C7. The four cluster `HM_FORM` records store the
second- and third-law **derived** sublimation estimates for C2–C5, referenced
to graphite at 0 K. A repeated second-law estimate for C4 or C5 is stored
once and identifies both printed rows; the alternative third-law results
remain separate. These are not independent of the relative-intensity data or
the adopted C(g) standard. Table I reports second-law C3 as 186.7 ± 1.5
kcal/mol; the 188.1 label in Fig. 1 matches the table's third-law estimate.

Cluster values are converted with 4184 J/kcal and stay **per mole of the
printed molecular formula**, not per mole of carbon atoms. The free-energy
functions cited from Pitzer and Clementi, bond energies, and inequalities
remain CSV-only. In particular, the C6 and C7 third-law limits are not
point-valued formation enthalpies.

All thirteen JSON files are **disabled**. `DG_REACTION` is a local comparison
label, not a stock ESPEI fitting output. `GAS_Cn_DROWART1959` and its single,
unit-site whole-formula constituent are comparison placeholders; none is an
existing LC-steels configuration. All JSON `P=101325` entries are indexing
conditions, not reported pressure points, an inferred standard-state
conversion, or a pressure dependence.

To reproduce the records from the repository root in an environment with
pycalphad installed, run
`python source-data/generate_drowart1959.py`. Add `--check` to verify without writing.
