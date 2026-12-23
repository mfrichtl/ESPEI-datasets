# Wille, Millot & Rifflet (2002) — aerodynamic levitation of Fe

`Wille2002JeonRef13`, [International Journal of Thermophysics 23,
1197–1206](https://doi.org/10.1023/A:1019888119614), September 2002,
not the 2001 workshop date. Supplied ten-page PDF SHA-256
`7b6c53dc2d980e9ae0fe195965ecd8de88b0d3682f38c94b549376c0f00a2504`.
[Transcription](Wille2002-Fe.csv); `*Wille2002*.json` in
[Fe/evaluated](../datasets/1-unary/Fe/evaluated/) (29), [Fe/volume](../datasets/1-unary/Fe/volume/)
(1) and [Al–O/evaluated](../datasets/2-binary/Al-O/evaluated/) (1).

## Caloric evidence

The **306 ± 2.5 K** on p. 1202 (PDF 6) is the slope of a transformed
heat balance. It does not use an adopted fusion enthalpy. With plateau
temperature 1808 K, undercooling ΔT = 1808 K − TA, plateau duration Δt,
sample amount n and surface area S, p. 1201 Eq. 2 gives

$$
n(\Delta H_m-C_p^\ell\Delta T)=kS\Delta t .
$$

Neglect the <1 ms recalescence, assume a common heat flux k, constant
liquid Cp and area proportional to mass to the two-thirds power. Thus

$$
x=m^{1/3}/\Delta t,\qquad y=x\Delta T=(\Delta H_m/C_p^\ell)x+b .
$$

Use Fig. 4 axes and Eq. 2: the printed Eq. 3 left denominator looks like
ΔT rather than Δt. Mass in g, time in s. The ordinate divided by the
abscissa gives the undercooling, **not** the slope. The rightmost plus
implies about 282 K; 306 K is the constant-Cp zero-plateau limit, not
an observed arrest. The nine separable markers are a partial transcription,
not an alternative regression. Both axes contain the same time and mass
factor. For variable Cp the sensible heat is the integral from TA to
1808 K; a line fitted over finite arrests need not give the exact
zero-time limit. No individual masses, times, error model or independent
Cp/fusion pair can be recovered from this plot.

Count [Lee 2013](Lee2013-Fe.md) [30] only as a requotation. Unlike the
CRC-based Cp estimates in Lee and [Jeon](Jeon2016.md), [26] is a
**comparison** on p. 1205: 3300 ± 100 cal/mol divided by 11 ± 0.2
cal/(mol K), reported 300 ± 14 K. Retain as quoted, not a new JANAF
observation. No uncertainty convention assumed. All kinetic, ratio and
optical records are disabled. No direct CPM, DH or ZPF here.

## Specimen and other properties

Pages 1198–1200 (PDF 2–4): Chempur 99.99% Fe, 43–140 mg, ~3 mm,
Ar with 10% H₂, 1 or 2 L/min, 10.86 µm CO₂ laser up to 800 W.
Pressure unreported; nominal 101325 Pa only. No assigned dissolved gas.
Imaging at 500 or 1000 frames/s. Calibration on liquid alumina visible
emissivity 0.92 at 2327 K [12] is archived separately, not a new Al–O
measurement. Solid Fe at 1808 K maps to δ BCC_A2 Fe:VA 1:3. Normal
spectral emissivities 0.54/0.42/0.40 at 0.4/0.55/0.8 µm are not total
hemispherical emissivities. A 5% liquid decrement is conditional; the
authors estimate 1% temperature error neglecting the difference. Fig. 3
caption prints 0.65 instead of 0.55 µm. Preserve channel colors without
wavelength assignment. `FE_CYCLE` is an archive label, not a phase.

Pages 1202–1204 (PDF 6–8): Eq. 5 uses five split mode frequencies,
σ = (3πm/40) Σνₖ², k = −2…2. Fig. 5 example lacks T and mass; 298.15 K
is only an indexing placeholder. No independent σ reconstruction.
Eq. 6: σ = (1888 ± 31) − (0.285 ± 0.015)(T−1808) mN/m (equivalently
mJ/m²), stated 1750–2500 K, precision 2%, upper limit evaporation.
Retain the ~1735 K first diamond outside that stated interval. Liquid–gas
surface tension is not Lee's crystal–liquid interfacial energy. Unsupported
FFT, surface tension and dependent regression disabled.

Fig. 7: projected image area and post-run mass, assuming spheres, from
2728 images with laser on or during free cooling. The legend does not
separate protocols. Do not reconstruct density from the printed area
formula: for projected area A a sphere gives 3m√π/(4A³ᐟ²), whereas the
printed prefactor appears different. Use the plotted densities as published.
Only [converted VM](../datasets/1-unary/Fe/volume/FE-VM-LIQUID-Wille2002-fig7.json)
enabled: 50 liquid Fe diamonds, 1775–2329 K, one-site unary Fe, m³/mol
Fe = 0.055845/(1000 ρ) with ρ in g/cm³. Preserve repetitions, descending
sequences and scatter. These are not 50 independent runs. §4 reports ~1%
low densities and 1–2% asphericity; [Assael](Assael2006.md) treats this
as secondary. Keep as a whole-source sensitivity or holdout in assessment
selection. No correction, no change to existing fits. Density copies
and literature overlays disabled. ESPEI configuration selection and
StepLogVA response checked against log(VM/V0) with isolated V0 = 7e−6.

## Replaying the figures

Top-left origin; linear tick interpolation. Raster `pdfimages -png`
indices and pixel centers for 2/4, otherwise PyMuPDF 1.28.7
`page.get_drawings()` zero-based paths and PDF points. CSV item is the
first stroke index or raster sample ordinal. Line samples use segment
starts plus path end (item count); breaks, dashed paths and repeated
coordinates are not extra experiments. Round to K, ms, 0.0001 s, 0.01 Hz,
0.001 amplitude, 1 mN/m or 0.001 g/cm³ as appropriate. Display precision
does not measure accuracy. Marker centers use bounding boxes, four cubic
starts for circles, common stroke origins for crosses and stars.

|Fig.|x ticks → values|y ticks → values|Extraction|
|---|---|---|---|
|2|171,1151 → 15000,45000 ms|550,15 → 1600,2100 K|001, 40 manual trace samples, 0.75 µm|
|3|72.77,303.52 → 0,3 s|482.54,331.03 → 1500,2000 K|black 285–288, red 289–293, green 294–296|
|4|170,853 → 0,30|557,54 → 0,10000|002, plus centers; omit merged cluster at left. Allow several pixels for touching crosses.|
|5|85.71,261.04 → 100,150 Hz|167.29,51.97 → 0,0.4|sum 0 item 12 through 7 item 29; difference 7 item 30 onward|
|6|64.32,247.56 → 1600,2600 K|161.34,38.81 → 1600,2000 mN/m|18 red fills 42:78 step 2; [1–6] paths 12–41, skip repeated outline in 39|
|7|53.87,264.52 → 1500,3000 K|491.43,371.87 → 6,7.4 g/cm³|50 red fills 135:235 step 2; [17–25] 235–291, one fill per diamond, [19] starts at 245 item 1|

## Bibliography audit (p. 1206)

Crossref additions use `FirstauthorYearWilleRefN`. [1] Sauerland thesis
unverified; [2] Seyhan printed Seihan; [3] Co–Fe/Co–Cu, verify endpoint;
[4–6] surface data and compilations. [7–11] methods, Si, alumina and Ni
([8] Rulison printed Rulinson); [9,12] original method/calibration need
verification. [13–15] spectral comparators; [16] Rayleigh (Strutt).
[17] `Saito1969Levitation`, [18] `Beutl1994Fe`, [19] `Hixson1990FeNi`
(do not substitute nominal ambient pressure for the original pulse
conditions). [20] **Drotning is distinguishable here**: 25 purple stars,
1800–2395 K, likely sampled trend, not primary points. [21] Desch–Smith,
[22] `Benedicks1930Volumes`, [23] Stott–Rendall, [24] Lucas; see
[Fe checklist](future-sources/Fe.md). [25] printed Trans. ASM 56 (1963)
281, check against `Kirshenbaum1962Fe` before merging. [26]
`ChaseEtAl1985JANAF`; [27] asphericity theory. No static comparison:
[MP 2026.09.28](MaterialsProject.md) Fe solids mp-13/150/136 do not
represent these drops (BCC phonons missing, FCC elasticity failed);
[COST 507](COST507-1998.md) unary assessments are not measurements.
