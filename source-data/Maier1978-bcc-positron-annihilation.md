# Maier et al. (1978): positron Doppler wings in Fe, Nb, Ta and W

K. Maier, H. Metz, D. Herlach and H.-E. Schaefer, *Journal of Nuclear
Materials* **69–70**, 589–592,
[DOI: 10.1016/0022-3115(78)90284-2](https://doi.org/10.1016/0022-3115%2878%2990284-2),
`Maier1978BccPositron`. This is the Argonne conference paper cited in
press by [Schaefer et al. (1977), ref. 9](Schaefer1977-iron-vacancies.md#citation-and-overlap-audit).
Verified the supplied snapshot (PDF pp. 1–4 correspond to printed
pp. 589–592) and publisher metadata. SHA-256:
`25acd706e861c77609cc18634eeb439dd10136d664cbf0a5cfb8a721e813f1f1`.

## What the Fe comparison establishes

Maier describes a zone-refined Fe specimen with residual resistivity
ratio 1200, a nominal 50 µCi sealed source on host foil inside the
specimen, electron bombardment and optical pyrometry above 1000 K
calibrated against a thermocouple-equipped dummy. Schaefer describes
Johnson–Matthey Fe, hydrogen annealing, a 6 µCi source, a furnace and
Pt–Pt 10% Rh thermometry. The reported measurement vacua also differ
(\(5\times10^{-7}\) vs \(10^{-4}\) Pa). Maier's Fig. 3 explicitly labels
six measurement series and uses a Celsius scale. Schaefer's Fig. 1
uses one marker style and a Kelvin scale. The reported specimen,
source loading, heating, thermometry and vacuum support treating
these as separate acquisitions. Their similar high-temperature
signals are therefore corroborating observations. The two studies
share a measurement method and related trapping-model assumptions;
separate acquisitions do not establish independent calibration or
eliminate shared systematic errors in the fitted enthalpies.

Four readable Maier δ markers give \(T=1671,1691,1712,1732\) K and
\(W=0.2274,0.2274,0.2275,0.2267\); Schaefer gives three at
1681, 1705 and 1727 K with \(W=0.2275,0.2275,0.2268\). This is close
agreement in the measured wing fraction. Maier interprets the δ
signal as evidence of saturation trapping. Even genuine saturation
would constrain the **trapped positron signal** \(W_t\), without
giving an absolute Fe vacancy site fraction. There is no δ-only
activation fit, measured trapping rate, independent formation
entropy, or published Fe window/channel/background correction.
Maier's BCC reduction joins α and δ, as does Schaefer's paramagnetic
BCC reduction. The [De Schepper Table I entry](DeSchepper1983-iron-vacancies.md#citation-and-overlap-audit)
repeats Maier's rounded 1.5 eV and lists ±0.1 eV and separate FM/PM
columns; Maier prints neither that uncertainty nor two separately
fitted BCC values.

## Apparatus and reported reductions

Figures 1 and 2 are schematics. The quoted axial temperature gradient
is under 10 K/cm. The detector resolution is 1.4 keV FWHM on the
497 keV \(^{103}\)Ru line at \(10^4\) counts/s. No absolute
positron-lifetime calibration is supplied. The welding pressure \(3\times10^{-6}\) mbar
(\(3\times10^{-4}\) Pa) is separate from the quoted measurement vacuum
\(5\times10^{-9}\) mbar (\(5\times10^{-7}\) Pa). Residual resistivity
ratios are 1200 (Fe), 5000 (Nb, Ta) and 40,000 (W); no composition
assay or per-marker pressure is reported. Fig. 5 extends to
cryogenic temperatures and the corresponding pressure and
thermometry are not specified. The few-ppm contamination scenario
is a worst case, not a specimen assay. The authors refer to source
retention in Au near 1300 K; the [original source test](HerlachMaier1976-integrated-source.md#original-observations-and-source-reductions)
annealed Au at **1310 K** and used a different geometry. Its
diffusion bound cannot be applied to these four metals.

Section 3, Eq. (1), uses the dimensionless Doppler fraction \(W\)
of counts in high-momentum regions of the annihilation line:

\[
\begin{aligned}
C(T)&=\exp(S^F_{1V}/k_{\rm B})\exp[-H^F_{1V}/(k_{\rm B}T)],\\
B&=\tau_{\rm nt}\sigma\exp(S^F_{1V}/k_{\rm B}),\\
a(T)&=\frac{\tau_{\rm nt}\sigma C(T)}{1+\nu\tau_t},\\
W(T)&=\frac{W_{\rm nt}(T)+a(T)W_t}{1+a(T)} .
\end{aligned}
\]

\(C\) is the dilute monovacancy site fraction in the parent metal,
\(T\) is in K, \(H^F_{1V}\) and \(S^F_{1V}\) are enthalpy and entropy
per vacancy, and \(k_{\rm B}\) uses matching units. \(\tau_{\rm nt}\)
and \(\tau_t\) are non-vacancy-trapped and vacancy-trapped positron
lifetimes (s); \(\sigma\) is the capture rate per unit vacancy
fraction and \(\nu\) the detrapping rate (s⁻¹). \(W_{\rm nt}\) and
\(W_t\) are the corresponding dimensionless wing parameters. The
paper does not give numerical channel limits, regional counts, a
background prescription, or a temperature-specific response model.
The cutoff in the related [1977 Cd/Au study](Herlach1977-positron-lifetimes-lineshape.md#what-transfers-to-schaefers-fe-experiment)
explains the observable's lineage; it does not recover those settings.

The [reported numerical reductions](Maier1978-reported-values.csv)
keep the author's assumptions and shared evidence:

| Host | Reported energy (eV/event) | \(B\) | Scope and assumptions |
| --- | ---: | ---: | --- |
| Fe BCC | 1.5 | \(10^6\) | Joint α+δ; \(W_{\rm nt}\) constant above 1000 K; no apparent detrapping. Fig. 3 labels the BCC dotted curve 1.52 eV. |
| Fe FCC | 1.5 | \(10^5\) | γ; same baseline assumption, no apparent detrapping. Fig. 3 labels the FCC dotted curve 1.53 eV. |
| Nb BCC | 2.0 | \(10^5\) | Temperature-independent \(W_{\rm nt}\) in the reported reduction. |
| Ta BCC | 1.3 | \(3\times10^2\) | No detrapping; data fit about as well as the preferred alternative. The authors reject its conditional vacancy fraction of order \(10^{-2}\) at melting and unusually small \(B\). No explicit entropy or absolute concentration calibration is printed. |
| Ta BCC | 2.2 | \(2\times10^5\) | With thermal detrapping; authors' choice. The signal does not saturate even near melting. |
| Ta BCC | 0.23 | — | Self-trapped **positron** energy above the free-positron ground state, used to describe the baseline below 1500 K; a proof note reports later scans with a nearly linear trend below 1800 K and similar high-temperature behavior. The later scan is not plotted or archived as another series. |
| W BCC | 3.5 | \(8\times10^5\) | Solid fit, preferred by comparisons of \(B\) across metals. No saturation near melting. |
| W BCC | 4.5 | \(5\times10^7\) | Dashed fit; same data as the solid fit. These endpoints are correlated alternatives, not uncertainty limits. |
| W BCC | 3.6 | — | Separate source-derived comparison via \(H^F_{1V}=Q_{\rm SD}-E^M_{1V}\) using refs. 10 and 11. \(Q_{\rm SD}\) is the self-diffusion activation energy and \(E^M_{1V}\) the migration energy in matching units. This paper does not tabulate the operands or their common range. |

The Fe curve labels have no separately printed \(B\); the archive
does not assign the rounded text prefactors to those labels. Source
reductions are correlated with each metal's observed spectrum. Full
fit settings, \(W_t\), weights, residuals and parameter uncertainties
are not tabulated. No optimization was performed in this audit.
Energetic outputs use \(1\ \mathrm{eV/event}=96485.33212331002\
\mathrm{J/mol\ events}\). The detector-signal prefactor \(B\) is
dimensionless and cannot isolate \(S^F_{1V}\). The conditional Ta
fraction is retained as metadata attached to its reduction.

## Figure transcription and replay

The [pixel transcription](Maier1978-figures-3-6-pixels.csv) retains
64 Fe centers and 149 Nb/Ta/W plotted bars. Coordinates are zero-based,
local to `pdftoppm -r 300 -f 3 -l 4 -gray -png` page crops, with
y increasing downward. Crop right/bottom are exclusive.

| Fig. | Crop `(left, top, right, bottom)` | x ticks (pixels) | Printed temperatures |
| --- | --- | --- | --- |
| 3 Fe | `305,325,1955,1480` | `340,738,1134,1531` | `0,500,1000,1500` °C |
| 4 Nb | `205,1960,1040,2620` | `92,227.5,361.5,496.5,630.5,766.5` | `0,500,1000,1500,2000,2500` K |
| 5 Ta | `210,320,1040,960` | `94,203,312.5,421.5,531.5,641.5,751` | `0,500,1000,1500,2000,2500,3000` K |
| 6 W | `1220,320,2055,960` | `92,192,291.5,391.5,490,591,690.5,790` | `0,500,1000,1500,2000,2500,3000,3500` K |

| Fig. | y ticks (pixels) | Dimensionless \(W\) |
| --- | --- | --- |
| 3 left | `77,279.5,484,687.5,892` | `.220,.230,.240,.250,.260` |
| 3 right | `275.5,482,687,892` | `.230,.240,.250,.260` |
| 4 | `84.5,203,322,439.5` | `.200,.205,.210,.215` |
| 5 | `59.5,181.5,303,423,542` | `.15,.16,.17,.18,.19` |
| 6 | `64.5,161.5,257.5,354,449.5,545` | `.20,.21,.22,.23,.24,.25` |

For each axis use unweighted linear regression of its printed
quantity on the corresponding tick coordinate. For Fe, evaluate the
left and right \(W\) calibrations at y and interpolate with fraction
\((x-101)/(1532-101)\); convert °C to K with \(T=t+273.15\).
For Nb/Ta/W, readable capped bars are the measurements; use the
vertical cap midpoint as the approximate center, keeping both
cap positions and their \(W\) conversions. The paper does not say
whether the caps represent counting error, standard deviations,
or another quantity. Fe glyph centers were read with enlarged
connected-component candidates and visual inspection; no Fe error
bars are drawn. Round temperatures to 1 K and ordinates to 0.0001
for replay, without snapping to nominal conditions, including the
1120 °C follow-up marker. Keep repeated or near-repeated temperatures.
Omit overlapping glyphs and caps where centers cannot be read
separately, especially near the Fe α–γ break and in dense low-\(T\)
Ta. No dotted Fe guide or refractory model curve was sampled.

| Fig. and series | Printed identification | Retained |
| --- | --- | --- |
| 3, ① | Open triangle, 147–1142 °C, \(t_m=2000\) s | 20 α, 9 γ |
| 3, ② | Open square, 711–928 °C | 12 α, 2 γ |
| 3, ③ | Filled circle, 895–950 °C | 1 α, 2 γ |
| 3, ④ | Filled square, 940–745 °C (descending) | 1 α |
| 3, ⑤ | Open ring, 1140–1457 °C, \(t_m=500\) s | 12 γ, 4 δ |
| 3, ⑥ | Large triangle at 1120 °C, after ⑤ | 1 γ |
| 4 Nb | Capped observations; caption ends “in niobium and 2500 K” without a lower endpoint | 46 bars, 289–2437 K |
| 5 Ta | Caption 5–3200 K | 75 bars, 52–3186 K |
| 6 W | Caption room temperature–3400 K | 28 bars, 285–3377 K |

Fe phase assignments follow the drawn branches. The text uses 1043,
1183 and 1663 K for the Curie, α–γ and γ–δ markers, respectively.
Rounded digitized temperatures within a few kelvin of a transition can
straddle the printed value; no phase is reassigned on that basis.
The archived rows carry series IDs; their usual within-series order is
increasing plotted temperature, with series ④ identified as descending
in the legend. Its one readable isolated marker does not establish the
full scan path. No absent measurement time is inferred. All 24 records
are disabled because stock ESPEI has no likelihood for the
positron observable or these associated reductions. For combined
or unreported states, \(T=-1\) and \(P=-1\) are indexing placeholders,
not measurements.

## Citation and overlap audit

| Ref. | Source and action |
| --- | --- |
| [1] | N. L. Peterson (1968), “Diffusion in Metals,” *Solid State Physics* **22**, 409–512, secondary tracer-diffusion guide. Trace the original BCC measurements and the assumed diffusion mechanism. |
| [2] | [Schultz (1974)](https://doi.org/10.1016/0036-9748%2874%2990029-5), `Schultz1974BccVacancyMigration`, BCC vacancy-migration/quench and recovery guide. Resolve transition-metal-specific evidence and the separation of migration from formation. |
| [3] | [Simmons–Balluffi (1960)](https://doi.org/10.1103/PhysRev.117.52), `SimmonsBalluffi1960AlVacancies`; primary FCC **Al** differential dilation. It illustrates an independent method; no new Al observations are printed in Maier. |
| [4] | Fourth International Conference on Positron Annihilation, Helsingør (1976); citation is to the conference rather than a paper. The [conference report](https://ui.adsabs.harvard.edu/abs/1977pafq.rept...23S/abstract) is a secondary guide to locate the FCC primary comparisons without assuming metal or scan assignments. |
| [5–6] | [Herlach–Maier (1976)](HerlachMaier1976-integrated-source.md) and [Herlach et al. (1977)](Herlach1977-positron-lifetimes-lineshape.md), Au source test and Cd/Au trapping/method context. These measurements do not calibrate Fe, Nb, Ta or W. |
| [7–9] | [Goland–Hall](https://doi.org/10.1016/0375-9601%2873%2990255-7), `GolandHall1973PositronEscape`, detrapping model; [Seeger 1974](https://doi.org/10.1007/BF00884229), `Seeger1974PositronDefects`, review and model cited in the Ta baseline discussion; [Seeger 1975](https://doi.org/10.1007/BF00884216), `Seeger1975PositronSelfTrapping`, metastable self-trapping model. None supplies a second host-metal vacancy observation. |
| [10–11] | [Mundy et al.](https://doi.org/10.1016/0022-3115%2878%2990264-7), `Mundy1978TungstenSelfDiffusion`, and [Rasch–Siegel–Schultz](https://doi.org/10.1016/0022-3115%2878%2990295-7), `Rasch1978TungstenQuench`, primary W tracer and quench/recovery sources. Verify the diffusion regime and matched migration energy that yield 3.6 eV before treating it as an independent constraint. Check overlap with the respective [expanded diffusion](https://doi.org/10.1103/PhysRevB.18.6566) and [quench](https://doi.org/10.1080/01418618008241833) papers. |

The [Ta PRL](https://doi.org/10.1103/PhysRevLett.39.484) and
[1979 refractory study](https://doi.org/10.1080/01418617908234869)
require point and specimen crosswalks with Figs. 4–6 before pooling.
Their later appearance in reviews, including De Schepper's refractory
prefactor comparison, does not add independent entropy evidence.
