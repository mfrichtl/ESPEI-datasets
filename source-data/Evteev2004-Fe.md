# Evteev, Kosilov & Levchenko (2004) — pure Fe at fixed volume

[Atomic mechanisms of pure iron vitrification](https://doi.org/10.1134/1.1809680),
JETP 99, 522–529 (PDF 1–8), `Evteev2004Han42`, [Han](Han2015-Fe.md) [42].
English snapshot SHA-256 `7ca26f09920b82f327b0c78eb3da0f4ee488643d99999fd9384132e4de900c1e`.
[Transcription](Evteev2004-Fe.csv) lists the exact `datasets/1-unary/Fe/evaluated/`
filenames. All 30 records disabled: one simulated history, model inputs,
dependent diagnostics and secondary comparisons. No experimental calorimetry,
equilibrium liquid density or ambient-pressure arrest point. No fitting.

## What was cooled

Pages 522–523: random dense packing, 100000 periodic atoms, Maxwell velocities,
Verlet step 1.523 fs. Density **imposed** at 7800 kg/m³ from α-Fe [8] with
about 1% allowance; equivalent cell edge 105.9 Å using 55.845 g/mol.
Equation 1, r in Å, energy in eV:

$$
\phi(r)=-0.188917(r-1.82709)^4+1.70192(r-2.50849)^2-0.198294 .
$$

At the stated cutoff 3.44 Å the printed polynomial gives about −0.000051 eV,
not exactly zero. [Yamamoto](Yamamoto1979-quench-Fe.md) model comparisons require
checking the last constant (−0.198284 in the periodic quench), cutoff and
implemented force. No explicit magnetic state or electronic thermal term.

At 2300 K: 3000 constrained steps then 3000 at constant internal energy.
Each subsequent 20 K bath decrement: 1000 constrained then 2000 adiabatic
steps. Thus 20 K per 4.569 ps = 4.38×10¹² K/s, about 525 ps for 115 cycles.
Fig. 1a,b average the last 1000 steps. The bath setting Ti differs from
system T. Fig. 1c,d and structural analysis use separate static minimization
to 0 K in local wells after each cycle. A minimized hot configuration is
not a sample slowly cooled to zero. Neither its pressure nor its energy
can be substituted for the dynamic value. The cited crystallizing run at
6.6×10¹¹ K/s (p. 528 [17,18]) is not a measured critical rate.

## Energy, pressure and structure on the same bath axis

Fig. 1, p. 524: divide PV per atom by the imposed atomic volume.
For a plotted number q in eV/atom, with molar mass in kg/mol,

$$
P\ [\mathrm{GPa}]=10^{-9}q\,96485.332\,7800/0.055845\simeq13.4763q .
$$

| Ti (K) | potential (eV/atom) | P (GPa) | minimized potential (eV/atom) | minimized P (GPa) |
|---:|---:|---:|---:|---:|
|2300|−0.98|8.4|−1.381|3.3|
|1180|−1.24|5.1|−1.409|2.9|
|600|−1.35|3.8|−1.426|2.7|
|0|−1.42|2.7|−1.427|2.7|

The minimized energy falls by about 4.4 kJ/mol Fe between endpoint
preparations, only about 0.1 kJ/mol below 600 K. This is **within** the
disordered trajectory. There is no matched BCC energy, unlike the separate
crystallizing comparison in [Xu](Xu2017-Fe.md). It cannot set the glass–BCC
offset or a bulk excitation gap. The printed minimized energy slope reaches
roughly 0.65 Boltzmann constants per atom near 1180 K. The corresponding
pressure-product slope is noisy. Both change as the dynamic slopes decrease
on cooling. These are path derivatives at fixed volume, excluding kinetic
energy in U; neither total Cv nor Cp. Numerical differentiation procedure
and actual T trace unavailable.

Pages 525–528: Fig. 2 identifies the icosahedron and dual dodecahedron.
The table's single zeros are shared across endpoints. Summing the listed
CN12 melt rows gives **8.931% vs printed 8.754%**; the other seven totals
close. Printed CN12–15 totals cover 71.826% and 80.768%. Fourteen types
exceed 1% at both endpoints. Isolated icosahedral, author-labeled hcp and
bcc polyhedra give −0.79, −0.69 and −0.73 eV/atom; sizes and boundaries
differ. As for Han, this ordering cannot establish bulk stability.

Fig. 3 and prose: centers rise from 4.315 to 8.033%, atoms involved from
about 38.813 to 59.024%. Their ratios (9.0 and 7.35 atoms per center)
measure overlapping coverage, not a change from 13 atoms in a motif.
The steepest changes occur near the minimized energy inflection. Fig. 4a
shows little change in center pair-function shape (penetration, face/edge
and split vertex contacts). Fig. 4b instead varies the linking distance;
the steep rise moves across the 5.46 Å criterion. Fig. 5 fixes that
criterion: the largest component fluctuates strongly below 1460 K and
grows by merging clusters near 1180 K. Fig. 6 projects the same component
at 1460/1300/1260/1200/1180/0 K; projections cannot recover 3D connectivity.
At zero, 7559 centers comprise **94.1% of centers** and involve 54.485%
of all atoms (92.3% of involved atoms). Reported dimension 2.99; 52.5%
at 1 mm³ is an extrapolation without reproducible scaling details.

The authors' 1180 ± 80 K is a finite-cell percolation interval, not a
statistical error or an equilibrium transition. Reduced displacement is
reported qualitatively. No mobility curve, hold series, reheating path or
replicate scatter establishes a relaxation time. For an internal-coordinate
description, test whether energy and connectivity follow the same relation
across preparation rates at matched volume. A sharp connectivity change can
accompany continuous local populations. Neither the center fraction nor
network coverage directly measures the thermodynamic excited fraction.

## Extraction and bibliography

Selected symbol centers and separable curve samples on `pdftoppm -scale-to
1300 -png` pages; top-left pixels u,v. JSON calibration `[a,b,c,d]` means
x=(u−a)/b, y=(c−v)/d. Fig. 1 upper traces in each panel use nominal
20 K grid positions including the dashed 1180 K marker; slopes use graphical
abscissae. Allow several pixels for scatter/overlap; tick and symbol size
limit endpoint agreement. Fig. 4a samples only the combined envelope, not
six resolved traces. Fig. 4b suffixes 1–6 use caption order, distinct
from Fig. 5 numbers. Counts from plots are approximate. Use printed values
before plots. T=0 is physical for minimized structures; absent T and
101325 Pa indices are placeholders. LIQUID is a history index only.

[All 18 citations](Evteev2004-references.csv) checked against p. 529 and
Crossref metadata. [1–5] structural guides; [6] journal abbreviation
conflicts with Yamamoto; [7] [earlier heating study](Evteev2002-Fe.md)
shares the model but starts from a different preparation; [8] density source;
[9–13] potential applications,
including Fe–B/C/P [13] (Levtchenko spelling in metadata). [14] Verlet
algorithm, [15] diffusion review (Russian edition), [16] transition analogy,
[17–18] possible shared crystallization evidence. Blank keys are unresolved
or method/edition leads; DOI leads alone do not verify editions. See
[Fe follow-up](future-sources/Fe.md).
