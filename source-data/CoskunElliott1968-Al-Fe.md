# Coskun–Elliott (1968): Al activity in Al–Fe at 1315 °C

A. Coskun and J. F. Elliott, “Activity of Aluminum in Al-Fe Alloys at
1315 °C,” *Transactions of the Metallurgical Society of AIME* **242**,
253–255, February 1968, `CoskunElliott1968AlFe`.
The supplied scan prints 1968; the year in its filename is 1969.
The [AIME volume index](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol242.html)
lists the paper; its old PDF URL redirects to the library homepage.
Inspected PDF SHA-256:
`963e728495c4dbf54d81e3c0d429c5910a751cc55fca25668d3b93d2044573dc`.

## Measurement and reference

Fig. 1 and the methods (pp. 253–254, PDF pp. 1–2) describe hydrogen
transpiration with a Pt-wire/Mo-foil condenser. At fixed temperature and
hydrogen pressure, the equilibrium partial pressures of Al(g) and AlH(g)
both scale with Al activity. The authors calculate an effective Al
pressure from the condenser weight gain. The common AlH contribution
cancels in the ratio to the effective pressure measured over pure liquid Al:

$$
a_{\rm Al} =
\frac{p_{\rm eff,alloy}}{p_{\rm eff,pure\,Al(l)}},
\qquad
\gamma_{\rm Al}=\frac{a_{\rm Al}}{x_{\rm Al}},
\qquad
\mu_{\rm Al}-\mu_{\rm Al}^{\rm pure\,liquid} = RT\ln a_{\rm Al}.
$$

The ratio and activity coefficient are dimensionless; \(x_{\rm Al}\) is
the as-prepared bulk atomic fraction. Both pressures in the ratio are
in \(10^{-6}\) atm. The pure-Al calibration is 109.4 in these units,
from six determinations, with a sample standard deviation of 5.7 in
the text and 6 in Table I. All alloy activities share this denominator.
The pure atomic vapor pressure quoted on p. 254 is from [4, 5] and cannot
replace the measured effective pressure.

The model comparison uses 1588.15 K (1315 °C) and nominal 101325 Pa
for the sample and standard, consistent with the discussion of
\(p_{\mathrm{H_2}}\) near 1 atm. The paper gives no run-by-run total
pressures. No pressure or temperature correction was applied. Estimated
instrument uncertainties are ±1% for molar flow, ±2% for condenser
weight gain, ±0.1% for elapsed time and ±3 °C for the equilibration zone.
Prepared assays checked by the authors were within 0.2 pct of target;
the mean Al content across the three pellets fell by up to 0.8 wt pct
after equilibration. No individual post-run compositions are given.

## Table I and dataset selection

[Table I transcription](CoskunElliott1968-table-I.csv), p. 255 (PDF p. 3),
preserves all nine lines, the printed precision, determinations, blank
cells, and qualifier marks. Its `pressure_source_alloy` column identifies
which measurement supplies the pressure. Footnotes:

- `*`: standard deviation of the experimental measurements,
  \(s=[\sum_i(X_i-\bar X)^2/(n-1)]^{1/2}\).
- `†`: condenser weight gain corrected for Fe vapor, assuming
  \(\gamma_{\rm Fe}=0.68\). The other corrections were too small to be
  significant. The printed `0.505†` in row 5 is a bulk fraction of 0.505.
- `‡`: endpoints of the liquid + solid region from Hultgren et al. [4].

| Alloy | \(x_{\rm Al}\) | \(a_{\rm Al}\) from the pressure ratio | \(\gamma_{\rm Al}\) recalculated (printed) | \(\log_{10}\gamma_{\rm Al}\) recalculated (printed) |
|---|---:|---:|---:|---:|
| 1 | 0.899 | 0.803473 | 0.89374 (0.89) | −0.04879 (−0.049) |
| 2 | 0.813 | 0.643510 | 0.79153 (0.79) | −0.10154 (−0.10) |
| 3 | 0.685 | 0.346435 | 0.50574 (0.51) | −0.29607 (−0.30) |
| 4 | 0.606 | 0.212066 | 0.34994 (0.35) | −0.45600 (−0.46) |

The four homogeneous liquids round to both printed coefficient columns.
The [enabled `ACR_AL` record](../datasets/2-binary/Al-Fe/activity/LIQUID/AL-FE-ACR_AL-LIQUID-CoskunElliott1968-table-I.json)
uses the pressure ratios rather than coefficients rounded in the table.
Their stored digits are for numerical reproducibility. The printed
pressure scatter is retained in source units, including the printed
zero for alloy 4; it does not imply an exact constraint. No independent
activity uncertainties or fit weights were inferred from the pressure scatter.
Row 0 is the calibration and defines unit activity.

The [disabled specimen record](../datasets/2-binary/Al-Fe/evaluated/AL-FE-ACTIVITY_AL_SPECIMEN-CoskunElliott1968-table-I-held.json)
preserves one derived activity for alloy 5 (0.167276) and one for
alloy 6 (0.062157). Table I describes alloy 5 as `Sol + liq` and alloy 6
as `Sol`, without identifying the solid. Alloy 6's pressure, scatter and
coefficients are parenthesized. Its coefficient from the ratio rounds to
0.19; the log of 0.19 rounds to −0.72, while the log computed before
rounding is about −0.725. The parenthesized printed numbers are preserved.
Rows 5A and 5B apply the same alloy-5 activity at literature endpoints
\(x_{\rm Al}=0.52\) and 0.44, giving different coefficients but adding
neither measured tie-line endpoints nor independent activities. Any
future plateau comparison should use alloy 5 once at its reported bulk
composition and verify the two-phase assemblage independently.

Fig. 2 (p. 254, PDF p. 2) replots Table I and literature data. It uses
\((x_{\rm Fe})^2\) on the abscissa and \(\log_{10}\gamma_{\rm Al}\) on
the ordinate. The authors' regression on p. 255 is

$$
\log_{10}\gamma_{\rm Al}=-3.0(1-x_{\rm Al})^2,
\qquad 0.6<x_{\rm Al}<1 .
$$

The reported coefficient uncertainty is approximately ±0.3. The
adjacent printed Fe relation is

$$
\log_{10}\phi_{\rm Fe}=-3.0(1-x_{\rm Fe})^2,
\qquad 0<x_{\rm Fe}<0.4 .
$$

The stated standard is infinitely dilute Fe in liquid Al, but this
expression tends to \(\phi_{\rm Fe}=10^{-3}\) instead of 1 as
\(x_{\rm Fe}\) approaches zero. No correction to the source is assumed.
Neither this relation nor the assumed Fe correction coefficient
supplies an independent Fe activity. No regression or replot is entered
as a second dataset. The four liquid results remain at 1315 °C.

## Likelihood preflight

`espei --check-datasets datasets` passed. The default loader selects one
Coskun–Elliott file with four `ACR_AL` values. Loading disabled data adds
the two archive-only specimen values. For the enabled file, ESPEI 0.9.1
with pycalphad `0.12.0+twostate.981af50` evaluated stock activity residuals
on two unchanged databases:

- Zienert–Fabrichnaya
  [`AlFe-18Zie.tdb`](https://orchid-project.org/data/databases/sgte-binary/AlFe-18Zie.tdb),
  SHA-256 `7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`.
- `LC-steels-thermo.xml` with native `SUBG` (`ModelMQMQA`),
  SHA-256 `339a7b0f801d7be3c9d4d4cb3ce1100fbc2e1d4bbef1fe2fa5d05d23dc76de5e`.

With `LIQUID` alone and with all phases available to each database in
Al–Fe, each measured composition gives one liquid composition set.
Independent pycalphad equilibria for each sample and for unary Al liquid
at the same \(T,P\) reproduce all ESPEI residuals within
\(2\times10^{-6}\) J/mol. The residual is

$$
r=\mu_{\rm Al}^{\rm model}-\mu_{\rm Al}^{\rm pure\,liquid,model}
-RT\ln a_{\rm Al}^{\rm obs}.
$$

Here \(R\) is the molar gas constant and both chemical potentials and
\(r\) are in J/mol. The stock likelihood uses a default 500 J/mol
Gaussian scale for each row; this is an engine default, with no
measurement covariance from the common calibration. No optimization
was performed. Both comparators overpredict the four activities; the
native liquid is ideal at these conditions because its Al–Fe exchange
is missing. The seed lacks key Al–Fe solids and the full-phase result
only covers phases present in each database. Pycalphad also warns about
the Zienert comparator's `B2_BCC` magnetic partitioning, so the check
does not validate its ordered solid description.

## Citation and overlap audit

- [1] `MorrisZellars1956` is the carrier-gas apparatus precedent; the
  actual measurements are in [Cu–Fe](future-sources/Cu-Fe.md) and
  [pure Cu](future-sources/Cu.md). [2] M. Jeannerod, MIT S.M. thesis
  (1966), is the apparatus modification cited on p. 253. The title and
  thesis contents remain unverified; the available article prints no
  separate observations from it.
- [3] The 1967 Dow JANAF evaluation supplies a spectroscopic AlH(g)
  pressure estimate of \(4.7\times10^{-5}\) atm at 1315 °C over pure
  Al(l) and \(p_{\mathrm{H_2}}=1\) atm. The authors estimate about
  \(3\times10^{-5}\) atm by subtracting the quoted atomic Al pressure
  from the combined signal, and quote 33,000 vs 31,400 cal for
  \(\Delta G_f^\circ\) of AlH. These estimates do not resolve AlH
  independently and reuse the pure-Al calibration. See
  [Al–H](future-sources/Al-H.md) and [Al–H–O](future-sources/Al-H-O.md)
  for the separate vapor evaluations. No new atomic-Al or oxygen-species
  vapor measurements are resolved.
- [4] `HultgrenOrrAndersonKelley1963` supplies 5A/5B's endpoints and,
  with [5] `ElliottGleiser1960` / `ElliottGleiserRamakrishna1963`, the
  quoted atomic Al vapor pressure \(8.11\times10^{-5}\) atm. [5] also
  supplies the Fe vapor-pressure input (\(\sim0.85\times10^{-6}\) atm
  as printed). Trace elemental phases and the exact tables under
  [Al](future-sources/Al.md) and [Fe](future-sources/Fe.md).
- [6] `Darken1967BinaryMetallicSolutions` is the quadratic plotting/
  interpretation guide. [7] `WilderElliott1960AlAg` and [8]
  `WoolleyElliott1967` provide the combined 1600 °C comparator, partly
  extrapolated into undercooled liquid in Fig. 2. For the shared
  partition and calorimetry evidence, see the
  [Chipman–Floridis audit](ChipmanFloridis1955-Al-partition.md) and the
  [Ag–Al](future-sources/Ag-Al.md) checklist.
- [9] [Gross–Levi–Dewing–Wilson](Gross1961-Al-Fe.md#replots-and-dependent-calculations)
  supplies the four open triangles at 1300 °C (two liquids and two
  solids). All four match Gross Table I's coefficient column, including
  the 0.21 Al row whose printed activity disagrees with its coefficient.
  These triangles reuse Gross's effusion data; the 1315 °C transpiration
  observations are separate.
  [10] `EldridgeKomarek1964AlFe` and [11] `RadcliffeAverbachCohen1961FeAl`
  are the original solid datasets behind the long extrapolations.
  Coskun's [10] agrees with the AIME index byline; Woolley–Elliott's
  added Miller at the same locator needs reconciliation with the original.
- [Belton–Fruehan](BeltonFruehan1969-liquid-activities.md) [2], Zheng,
  Phan and Paek cite or replot Coskun–Elliott. A replot or a
  temperature-adjusted reduction is a reuse of the 1315 °C evidence.
  See the [Al–Fe source checklist](future-sources/Al-Fe.md) for the
  remaining original measurements and comparison leads.
