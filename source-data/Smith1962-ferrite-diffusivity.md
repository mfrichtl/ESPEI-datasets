# Smith (1962): carbon diffusion and solubility in ferrite

Rodney P. Smith, *Transactions of the Metallurgical Society of AIME*
**224**, 105–111, February 1962, `Smith1962CarbonFerrite`.
[OneMine](https://www.onemine.org/documents/institute-of-metals-division-the-diffusivity-and-solubility-of-carbon-in-alpha-iron)
confirms the author, title, year and article length; the printed pages
give the month and pagination. Inspected seven-page scan SHA-256:
`795e8762bc8faeb6c44dd75e061f353bce4cada526568cab5aaf6196d75daa2e`.
The first and last pages also contain portions of unrelated papers.

## Decarburization and diffusivity

| Source | Evidence |
| --- | --- |
| [Table I](Smith1962-table-I.csv), p. 107 (PDF p. 3), column 4 | [31 measured boundary-motion slopes](../datasets/2-binary/C-Fe/kinetics/C-FE-DECARBURIZATION_X2_OVER_T-BCC_A2-Smith1962-table-I.json), 503.0–865.0 °C. Each comes from squared layer depths measured at four or more decarburization times. |
| Table I, column 6 | [31 published ferrite carbon diffusivities](../datasets/2-binary/C-Fe/kinetics/C-FE-CARBON_DIFFUSIVITY-BCC_A2-Smith1962-table-I.json) calculated from those slopes and evaluated boundary carbon. The two columns are alternative representations of the same runs. |
| [Table II](Smith1962-table-II.csv), p. 110 (PDF p. 6) | [19 smoothed ferrite diffusivities](../datasets/2-binary/C-Fe/kinetics/C-FE-CARBON_DIFFUSIVITY-BCC_A2-Smith1962-table-II-smoothed.json), 25–850 °C, with corresponding calculated boundary carbon and permeability in the CSV. The low-temperature values are a continuation of the author's curve, not new low-temperature runs. |

The source codes are A (National Research Corp. high-purity iron), B
(ingot iron), C (Electrolytic–Plast iron), D (Battelle Memorial Institute
high-purity iron) and E (electrolytic iron). Print order and repeated
states are retained, including the two 693.0 °C runs with 0.457 wt% initial
C. The initial carbon is the specimen's bulk carbon before decarburization.
The ferrite layer is dilute and has a concentration gradient. On p. 106
(PDF p. 2), Smith describes carburization at 1000 °C except for the cast
high-carbon material, spheroidization for tests below 600 °C, and
decarburization in H₂/H₂O or H₂/H₂O/CO₂. Depths were measured after
sectioning and corrected for the difference between room and furnace
temperatures. No row-specific gas composition, total pressure, or formal
point uncertainties are given. No other alloy system has a resolved
experiment series in this article; the listed trace metals are feedstock
impurities without per-run local assays.

Smith's Eq. (1), assuming surface carbon is nearly zero, is
\(D C_B=[(C_i-\tfrac23 C_B)/2](x^2/t)\). Here \(x\) is the ferrite
layer depth, \(t\) is time, and \(C_i\) and \(C_B\) are initial bulk and
calculated ferrite boundary carbon on the same mass basis. Rows 1–10
use the evaluated α/γ boundary (Fig. 5, line A); rows 11–31 use the
thermochemical α/cementite solubility (line C). The stored slope is
column 4 × \(10^{-12}\) m²/s and the stored diffusivity is column 6 ×
\(10^{-11}\) m²/s, after undoing the printed \(10^8\) and \(10^7\)
scales and converting cm² to m². Temperatures use \(T=t_{\rm °C}+273.15\)
K. Eq. (1) applied to the printed inputs reproduces the published D to
within 5%; rows 12 and 30 differ by about 4%. The archive preserves the
printed values without replacing them with recomputed D. Table II
diffusivity uses \(10^{-4}\) m² per cm². Table II's printed permeability
is numerically \(D C_B\) with \(D\) in cm²/s and \(C_B\) entered in wt%,
within 5% at 18 of 19 rows. At 25 °C the printed D and \(C_B\) give
\(1.10\times10^{-29}\) on that basis; the printed permeability is
\(1.1\times10^{-28}\). All three entries are retained as printed; the
25 °C comparison should not be used quantitatively without reconciling
the exponent discrepancy.

These records are disabled because ESPEI does not fit these kinetics.
A later kinetics assessment can use either the published D with its
solubility assumptions or the boundary-motion slopes with an explicit
model for \(C_B\); it should not count both. The diffusivities describe
transport through the ferrite layer and are not isotope tracer measurements
or point values at the initial bulk carbon. The unpublished per-time
depths are not inferred from the slopes: Fig. 3 illustrates the same
693.6 °C, 4.39 wt% series (row 14), and its ordinate label says width
while the text describes a squared-depth plot. Figs. 7–9 use the same
decarburization inputs. Fig. 8 curves I and II correspond to the two
Table I branches; curve III substitutes anelastic cementite solubility
and gives a different inferred activation energy. The other symbols in
Figs. 8–9 belong to earlier work. Figure 9's caption says the curves are
the same as Fig. 6; the body text identifies them as the diffusivity
curves I–III of Fig. 8.

## The 619 °C gas equilibration

[Figure 6](Smith1962-fig-6.csv) (p. 108, PDF p. 4) reports carbon
assayed by combustion/CO₂ volume after gas equilibration of annealed
high-purity iron, at 892.15 K. The three [gas-quotient/assay pairs](../datasets/2-binary/C-Fe/activity/BCC_A2/C-FE-RP_CH4_H2-BCC_A2-Smith1962-fig-6.json)
are separate from the [graphite-saturation estimate](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-GRAPHITE-Smith1962-fig-6.json).
Digitization used the rendered page at 180 dpi, origin at the top left.
The linear axes were read at approximately (883, 1094.5) for (0, 0),
(1341.5, 1094.5) for (5, 0), and (890.5, 188) for (0, 0.4), correcting
the horizontal skew along the ordinate. The abscissa is wt% C × 1000,
and the ordinate is \(p_{\rm CH_4}/p_{\rm H_2}^2\) as plotted. The CSV
keeps individually picked circle centers and the solid/dashed line
intersection. The two upper centers partly overlap. A pixel corresponds
to about 0.1 wt ppm C or 0.0004 on the quotient axis; this is graphical
resolution only, not measurement uncertainty. Binary atom fractions
use \(X_C=(w_C/12.011)/[(w_C/12.011)+(1-w_C)/55.845]\) with
\(w_C=(\mathrm{wt\%\,C})/100\); the plotted values are total carbon,
and no blank subtraction is reported.

For \(C(\mathrm{graphite})+2H_2(g)\to CH_4(g)\) at a 1 atm standard,
the ideal-gas dimensionless quotient is \(p^\circ p_{\rm CH_4}/p_{\rm H_2}^2\).
The [verified Wagman Table 8 bracket](../datasets/1-unary/C/equilibrium-thermochemical/Wagman1945/C-LOG10_KP_CH4_FORM-GRAPHITE-Wagman1945-800-900K.json)
has \(\log_{10}K=0.1494,-0.4881\) at 800 and 900 K. Linear interpolation
in \(1/T\) gives \(K=0.3604\) at 892.15 K, consistent with the plotted
graphite line at about 0.357. The interpolation checks the numeric
gas-pressure convention; it does not establish the apparatus pressure.
Keep the source's intersection (~38 wt ppm C), without overwriting it
with a new reduction of the graph. The [62 wt ppm cementite estimate](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-CEMENTITE_D011-Smith1962-619C.json)
uses the same gas data and the evaluated ratio of graphite to cementite
solubility from ref. 18. The separate 61 wt ppm is the line C prediction.
Neither is an independent cementite-contact measurement.

The [enabled `ACR_C` record](../datasets/2-binary/C-Fe/activity/BCC_A2/C-FE-ACR_C-BCC_A2-Smith1962-619C-fig-6-reduced.json)
divides the three plotted quotients by the interpolated Wagman
\(K_p=0.3603916671\) at 892.15 K. It preserves the plotted combustion
compositions without a blank correction and uses pure graphite at the same
temperature and nominal 101325 Pa. This model pressure is distinct from
the gas standard pressure and does not establish the experimental total
pressure. Evaluate `BCC_A2` alone, including for the two points at
\(a_C>1\); an unrestricted equilibrium can precipitate graphite and give
the wrong residual. In ESPEI 0.9.1, evaluating the pure graphite reference
as a binary `X_C=1` equilibrium yields a nonfinite chemical potential in
the tested Fe–C database. Use the unary graphite reference adapter with
phase-constrained ferrite for finite residuals. Treat the three points as
one experimental source, with overlapping upper markers and a shared
calibration. The raw quotients and both derived solubilities remain
disabled so the same evidence is represented only once by default.

The [Smith (1946) raw archive](Smith1946-carbon-activities.md) has no
619 °C isotherm. Its Table I runs are not the Fig. 6 assays, although
the studies share the methane/graphite reference lineage. The 1946
data also enter the *high-temperature* boundary calculation for Table I
(Fig. 4 and Fig. 5 line A). Neither that calculated boundary nor the
column 6 diffusivities should be used as additional independent support
for the earlier thermodynamic measurements.

## Citation and overlap audit

- Reuse `Smith1953` [1] (Fig. 8's filled symbols, p. 584 footnote)
  and the [Stanley](future-sources/C-Fe.md#ferrite-and-gas-reference-checks)
  [2], Wert diffusion [3], Babikova–Gurzin [12], Thomas–Leak [34] and
  Maringer–Manning [36] leads in the [kinetics checklist](future-sources/C-Fe.md#ferrite-diffusion).
  The article misprints Stanley's volume as 85; the publisher gives 185.
  `Wert1950CarbonDiffusion` [3] is distinct from `Wert1950` [14], the
  cementite-solubility paper. Fig. 5 appears to cite [3] for Wert's
  solubility; the bibliography lists that paper as [14].
- Darken [4] and Wagner via Jost [5] supply the moving-boundary method,
  not new data. `SmithDarken1959` [6], `Smith1946` [7],
  `Smith1948FeCSiMn` [8], `Adcock1937` [9],
  `BuckleyHumeRothery1960` [10] and `Mehl1937` [11] supply the
  eutectoid or the upper α/γ reduction. The alloy scope of [8] is
  tracked under [C–Fe–Mn](future-sources/C-Fe-Mn.md) and
  [C–Fe–Si](future-sources/C-Fe-Si.md).
- Dijkstra [13], Wert [14], Lindstrand [15], Stark–Averbach–Cohen
  [16] and Lagerberg–Josefsson [17] underpin the anelastic comparison.
  `DarkenGurry1953` [18], `DarkenGurry1951` [19], `DarkenSmith1951`
  [20], the NBS series [21] and `ElliottGleiser1960` [22] are
  thermochemical input lineage, not additional diffusion measurements.
  The NBS edition in [21] is not fully specified and should not be
  identified with `Rossini1947` without checking the original table.
  The cited Bruk, Petrova, Borelius, Singer and pearlite heat studies
  [23–28] are separate leads for the solubility/reduction audit.
- `Wagman1945` [29] supplies the graphite reference. The Fe
  self-diffusion [30–31], Fe–V [32] and Fe–Ni [33] citations compare
  substitutional transport; they are indexed under
  [Fe](future-sources/Fe.md#thermal-vacancies),
  [Fe–V](future-sources/Fe-V.md) and [Fe–Ni](future-sources/Fe-Ni.md).
  The silicon-bearing diffusivity in Leak–Leak [35] belongs with
  [C–Fe–Si](future-sources/C-Fe-Si.md); it is not a fresh binary
  observation. Brissoneau and Rathenau in Fig. 9 are reproduced via
  [36]; their primary citations need recovery.
