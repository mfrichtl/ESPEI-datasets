# Curie shifts and a competing thermocouple calibration

Inspected supplied scans; editions and DOIs checked against Crossref.
SHA-256:

- [Leger1972](https://doi.org/10.1103/PhysRevB.6.4250), pp. 4250–61 (PDF 1–12):
  `3e0c647dc8b287254e1015ba97896177040118147dc5191c909cd9c8f76f62f3`.
- [Getting1970](https://doi.org/10.1063/1.1658495), pp. 4552–62 (PDF 2–12):
  `6cfdd92e75c2005c3f6c124622672af090fba66bb0f4840d9a3e74e9c99da48e`.

All `evaluated/*-{Leger1972,Getting1970}*.json` held. No supported direct
likelihood for these pressure slopes, magnetic observables, hysteretic
arrests or instrument coefficients. No equilibrium reconstruction.
Atmosphere indexed at 101325 Pa; nominal zero applied pressure. Reported
± values have no stated confidence level. Multiply K/kbar by ten for K/GPa.

## Leger

Tables I–II and §III: spectroscopic Johnson-Matthey metals; 30 and 36 wt%
Ni commercial (<0.8 wt% impurities), others vacuum induction (<0.2 wt%).
Use printed bulk Ni weight percentages and normalize w/M for binary mole
fractions (masses in JSON). Zero bias, ~1 kHz permeability inflection or
midpoint, belt press, solid medium (BN above 1000 K). Compare shifts rather
than imposing absolute points. Fe: 1044 K and 0 ± 0.03 K/kbar uncorrected
to the α/γ intersection at 17.5 kbar. Fig. 4 uses Bi 25.4 and Ba 58.6
kbar, not the general Ba 55; nominal accuracy ~1% below 20 and ~3% above,
excluding scale variations. The quoted <0.5 °C shift accuracy above 20
kbar does not cover this Fe series. Table I previous authors not recounted.
Thermocouple alternatives +0.05 or −0.08 K/kbar for Fe are systematic
alternatives to the same raw slope. Discussion uses Hanneman except where
specified; §IV.A favors Getting's sign by comparison with an order −0.1
K/kbar Ehrenfest estimate [21,22], not an independent pressure observation.

Digitization: centers on supplied page renders normalized to width 1334 px,
origin upper left, linear interpolation. Fig. 4 `calibration` is
[x0,x1,Pmax_kbar,y0,y1,T0,T1], x0 at zero; inlet Δ°C = ΔK.
Keep three marks separate including near-overlaps. Main panel filled
upper/lower pairs only (tails down on cooling), excluding unpaired low-P
points, open literature marks and midpoint line tied to ambient Clapeyron
tangent. Fig. 5 x=183–639 → 0–100 kbar; y=1528–1167 → 0–40 K.
Fig. 11 x=731–1113 → 0–70 kbar; y=1474–1207 → 0–25 in plotted
10⁴ K² units. Graphical subsets only, roughly 1–3 px picking/scan
uncertainty, no deskew. Do not weight by stored digits. Figs. 6–10,12
are curves, summaries and electronic model comparisons; no additional
individual runs identified. Fig. 11 extrapolation and hypothetical single
state γ-Fe (+1.5 K/kbar assuming 1800 K) do not measure pure BCC.

## Getting

Table II correction columns stored as coefficient records (a1 in values;
full ordered vector in source). The Fe record indexes Leger's instrument,
not a property of Fe. Pt–Rh indexes the companion calibration only. Do
not add separate leg fits to these corrections. For both junction and seal
evaluate the polynomial relative to **20 °C**, then subtract voltages;
do not use the junction–seal difference as the polynomial argument.
For Chromel–Alumel divide by ~41 µV/K; uncertainty ±(20% of magnitude
+20 µV) applies to the correction inside the explored region, not to each
Fe slope. Table II ±6.9 µV describes surface fit scatter instead. Leger
does not give seal temperatures or wire pressure profiles. Contamination
above ~700 °C and nonhydrostatic loading can matter. Getting's own seal
relation is apparatus-specific. No correction applied to archived points.

Single-wire runs (Figs. 5–10; 115 paired Chromel–Alumel points, 273
Pt–Pt10Rh, different seal histories) underlie the surfaces, not additional
calibrations. Figures lack individual seal temperatures and complete run
mapping. Figs. 11–12 extrapolate above 35 kbar or 1000 °C; Fig. 13 is
ambient Pt reference response. No elemental Fe volume, elasticity or Cp.

## Citation audit

Leger [1–3] historical nulls; [4] Patrick1954; [5,6] Bloch and
Okamoto1967Ni; [7] McWhan1967 (rare-earth methodology); [8–10] earlier
reports likely overlapping; [11–13] Kaufman, Kennedy–Newton and
Claussen1960; [14] method; [15] ambient tangent citation appears malformed
(check Basinski edition). [16,17] conference calibrations, [18] Getting1970;
[19,20] abstracts only; [21] RidleyStuart1968, [22] Dench–Kubaschewski
(not Dench's calorimeter article); [23,24] Lang1968Ni and Hodges1966Ni;
[25] elastic input; [26–29] Invar theory and analogy including
Smith1971ZrZn2, private communications not separately verified; [30,31]
Weiss and unpublished Leger thesis. Getting [1] Bourassa1968; [2,10,11]
alternative calibration, [3–6] early measurements including Bundy1961;
[7–9] preliminary conference overlap with Leger [16–18]; [12–14] relative
or noise methods, [15] vessel. Unresolved secondary citations are leads,
not verified numerical inputs.
