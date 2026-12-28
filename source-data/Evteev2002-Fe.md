# Evteev, Kosilov & Levchenko (2002) — annealing instantly quenched Fe

[Structural Model for Vitrification of Pure Metals](https://doi.org/10.1134/1.1510067),
JETP Letters 76(2), 104–106, PDF 1–3, translated from pp. 115–117.
`Evteev2002Han41`, [Han](Han2015-Fe.md) [41]. English PDF SHA-256
`0e93ec6203eedc8d4ef100110752c99ebf6076d6be085d8d727d8e66b07e1b22`.
[Transcription](Evteev2002-Fe.csv) indexes all 18 files under
`datasets/1-unary/Fe/evaluated/`. All disabled: inputs, simulated
snapshots, linked structural reductions and extrapolation. Only Fe was
simulated. No optimization or experimental property selection.

## Two preparations, not a heating–cooling loop

Page 104, Eq. 1: identical printed Pak–Doyama coefficients and 3.44 Å
cutoff to [Evteev 2004](Evteev2004-Fe.md), including the small cutoff
residual. Same 100000-atom periodic size, random close packing, Maxwell
initial velocities and Verlet step (1.523 fs). Here the starting melt
is at 1823 K and **7030 kg/m³** [5], with 2000 constrained steps and
4000 at constant internal energy. Density is then raised to **7800 kg/m³**
before static minimization. That imposes a 9.87% volume reduction, not
a measured glass contraction. The assumed target comes from α-Fe with
an approximate 1% adjustment [7]. Compression path and work unavailable.

Heating at fixed volume: 20 K bath steps, 1000 constrained and 2000
adiabatic steps each. Thus 4.569 ps/cycle, 4.38×10¹² K/s, about 210 ps
to 920 K. This rate describes heating, not the instantaneous quench.
Bath setting Ti differs from instantaneous T. After each cycle they
minimize the configuration to 0 K. Fig. 1 reports these local minima,
not the thermal trajectory. In 2004 the melt starts at 2300 K already
at 7800 kg/m³ and cools in steps. The two histories share assumptions
and cannot be counted as independent model validations. Reuse of initial
coordinates or code is unknown.

## Static energy and pressure

Fig. 1 (p. 105), approximate except printed fractions at 0 and 920 K.
At the imposed density multiply the numerical P₀V in eV/atom by
13.4763 for GPa (55.845 g/mol Fe; see 2004 audit).

| Bath (K) | U₀ (eV/atom) | P₀V (eV/atom) | P₀ (GPa) | Centers (%) | Involved (%) |
|---:|---:|---:|---:|---:|---:|
|0|−1.382|0.256|3.46|4.593|40.276|
|920|−1.421|0.208|2.80|7.258|56.502|
|1300|−1.408|0.218|2.94|5.6|46.6|

Using 96.4853 kJ/mol per eV/atom, the minimized energy falls about
3.8 kJ/mol Fe on heating to 920 K, then rises about 1.3 kJ/mol by 1300 K.
At the same zero bath setting the 2004 stepped quench ends near −1.427
eV/atom and 8.033% centers, about 4.4 kJ/mol lower than the instantaneous
quench and 0.6 kJ/mol below the best sampled annealed configuration.
The offsets compare local minima, not crystallization heat, a measured
exotherm, Cp or a bulk excitation energy. No crystalline reference here.

The authors describe a common minimum around 920 K. The energy bottom
is broad (roughly 900–940 K); the lowest sampled pressure square is
near 820 K and the pressure scatters across this region. Keep the printed
interpretation distinct from readings. Increased displacement above 920 K
is qualitative. Neither 920 K nor the difference from the 2004 cooling
percolation interval (1180 ± 80 K) measures laboratory Tg or hysteresis.

## Connectivity and structural arrest

Pages 105–106: the (0,0,12) Voronoi cell identifies an icosahedral center.
Unique involved atoms per center fall from 8.77 to 7.78 as sharing grows.
The authors report no contacting percolation cluster in the initial frozen
melt. It forms during annealing and breaks down on further heating. Fig. 2a
shows similar center–center radial structure throughout (penetration,
face/edge sharing, then split edge/vertex sharing). The ordinate looks like
NII, caption and text use gII; retain the dimensionless band only.

Fig. 2b varies the maximum center separation **within each snapshot**.
At 920 K the reported contacting network has 2536 centers (34.9% of
7258), dimension 2.51. Near bond rupture it has 6594 (90.9%), dimension
2.992, involving 49.649% of all atoms. The latter is 87.9% of involved
atoms; 45.613% at 1 mm³ is an undocumented extrapolation. First cutoff
unspecified; dashed line near 5.45 Å, consistent within graphical precision
with 5.46 Å in 2004. Do not assign both counts to that line.

This is a useful test for a history-dependent model: allow initially
disordered material to lower its structural energy during heating before
disordering again. Compare equal-volume histories and hold the geometric
criterion fixed. Percolation is not necessary for an instantaneous frozen
configuration in these simulations. Neither study identifies the
thermodynamic population, a regular interaction or a relaxation law.

## Extraction and citation audit

Page 105 rendered with `pdftoppm -scale-to 1580` (1221×1580). Selected
visible marker centers, separated curve portions and combined Fig. 2a
band, not three independent RDF datasets. Top-left pixels u,v; JSON
calibration `[a,b,c,d]` gives x=(u−a)/b and y=(c−v)/d. Fig. 1 snaps
x to the nearest 20 K cycle (0–1200 K at u≈200–464). Triangles use
left axes, squares right. Allow several pixels, especially at the
initial frame; plotted counts are estimates. Printed values take priority.
Fig. 2b suffixes 1/2/3 mean 0/920/1300 K. LIQUID indexes the history,
101325 Pa and missing temperatures indexed at zero are placeholders;
the minimized states really are at 0 K.

Page 106 checked against Crossref. See [Fe leads](future-sources/Fe.md).

| Ref. | Source and disposition |
|---|---|
|1|Pak & Doyama (1969) B30, 111; Eng. agrees with Yamamoto, unlike 2004 [6] Sci.; original pending.|
|2|`Yamamoto1978Evteev9`, structural relaxation; also 2004 [9].|
|3|Belashchenko (1985) 60, 1076; 2004 [10], unresolved model comparison.|
|4|Evteev & Kosilov (1998) Rasplavy 1, 55; 2004 [11], check shared inputs.|
|5|Vertman & Samarin (1969), Properties of Iron Melts; trace liquid density parent.|
|6|`Verlet1967Evteev6`, integration method; also 2004 [14].|
|7|Smithells (1976/1980), no edition specified here; check against 2004 [8].|
|8|`Belashchenko1999Evteev15`, diffusion review; also 2004 [15].|
|9|`Finney1979Evteev9`, Voronoi method, distinct from earlier packing papers.|
