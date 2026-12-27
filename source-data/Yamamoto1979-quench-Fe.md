# Yamamoto, Mihara, Taira & Doyama (1979) — periodic Fe quench

[Physics Letters A 70, 41–43](https://doi.org/10.1016/0375-9601(79)90321-9),
5 February, `Yamamoto1979GlassFe`. PDF page + 40 = print. Supplied
SHA-256 `2b342fa1ed60820c987a3fcc4e4882304b1bb7ced3cfd497240f13a3b9b1a70b`.
Print and Crossref checked. Distinct from the [J. Phys. F packing
paper](Yamamoto1979-Fe.md). No optimization. [CSV](Yamamoto1979-quench-Fe.csv)
joins basename and one-based entry to 14 disabled files in
`datasets/1-unary/Fe/evaluated/*Yamamoto1979Q*.json`: 13 printed
entries and 387 graphical samples. The calculations are not measured
equilibria. The [MP 2026.09.28 inventory](MaterialsProject.md) has
crystalline Fe (mp-13 BCC, mp-150 FCC, mp-136 HCP; missing BCC phonons
and failed FCC elasticity), no equivalent liquid or glass. Neither
the crystalline references nor [COST 507](COST507-1998.md) supply the
missing quench histories.

## Which density?

686 atoms, cubic periodic cell, specified volume and temperature,
liquid prepared at **1833 K** (the authors' melting designation, not
a melting measurement), 1 fs step. P. 42 prints **0.756** atoms/Å³
in prose, but Table 1 gives **0.0756** twice, the Fig. 2 caption
starts there and p. 43 repeats that sequence for both initial states.
The latter also matches the [other 1979 paper](Yamamoto1979-Fe.md).
Treat the prose and the similar [1980](Yamamoto1980-Fe.md) value as
likely decimal errors, retaining both. The 1980 trajectory cannot
be identified from size, potential and preparation temperature alone.

For n in atoms/Å³ and conventional M = 55.845 g/mol Fe, mass density
in g/cm³, cubic edge in Å and fractional change of volume from a are

$$
\rho=\frac{10^{24}Mn}{N_A},\qquad L=(686/n)^{1/3},\qquad
\frac{V-V_a}{V_a}=\frac{n_a}{n}-1.
$$

| Stage in both figures | Imposed n | ρ | L | ΔV/Va |
|---|---:|---:|---:|---:|
|a liquid|0.0756|7.011|20.858|0|
|b “supercooled”|0.0787|7.298|20.580|−3.94%|
|c “supercooled”|0.0817|7.576|20.325|−7.47%|
|d “amorphous”|0.0848|7.864|20.074|−10.85%|

The final value was chosen to match α-Fe. For scale, 686 = 2 × 7³;
a BCC cell at that density would have edge 2.868 Å. This is a geometric
check, not evidence that the structure crystallized. The contraction is
imposed, not measured thermal expansion, fusion volume or glass density.
Even the proximity of c to a proposed 7.6 g/cm³ glass is incidental.

Two frozen liquid arrangements were densified and energy-relaxed.
Every 25 steps velocities were renormalized to remove most kinetic
energy. No equilibration holds, time–temperature path, pressures or
removal fraction are given. The order-of-magnitude quench rate on p. 41
describes ordinary MD limitations, not a rate for this procedure.
The authors explicitly exclude an isobaric glass-transition interpretation.

## Structure, overlap and graphical checks

Use the α-Fe Pak–Doyama parameters already archived in the four
`FE-PAIR_POTENTIAL_*-BCC_A2-Yamamoto1980-eq1-potential.json` files.
P. 42 matches term by term (r in Å, energy in eV per pair):

$$
\phi(r)=-0.188917(r-1.82709)^4+1.70192(r-2.50849)^2-0.198284,
\qquad 0\le r\le3.44 .
$$

Table 1 ratios, in order of increasing radius, and number densities:

| Row | Second / first | Third / first | n | Archive |
|---|---|---:|---:|---|
|Liquid simulation|1.83|2.66|0.0756|`Yamamoto1979-table1-liquid`, path a|
|Liquid [11]|1.85|2.73|0.0756|`Yamamoto1979-table1-WasedaOhtani1974`, input `Yamamoto1979-sec2-liquid`|
|**Fig. 2d only**|1.65, 1.90|2.49|0.0848|`Yamamoto1979Q-table1-fig2d`, path d|
|Film [13]|1.67, 1.96|2.51|unreported|`Yamamoto1979-table1-Ichikawa1973`|

Ratios refer to `FE-PAIR_PEAK_RATIO-LIQUID-*` records. The new d
ratios differ from the film by −0.02, −0.06 and −0.02. Do not assign
them to Fig. 3d. Fig. 4 repeats the [1978](Yamamoto1978-Fe.md)
relaxed dense random packing and film comparison (`FE-PAIR_DISTRIBUTION-LIQUID-Yamamoto1978-fig2b-{PakDoyama,Ichikawa1973}.json`).
Its 900-atom free cluster is not a third periodic history. Fig. 1's
dashed liquid trace credits [12], not Table 1's [11]; check overlap
with both the 1979 Fig. 1d and 1980 Fig. 2 replots. Count no plot
or ratio as an additional independent experiment.

Render using `pdftoppm -scale-to-x 1289 -scale-to-y 1598 -png`.
From upper-left pixel (x,y), JSON calibration is x origin, pixels
per Å, local zero line and pixels per unit PDF. Subtract origin from
x and y from zero line, divide by corresponding scales. Approximate
line centers for Fig. 1 and the first shells; sparse dashed segments
only. For Figs. 2–3 sample every fourth column from 116 through 260
pixels beyond origin, taking the rounded median of pixels darker than
140/255 from 86 to 4 pixels above local baseline; skip empty or
multi-trace spans ≥16 pixels. Omit obscured Fig. 3c apex. Allow several
pixels and additional sampling error. The stacked tails do not uniformly
approach one; avoid absolute coordination integrals or cross-row height
calibration.

At d the selected second-shell lobes and intervening minimum are about
**1.39 / 1.25 / 1.41** in Fig. 2 versus **1.02 / 0.68 / 1.28**
in Fig. 3. The first contrast between lobes is within readout ambiguity;
the second clearly favors the outer lobe. The authors note reversed
subpeak ordering relative to experiment and suggest insufficient
equilibration. These two starts demonstrate dependence on starting
configuration under this algorithm, not two equilibrium populations.

## How to improve the fit

1. Trace [11] density and [12] liquid diffraction calibration separately,
   then compare both liquid and frozen predictions with independent
   density and film/powder diffraction at matched preparation. Do not
   optimize a volume parameter against prescribed simulation cells.
2. Test the predicted subpeak ordering at fixed density across several
   starts, with and without equilibration, before attributing a mismatch
   to the pair potential. Check whether the film and held powder results
   agree. Distinct histories need not imply distinct equilibrium phases.
3. For Fe arrest or crystallization energy require actual thermal histories
   and corresponding heat or enthalpy measurements. No Tg, relaxation
   time, Cp, phonon spectrum or formation energy is supplied here.

## References (p. 43)

All 13 printed numbers match publisher slots. [1] `Bernal1960YamamotoQuench1`
is not Bernal & Mason; [2] `Bennett1972GlassFe`, [3] `Finney1977Yamamoto12`
are packing guides. [4] `Yamamoto1978Yamamoto34` is the [reviewed
cluster](Yamamoto1978-Fe.md). [5] `Boudreaux1977YamamotoQuench5`
is the [Pd–Si](future-sources/Pd-Si.md) lead, not p. 152 (Crossref
spells “Structrue”). [6] `Rahman1976Yamamoto26`, [7]
`Kristensen1976Yamamoto22`, [8] `Woodcock1976Yamamoto32` are simulation
comparators; [8] covers ionic systems and silica despite the grouped
Lennard-Jones description. [9] Pak & Doyama, J. Fac. Eng. Univ. Tokyo
B30 (1969) 111 remains unresolved. [10] `Woodcock1971Yamamoto31`
is the thermostat method. [11] `Waseda1974Yamamoto28`, [12]
`Waseda1975Yamamoto29` and [13] `Ichikawa1973Films` are the parent
checks on the [Fe checklist](future-sources/Fe.md).
