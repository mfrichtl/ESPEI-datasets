# Hixson, Winkler & Hodgdon (1990): pressurized liquid Fe and Ni

[Physical Review B 42, 6485–6491](https://doi.org/10.1103/PhysRevB.42.6485),
issue 10, 1 October 1990, `Hixson1990FeNi`. Crossref title and pagination
checked. Inspected supplied PDF pages 1–7, SHA-256
`a3028bf82cd7b9ded6b91da236a8ffa899e26c5f6407d2f620167f59bdb74a33`.
The `datasets/1-unary/{Fe,Ni}/evaluated/*-LIQUID-Hixson1990.json`
records are disabled: custom mass-basis and density-indexed properties,
shared calibration and reductions, no validated atmospheric conversion.

## Thermal and electrical series

Section II (6485): 99.99% polished 0.75 mm wires, approximately 25 mm long,
argon 2 kbar (200 MPa). Integrate current times voltage from pulse start,
not an identified thermochemical reference. No absolute HM or assumed
298 K anchor. The 700 nm channel cannot see melting. Temperatures (±5%)
use an extrapolated Vollmer enthalpy tie at 2300 K. That is a calibration
dependency even if different specimens were used. No tie enthalpy or
propagation law is printed. H uncertainty ±2% and resistivity ±4% are
given in the Fe discussion, not independent point errors or Cp weights.

[Tables I and II](Hixson1990-tables.csv), pp. 6486, 6488 (PDF 2,4):
16 Fe and 18 Ni rows at uniform H intervals; not necessarily distinct
shots. Preserve repeated values, Ni 4258 K despite abstract 4250, and
four empty terminal Ni resistivities. Figs. 1,2,4,9,10 duplicate the tables.
Density and V/V0 share streak imaging (nominal reference densities
7860/8900 kg/m³); resistivity uses the measured area. Use one reduction
per observable. [Savvatimskiy Fig. 1](Savvatimskiy2018-Fe.md) squares
are a replot of the Fe experiment.

`PULSE_REGRESSION` preserves printed slope and intercept pairs in equation
order, plus reported Cp. Fe Eqs. 1–5: 2125–3950 K, 1.5–3.0 MJ/kg;
Eq. 4 prints MJ/kg K on H despite Fig. 4. Ni Eqs. 6–10: 1906–4258 K,
1.2–2.9 MJ/kg, resistivity only to 2.5; sound fit 7000–7600 kg/m³.
Ordinary linear regression of H on tabulated T as a transcription check
gives 815.368 and 722.999 J/(kg K), consistent with reported 815.4 and
723. At 55.845 g/mol the Fe result is 45.536 J/(mol K). No extra Cp
points. P. 6486 quotes Vollmer as 824.1 J/(kg K) (46.02 J/(mol K)),
versus 42.0 in `FE-CPM-LIQUID-Vollmer1966-table-2.json`; p. 6488
quotes 743 for Ni versus 39.0 J/(mol K) in the Ni counterpart.
Do not infer which value entered the tie. Eq. 4's **negative** intercept
would give negative Fe resistivity; Table I refits to approximately
22.856 H + 117.049. Do not repair it. Ni Eq. 9 also differs from a
refit of the rounded table. No independent measurements from these lines.

## Sound, expansion and elasticity

[Figs. 5 and 11](Hixson1990-sound.csv), pp. 6487 and 6489 (PDF 3,5):
separate laser transit experiments, ±5% speed. Pressure is nominal series
pressure only. Never assign a temperature by row alignment. Render with
`pdftoppm -scale-to-x 1350 -scale-to-y 1752 -png`, upper left pixel origin.
Read circle centers (dark 5×5 neighborhoods, visually separate touching
Ni doublet); retain all nine Ni and eight Fe circles, omit square
comparators. Allow ~2 px. Interpolate linearly and round to kg/m³ and m/s:

| Figure | x pixels | density | y pixels | speed |
|---|---|---|---|---|
|5|746–1199|5400–7100|166–525.5|4000–2800|
|11|172–625|7000–7900|1160–1518|4100–3400|

Ni Eq. 10 intercept −2.1265 is consistent with scaled axes, not an
SI intercept. For Fe only, reconstruct adiabatic modulus and its inverse
from rounded circles as described on p. 6487. These share the sound data.

Figs. 3,6 (PDF 3), 7,8 (PDF 4) are **dependent calculations**.
Sample solid curve centers at the stored pixel columns; avoid dashed
Drotning series, arrows and intersections. Each `calibration` is
[x left, x right, density left, density right, y top, y bottom, value top,
value bottom], linear. T fields for these and sound are only ordinals.
Volumetric expansion comes from the density derivative (±10% or more);
Grüneisen parameter from expansion times speed squared divided by mass
Cp (±20% or more). In Fig. 7 use the rising curve with the left 500–625
scale for Cv (~±20%) and the falling curve with right 1.3–1.7 for Cp/Cv,
**opposite the printed axis titles**, consistent with the ratio and
curve annotations. Printed Cv equation lacks the speed-squared factor
needed for dimensional consistency. Hold both readings. Fig. 8 rising
isothermal modulus uses left kbar; falling compressibility retains raw
right ticks, decimal placement unclear. Do not apply a guessed scale.
Eqs. 11–16 and Figs. 12–13 model current diffusion, not liquid property
observations. The ~11 μs uniformity estimate depends on geometry, ramp
and magnetic assumption; Eqs. 15–16 have suspect printed powers/units.

## References and scope

Numbers follow printed pages 6490–91, not Crossref list indices. [1]
`Gathers1976Pulse` (Brier initials differ), [2] Cezairliyan apparatus,
[3] `Seydel1977Resistivity`, [4,5,8] Hixson apparatus and methods,
[6,7] `Hixson1990W`, `Hixson1990Nb`; [9] `VollmerKohlhaasBraun1966`;
[10–12] Pottlacher, Treverton–Margrave and Drotning comparisons; [13]
private communication unavailable; [14] Kurz (text Kurtz) and Lux;
[15] `Birch1968Volume`; [16,17] Margrave and Keita; [18] Hodgson on
Pb; [19] finite-element methods; [20,21] handbook inputs, verify
volume attribution before use. Leads in [Fe](future-sources/Fe.md),
[Ni](future-sources/Ni.md), [Co](future-sources/Co.md), [Pb](future-sources/Pb.md),
[Nb](future-sources/Nb.md), [W](future-sources/W.md). No new measured
properties of other elements. No static MP structure or COST 507 unary
description substitutes for a 2-kbar liquid measurement.
