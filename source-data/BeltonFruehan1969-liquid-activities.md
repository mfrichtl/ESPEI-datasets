# Belton–Fruehan (1969): liquid Al–Fe and Ag–Al activities

G. R. Belton and R. J. Fruehan, “Mass Spectrometric Determination of
Activities in Iron-Aluminum and Silver-Aluminum Liquid Alloys,”
*Transactions of the Metallurgical Society of AIME* **245**, 113–117,
January 1969, `BeltonFruehan1969`.
[OneTunnel](https://www.onetunnel.org/documents/part-i-january-1969-papers-mass-spectrometric-determination-of-activities-in-iron-aluminum-and-silver-aluminum-liquid-alloys)
lists 1970; the supplied journal scan prints January 1969. Inspected PDF
SHA-256: `62291a0d8b8afca7dc74471050bea8c8e81088c108ca596b84ad51eb2288092f`.

## What the tables represent

The authors melted and homogenized the metallic alloys in Knudsen cells,
then measured the ratios of the two elemental ion currents by mass
spectrometry. Table I (p. 114, PDF p. 2) reports ten Al–Fe ratios
interpolated to 1600 °C. Runs span approximately 1550–1650 °C on the
Fe-rich side and 1500–1600 °C on the Al-rich side. For \(x_{\rm Al}<0.69\)
the authors constrained the temperature slopes using pure heats of
vaporization from Hultgren et al. [7] and Woolley–Elliott calorimetry [9].
At and above the tabulated \(x_{\rm Al}=0.694\) they used straight lines
through their measurements without that slope normalization. This
dependence carries through the composition integration in Table II; the
Al–Fe activity branches are neither independent of each other nor an
entirely independent check on Woolley–Elliott.

Table III (p. 115, PDF p. 3) reports twelve Ag–Al ratios, averaging two
to five measurements bracketing 1340 °C within ±12 °C. This table uses
**Ag** atomic fraction and \(\ln(I^+_{\rm Ag}/I^+_{\rm Al})\), whereas
Table I uses **Al** atomic fraction and
\(\ln(I^+_{\rm Al}/I^+_{\rm Fe})\).
The Ag–Al study did not correct the Al current for fragmentation of
crucible-derived \(\mathrm{Al_2O}\); the authors argued that the
dominant fragment would not interfere. The estimated maximum composition
change in the reported runs was about 0.2 pct and was not corrected.
No absolute experimental pressure is reported. The JSONs use nominal
101325 Pa for both sample and standard, with no pressure correction.

Tables II and IV (p. 115, PDF p. 3) give both activity branches after
graphical Gibbs–Duhem integration (Eqs. 1–2, Figs. 2 and 4), at
1873.15 K and 1613.15 K respectively. These are derived values on the
authors’ composition grid, not individual measurements at those grid
compositions. The dimensionless activities are copied as printed. For
element \(i\) at the stated temperature and common pressure,

$$
a_i = x_i\gamma_i,\qquad
\mu_i-\mu_i^{\mathrm{pure\,liquid}} = RT\ln a_i,\qquad
RT\ln\gamma_i = RT\ln a_i-RT\ln x_i.
$$

Here \(x_i\) is the bulk atomic fraction, \(\gamma_i\) the dimensionless
Raoultian activity coefficient, and \(\mu_i\) the chemical potential
in J/mol. The pure standard is the same element in `LIQUID` at the same
\(T,P\). The figures use different ordinates: Fig. 6 in the original
plots \(\log_{10}\gamma_{\rm Al}\); Phan Fig. 2 plots \(RT\ln\gamma_i\).
Neither is an additional activity dataset.

## Transcription and selection

- [Activity tables](BeltonFruehan1969-activity-tables.csv): 11 composition
  rows in each system, including the pure endpoints, infinite-dilution
  coefficients and every reported ± estimate. The `other` element is Fe
  for Table II and Ag for Table IV. The ± entries come from alternative
  smooth integration curves at three compositions; they are preserved
  as reported, without treating them as independent standard deviations
  or interpolating missing values.
- [Ion-current tables](BeltonFruehan1969-ion-current-ratios.csv): 22
  printed, temperature-reduced ratios in composition order (left column
  block followed by right). These are instrument ratios, not absolute
  activities or extra fit targets. Raw Fig. 1 points and Eq. 4–6
  terminal approximations are not additional observations.
- Enabled `ACR_AL`/`ACR_FE` at eight interior compositions each from Table II
  and `ACR_AL`/`ACR_AG` at 9/9 from Table IV. The four \(a=0\) and four
  \(a=1\) endpoint values are limits/normalizations retained in the CSV;
  the infinite-dilution \(\gamma_i\) values are not zero-composition
  activities. At \(x_{\rm Al}=0.30\) in Al–Fe, the printed
  \(a_{\rm Al}=0.095\) disagrees with \(0.30\times0.324=0.0972\) beyond
  printed rounding. At \(x_{\rm Al}=0.40\), the printed
  \(a_{\rm Fe}=0.328\) similarly disagrees with
  \(0.60\times0.538=0.3228\). Both activities are held as printed, with
  no replacement. Each companion activity in the same row is consistent
  and enabled.
- Eq. 9 is an indirect Al–Fe reduction using the authors’ Ag–Al Eq. 6
  extrapolated from 1340 to 1600 °C and the Chipman–Floridis [4]
  Al partition in Ag-rich and Fe-rich liquids (Eqs. 7–8). The reported
  infinite-dilution values 0.028 (indirect) and 0.024 (Table II/direct
  reduction) are not independent evidence. The Fig. 5/6 literature
  comparisons, Eq. 9, and the Phan/Zheng replots were not entered as
  new observations. The [partition audit](ChipmanFloridis1955-Al-partition.md#comparison-with-beltonfruehan)
  documents the measured mutual solubilities and the difference between
  printed Eq. 9 and a literal substitution of Eqs. 6–8 away from dilution.

## Validation

`espei --check-datasets datasets` passes. The default loader selects four
files (34 finite activity values); loading disabled data adds two held
Al–Fe values. With `LIQUID` selected, the stock ESPEI activity residual
evaluates all 16 Al–Fe values on unchanged Zienert–Fabrichnaya
[`AlFe-18Zie.tdb`](https://data.orchid-project.org/databases/sgte-binary/AlFe-18Zie.tdb)
(SHA-256 `7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`)
and all 18 Ag–Al values on unchanged Lim–Rossiter–Tibballs
[`AgAl-95Lim-LB.tdb`](https://orchid-project.org/data/databases/sgte-binary/AgAl-95Lim-LB.tdb),
from [Hallstedt’s SGTE collection](https://doi.org/10.1016/j.calphad.2025.102833)
(SHA-256 `50d3ba34c63e1b8b6e5de02031794cf0830a185f34d33df3a3be2f6597dda704`).
Each measured-grid composition gives one liquid composition set, also
with the comparator’s full phase set. The residuals agree with direct
pycalphad chemical-potential differences using separate unary-liquid
calculations to within \(2\times10^{-6}\) J/mol. ESPEI’s stock activity
residual uses its supplied candidate phases for the sample, so repeat
the phase-scope check for each new candidate.

## Citation and follow-up audit

- [1] [Gross–Levi–Dewing–Wilson](Gross1961-Al-Fe.md): two independent
  liquid effusion activities at 1300 °C. The paper and discussion end on
  p. 412; Campbell's appendix explains the citation through p. 416.
  [2] [Coskun–Elliott](CoskunElliott1968-Al-Fe.md): four
  direct Al-rich liquid measurements now available at 1315 °C.
  Keep them at the reported temperature and treat extrapolations as
  reuse. [3] Pehlke: phase-diagram-derived comparator, not direct
  activity data. See the [Al–Fe checklist](future-sources/Al-Fe.md).
- [4] `ChipmanFloridis1955AlActivity` and [5] Vachet–Desré–Bonnier:
  primary partition measurements, with mutual solvent solubility and
  calibration caveats. The same [Ag–Al](future-sources/Ag-Al.md) standard
  also affects the [Al–C–Fe](future-sources/Al-C-Fe.md) and
  [Al–C–Fe–Si](future-sources/Al-C-Fe-Si.md) reductions of [4].
- [6] Chou–Elliott, [7] `HultgrenOrrAndersonKelley1963`, [8]
  `WilderElliott1960AlAg`, [13] Lorenz–Erbe, and [14]
  `Kleppa1956DiluteLiquidAlloys`: distinguish the primary Ag–Al EMF
  experiment, the Ag partition into Al-rich/Pb-rich melts, the Ag–Pb
  calorimetry, and their use in the two extrapolations to 1340 °C.
  The [Ag–Al](future-sources/Ag-Al.md), [Ag–Al–Pb](future-sources/Ag-Al-Pb.md)
  and [Ag–Pb](future-sources/Ag-Pb.md) checklists track these separately.
  [6] and [13] retain the printed journal locators pending original
  article verification.
- [9] `WoolleyElliott1967` is the linked Al–Fe calorimetry, [10]
  `BeltonFruehan1967MassSpectrometry` gives the original method and
  Fe–Co/Fe–Ni examples. The 1969 paper cites pp. 1402–1409 for [10];
  the indexed article starts on p. 1403. Refs. [11–12, 15–20] are
  instrumentation, vapor chemistry, effusion theory or method background
  in this article. The ancillary Sn–Ag check gives no numerical ratio.
