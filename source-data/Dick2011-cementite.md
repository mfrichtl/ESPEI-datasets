# Dick et al. (2011): calculated thermodynamics of cementite

A. Dick, F. Körmann, T. Hickel, and J. Neugebauer, *Physical Review B*
**84**, 125101, [DOI: 10.1103/PhysRevB.84.125101](https://doi.org/10.1103/PhysRevB.84.125101).
Supplied nine-page PDF SHA-256:
`02353cda13bfea13d2f63bf2db668b707a15d5a31643bea886e02db6c4fafa47`.

## Heat capacity (Fig. 3, p. 125101-5, PDF p. 5)

The solid red curve is **calculated total \(C_p\) at zero pressure**.
Sections II and III.D combine quasiharmonic phonons, finite-temperature
PAW/PBE electronic excitations, and magnetic excitations from spin QMC
on an effective nearest-neighbor Heisenberg model. The exchange parameter
is set using **Umemoto et al.'s \(T_c=483\) K** (Ref. 25); the peak is
not an independent observation of \(T_c\). The calculations do not
include coupling of magnetic disorder to the phonons.

[Vector samples](Dick2011-fig3-cp.csv) preserve the total (solid),
vibrational + electronic (dash-dot), and vibrational-only (dashed) red
paths. Only the total is a `CPM` record; the other paths are raw
source evidence, not additional targets. The open markers are previously
published experimental evidence (Seltz, Näser, Mazur–Zacharko, Andes,
Umemoto); use the existing records rather than reimporting these
markers. The green symbols/line are evaluations, including Hallstedt,
Chipman, Darken–Gurry, and Gustafson, not new experiments.

Digitization used `pdftocairo -f 5 -l 5 -svg INPUT.pdf page5.svg`.
Select the three long red paths in Fig. 3 (`stroke-width="0.711"`;
solid, dash array `0.71063 2.1319 3.5531 2.1319`, and dash array
`4.9744 2.1319`), excluding legend swatches and shaded fills. Apply their
SVG transforms to the polyline vertices. In page points with \(y\)
increasing downwards, the main tick centers are \(x_0=103.3632816\),
\(x_{1500}=254.3046877\), \(y_0=211.1406250\), and \(y_4=90.7343750\).
Sample each path at \(x=x_0+(x_{1500}-x_0)T/1500\) by linear interpolation
between adjacent vertices. Convert the resulting ordinate by
\(C_p=4R(y_0-y)/(y_0-y_4)\), where \(R=8.3145\) J/(mol·K)
(`float(pycalphad.variables.R)`). The axis is \(k_\mathrm B/\mathrm{atom}\),
so there is no formula-unit division. The CSV keeps plot coordinates
and values on the original scale; the JSON rounds to 0.001 J/(mol atoms·K)
for storage, not as an uncertainty.

There are 38 samples from 30–1490 K, denser near the peak and at low
temperature; the red paths run from about 25 to 1499 K with this
calibration. No endpoints were extrapolated. The cumulative curves
cross at low temperature in the PDF; do not interpret their small
differences there as resolved magnetic or electronic \(C_p\). Use the
total as a **theoretical shape comparison** in the 20–68 K and
high-temperature experimental gaps, not as measured Cp filling them.
The 67-row next-trial selection is unchanged.

## Formation energy (Table I, p. 125101-4, PDF p. 4)

Equation (2) uses per-atom Helmholtz energies:
\(\Delta_\mathrm f F=F_{\mathrm{Fe_3C}}-(3F_{\alpha\mathrm{-Fe}}+F_\mathrm{C})/4\).
The disabled custom output `FM_FORM` keeps this definition and the
zero-pressure, 0 K limit. The six values below are variants of **one**
PAW/PBE study; bracketed Table I values include zero-point vibrational
energy (ZPE). Convert each directly from meV/atom by multiplying by
\(10^{-3}eN_\mathrm A=96.48533212331002\) J/(mol atoms) per meV/atom,
with \(e\) the exact elementary charge in C and \(N_\mathrm A\) the
exact Avogadro constant in mol⁻¹.

| Carbon reference | Static (meV/atom) | With ZPE (meV/atom) |
| --- | ---: | ---: |
| PBE graphite, directly calculated (b) | +45.6 | +24.3 |
| Diamond (c) | +14.5 | −8.7 |
| Graphite estimated by shifting diamond (a) | +19.5 | −13.7 as printed |

The last bracketed value does not follow from lowering the diamond
reference by 20 meV per **carbon** atom: Eq. (2) predicts a **+5**
meV/atom change relative to diamond, not the **−5** printed for the
ZPE pair. Preserve the printed number but do not use it quantitatively
until resolved. Do not substitute any diamond result for a graphite
result. The authors warn that static PBE with uncorrected graphite
benefits from error cancellation; ZPE and the carbon convention matter
to both the absolute value and predicted stability.

Dick's static shifted-diamond result (+1.881 kJ/mol atoms) is close
to the already-enabled Hallstedt et al. (2010) result (~+2.0),
which also uses static PAW/PBE and a diamond-to-graphite correction
(2.4 kJ/mol C, with no ZPE). Hallstedt cites the same authors' work
then in preparation (Ref. 6); do not give these values independent
weights or replace the Hallstedt target based on this source audit.
Table I's secondary 298 K calorimetry range and the 47.5 meV/atom
estimate to 0 K are not new observations. The latter's footnote g
points to Refs. 10 and 45, not to the EELS/XMCD structural and
magnetic references in its row.

## Free-energy comparisons and citations

Figures 4–5 compare zero-pressure phase \(F(T)\) curves aligned to
CALPHAD at 200 K. Figure 6 shows both unaligned and 200 K-aligned
\(\Delta_\mathrm f F(T)\), with different iron magnetic treatments
(QMC vs RPA) and distinct graphite/diamond panels. The aligned curves
strip out the offset difference by construction. Neither the aligned
curves nor the CALPHAD curves establish an independent absolute
formation energy or entropy; the plotted zero of \(\Delta_\mathrm f F\)
is not an independently observed equilibrium. No free-energy traces
were digitized in this pass. If needed for detached review, use
unaligned curves for absolute comparisons and label any separately
aligned thermal-shape comparison and its origin.

Reuse `Dick2011`, `Hallstedt2010`, `Umemoto2001`, `Chipman1972`,
`Gustafson1985`, `DarkenGurry1951`, `Naeser1934`, `Mazur1969`,
`Andes1935`, `Seltz1939`, `Meschel1997`, and `Roth1929` as appropriate.
The plotted Andes 1936 paper and Seltz 1940 publication are leads
to check against the existing thesis/earlier records, not extra
series here. Dick's primary-reference leads are listed in the
[C–Fe source checklist](future-sources/C-Fe.md#cementite-calorimetry-and-formation).
No fits or model comparisons were run.
