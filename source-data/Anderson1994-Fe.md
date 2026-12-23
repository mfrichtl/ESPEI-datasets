# Anderson & Ahrens (1994) — liquid Fe, source comparison

[JGR Solid Earth 99(B3), 4273–4284](https://doi.org/10.1029/93JB03158),
10 March 1994, `AndersonAhrens1994Fe`. Crossref metadata checked against
the [Caltech scan](https://web.gps.caltech.edu/~asimow/TJA_LindhurstLabWebsite/ListPublications/Papers_pdf/Seismo_1678.pdf),
12 pages, SHA-256 `d6e8bd6fd1d3e56d6e6353814215db00fbb9cd63eec8be06c35414d4d7211c7b`.
Printed page = PDF page + 4272. This is a secondary assessment of **pure Fe**.
Earth models, light-element discussion and compound citations do not
supply composition-resolved measurements of another system.

All `datasets/1-unary/Fe/evaluated/FE-*-LIQUID-Anderson1994*.json`
and the two `Hixson1990-{Drotning,Kurz-Lux}` records are disabled.
The observations are replots, the reductions share inputs, and the
shock and EOS records are archival, not equilibrium fitting targets.
No fitting, optimization, selection changes or pressure conversion.

## Recoverable markers

[Raw crop coordinates](Anderson1994-figures.csv) are x right, y down from
the upper left. Render with `pdftoppm -png -f N -l N -singlefile -scale-to S
-x X -y Y -W W -H H`. Linear interpolation on each axis using the JSON
`calibration` arrays `[x0,x1,X0,X1,y0,y1,Y0,Y1]`. Pick visually resolved
centers, including exposed ends of vertical stacks, excluding merged interiors,
fit lines and legend symbols. Allow roughly 2–3 pixels for scan, tilt and
centering; this is not experimental error. Retain visible bar endpoints
without assigning a statistical meaning. Round T, speed and density to
nearest K, m/s and kg/m³; shock readouts to 10 K and 1 GPa.

| Figure | N, S, X, Y, W, H | Interpretation |
|---|---|---|
| 1 | 2, 4400, 220, 170, 1700, 1300 | 11 resolved density readouts, 1822–2311 K. Lucas (1972) and Drotning (1981) use indistinguishable markers. **No individual attribution**, no count of hidden points. Two circles near 1922 K. Mg/m³ × 1000. |
| 2 | 2, 4400, 1060, 2030, 900, 730 | Three Tsu et al. (1985) circles and two Kurz & Lux (1969) squares. Omit merged cluster near 1860 K; rightmost square lacks a resolved bar. Both axes × 1000. |
| 7 | 7, 3610, 195, 150, 705, 480 | Three Yoo et al. (1993) shock squares; not the calculated line. |
| Hixson 3, 5 | 3, 1752, 55, 165, 1170, 425 | Crop the 1350×1752 page described in the [Hixson audit](Hixson1990.md). Five dash centers on Drotning's derived expansion curve (0.01 ppm/K storage), three Kurz & Lux squares, not Hixson circles. |

The retained Hixson page render SHA-256 is
`3206010d71972fe2cbeeeb0131e7d9d3eb4c315081ef051ee95ac53621c44594`.
Hixson prints “Kurtz” in Fig. 5. The square speeds 3872, 3900, 3930 m/s
are indexed by density only. The first two are within 2 m/s of the two
resolved Anderson squares (3871 and 3902); this does not establish shot
identity. No assigned temperature, pressure or new acoustic weight.
The [Beutl](Beutl1994-Fe.md) triangles include an energy-axis conversion
with Beutl Cp. Their primary scan was not recovered for this pass; use
the archived Beutl Table II rows, not inferred Drotning observations.

## Comparison on the published axes

`REFERENCE_REGRESSION`, `SOUND_SPEED`, `MASS_DENSITY` and
`VOLUMETRIC_EXPANSIVITY` give the 1-bar fits (pp. 4273–74). For T in K,
specific volume v in m³/kg, density ρ in kg/m³, volumetric α in K⁻¹,
sound u in m/s and molar volume in m³/mol Fe:

$$
v=1.4247\,10^{-4}+1.3105\,10^{-8}(T-1811),\quad
\rho=1/v,\quad V_m=0.055845/\rho
$$

$$
\alpha=1.3105\,10^{-8}\rho,\quad
d\rho/dT=-1.3105\,10^{-8}\rho^2,\quad
u=3954-0.54(T-1811)
$$

At 1811 K these reproduce 7019 kg/m³, −0.646 kg/(m³ K), 92.0 ppm/K
and 3954 m/s. The fit intercept is not a measured sound shot. Eq. 5
and Eq. 11 give 109.74 GPa and 1.723 using the adopted Desai Cp
835 ±54 J/(kg K). Compare Hixson's 815.4 and Beutl's 825 ±7% from
`PULSE_REGRESSION-LIQUID-Hixson1990` and `CP_INTERVAL-LIQUID-Beutl1994`;
the latter two are interval reductions. No common isobar implied.

$$
K_S=\rho u^2,\qquad \gamma=\alpha u^2/C_p
$$

The following are **source minus Eq. 1**, restricted to the common
temperature window of the resolved Fig. 1 subset. Inputs:
`FE-MASS_DENSITY-LIQUID-{Hixson1990,Beutl1994}.json`.

| Source | K | Reported kg/m³ | Eq. 1 kg/m³ | Difference |
|---|---:|---:|---:|---:|
| Hixson Table I, 200 MPa | 2125 | 6850 | 6822.0 | +0.41% |
| Hixson Table I, 200 MPa | 2250 | 6750 | 6746.6 | +0.05% |
| Beutl Table II, unspecified pressure | 2044 | 6817 | 6871.7 | −0.80% |

Hixson's global density derivative is close to the **local** Eq. 1
melting derivative. Beutl's linked Eqs. 1–2 imply −0.82268 kg/(m³ K),
27% steeper in magnitude there. These are descriptive differences, not
independent scores. Use only the intersection of Beutl's open ranges;
the tabulated 2.25 MJ/kg row lies outside Eq. 2. H is MJ/kg, unrelated
zeros. The 2000 bar resistivity condition does not label Beutl density.

$$
\rho_H=8171-0.64985T,\quad 2125\le T\le3950
$$

$$
H_B=-0.18626+0.00082516T,\quad \rho_B=8312-997H_B,\quad
1808<T<5000,\quad 1.3<H_B<2.2
$$

Hixson Fig. 3's **Drotning-only calculated** curve falls from 91.47
to 88.31 ppm/K as density rises from 6771 to 7016 kg/m³. Its product
ρα is approximately 0.619 kg/(m³ K). The combined Anderson curve
instead rises from 88.73 to 91.94 ppm/K on the same density interval:
linear specific volume and linear density are not interchangeable.
These reductions share Drotning; neither reconstructs his raw table.

`PULSE_REANALYSIS` and Table 3 reuse Hixson, including the extrapolated
6994 kg/m³ at 1811 K. In SI, Hixson's fitted speed and density slope
recover Anderson Eq. 12 to within 3×10⁻⁷ in γ at all three densities
(5500, 6000, 6500 kg/m³), yielding 1.344, 1.547, 1.751. Use the
unrounded enthalpy slope 815.37 J/(kg K). Do not transfer temperature
by row order or use the extrapolation as a melting observation.

$$
\gamma_H=\frac{0.64985(0.7326\rho-983.4)^2}{815.37\rho}
\simeq\frac{(0.5905728\rho-792.7509)^2}{815.37\rho}
$$

## Other evidence and conflicts

- [Table 1](Anderson1994-table1.csv), p. 4275: 12 compiled principal
  Hugoniot states. Us and up are shock and particle speed, not bulk
  sound. Rankine–Hugoniot replay from the printed speeds is within
  0.55 GPa and 9 kg/m³. Preserve the printed states and uncertainties.
- [Table 2](Anderson1994-table2.csv), p. 4275: three reevaluations
  paired with Brown & McQueen's parenthesized values. The first original
  speed prints **920 ±70 m/s**; do not supply a missing digit. The
  column printed ρ₀ is retained as the tabulated density, not the
  1-bar reference. [Table 3](Anderson1994-table3.csv), p. 4276, repeats
  the three γ values with different pressures. Keep both versions.
  CSV `d` columns are printed ± values; blank is unspecified. P in
  JSON conditions is Pa; zero T is an index, except the Table 3
  reference state is explicitly identified as 1811 K in metadata.
- [Table 4](Anderson1994-table4.csv), p. 4277: 12 trial forms. Row 10
  prints an identical coefficient twice. Row 4 scales both numbers
  by 10⁻⁵. Keep distinct from the iterated Appendix C coefficients.
  Figs. 3–6 reuse the tables or show calculations. Figs. 8–9 porous
  Hugoniots remain for primary review; Fig. 10 and B1 Earth comparisons
  and isentropes are not additional laboratory states.
- `EOS_PARAMETERS`, `CV_MODEL` and `TRANSITION_INTERNAL_ENERGY` preserve
  Appendix C, p. 4283. Keep the unusually large printed K″ uncertainty.
  E₀ is liquid Fe at 1811 K and 1 bar. The transition from α Fe at
  298 K includes heating and transformations, not just fusion.
  Eq. 4 prints a **plus** pressure term; the authors neglect it.
  Do not apply that sign as a general internal-energy conversion.
  The model Cv is not a measured Cp. No EOS implementation inferred.
- Referrals on pp. 4283–84 are tracked in the [Fe checklist](future-sources/Fe.md).
  `Desai1986`, `Hixson1990FeNi` and `Beutl1994Fe` are existing records;
  Beutl is an external comparison. Materials Project 2026.09.28
  mp-13 elasticity, missing BCC phonons and failed FCC elasticity do
  not supply liquid data. COST 507 July 1998 and the separate frozen
  January 1999 release do not substitute for the original measurements.

## How to improve the fit

1. Recover Kurz & Lux and Tsu first. Verify the 1-bar sound scale
   against the separate 200 MPa Hixson shots at matched density and
   temperature before using near-melting compressibility.
2. Resolve the Drotning and Lucas assignments and original functional
   forms. Check local density slopes against the held Beutl increments
   with verified pressure, rather than fitting the replot a second time.
