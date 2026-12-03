# Jackman–Schulte–Campbell (1978): low-temperature Ni, Fe and V positron data

J. A. Jackman, C. W. Schulte and J. L. Campbell, “Comparison of positron
annihilation behaviour with lattice expansion in Ni, Fe and V at low
temperatures,” *Journal of Physics F: Metal Physics* **8**(1), L13–L16
(January 1978), [DOI](https://doi.org/10.1088/0305-4608/8/1/004),
`Jackman1978LowTemperaturePositron`. The supplied IOP PDF has a cover
sheet; printed pp. L13–L16 are PDF pp. 2–5. SHA-256:
`da49241354ed0de3f4061b4f75cb1a6c09c1e6b009786a96a3227282858998a6`.
The three metals are separate unary experiments.

## Measurements and detector drift

The samples were 99.99% Ni, 99.95% Fe and 99.99% V (percentage basis
unstated), polished, etched and annealed to grains several mm across.
The 10 mm diameter, 1.6 mm thick disks sandwiched a \(^{68}\mathrm{Ge}\)
positron source on 0.01 mm Kapton. The vacuum cryostat's nominal range
was 80–330 K, measured by a chromel–alumel thermocouple inserted into
the specimen. Numerical pressure, temperature-scale corrections and
annealing temperatures are unreported. Phase labels assign FCC Ni,
α-BCC Fe and BCC V from the nominal material and temperature.

The authors recorded approximately 20 spectra per metal, each with
\(3\times10^6\) counts in the 511 keV peak. They used Ge(Li) spectroscopy,
stabilizing zero on the \(^{57}\mathrm{Co}\) 122 keV line and gain on
the 511 keV peak. \(S(511)\) is the dimensionless fraction of the
annihilation peak in its central window; \(S(497)\) is the analogous
lineshape for the \(^{103}\mathrm{Ru}\) 497 keV monitor. See
[Campbell's analysis](Campbell1977-positron-lineshapes.md#what-transfers-to-fe-and-v)
for the definition and conditional counting error. Neither paper
specifies the actual channel windows for these measurements.

Fig. 2 holds **Ni at 103 K** over 15 successive spectra. The paper
reports correlation \(r=0.92\) and Eq. (1),
\(\mathrm dS(511)/\mathrm dS(497)=0.30\), both dimensionless.
When the 497 keV monitor departs from its mean by more than three
standard deviations, the slope estimates the corresponding 511 keV
shift. This is a drift correction measured on this setup, not a
material coefficient. The monitor scattered statistically in the
Ni and Fe temperature runs. For V the authors report an upward scan
from 102 to 304 K and a new monitor level \(4\sigma\) lower during
the downward scan. They applied Eq. (1) to the latter data. The
archived V points use the corrected plot as printed; the individual
up/down assignments, raw monitor counts and uncorrected series are
unavailable. The plot extends beyond 304 K; the prose endpoint of
the upward scan was not used to truncate or recalibrate it.

## Digitization

Both plots are on printed p. L15 (PDF p. 4). The
[raw coordinates](Jackman1978-figures-2-3-pixels.csv) are local,
zero-based, \(x\) right and \(y\) down. Extract the 1928×2903 embedded
image with `pdfimages -f 4 -l 4 -png`. The bounds below are left, top,
right, bottom (right and bottom exclusive). Pick visible filled-dot
centres, using component bounding boxes for isolated dots and visual
centres for identifiable dots that touch a line or error bar.

| Series | Crop | Horizontal tick pairs \((x,\text{value})\) | Vertical \(S(511)\) tick pairs \((y,S)\) | Points |
| --- | --- | --- | --- | ---: |
| Fig. 2 Ni monitor, 103 K | (445, 220, 1485, 752) | (299, 0.502), (958, 0.506) in \(S(497)\) | (416, 0.4020), (83, 0.4040) | 14 |
| Fig. 3 Ni | (425, 1270, 1500, 2140) | (130, 100), (730, 300) in K | (350, 0.4030), (112, 0.4070) | 15 |
| Fig. 3 Fe | (425, 1270, 1500, 2140) | (134, 100), (734, 300) in K | (769, 0.463), (527, 0.467) | 16 |
| Fig. 3 V | (425, 2090, 1500, 2585) | (132, 100), (1032, 400) in K | (365, 0.4820), (125, 0.4860) | 19 |

Apply the independent affine transform on each axis,
\(v=v_1+(p-p_1)(v_2-v_1)/(p_2-p_1)\) for pixel \(p\). Round
temperature to whole K and either \(S\) to \(10^{-5}\) (nearest,
ties to even). List marks left to right, preserving repeats. This
is archive precision; centres touching a curve are less certain.
Keep the dot under each illustrated error cross/bar. The CSV
records only the drawn ±1 standard deviation cap positions.
They give half-spans of about 0.00042 in \(S(497)\) and 0.00025 in
\(S(511)\) for Fig. 2, and 0.00027–0.00028 in \(S(511)\) for
Fig. 3; these are not row-by-row weights or temperature errors.

Fig. 2 has 14 readable marks including the dot at the error-bar
crossing; the fifteenth reported spectrum cannot be separately
identified. The Fig. 3 Fe panel has ambiguous blobs near
\((115,708)\) and \((245,697)\); their individual centres and
multiplicities could not be established and were omitted. No
points were inferred from the smooth curves. The recovered
temperature spans are 104–290 K (Ni), 94–323 K (Fe) and 104–318 K
(V); the abstract describes the experiment overall as 90–330 K.

Four disabled records preserve \(S(511)\): the three temperature
series and the paired Ni drift check, whose \(S(497)\) values are
aligned in row order in `source.S_497_keV`. No converted vacancy
concentrations are implied; stock ESPEI does not fit these signals.
The monitor series is instrument evidence and is not part of the
temperature-dependence series. Unknown pressure is encoded as
`P: -1` solely for archive loading.

## Baseline and limits of transfer

Fig. 3 compares \(S(T)\) with Gray's handbook lattice volume
normalized to the measured lineshape at 293 K, i.e. a shape
comparison to \(S(293\,\mathrm K)V(T)/V(293\,\mathrm K)\). The
curves are derived literature comparisons, not measured expansion
or Doppler points. Fig. 1 is schematic. Below room temperature the
Doppler points depart from the normalized volume curves. For V the
authors report a change from a flat signal to approximately
expansion-like behavior near 200 K, and “92%” for a two-line
least-squares parametrization; they do not define that statistic
or give a breakpoint uncertainty. This summary reuses Fig. 3 and
is not a second constraint or a vacancy onset. The observations
show that thermal expansion alone is insufficient for the
low-temperature signal. They neither establish self-trapping nor
specify the shape of the high-temperature pre-trapping baseline.

The [high-temperature Fe/V article](Schulte1978-positron-annihilation.md)
matches the submitted Schulte study cited here. It uses a shared
497 keV stability concept, but high-temperature measurements used
a neon source, different specimen geometry, and Pt–Rh thermometry.
Fe's low-temperature \(S\) is on a different detector scale; V's
high-temperature plotted observable is \(D=S-W\), not \(S\).
No raw window or transfer data justify joining the datasets or
using the coefficient 0.30 to correct the high-temperature data.
The [Ag/Ni article](https://doi.org/10.1088/0305-4608/7/10/002) is
the cited higher-temperature Ni series. The Ni specimens and
detector settings have not been cross-matched. This letter gives
no new Ag spectrum or key to [Campbell's Fig. 2](Campbell1977-positron-lineshapes.md#silver-spectra).
None of the four records supplies a δ-Fe trapping baseline,
vacancy fraction, or formation enthalpy or entropy.

## Citation and overlap audit

The original list on p. L16 is unnumbered. These positions are in
printed order.

| Position | Source and use |
| --- | --- |
| 1 | [Campbell (1977)](Campbell1977-positron-lineshapes.md), `Campbell1977Lineshape`; analysis and counting-error reference. Its measured spectra are Ag. |
| 2 | [Ag/Ni high-temperature study (1977)](https://doi.org/10.1088/0305-4608/7/10/002), same volume, first page and title in publisher metadata; this letter prints Campbell–Jackman–Schulte, whereas the DOI record orders Schulte second and gives his initials as C. S. Confirm the byline from the original. Check Ni specimen and figure overlap before pooling. |
| 3 | [Dlubek–Brümmer–Meyendorf (1977)](https://doi.org/10.1007/BF00890723), [Cu](future-sources/Cu.md#thermal-vacancies) and [Au](future-sources/Au.md) angular correlation. Verify the low-temperature linearity and the separate mono-/divacancy reduction in the full paper. |
| 4 | [Fukushima–Doyama (1976)](https://doi.org/10.1088/0305-4608/6/5/011), vacancy positron measurements in Cu, [Cu–Ga](future-sources/Cu-Ga.md), [Cu–Mn](future-sources/Cu-Mn.md) and [Cu–Si](future-sources/Cu-Si.md), cited here for expansion interpretation. Recover alloy compositions and reductions in the primary source. |
| 5 | D. E. Gray (ed.), *American Institute of Physics Handbook*, 3rd ed. (McGraw-Hill, 1972). Secondary source for Fig. 3; the chapter, tables and underlying references are not given. Locate the original Fe/Ni/V expansion curves before using absolute volume data. |
| 6–8 | [Herlach et al. (1977)](https://doi.org/10.1007/BF00900069), [Kim–Buyers (1976)](https://doi.org/10.1088/0305-4608/6/3/002), and [Lichtenberger–Schulte–MacKenzie (1975)](https://doi.org/10.1007/BF00883646); Au/[Cd](future-sources/Cd.md) comparison and alternative interpretations. Keep the independent methods and specimens distinct. Herlach's T. E. Jackman is as printed, separate from this letter's J. A. Jackman attribution. |
| 9 | [MacKenzie–Lichtenberger (1976)](https://doi.org/10.1007/BF00900459), Cu comparison and secondary threshold/transport guide. Locate the cited low-temperature Cu slope change rather than treating the threshold correlation as another measurement. |
| 10 | [Schulte–Campbell–Jackman (1978)](Schulte1978-positron-annihilation.md), `Schulte1978Positron`; the letter calls it a 1977 submission. Separate high-temperature Fe/V measurements. |
| 11 | [Seeger (1975)](https://doi.org/10.1007/BF00884216), self-trapping model predicting saturation of the pre-vacancy trend. A model comparator, not measured formation data. |
| 12 | [Smedskjaer et al., *J. Phys. F* **7**, 1261 (1977)](https://doi.org/10.1088/0305-4608/7/7/024) is **Cd**, despite being cited in the Cu paragraph. The same group's [Cu paper, **7**, 1715 (1977)](https://doi.org/10.1088/0305-4608/7/9/016) is a candidate for the intended comparison; its title gives 93–665 K, so it does not verify Jackman's “down to 80 K” claim. |
| 13–14 | [Triftshäuser–McGervey (1975)](https://doi.org/10.1007/BF00883748), Cu/[Ag](future-sources/Ag.md)/Au expansion-baseline interpretation, and [West (1973)](https://doi.org/10.1080/00018737300101299), secondary trapping review. Recover primary spectra and test the expansion assumption before using their reductions together. |

The discussion's West–Stott private communication has a likely
published counterpart in [Stott–West (1978)](Stott1978-positron-temperature.md#implications-for-iron).
Its expansion and lattice-vibration contributions do not predict
the Doppler \(S\) of Fe, V or Ni. [Smedskjaer's 1982 review](https://inis.iaea.org/records/xyqbe-2nk70)
cites this letter and the published Stott–West work. It is a guide
to primary measurements and competing baseline explanations,
not new evidence from the Jackman specimens.
