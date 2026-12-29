# Abdullaev, Khairulin & Stankus (2020) — Fe volume

[Volumetric properties of iron in the solid and liquid states](https://doi.org/10.1088/1742-6596/1675/1/012087),
J. Phys.: Conf. Ser. 1675, 012087, `Abdullaev2020Fe`, CC BY 3.0.
Seven-page PDF SHA-256 `4eda04e6ca2c731e693c8c213d901356d08c89492b3afd4309ef6e92dd7c2676`.
PDF page = printed page + 1. CSV and JSON are transcriptions and graphical
estimates, not the authors' raw data. DOI metadata checked against Crossref.

## What is independent?

Sections 2–3, pp. 1–3: ≥99.98 mass% carbonyl refined Fe (Sintez-CIP),
vacuum degassed ~1 h in BeO, 158 g gamma sample, interface scanned for gas.
Pure Ar, 29 mm ID cylindrical BeO cell, immersed W–Re thermocouples in BeO;
five calibration freezing points within 3 K over 293–2100 K, not individual
error bars. No reported pressure setpoint; nominal 101325 Pa for indexing.
Heating and cooling cycled; cycle identities, counts and covariance absent.

* **Absolute scale:** 7871.7 ± 3.9 kg/m³ at 293.15 K by Archimedes in
  deaerated distilled water on a defect-free piece cut after gamma work.
  Reported same ingot as [19] dilatometry (130–1180 K); see the
  [purity and preparation discrepancy](Kozlovskii2019.md) and numerical
  reconstruction. That expansion and the room
  density give the α reference 7564.2 ± 5.3 kg/m³ at 1181.4 K, just outside
  [19]'s stated range. The α curve down to 130 K is a reconstruction.
* **Relative response:** with D = ln(J₀/J), Eq. 1 uses ρ = ρα(D/Dα)³ᐟ²
  for γ and δ; Eq. 2 uses ρ = ρf (D/Df) Lf/L, L = 1 + ᾱg(T)(T−293.15)
  for the melt. The liquid anchor carries the solid calibration through
  melting. The relative jumps and β = −d ln ρ/dT cancel absolute scale,
  not thermometry, geometry or crucible corrections. [23]'s title ends
  at 1550 °C (~1823 K); verify the correction above that limit to 2090 K.
* Use one publication group linked to [19]. For EOS review prioritize
  [Table 1](Abdullaev2020-transitions.csv) weighted means and the room
  anchor. Do not also score the corresponding slopes, endpoints, jumps
  and individual readings as independent data. No justification here
  for imposing the measured temperatures as new equilibrium constraints.

## Records and numerical checks

In [Fe/volume](../datasets/1-unary/Fe/volume/), five `FE-VM-*-Abdullaev2020-*`
records are enabled for opt-in unary volume work. VM = 0.055845/ρ m³/mol Fe
for ρ in kg/m³. α and δ → BCC_A2 FE:VA 1:3, γ → FCC_A1 FE:VA 1:1,
melt → LIQUID FE 1 (volume workflow, not native SUBG). The other 24 records
are disabled: unsupported properties, ambiguous branches or dependent
comparisons. Both loading modes checked. On isolated models with V0 = 7×10⁻⁶
m³/mol, ESPEI `StepLogVA` reproduced ln(VM/V0) for 21 BCC, 36 FCC and
25 liquid rows within 2.3×10⁻¹⁶. No parameter estimation.

### Figure 1 (p. 3)

[99 resolved positions](Abdullaev2020-fig1.csv) from embedded 2598² image
57, zero-based pixels from upper left. T = 2200(x−368)/2078 K;
ρ = 7950−1200(y−207)/2078 kg/m³. Linear axes; round to nearest unit.
Manually locate open circles, refine within ±4 px by maximizing black
fraction in the 12–15 px annulus minus 0.13 times inner (<10 px) and 0.12
times outer (17–20 px) black fractions. Require ≥78% ring and ≤89% inner
black; inspect contacts and remove duplicate centers. Allow several pixels
(4 px ≈ 4.2 K, 2.3 kg/m³), more for heavy overprinting. No snapping to
1020–2090 K or Eq. 4. Dashed [19] and solid fits are not markers.

81 branch readings: α 10, γ 36, δ 10, melt 25. Hold 1/2/15 readings near
α–γ/γ–δ/δ–melt without assigning a pure phase, equilibrium or phase fraction.
Near-melting lower-T markers could include undercooling. Distinguish by
branch and proximity, not temperature alone. Overlapping marks and symbols
hidden under the regression lines preclude a full census. Mean recovered
ρ minus Eq. 4 for γ/δ/melt: +0.31/+2.04/−9.95 kg/m³. Visible liquid
arcs preferentially sample below the line; do not infer a revised absolute
density or give the marker count statistical weight. Seek original points.

### Tables 1–3 (pp. 3–5)

Eq. 3 uses d = (ρlow−ρhigh)/ρlow, **not** ΔV/Vlow = d/(1−d).
The last column is diagnostic; propagate quoted half-widths to first order
by dividing by (1−d)², without assuming a confidence level.

|Heating transition|K|100d (%)|100 ΔV/Vlow (%)|
|---|---:|---:|---:|
|α → γ|1181.4|−1.39 ± 0.20|−1.371 ± 0.195|
|γ → δ|1668.3|0.40 ± 0.15|0.402 ± 0.151|
|δ → melt|1811.0|3.39 ± 0.12|3.509 ± 0.129|

[Table 2](Abdullaev2020-table2.csv): JSON values A at T₀ with B in
metadata. Eq. 4, ρ = A−B(T−T₀), gives β = B/ρ. With the α anchor,
the jumps reconstruct to −1.3894, 0.3999 and 3.3892%. At melting the
δ and liquid fits give 7315.02 and 7067.1 kg/m³. The liquid slope is
−0.6119 kg/(m³ K); β = 8.6584×10⁻⁵/K versus Table 1 (8.66 ± 0.22)×10⁻⁵/K.
[Table 3](Abdullaev2020-table3.csv): 36 smoothed rows including both sides
of each transition and Tc = 1042.7 K. Keep β in 10⁻⁵/K in CSV, convert
to K⁻¹ in JSON. Table 3 errors are relative percentages, not Table 1's
absolute uncertainties. Across 15 non-α rows the largest Eq. 4 differences
are 0.453 kg/m³ and 0.00522 in printed β units (γ endpoint 7.00479 vs
7.01). Preserve printed values. No Table 1 α-side β is reported.

### Table 4 (p. 5)

[All 15 literature deviations](Abdullaev2020-table4.csv) at 1811 K, not
measurements at that temperature. Blank purity means unreported. Preserve
the table years and method labels; the stray “[5]” in the heading does
not define the denominator. Percentage differences relative to Eq. 4:

* [Assael](Assael2006.md) [8], `evaluated/FE-MASS_DENSITY-LIQUID-Assael2006.json`:
  7034.96 and 0.926 give −0.455% density and +52.02% logarithmic slope,
  matching −0.45/+52.0. Saturation-path slope need not be isobaric.
* [Kirshenbaum](Kirshenbaum1962.md) [9],
  `volume/FE-MASS_DENSITY-LIQUID-Kirshenbaum1962-table-I.json`:
  8523−0.8358T gives −0.817/+37.72%, not −0.75/+45.4. Check temperature,
  regression selection or re-reduction. Do not correct either record.
* Drotning [17] −0.74/+1.9% and Yavoyskii [14] +0.16/+6.1% are secondary.
  Drotning's listed 1830–2306 K excludes 1811 K. Gamma-method agreement
  alone does not establish unbiased expansion; shared corrections matter.

## Citation audit (p. 6)

Crossref and OpenAlex metadata, not verification of primary values.
Open leads: [Fe](future-sources/Fe.md#liquid-density).

* [1–5] `Swartzendruber1982Fe` phase guide (introductory 1185/1667 K
  distinct from Table 1); [2] likely `TouloukianEtAl1975Expansion`, volume
  unspecified; `Benedicks1930Volumes`; Lucas 1960 (journal abbreviation
  conflicts with C. R. Acad. Sci. lead); `FrohbergWeber1964Density`.
* [6–11] `Brillo2006CuCoFe`; Sato et al. conference 2002 vs table 2003;
  `Assael2006AlFe` evaluation; `Kirshenbaum1962Fe` 1962 vs table 1963;
  `Watanabe2016FeNi`; Popel et al. 1969, not Saitō.
* [12–18] Basin et al. 1979; `Kobatake2013CrFeNi`; Yavoyskii et al.
  1974 (same locator as [Drotning 1979](Drotning1979.md) [5], not a second
  study); `Nasch1995Density` 1995 vs table 1994; Lucas 1972; Drotning
  1981; Karmalin et al. 1972. No verified DOI here for [12,14,16–18].
* [19–24] `Kozlovskii2019Fe` same-ingot linear expansion; Stankus 1991
  preprint 247–91 review; Stankus & Khairulin 1992 apparatus;
  `Abdullaev2015Ni` method and Ni data; `Kozlovskii2014BeO` cell;
  `Polcarova1988FeSi` lattice comparison (verify pure endpoint before use).

[Materials Project](MaterialsProject.md) 2026.09.28: mp-13 static elastic
data, absent BCC phonons and failed FCC elasticity do not supply liquid
density or thermal jumps. [COST 507](COST507-1998.md) Fe appendix and
distinct 1999 database are descriptions, not measurements.
