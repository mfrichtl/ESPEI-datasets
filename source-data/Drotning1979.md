# Drotning (1979) — gamma attenuation, SAND-79-0074

[Sandia report](https://doi.org/10.2172/6007362), `Drotning1979Sandia`, May 1979.
59-page scan SHA-256 `87467ef59c4c007b1b08c2051148f5bd68f8e1c4aca75593d42b5d19d32a310b`.
Add two to printed pages for PDF pages. OSTI indexes a separate
[December article](https://www.osti.gov/biblio/5186228) (`Drotning1979Molten`);
check run overlap before using it. Neither record establishes the data in
the 1981 Fe/Co/Ni/Cu paper. **No Fe observations here.** The Fe/Cu statement
on p. 3 refers to [5], not a Sandia demonstration.

## Evidence and dependence

All `datasets/1-unary/{Al,Pb,Sn}/volume/*Drotning1979*.json` are disabled.
Mass density and relative length are archival observables; the polynomials
are alternative reductions and secondary comparisons, not additional points.
For eventual molar volume use the assessment's declared mass in kg/mol
divided by 1000 times density in g/cm³. No inferred pressure correction.

* Section V.A, pp. 31–39: 99.999% polycrystalline rods, POCO AXM-5Q graphite,
  vacuum or 4 psig Ar (no per-point mapping). The nominal 1300 K tubular
  furnace with Type K thermocouple was used despite table maxima of 1340 K;
  do not assign the 3200 K optical apparatus. Method 3 uses near-melting
  densities from Crawley [14]. Exact reference pairs, count histories,
  reaction checks and covariance unavailable. Compare slopes or changes
  before absolute levels; never independently score the calibrant twice.
* [Table transcription](Drotning1979-fits.csv), IV/V/VI pp. 34/37/39 in
  printed order. Eq. 25: ρ = a + b(T−Tm) + c(T−Tm)²; T in K, ρ in g/cm³.
  Multiply CSV b and c by 10⁻⁴ and 10⁻⁷ respectively; absent quadratic terms
  are zero. Each JSON stores a at the polynomial origin and b,c in source
  metadata. Maxima are reported limits, not fabricated endpoint observations.
  Sn IV.4 and IV.6 fit the same evidence. Fig. 4 curves 1/2/3 correspond to
  [14] via [15], [16] and IV.6; Fig. 5 line to [14] via [15] (800 K limit
  of [15]); Fig. 6 lines 1–4 to VI.1–4. Drotning questions [14]'s preferred
  [20] Al slope despite using a literature density anchor. Weak attenuation
  increases Al scatter.
* Section V.B, pp. 36, 40–41: 99.999% polycrystalline solid Al, rectangular
  prism and cylinder with effective chord. No symbol-to-geometry mapping.
  Laboratory ambient densities, not a transferred liquid reference.
  Fig. 7 is percentage length change, not expansivity; divide by 100.
  The 293 K zero is definitional. TPRC [24] line is a comparison only.

### Graphical recovery

[Marker centers](Drotning1979-markers.csv) in `pdftoppm -scale-to 940 -png`
pixels from upper left. Figs. 4/5/6/7: PDF 34/37/40/42. For each row use
T = T₀ + (x−x₀+d(y₀−y)/h)ΔT/w and
v = v₀−(y−yᵥ+(x−xᵥ)/W)Δv/H. The small cross terms compensate scan skew.

|Fig.|T₀,x₀,d,y₀,h,ΔT,w|v₀,yᵥ,xᵥ,W,Δv,H|
|---|---|---|
|4|600,291,4,483,402,800,423|7,108.5,222,528,0.6,321|
|5|600,192,2,693,517,800,372|10.6,246,170,412,0.8,367|
|6|900,204,1,539,292,500,328|2.4,345,187,360,0.2,130|
|7|400,242,1.5,722,501,600,276|0,700,184,357,2,457|

Round to K and 0.001 ordinate, except the stated Al origin. Allow at least
1–2 px (roughly 2–5 K, 0.002–0.004 g/cm³ or 0.004–0.009 percentage points),
more for overlaps. Do not clip graphical maxima to table limits. Fig. 4:
20 circle readings including two lobes near melting; additional overlap
unresolved. Fig. 5: Pb-1 circles, Pb-2 triangles, Pb-3 squares; one merged
near-melting cluster recorded once without run assignment. Touching symbols
near 778 and 1068 K are tentative. Figs. 6/7: ten/eight circles. These are
readable positions, not counts of independent experiments.

## Reduction checks

Eqs. 1–6: correct each measured rate R to I = R/(1−Rτ) before forming
D = ln(I₀/I) = μρℓ. Check dead time by two sources, empty beam at temperature,
path expansion, attenuation calibration and alignment separately. With
q = ℓ₂/ℓ₁ ≈ 1+αΔT, Eqs. 7–10 give D₂/(μℓ₂),
ρ₁D₂/(qD₁), or [ρ₁+ln(I₁I₀₂/(I₂I₀₁))/(μℓ₁)]/q.
The last two transmit an anchor error with multipliers D₂/(qD₁) and 1/q.
Eq. 11 is fractional density change, opposite in sign to volume expansion
to first order. Eqs. 12–21 use z = (ρℓ)₂/(ρℓ)₁−1. For isotropic strain x,
the report's truncated density change −3x+6x² gives z = −2x+3x²+6x³.
Use the root continuous from zero; exact mass conservation gives
z = (1+x)⁻²−1, agreeing only through second order.

Section IV, Tables I–III, Eqs. 22–24 are illustrative error propagation,
not sample uncertainties. With τ = 3 μs, q = 1.0028, μℓ₁ = 0.14 cm³/g,
Method 1 at 700 K gives ln[I(40000)/I(16000)]/(0.14q) = 7.08683 g/cm³,
supporting prose 7.087 over Table I 7.127. With ρ₁ = 7.30, Method 2
uses empty/loaded rates 40000/15400 then 40100/16000: 7.01748 vs printed
7.018. Method 3 uses empty intensity ratio 1.004: 7.02235 vs 7.022.
Reported precisions ±0.15/0.21/0.23% do not exclude percent-scale systematic
errors. Expansion uncertainties increase from 2.3 to 4.5 to 8.6% as ΔT falls
from 200 to 100 to 50 K. Appendix A: circular-beam average chord for centered
1.200 inch cylinder and 0.25 inch beam ≈1.193 inches. Appendix B:
ε ≈ 2αμρℓ for isotropic walls; MgO 3.9 vs measured ~4 ×10⁻⁶/K, not graphite.

## Citation audit (pp. 49–50)

* [1–2] `Dillon1971Gamma`, `LeVert1973Gamma`: alkali methods, verify actual
  specimens before assigning runs. [3] `Doge1966Gamma` Pb–Sn. [4] Basin &
  Solov'ev and [5] Yavoyskiy unresolved; see element queues.
* [6–12] methods only: `Gardner1972Gamma`, `Preiss1970Gamma`, Elias/Segal/Notea
  (Nuclear Technology 21, 57, 1974), Evans (The Atomic Nucleus, 1955),
  `Picot1976Gamma`, Evans (Radiation Dosimetry 1, 93, 1968),
  `Reginato1974Gamma`. [8,9,11] not independently verified.
* [13,24] TPRC 12 pp. 4a, 2: verify printed 1977 vs `TouloukianEtAl1975Expansion`.
  [14] `Crawley1974LiquidDensity`. [15] Thresh et al.; [16] `Berthou1968Density`
  concerns Sn–Tl; [17] Desré/Lucas forthcoming; [18] `Schwaneke1972Density`;
  [19] `Kirshenbaum1961Density` metadata adds Grosse and truncates title.
  [20–23] see [Al](future-sources/Al.md); [23] indirect through Lucas.
* [25] Rita's 1976 thesis concerns a **similar** glass. HD-11 (pp. 41–45)
  is primarily lead silicate, full composition unspecified; no assigned
  ternary observations. Ambient 6.13 g/cm³, approximate transition 420 °C.
  Fig. 8 strain, Fig. 9 attenuation product ρℓ and Fig. 10 derived density
  are linked. Flow near 500 °C changes the relevant path from specimen to
  crucible; the product jump is not a density jump. Recover composition and
  geometry before quantitative use. No Fe glass inference.
