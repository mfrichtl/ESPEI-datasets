# Inui et al. (2009) — diffraction and local order in liquid Fe

[Phys. Rev. B 80, 180201(R)](https://doi.org/10.1103/PhysRevB.80.180201),
`Inui2009Xu10`, [Xu](Xu2017-Fe.md) [10]. Printed 180201-1 to -4 = PDF
1–4. SHA-256 `03a57b08028fd9fdecbd6c0b2c68480cf5ede6d42d0a76d85afd23b78f0ac59e`.
[Transcription](Inui2009-Fe-Cu.csv) gives filenames under
`datasets/1-unary/{Fe,Cu}/evaluated/`. All 36 records disabled: structural
evidence outside thermochemical objectives. The present X-ray reduction,
its Fourier transform, reverse Monte Carlo (RMC), inverse potential and
forward Monte Carlo (MC) share one experiment. Comparators are replots,
not new measurements. No optimization here.

## Experimental basis and Fig. 1

Pages 1–2: BL28B2/SPring-8, proposal 2008B1105. Energy-dispersive
transmission, double slits, 0.2 × 0.2 mm beam, Ge detector. Scattering
angles 4, 7, 11.5, 15, 20, 25 and 33 degrees. A 99.998% Fe sheet in a
0.2 mm sapphire cell, two W–Re thermocouples, 1843 K, approximately
10 MPa under 99.999% He. The 196 MPa vessel rating is not the run
pressure. Partial filling allowed a background measurement on the empty
part of the same hot cell. Cu agreement with [10] in this apparatus is
qualitative only; it does not constitute a pressure series for Fe.

The preliminary first peak (~2.8) failed RMC reproduction and potential
inversion convergence. Reanalysis gave a final graphical height ~3.11.
The difference (~11% of the preliminary height) merits checking the
original corrections against the cited ±5% peak-height accuracy; the
preliminary number is approximate and no uncertainty budget is supplied.
The authors favor width from the single 7° spectrum. The low-Q part
through 2 Å⁻¹ is extrapolated toward S(0); do not infer compressibility
from it. The shoulder near 6 Å⁻¹ survives above melting.

| Fig. 1 series | K | Q at sampled peak (Å⁻¹) | S | width (Å⁻¹) |
|---|---:|---:|---:|---:|
| Present X-ray |1843|3.00|3.11|0.37|
| RMC fit |1843|3.02|3.09|0.37|
| Waseda [10] |1833|2.95|2.38|0.48|
| Schenk [4] neutron |1830|3.02|2.39|0.35|
| Ganesh & Widom [9] simulation |1800|2.95|3.08|0.34|

Widths are diagnostics from linearly interpolated nearest crossings
halfway from unity to each peak, not reported widths. Schenk supports
the narrower profile better than the absolute height. Check original
normalization, magnetism and resolution before quantitative comparisons.

## Figs. 2–3: coordination depends on the shell

The Fourier g(r) peaks at ~2.52 Å, compared with ~2.58 Å for the MC
trace and ~2.60 Å for [10]. Preserve the small sub-2 Å Fourier feature
as drawn, not a new shell. The authors integrate number density n
(atoms/Å³) out to radius R (Å):

$$
N(R)=4\pi n\int_0^R r^2g(r)\,dr .
$$

Reported N is 10.2 ± 0.4 at 3 Å and 13.3 ± 0.4 at the 3.5 Å first
minimum. The extra 3.1 neighbors reflect the definition. As a consistency
check, omitting the low-r ripple and integrating the drawn curve from
2 Å by trapezoids to interpolated endpoints implies n ≈ 0.07525 and
0.07541 respectively. These are dependent estimates, not a reported
density. The actual normalization, transform window and raw data are absent.

RMC uses 8000 particles, 1.5 Å exclusion. Forward MC uses 4096 particles
in a periodic cube at 1843 K with the inferred pair potential. Fig. 3
uses a 3 Å neighbor cutoff for both. Plotted coordination bars sum to
0.999 and 0.998; dividing first moments by those sums gives 10.03 and
10.41 neighbors. Bond-angle maxima occur near cosine 0.53 and 0.51.
These simulations check consistency, not independent predictive accuracy.

## Fig. 4: unresolved one-bin difference

The normalized bond-orientational statistic has a regular-icosahedron
limit of −0.169. The two RMC tail criteria are nested. For a check use
the horizontal step midpoints, a mean normalized by the digitized total
(0.9933), and unscaled sums of fractions at or below each threshold.

| RMC interpretation | Mean | ≤ −0.13 | ≤ −0.09 |
|---|---:|---:|---:|
| Text, p. 3 |−0.04235|~2%|~14%|
| Drawn bin centers |−0.05262|3.55%|19.22%|
| Diagnostic only: centers +0.01 |−0.04262|1.81%|14.05%|

One nominal bin reconciles all three approximately. The axis, original
histogram convention and snapshot identity need verification. No shift
was applied to the records. MC and the [9] replot also have similar
negative tails, but [9] here is **1900 K**, not the 1800 K Fig. 1 curve.
The inset is one example, not an additional count. Cu shading uses the
right frequency scale; the ~10% statement comes from [20], not a sum
of the shaded vertices. Di Cicco supplied numerical data to the authors;
the temperature represented and binning are not specified here.

Local fivefold order is credible in the liquid already. A 3 Å orientational
criterion is different from [Evteev's](Evteev2004-Fe.md) Voronoi centers,
network coverage or [Han's](Han2015-Fe.md) cluster classes. Neither 14%
nor 19% establishes a thermodynamic population, an excitation entropy,
an interaction strength or a separate phase. A single temperature cannot
locate a structural Cp maximum.

## Fig. 5 and p. 4: effective interactions

Reatto [13] predictor–corrector inversion with a modified hypernetted-chain
bridge [24] gives a well near 2.69 Å and −499 meV/pair. The [21] Waseda-based
and [27] theoretical curves read about 2.88 Å/−206 and 2.61 Å/−350 meV.
The deeper well is discussed in terms of unoccupied d states [27,28];
soft repulsion [29] is not isolated. Neither the effective potential nor
these cluster totals are transferable bulk Gibbs energies.

For a diagnostic reconstruction set the center-to-nearest distance to
2.5 Å and linearly interpolate the solid curve, summing each distinct
pair once. For a centered regular icosahedron use 12 vertices, for FCC
the 12 permutations of (±1,±1,0), and for BCC the eight (±1,±1,±1)
and six axial (±2,0,0) permutations, scaling each geometry separately.

| Geometry | Published eV/cluster | All-pair check | Pair counts by increasing distance |
|---|---:|---:|---|
| Icosahedron |−18.0|−18.18|12,30,30,6|
| FCC |−11.2|−12.42|36,12,24,6|
| BCC |−17.3|−17.80|32,18,24,24,4,3|

Only the 15-atom BCC size is explicit. Ordering agrees but the FCC
discrepancy exceeds the published icosahedron–BCC separation. Bond
convention, neighbor truncation and original potential grid are needed.
Do not compare unequal cluster totals as a molar stability difference.

## Extraction and references

Poppler `pdftocairo -svg` pages 2–3, PDF points before the vertical
reflection (origin lower left, page 612 × 810). CSV u,v and per-series
JSON `[a,b,c,d]` give x=(u−a)/b and y=(v−c)/d. Preserve drawn vertices,
dropping adjacent duplicates, without filling dashed gaps. These are
graphical samples, not original observations or weights. Fig. 1 uses
solid black, red chain, blue broken, teal dot and open-circle centers;
the enlarged inset repeats the peak. Split at the actual 2 Å⁻¹ tick
u=135.925781 (about 2.003 by full-span calibration). Fig. 2 separates
main curves and noisy snapshot inset, omitting clipped top vertices.
Fig. 3a uses integer N from grouped bar positions and left/top coordinates;
Fig. 3b has reversed cosine. Fig. 4 uses black RMC, blue MC and red
simulation steps, splitting long plateaus into nominal 0.01 bins;
Cu uses the upper edge of the gray fill. Fig. 5 retains visible ranges.
Only present Fe results carry parent 10 MPa metadata; missing indexing
conditions are placeholders, never state assignments.

[All 29 citations](Inui2009-references.csv) checked against p. 4.
[1–3,6] levitation and alloy context; [2] metadata gives G. N. Greaves
rather than M. N. [4,9,10,20,21,27] replot parents; [10] also underlies
related inversions [25,26] according to Inui, pending original checks.
[5,18,19,28,29] physical and methodological context. [7,8] core-condition
MD and PAW. [11–17,22–24] instruments, inversion, dynamics and bridge
methods; [17] slow decay is a separate observable. [21] journal is
Physica B, printed “Phisica”. Metadata does not verify parent data.
See [Fe](future-sources/Fe.md) and [Cu](future-sources/Cu.md) queues.
