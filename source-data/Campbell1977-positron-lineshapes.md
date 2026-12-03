# Campbell (1977): positron lineshape statistics and Ag spectra

J. L. Campbell, “Annihilation gamma-ray lineshape parameters,”
*Applied Physics* **13**(4), 365–369 (August 1977),
[DOI](https://doi.org/10.1007/BF00882612), `Campbell1977Lineshape`.
The five-page supplied PDF has SHA-256
`1e14764b7d888c15e811fd3f39d4f67c238c2d3d8a0ba0823eb38cca57a2d2c4`;
printed p. 365 is PDF p. 1. This is the analysis citation [10] in
[Schulte–Campbell–Jackman (1978)](Schulte1978-positron-annihilation.md).

## What transfers to Fe and V

In Eqs. (1), (15) and (16), \(N\) is the total annihilation peak
count after background correction, \(n_1\) the central-window count
and \(n_2\) the sum over the two disjoint wing windows. The dimensionless
observables are \(S=n_1/N\), \(W=n_2/N\), \(L=S/W\), and \(D=S-W\).
If all components share the same normalized acquisition and windows,
\(S,W,D\) mix linearly with fractions of annihilations; \(L\) does not.
Under the fixed-\(N\) counting model of §§1.1 and 1.3 (pp. 366–368,
PDF pp. 2–4), let \(p_1,p_2\) be the probabilities for a central
or wing event. The residual category has \(p_3=1-p_1-p_2\).
The binomial and trinomial results give

\[
\begin{aligned}
\operatorname{Var}(S)&=p_1(1-p_1)/N,\\
\operatorname{Var}(W)&=p_2(1-p_2)/N,\\
\operatorname{Cov}(S,W)&=-p_1p_2/N,\\
\operatorname{Var}(D)&=\big[p_1+p_2-(p_1-p_2)^2\big]/N.
\end{aligned}
\]

The covariance follows from Eq. (17); the last result is Eq. (19).
Campbell's plug-in standard errors (Eqs. (6), (20)) substitute the
observed fractions for the probabilities, and Eq. (15) gives
\(\sigma_L/\langle L\rangle\approx\sqrt{1/n_1+1/n_2}\) for large
counts. Treating \(S,W,D\) from the same spectrum as independent
would count the same data twice and misstate the uncertainty of \(D\).
These are conditional counting errors. The derivation assumes
stabilized gain/zero and an already removed background; its errors
do not include uncertainty in that subtraction, energy drift,
temperature calibration, figure digitization, or the positron capture
model. The archived Fe/V points lack corresponding \(N,n_1,n_2\) by
temperature; the paper does not license new pointwise weights.

For window choice, Campbell compares two spectra acquired to the same
total intensity, \(I(c)\) and \(K(c)\), representing negligible and
saturation trapping in the design example. The merit curve
\(F(c)=|I(c)-K(c)|/\sqrt{I(c)}\) is Eq. (7), with \(c\) the channel
number and \(I,K\) counts per channel. The troughs between its three
lobes inform the window limits. This is a window-selection heuristic;
it is not the uncertainty of a two-spectrum difference or a likelihood.
Section 2 defines sensitivity as the change between states divided by
its statistical standard error. For this **Ag** example the quoted
sensitivities are about 100 for \(S\), 95 for \(W\), and 102 for \(D\);
\(D\) stays near 100 over a broader range of window limits (Fig. 4,
p. 369, PDF p. 5). The text describes a symmetric central segment
shorter than 35 channels and wing segments centred on their respective
merit-curve peaks. These are illustrations of how to select limits, not
the adopted Ag channel limits or any Fe/V channel-to-energy conversion.

The paper supplies no Fe/V spectra, adopted windows, free or saturated
δ-Fe lineshapes, capture rate, or proof that the high-temperature
δ-Fe signal saturated. A lineshape difference measures a change in the
fraction of *annihilations* occurring in a trap; converting that to
Fe-site vacancy fraction still requires the trapping calibration and a
phase-specific background. See also the
[1976 apparatus crosswalk](Schulte1976-positron-apparatus.md#what-carries-over-to-the-fe-and-v-experiment).

## Silver spectra

Figure 2, p. 367 (PDF p. 3), gives two measured 511 keV lineshapes
for nominal elemental Ag (FCC assigned), at 348 and 1213 K. There
is no symbol-to-temperature key in the caption or §1.2.

| Symbol | Peak counts/channel | Full width at half maximum (channels) | Inferred temperature |
| --- | ---: | ---: | ---: |
| Open circle | ≈68,400 | ≈32 | 1213 K |
| Open triangle | ≈63,400 | ≈36 | 348 K |

The heights are the largest digitized counts; the widths use linear
interpolation between the adjacent digitized points on either side of
each half-maximum crossing. The circles have a taller, narrower peak
and weaker wings on both sides. For spectra taken to the same total
intensity, this is consistent with the increased central fraction and
depleted wings Campbell describes for vacancy trapping. Section 1.2
uses near-melting data for the trapped spectrum and near-room-temperature
data for negligible trapping. This supports the assignment in the
table as an inference; it supplies neither a verified symbol key nor
an independent check of saturation. Purity, specimen history,
acquisition details, pressure and exact channel-energy scale are
unreported for this pair.
The two disabled records preserve the open-circle and open-triangle
spectra, with both reported temperatures recorded as candidates and
repeated `T: -1` indexing the channel rows. `P: -1` indicates unknown
pressure. Detector counts are unsupported by stock ESPEI.

### Digitization

[Raw pixel centres and reduced coordinates](Campbell1977-fig-2-pixels.csv)
are from `pdfimages -f 3 -l 3 -png` on the supplied PDF. Crop the
2475×3300 bilevel image at (315, 425, 1540, 1345), left/top inclusive
and right/bottom exclusive. Coordinates are local, zero based, with
\(x\) right and \(y\) down. Identify open markers as connected ink
components (8-neighbour) in the readable paired region (centre
\(100\le x\le1106\); bounding boxes 8–12 pixels wide and 7–12 high).
Use bounding-box centres with half-pixels retained. Verify each label
against the open-circle and open-triangle shapes on the figure.

The scan has mildly tilted axes. Project \(x\) to the lower axis with
\(x_b=x-5(908-y)/858\) using the left axis tilt. Interpolate
piecewise linearly through \((x_b,c)=(131,760),(613,800),(1087,840)\)
(use the nearest segment outside the two end anchors). Round \(c\)
to the nearest channel. Project the ordinate to the left axis with
\(y_\ell=y-7(x-10)/1077\) using the baseline tilt between about
\((10,908)\) and \((1087,915)\). Use \((y_\ell,C)=(908,0),(50,70000)\)
as the count anchors, consistent with the intermediate 10–60
thousand counts/channel ticks. Round \(C\) to the nearest 100 counts
and use exact ties-to-even for both axes. The rounding captures the
graphic scale and is not counting precision. Channel numbers are an
approximate coordinate in the published figure, not recovered raw
acquisition indices.

There are 80 matched, separable positions per spectrum in nominal
channels 758–841. The tail portions have touching markers; retain
only paired positions within the readable span. Around the two
crossings (nominal channels 787–788 and 812–813), omit the pairs
because marks touch or cannot be confidently separated. No count
was inferred from missing symbols or used to complete or renormalize
a peak. Figure 3 is the **derived** merit curve of the same spectra
and Fig. 4 derives sensitivities from the same worked Ag example;
neither is an independent observation or a source of missing counts.
The [Campbell–Schulte–Jackman Ag/Ni paper](https://doi.org/10.1088/0305-4608/7/10/002)
is a likely related apparatus and measurement series. Recover its
methods and figure or raw spectra to establish the symbol mapping,
actual windows, and experiment overlap before assigning any shared
evidence twice.

## Citation and overlap audit

- [West, ref. 1](https://doi.org/10.1080/00018737300101299) is a
  secondary trapping review also cited in both Schulte papers. Use the
  original sources for phase-specific spectra and capture rates.
- [MacKenzie–Eady–Gingerich, ref. 2](https://doi.org/10.1016/0375-9601%2870%2990138-6)
  introduced the central fraction in a dislocation study of [Cu](future-sources/Cu.md#thermal-vacancies)
  and an [Al alloy](future-sources/Al.md); verify the alloy composition
  before assigning a chemical-system record. It is a deformation
  comparator, not thermal monovacancy data.
- The submitted [Jorch–Campbell, ref. 3](https://doi.org/10.1016/0029-554X%2877%2990246-4)
  matches the authors, journal and scope of the published detector peak
  fitting paper. Check whether its complementary-error-function
  background treatment was used for the specific Fe or V runs.
- Ref. 4 credits P. C. Lichtenberger's Waterloo thesis (1975 as cited)
  for the merit-curve method. [Lambrecht's bibliography](https://www.osti.gov/biblio/7144751),
  entry 2320, gives *Annihilation Spectrometry of Defective Metals
  Using Germanium Detectors* with year 1974. Obtain the title page and
  spectra before resolving the year or treating this as a source of new
  measurements. Do not conflate it with the separate 1975 Cd article.
- [Jackman et al., ref. 5](https://doi.org/10.1088/0305-4608/4/1/001)
  is a multi-metal Ge(Li) source for the earlier \(S/W\) application.
  The publisher abstract confirms annealed, deformed and aged samples
  but does not enumerate their systems. Recover the phase and specimen
  states before comparing against these Ag spectra.
- [Petersen–Thrane–Cotterill, ref. 6](https://doi.org/10.1080/14786437408213550)
  is [Mo](future-sources/Mo.md) post-irradiation annealing and void
  formation, a lineshape comparator distinct from an equilibrium
  monovacancy series. The last author's initials are R. M. J. in the
  publisher record rather than R. M. I. as printed by Campbell.
- [Campbell–Schulte, ref. 7](https://doi.org/10.1016/0375-9601%2876%2990257-7)
  is the [Cu short paper already traced](Schulte1976-positron-apparatus.md#copper-temperature-series).
  Campbell cites it as an application of the approach; it is outside
  the Ag experiment.
