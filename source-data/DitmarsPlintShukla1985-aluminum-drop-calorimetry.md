# Ditmars–Plint–Shukla (1985): solid Al drop calorimetry

D. A. Ditmars, C. A. Plint and R. C. Shukla, *Int. J. Thermophys.* **6**,
499–515, [DOI](https://doi.org/10.1007/BF00508893),
`DitmarsPlintShukla1985Al`. The supplied PDF has 17 pages (SHA-256
`c12c6181627dc19cd56f7bb8cf5d82795129942ef2df8caa1c3fc93c3d55176e`).
The tables were checked on the rendered pages. The original IPTS-68
temperatures are retained without any ITS-90 shift.

## Table II — independent FCC holdout

[Table II transcription](DitmarsPlintShukla1985-table-II.csv), p. 506 /
PDF p. 8, preserves the printed order and chronological run IDs, including
the last three rows' missing percentage residuals. The specimen was
4.97679 g (reported 0.184452 mol, 26.9815 g/mol) of polycrystalline
NBS SRM 44f from the Cominco batch, reported at least 99.999% pure. It was
held in 4.80481 g of vitreous silica inside sealed Pt–10Rh capsule A
with He at a few mm Hg. The hot measurement pressure is unreported;
101325 Pa is nominal. No pressure or impurity correction was applied
in this ingestion.

| Source column/selection | Values | Assessment use |
|---|---:|---|
| Measured net, author-retained | 25, 323.564–922.89 K | [Enabled `DH`](../datasets/1-unary/Al/non-equilibrium-thermochemical/FCC_A1/DH/AL-DH-FCC_A1-DitmarsPlintShukla1985-table-II.json), `AL:VA` on 1:1 sites. Whole-source holdout for direct FCC \(C_p\) fitting. |
| Measured net, `h` | 3 (674, 729, 702 in table order) | Disabled statistical outliers, assigned zero weight by the authors. Optional sensitivity without changing the default score. |
| Apparent net, `g` | 5 (737, 736, 739, 735, 734 in table order) | Disabled reacted-capsule evidence. The specimen reacted with the encapsulation near 928.08 K, apparently forming a liquid aluminum silicate. Later low-temperature runs 736 and 737 still carry `g`. No phase assignment to pure Al, usable liquid enthalpy, or fusion datum. |
| Smoothed net, Eq. (4) | 33 | Disabled. Includes predictions at excluded runs, all from the same retained-drop regression. |

The enabled values are the printed **net** column, already in J/mol Al:
\(\Delta H=H_\mathrm{FCC}(T,P)-H_\mathrm{FCC}(273.15\,\mathrm K,P)\).
273.15 K is the calorimeter reference, not a separate observed zero row.
McDonald's independent drops use 298.15 K; evaluate each source with
its own subtraction at the same pressure on both legs. These are
same-phase enthalpy increments, insensitive to constant Gibbs enthalpy
offsets. Stock ESPEI loads the record but does not score `DH`. Use an
explicit phase-constrained evaluation, and select/reference the two
authors' records separately if using a same-reference unary reader.

The authors used equal weights on the 25 retained rows in Eq. (4) and
report residual standard deviation 6.70 J/mol. Their approximate 0.2%
enthalpy and 0.3% derived \(C_p\) inaccuracy statements are not rowwise
uncertainties. Fig. 2 plots residuals from the same observations.

## Capsule corrections and blank crosswalk

The Bunsen ice calorimeter measures volume change on ice melting via a
mercury dilatometer; calibration uses an electrical heater in the well.
The reduction assumes equal in-flight losses for matching capsules and
no direct heat loss from the specimen. Pt–10Rh masses were matched within
about 1 mg. The source distinguishes (SB) the empty sealed alloy
standard, (B) an alloy capsule with **4.70086 g vitreous silica** but no
Al, (A) the encapsulated Al, and (C) an independent SRM 720 corundum check.
The reported mass corrections are under 0.01% for Pt–Rh and under 0.8%
for the silica excess in A. No impurity-phase contribution was subtracted.

- **SB:** [Ditmars–Douglas (1971)](https://doi.org/10.6028/jres.075A.031)
  Table 1 (p. 406 / PDF p. 6) tabulates 38 drops on two sealed Pt–10Rh
  blanks (18 on Blank 1, 20 on Blank 2). Eq. (1), p. 405, fits the
  combined, temperature-adjusted values; the alloy and He masses of
  Blank 2 define the standard. Blank 1's values are already mass-adjusted
  to it. In the [raw transcription](DitmarsDouglas1971-table-1-blanks.csv),
  the signs for 464.57 J at 250 °C and 1464.14 J at 750 °C are preserved
  as printed, though Eq. (1) gives the opposite residual signs. The
  separate disabled Pt–Rh records store J per sealed, standardized
  capsule, including repeated temperatures. They do not describe
  molar alloy \(H\) or a phase model. The [NIST PDF](https://nvlpubs.nist.gov/nistpubs/jres/75A/jresv75An5p401_A1b.pdf)
  has SHA-256 `670f48f67e62f62fd9f7b14142199ca09e11e4e2ce9b08a47d9435626cdc9f55`.
  Its ¼-atm He sealing pressure and its electrical calibration are
  specific to that experiment; do not substitute them for 1985 conditions.
- **B:** [Table I transcription](DitmarsPlintShukla1985-table-I.csv),
  p. 504 / PDF p. 6, gives 21 drops at 323.358–929.92 K. Net increments
  and separately smoothed values are in J/mol of source SiO₂ formula
  units (60.0848 g/mol), relative to the same glass at 273.15 K. Both
  [O–Si records](future-sources/O-Si.md) are disabled. The authors'
  `SiO₂(l)` denotes vitreous silica, with unknown thermal history and
  reported trace impurities; neither an equilibrium liquid nor a
  crystalline polymorph is assigned. Table II's capsule B column
  includes the entire smoothed B assembly in J. It is not an observation
  of empty alloy or of silica alone.
- **C:** Four measurements on 0.132835 mol of α-Al₂O₃ SRM 720 at 373,
  573, 773 and 928 K agreed with the 1982 NBS evaluation within 0.05%
  as reported. No individual values or signs are printed, so there is no
  new alumina dataset. Do not reuse the evaluated values as these four
  measurements. See [Al–O](future-sources/Al-O.md).

### Published equation discrepancies

Write \(t=T-273.15\,\mathrm K\) as the numerical Celsius temperature,
and use the numerical kelvin \(T\) in the denominators. The 1971
Eq. (1) has the form
\(a t^3+b t^2+c t+d t/T\) in J per capsule, with
\((a,b,c,d)=(4.529744\times10^{-8},\,8.068654\times10^{-5},\,1.901653,\,-34.94647)\).
The claimed reprint in 1985 Eq. (2) instead shows **1.9801653** for \(c\).
The coefficients multiplying \(t^n\) carry J/K\(^{n}\) per capsule;
the ratio term has a coefficient in J per capsule. Subtracting the
1971 function from Table I gross heats and comparing with the printed
SiO₂ net heats on the capsule basis leaves at most **0.059 J**. The
1985 reprint misses by up to **51.62 J**. Preserve both printed
coefficients; there is no evidence that the larger coefficient was
used in the table reductions.

In the same form, the 1985 Eq. (3) prints
\((-8.88561\times10^{-7},\,2.10823\times10^{-3},\,5.91179,\,-255.669)\)
in J/mol of source SiO₂ (coefficient units as above, per mole rather than
per capsule). At run 716, 929.92 K, this gives **4359.77 J/mol** versus
**39469.05 J/mol** in Table I's smoothed column; the printed residual
standard deviation of 1.0 J/mol also cannot describe the printed
measured-minus-smoothed differences (RMS **11.51 J/mol**).
For a reduction check only, reconstruct the smoothed silica column
by least squares in the four basis functions above, using all 21
printed temperatures and smoothed values. The maximum reproduction
difference on that column is 0.224 J/mol SiO₂. Adding this check
function times \(4.70086/60.0848\) mol to the 1971 blank reproduces
Table II's B column within **0.083 J**. With \(q_A\) the Table II gross
heat, \(q_B\) its printed B heat, and \(\widehat{\Delta H}_{\rm SiO_2}\)
this silica check function, the recipe
\[
 \Delta H_{\rm Al} =
 \frac{q_A-q_B-\big((4.80481-4.70086)/60.0848\big)
                  \widehat{\Delta H}_{\rm SiO_2}(T)}{0.184452}
\]
reproduces all 33 printed net Al values within **0.035 J/mol Al**.
This is a consistency check of the published reduction, with rounded
table inputs. It does not repair Eq. (3), certify a silica model,
or replace any reported Al values.

## Table AI — dependent 0 K evaluation

[Table AI transcription](DitmarsPlintShukla1985-table-AI.csv), pp.
511–513 / PDF pp. 13–15, gives 97 temperatures and six functions.
All are archived separately and disabled: `CPM`, `DH`, `SM`,
`H_MINUS_H0_OVER_T`, `NEG_G_MINUS_H0`, `NEG_G_MINUS_H0_OVER_T`.
The latter functions retain the printed signs. Use J/(mol·K) for
\((H-H_0)/T\) despite the printed column unit omitting K⁻¹. The
enthalpy datum throughout Table AI is **FCC Al at 0 K**, unlike Table II.
The reduced columns at 0 K are printed limiting values. Neither
Gibbs function nor the reference zero supplies a formation constraint.

The splice is Chase/JANAF through 290 K; a spline between 290 and 350 K;
and the derivative of Eq. (4) from 350 to 933.45 K. Above 922.89 K it
extrapolates beyond the last accepted Al drop. Eq. (4) is
\(A t^3+B t^2+C t+D t/T\) in J/mol Al on the same Celsius scale,
with \((A,B,C,D)=(5.590286\times10^{-6},-1.501113\times10^{-3},
28.01949,-1244.410)\) in the respective coefficient units. \(C_p\) for
the high branch is its derivative, \(3At^2+2Bt+C+D(273.15)/T^2\).
Enthalpy and entropy in Table AI integrate the whole composite from
0 K, with the quoted Gibbs functions related by \(G=H-TS\).
The printed columns do not always close within half-last-digit rounding.
For example at 1 K the printed \(TS-(H-H_0)\) is 0.000169 J/mol,
versus 0.000355 J/mol in the negative Gibbs column. At 780 K the
printed 17680 J/mol and 22.668 J/(mol·K) disagree on \(H-H_0\)
at the stated precision. Preserve the printed data; do not score
inconsistent reductions without reconciliation.

## Citation and overlap audit

| References | Evidence and follow-up |
|---|---|
| 1–3, 34 | `BrooksBingham1968Al` and `Leadbetter1968Calorimetry` are primary studies, but Fig. 5 compares literature results, with Brooks–Bingham represented by a smoothing of 210 measurements [34]. Takahashi [3] is a private communication of 4 Dec 1981 with 107 runs above 250 K. The verified 1989 Table 1 also has exactly 107 above 250 K (6/18/15/35/33 by series). This supports shared lineage without identifying individual preliminary runs. Count no additional observations from the replot or preliminary reports until matched. |
| 4–9; companion Part II | [Shukla–Plint (1980)](https://doi.org/10.1007/BF00517128) reanalyzes the Brooks–Bingham and Leadbetter \(C_p\) sets; [Shukla–Plint–Ditmars (1985), Part II](https://doi.org/10.1007/BF00508894) reuses Table AI for the \(C_{V_0}\) reduction and anharmonic models. Slater–Overton and the Harrison, Ashcroft and Dagens–Rasolt–Taylor pseudopotentials are methods or theory, not new measurements. |
| 10–13, 17 | `DitmarsDouglas1971Alumina` supplies the blank crosswalk above. Douglas–King, Ditmars (1976), and [Ginnings–Douglas–Ball (1950), RP2110](https://nvlpubs.nist.gov/nistpubs/jres/045/jresv45n1p23_A1b.pdf) are apparatus leads; RP2110 also has separate primary [Na](future-sources/Na.md) calorimetry. [Ditmars et al. (1982)](https://doi.org/10.6028/jres.087.012), with E. D. West omitted from the 1985 citation, supplies the SRM 720 comparison. |
| 14–16 | SRM 44f certificate (1973), [Furukawa (1974)](https://doi.org/10.6028/jres.078A.031) and [NBS SP 260-77](https://doi.org/10.6028/NBS.SP.260-77) provide specimen and fixed-point provenance. The quoted 933.45 K is not a new freezing-point observation in this experiment. |
| 18–25 | Chase communication (1981) and the 30 June 1979 JANAF Al table underlie the low-\(T\) evaluation, distinct from later JANAF editions. This reuses Giauque–Meads, Downie–Martin, Berg and low-\(T\) equations attributed to Phillips, Dixon et al. and [Hartmann–Culbert–Huebener](https://doi.org/10.1103/PhysRevB.1.1486). Check pure-Al and [Al–Ag](future-sources/Ag-Al.md) results separately in the last paper. Ref. 18 is also cited in §3.3 for silica; the actual recommended SiO₂ table is not identified by that private-communication entry. |
| 26–27 | Fig. 4 compares McDonald and Marchidan–Ciopec against Table AI. Use McDonald's original table with its own zero; the Marchidan–Ciopec original (*Rev. Roum. Chim.* **15**(7), 1005–1009) remains unavailable from the publisher archive. The replot cannot establish its reference zero. |
| 28–33, 35 | Umino, Seekamp, Avramescu, Pochapsky, Schmidt et al. and Maier–Anderson are primary leads; Fig. 5 does not add primary rows. Avramescu also covers [Cu](future-sources/Cu.md). Fig. 6 compares Hultgren et al. (1973) and JANAF evaluations; these inherit primary data and do not add observations. |

## Validation

Verified the 1985 Tables I, II and AI and the 1971 Table 1 against the
rendered pages. The transcriptions retain gross, reduced, smoothed and
residual columns. Checked all **728 JSON ordinates** against the
transcriptions (including branch/flag selections, run or table-row IDs,
temperature conversion for the 1971 blanks, and reference metadata).
One of the 14 new records loads by default, and all 14 load when disabled
records are included. `espei --check-datasets datasets` passed. The
direct FCC \(C_p\) pool still consists of 337 observations, including
229 below 298.15 K.
