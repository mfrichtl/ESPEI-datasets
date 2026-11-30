# Heumann and Große-Wördemann (1959): Fe–C solvi and thermal arrests

Theo Heumann and Joseph Große-Wördemann, *Archiv für das Eisenhüttenwesen*
**30**(1), 35–39, [DOI 10.1002/srin.195902819](https://doi.org/10.1002/srin.195902819),
`Heumann1959`. The printed byline and January 1959 issue agree with Wiley;
the report was presented on 21 June 1957 (title-page footnote). The inspected
five-page PDF has SHA-256
`3a8b379e95f27235aeba40fd9530c06c39d29eb3804c088dce242380e0235167`.
There are no primary tables; the measured series are in Figs. 4–6 and the
arrest temperatures are printed in the text.

## FCC solvus evidence

The starting carbonyl iron had 0.02% C, 0.006% P, 0.005% S, and
0.01–0.015% Ni; the carbon powder was described as spectrally pure.
Alloys were melted under Ar in corundum crucibles and solid samples
were subsequently heat treated in evacuated quartz. No solubility
measurement pressure or absolute temperature uncertainty is printed.
Use 101325 Pa as a nominal record index only; no pressure correction
or dependence is inferred. The \(10^{-2}\) mm Hg quoted on p. 37
belongs to the separate cementite–graphite powder anneal.

The 4.28 and 4.52 wt% C bulk alloys were preannealed at about 1145 °C
with graphite already present, then quenched. For some specimens, an
additional anneal and quench at 1110, 1050 or 1000 °C enabled a
microstructural check. The authors report 0.5 h in the hot camera
before exposures at those three temperatures to redissolve secondary
cementite and 2 h before the 800 and 900 °C exposures. At the lower
bulk compositions, the untreated hypoeutectic specimens showed no
graphite after cooling from the melt and provided the metastable arm.
The authors report no change on longer annealing but give no
replicate scatter or general kinetic proof. The measurements were
made **at temperature**, not by assuming FCC was retained after
quench. Fig. 5 plots the spacing of the FCC (311) back-reflection
lines on the film in mm. Its high plateau is the graphite arm and
the lower plateau the cementite arm. Dissolved carbon is inferred
from the break in slope versus **bulk** composition, not from a phase
assay or a direct lattice-to-composition calibration.

The two enabled partial `ZPF` records contain **only** the ten
half-filled markers labeled *eigene Werte* in Fig. 6, from the five
measurement isotherms. Partner compositions are `null`; use the
cementite arm only with graphite suppressed. No gas reference is
used, and the results are not new carbon activities or α/γ tie lines.
The full plotted lines, the open Mehl–Wells symbols, the filled
Darken–Gurry calculated symbols, and the extrapolated invariant
endpoints are not independent observations.

| Temperature (°C) | FCC with graphite (wt% C) | FCC with cementite (wt% C) |
| ---: | ---: | ---: |
| 800 | 0.89 | 1.02 |
| 900 | 1.11 | 1.24 |
| 1000 | 1.35 | 1.50 |
| 1050 | 1.52 | 1.66 |
| 1110 | 1.71 | 1.85 |

The 0.01 wt% read resolution is not a reported uncertainty or weight.
Systematic limitations include the finite film-line separation and
finding each breakpoint from only a few bulk concentrations on
either side. The paper does not quantify stress or peak shifts from
the precipitates, impurity corrections, or error covariance.
No such correction or weighting is inferred. Fig. 5's 52 visible
open-circle readings and the two printed lattice parameters at
1000 °C are archived as disabled structural outputs. The lattice
parameters are **3.659 kX** (saturated FCC; the printed text does not
specify the partner) and **3.648 kX** (0.02 wt% C FCC, not pure Fe).
The third decimals are printed as subscripts, with no uncertainty
assigned. These are related evidence, not another two solvus points.

## Cooling arrests, extrapolations, and cementite breakdown

- **1152 °C** (liquid → FCC + graphite) and **1144 °C** (residual
  liquid → FCC + cementite) are reported cooling arrests at roughly
  10–15 K/min with a Pt/Pt–Rh thermocouple, not simultaneous
  equilibrium constraints. Hypereutectic charges above about 4.25 wt%
  C were held near 1400 °C for about 10 min; a separate illustration
  (Fig. 3) shows graphite lamellae in austenite and ledeburite after
  quenching a ~4.35 wt% C alloy from between the two arrests. The
  paper reports no primary arrests and no coexisting liquid assay.
  Neither the approximate 4.25 wt% threshold nor the ~4.35 wt%
  micrograph specimen identifies a measured liquid composition.
- **1.86 wt% C** at 1152 °C and **1.97 wt% C** at 1144 °C are the
  authors' extrapolated FCC-side eutectic compositions. **735 °C /
  0.77 wt% C** is their extrapolated stable FCC-side eutectoid
  estimate, with no measured ferrite endpoint. All three are
  comparison-only and depend on the solvus measurements. No exact
  experimental metastable eutectoid is stated.
- The measured traces in Fig. 4, at a reported heating rate of
  about 30–40 K/min, are archived as disabled time–temperature
  series: 19 open points for the ~4.3 wt% C alloy and 41 filled
  points for the near-cementite powder. The latter weighed 6.5 g,
  with excess carbon and ~2–3% residual Fe estimated from the
  diffraction lines; no exact composition was printed. The dashed
  no-decomposition trace is hypothetical and is not sampled.
  The delay above ~1200 °C and the reported rapid decomposition at
  1200–1250 °C are **not** melting points of pure Fe₃C, a Cp, or
  a measured liquid–cementite solubility. The annealed powder with
  added graphite was a separate treatment; its text-only phase
  identifications lack run-wise time/temperature or quantitative
  fraction records. Likewise, disappearance of the second arrest
  after intermediate annealing and the microscopy are qualitative
  checks, not measured zero phase fractions.

## Digitization and conversion

Render with `pdftoppm -gray -r 350 -png` and use the following
crop rectangles (`width × height + left + top`; CSV coordinates
are relative to the crop, with y down). Read only visible marker
centers. Axis readings are linearly interpolated within adjacent
calibration ticks to account for small scan distortions.

| Source | Crop | Calibration and rounding |
| --- | --- | --- |
| [Fig. 6, p. 38 / PDF p. 4](Heumann1959-fig-6.csv) | `1110x1280+300+2355` | x = 111, 325, 539, 752, 965 at 0, 0.5, 1, 1.5, 2 wt% C. Round graphical compositions to 0.01 wt%; y = 904, 690, 476, 263, 46 at 800, 900, 1000, 1100, 1200 °C, a check only. Take the five temperatures from the text/Fig. 5, not from noisy y coordinates. |
| [Fig. 5, p. 38 / PDF p. 4](Heumann1959-fig-5.csv) | `1140x700+250+685` | y = 57, 200, 346, 491, 637 at 264, 260, 256, 252, 248 mm, rounded to 0.1 mm. Take the bulk specimen labels from pp. 37–38 and keep the raw x coordinates. The high-composition x segment is compressed (printed ticks transition from 2.5 to 4.1 to 4.6); the two rightmost samples are assigned in order to the only two reported hypereutectic XRD alloys, 4.28 and 4.52 wt%. They are not FCC compositions. No fill-in markers at missing bulk compositions. |
| [Fig. 4, p. 37 / PDF p. 3](Heumann1959-fig-4.csv) | `785x1300+435+1940` | x = 137, 329, 519, 710 at 0, 5, 10, 15 min (round to 0.01 min); y = 69, 265, 462, 660, 859, 1060, 1257 at 1600, 1500, 1400, 1300, 1200, 1100, 1000 °C (round to 1 °C). |

[Printed values](Heumann1959-printed-values.csv) retain source units.
Convert \(T=t+273.15\) and
\(X_C=(w/12.011)/[(w/12.011)+(1-w)/55.845]\), where \(w\) is wt% C
divided by 100 and masses are in g/mol. No change to the historical
temperature scale was inferred. Disabled custom records with
`X_C: [0.0]` use it solely as an archive index; the one printed
0.02 wt% FCC lattice value retains its known bulk composition.

## Comparison and overlap

[Scheil–Schmidt–Wünning (1961)](Scheil1961-gas-equilibria.md) Fig. 6
(p. 258 / PDF p. 8) replots these observations as **small open
circles for graphite and triangles for cementite**. Use the primary
Fig. 6, not both. The 1961 paper's own FCC–graphite solvus is
obtained from foil fits and a gas equilibrium reduction, not
annealed FCC–graphite specimens. As a source-to-source illustration,
linear interpolation in °C of the unparenthesized **Wagman** rows
of its Table 5 gives 1.221, 1.540, 1.689 and 1.857 wt% C at
900, 1000, 1050 and 1110 °C. The corresponding XRD readings
are lower by about 0.11–0.19 wt% C. The Table 3 **cementite**
branch differs from the XRD values by at most 0.061 wt% C at
the four bracketed shared isotherms (800–1050 °C), and the
sign changes. Neither comparison extrapolates. The scatter
and method differences do not give a correction or fitted
weight, and the XRD branches do not cross. The 1144 °C cooling
arrest and Scheil's ~1150 °C localized-to-bulk melting estimate
are distinct methods; do not average or interpret the difference
as a measured pressure effect. The paper supplies no new
liquid–cementite solvus series.

## Citation audit and system scope

| Refs. | Provenance and follow-up |
| --- | --- |
| [1]–[4], [17] | Earlier *Metals Handbook* (1948), Hansen (1936), Körber–Oelsen–Schottky–Wiester (1949, VDEh report 180), and `Hansen1958` (2nd ed.; pp. 354–355 in [17]) are compilations. Fig. 1 contrasts inherited diagram versions, not new solidus, eutectic composition, or Fe₃C melting data. |
| [5]–[6] | Kubaschewski–Catterall (1956) is a thermochemical compilation. Fig. 2 and the filled Fig. 6 symbols reproduce the assessment in [`DarkenGurry1951`](DarkenGurry1951-cementite.md). Fig. 2 uses Fe–C alloys in equilibrium with graphite as the Fe-bearing reference, not pure Fe. The paper's qualitative comparison to a pure-Fe reference is not a new formation datum. |
| [7]–[8] | Ruer–Goerens, *Ferrum* **14** (1916/17), 161–177 and one plate, and Piwowarsky, *Stahl u. Eisen* **54** (1934), 82–84, are primary leads for thermal arrests. The reported 8–10 °C spacing credited to Piwowarsky is a summary; verify the original runs and overlap rather than treating it as another observation. |
| [9]–[10], [19] | `Scheil1951FeC` and `Smith1946` guide earlier activity methods; only `Mehl1937` supplies Fig. 6 open symbols and the prior cementite branch. Do not duplicate these in Heumann's data. |
| [11]–[15] | `HoudremontKrisement1953` (a guide to transformation and prior lattice work), `ScheilSaftig1957` (stress and FCC lattice parameter), `FalkenhagenHofmann1952` (quench-retained FCC, not an in-situ determination), W. Schmidt (1933, X-ray proceedings pp. 194–201), and `BasinskiHumeRotherySutton1955` (unary Fe lattice expansion) are separate sources. No unary measurement is reproduced in this paper; the dilute Fe–C value does not become one. |
| [16], [18] | `Ruer1921FeC` is a separate experimental lead for cementite decomposition and quenched Fe–C melts. `Hillert1955CementiteLiquid` is a thermodynamic argument for liquidus topology, not measured liquid composition. Verify whether any Ruer liquid claims rest on quenched products rather than equilibrated phase assays. |

Fe–C–W motivated the binary study (p. 35), but this paper
contains no W-bearing specimens or data for that system; its
other alloying-element remarks are qualitative. All primary
observations extracted here are binary Fe–C. See the
[Fe–C checklist](future-sources/C-Fe.md) for follow-ups and the
[Fe checklist](future-sources/Fe.md) for the separate unary lead.

Replay with `python3 source-data/generate_heumann1959.py --check datasets`
and validate with `espei --check-datasets datasets`. No existing
record flags, assessment inputs, or installed phase models changed.
