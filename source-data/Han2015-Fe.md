# Han et al. (2015) — pure Fe cooling and finite cluster pathways

[ChemPhysChem 16, 3916–3927](https://doi.org/10.1002/cphc.201500699),
`Han2015Mo37`, final article 18 November. PDF pp. 1–12, SHA-256
`ca0c979d32a6f58516e3bf89400684e9993d77230e580d75c2f0b355eb97e80d`.
[Transcription](Han2015-Fe.csv) indexes 134 disabled datasets by basename
and one-based row in `datasets/1-unary/<element>/evaluated/`. 2,030
entries including 1,887 graphical readings and classifications. No fit.

## Cooling history and volume (pp. 3917–19, 3925–26)

Periodic 5,324-atom Fe cell, LAMMPS NPT, Nosé–Hoover chains, 1 fs step,
0.5 ns relaxation at 2500 K, then continuous cooling to 298 K. Eleven
configurations nearest a target temperature are samples, not independent
quenches. Mendelev [51] is the same citation as [Mo](Mo2017-Fe.md)
[33]; pressure setpoint, actual potential file/variant, spin treatment
beyond effective EAM and independent run scatter are unavailable.

|Fig. 1|Rate (K/s)|Ramp duration (ns)|Volume criterion (K)|First sampled T (K)|Density (g/cm³)|
|---|---:|---:|---|---:|---:|
|a|3.67×10¹³|0.06|glass intersection 1100|320|7.72|
|b|7.34×10¹²|0.30|glass intersection 1055|320|7.72|
|c|3.67×10¹²|0.60|crystallization jump 982|365|7.90|
|d|7.34×10¹¹|3|crystallization jump 1060|320|7.91|
|e|3.67×10¹¹|6|crystallization jump 1112|320|7.94|
|f|7.34×10¹⁰|30|crystallization jump 1130|320|7.92|

For plotted cell volume V in Å³, using 55.845 g/mol as conversion
convention and Avogadro's constant in mol⁻¹:

$$
\rho=\frac{5324(55.845)}{N_A\,10^{-24}V}.
$$

The first two volumes (~63,982 and 63,938 Å³) differ by only one
vertical pixel. They suggest ~2.6% more volume than the slowest BCC
quench at matched temperature. Use ~7.72 as a **simulation sensitivity**
near the upper end of the 7.6–7.7 investigation, not a measured ambient
density or equilibrium excitation volume. The authors report ~7.90 for
final BCC at 298 K vs 7.874 quoted from CRC [43]. Do not substitute
the first graphical points for the stated endpoint. No intrinsic thermal
expansivity or compressibility follows from a single cooling path.

The explicit pairs in §2.1, methods and plot labels resolve the truncated
Fig. 1a exponent, malformed §2.3 rate and strict inequalities at the
boundary. Faster cooling **raises** the two glass intersections and
**lowers** crystallization onset in the four crystallizing runs, opposite
the trend sentence. [Xu](Xu2017-Fe.md) classifies 3.67×10¹² K/s as
above its glass threshold, whereas Han crystallizes there. Compare
cell size, thermostat, potential, endpoint/hold and stochastic sampling
before transferring rates. Neither provides a universal critical rate.

The ~1200 K caging scale is a flattening of displacement accumulated
from 2500 K, above both types of volume event. Even a near plateau does
not exclude local rearrangements. The low-temperature MSD readings in
a and f differ by ~490-fold while ramp durations differ by 500-fold.
They are neither isothermal diffusion coefficients nor absolute structural
relaxation times. Keep these three temperatures separate from magnetic
ordering and the equilibrium liquid Cp maximum.

## Local order and magnetism (pp. 3919–23)

Figs. 2–4 show local rearrangement and replacement of isolated ⟨0608⟩
centers before sustained collective growth. Fig. 3c samples a narrow
interval (~2.45 ps for 9 K at this rate); the stated ~1 ps fluctuation
period has very few cycles here. Selected Voronoi fractions are not
exhaustive. Fig. 3d groups unstable sites by coordination and is not
additive to c. Coordination is the sum of face counts: ⟨0526⟩ has 13,
not 14 despite the grouping on p. 3922. Fig. 9 marks Fe BCC13 and BCC14
red despite the statement that BCC-like clusters below 14 are unstable.
Preserve both. Fig. 6 and Scheme 1 illustrate rearrangements, not rates.

Table 1 includes 13 cluster records and 19 transformations. A central
atom plus 14 neighbors is Fe15. At that fixed size the isolated
⟨0,0,12,2⟩ cluster binds at −3.981 vs −3.905 eV/atom for ⟨0608⟩:
the former is lower by 0.076 eV/atom (~7.33 kJ/mol atoms). **Neither
is a bulk solid.** Do not reverse this sign to create a glass–BCC
energy difference or compare directly with Xu's periodic cell excess.
DMol³, unrestricted GGA-PW91 as described, DNP/DSPP, no imposed
symmetry. “Quaternary” multiplicity wording, binding reference, spin
starts, mode handling and zero-point treatment are insufficient to
reproduce the calculations ([61] actually describes correlation of the
electron gas). No matched bulk magnetic-state reference.

Table 1 mean moments span 0.970–2.871 μB/atom. Even two ⟨0363⟩
configurations have distinct symmetries, energies and moments; isolated
Fe13 icosahedron 2.394 vs 2.77 quoted from [47]. These are not direct
Xiong β estimates. Fig. 5 compares MD **central** energy at 300 K with
DFT **whole-cluster average**; the icosahedron and ⟨0364⟩ reverse order.
The ⟨0363⟩ x coordinate reads ~−3.745, not the lower −3.753 of the
two variants despite the stated most-stable selection. Bar meaning unknown.

## Path and reference checks (pp. 3923–26)

Fig. 7a–d show relative energies per atom along normalized paths, not
elapsed time. The same nominal initial ⟨0284⟩ reads ~0.019 and ~0.025
eV/atom in a and b; do not transfer a common zero or force agreement
with Table 1. Some suffixes and maxima are obscured or unspecified.
An energy per atom is not the activation energy for the entire event.

For initial cluster A, distorted D=⟨0446⟩ and B=⟨0608⟩, Eq. 2 uses
initial minus final, opposite to the forward reaction change. Fig. 7e,f
use vibrational/Hessian thermochemistry and label kcal/mol without
clearly specifying mol atoms or clusters. The reference identity is

$$
\Delta G_{A,B}(T)=G_A(T)-G_B(T)
=\Delta G_{A,D}(T)+\Delta G_{D,B}(T).
$$

At 1000 K the e values for ⟨0284⟩, ⟨0,1,10,3⟩ and ⟨0,0,12,2⟩
are −16.29, −17.93, −12.30; adding +12.94 gives the f values
−3.37, −5.00, +0.60 within graphical resolution. Maximum absolute
closure error ~0.112 across 93 common comparisons (250–1000 K, nearest
25 K grid). The last motif changes sign around 725–750 K, consistent
with temperature-dependent relative stabilization, not a bulk transition
or a calibrated vibrational gap. These are dependent differences.

Fig. 8a ⟨0608⟩ drops from ~−3.86 to −3.99 eV/atom over 1003→985 K
as nuclei grow, approaching the low ⟨0,0,12,2⟩ trace. Fig. 8b instead
plots **total eV**, with unoptimized MD endpoints. Approximate sampled
extrema relative to the supercooled start:

|Atoms|Maximum (eV)|Final (eV)|Maximum minus final (eV)|Final per atom (eV)|
|---:|---:|---:|---:|---:|
|38|4.3|−2.3|6.7|−0.062|
|77|10.5|−7.9|18.3|−0.102|
|109|14.8|−8.9|23.6|−0.081|
|144|16.3|−9.7|26.0|−0.068|

The reverse energy rise grows in total but stabilization per atom is
not monotonic. Neither the NEB extrema nor the volume intersections
identify a bulk relaxation law. For a one-coordinate glass model,
retain structural history separately from nucleation; topology alone
does not identify population weights or a regular interaction.

## Extraction and scope

Render individual pages with `pdftoppm -scale-to-x 1323 -scale-to-y 1872
-png`. Upper-left pixel origin. JSON `[a,b,c,d]` gives x=(u−a)/b,
y=(c−v)/d. Fig. 1 uses selected median black/red ordinates within
±3 px of sampled columns, excluding guides, legend and ambiguous
overlap. Volume multiplier 10⁴, MSD multipliers 10², 10³, 10³, 10⁴,
10⁴, 10⁵ applied. Break at jumps. Fig. 3 uses sampled markers, separate
upper broken-axis segments and color medians in d. Fig. 5 caps are
approximate. Fig. 7e,f use color medians near nominal 25 K positions;
other paths use visible marker picks. Allow several pixels, especially
for dense overlap; do not reconstruct hidden maxima. Fig. 8a uses
nominal Fig. 4 temperatures as conditions alongside graphical x.
Fig. 9 samples interior colors at all 162 cells in 18 unary systems,
red combines stable and metastable. No quantitative trajectories from
projections. No raw errors supplied for the digitization.

All records are unsupported path, cluster or secondary evidence;
`REVIEW_CLUSTER` is archival only. [MP](MaterialsProject.md) release
2026.09.28 bulk Fe references and [COST 507](COST507-1998.md) do not
supply matching cluster or quench references.

[62 citations](Han2015-references.csv), pp. 3926–27, 56 mapped using
Crossref/OpenAlex or existing keys. Unresolved metadata: [3] Kelton,
[6,7] Westbrook/Fleischer and Mason volumes, [40] Mysen/Richet,
[43] CRC edition, [57] Hirano manual contribution. [51] duplicates the
author list; [56] indexed end page 507 vs printed 503. [49] is theory.
Metadata is not primary data verification. See [Fe](future-sources/Fe.md)
especially [41,42,47], [Cu–Zr](future-sources/Cu-Zr.md) for structure,
Cp and arrest, [Nb](future-sources/Nb.md) and [V](future-sources/V.md)
for related crystallization calculations. [1] comments on the pure
metal glass work, not a new experiment.
