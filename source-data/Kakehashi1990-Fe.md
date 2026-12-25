# Kakehashi (1990) — local environments and spin freezing in amorphous Fe

[Physical Review B 41, 9207–9220](https://doi.org/10.1103/PhysRevB.41.9207),
1 May 1990, `Kakehashi1990Lorenz12`. Crossref title, author and pagination
match the supplied PDF (print = PDF + 9206), SHA-256
`c9fa6a1063e65283592a3f7cdb0de679d6055eb7c65b5703c40782cc9030a538`.
[Transcriptions](Kakehashi1990-Fe.csv) join by JSON basename and one-based
row to `evaluated` under unary Fe and binary Ce–Fe, Fe–La, Fe–Lu, Fe–Y,
Fe–Zr. All 76 records disabled: theoretical comparisons, model inputs
or secondary reductions. No optimization. `LIQUID` indexes the amorphous
solid; the general theory also covers liquids but the numerical example
does not give molten Fe properties. Pressure unspecified; see JSON for
temperature placeholders. Transition temperatures are outputs.

## What orders?

Pp. 9208–9215: static functional integral for a degenerate Hubbard model,
charge neutrality, Bethe nearest-neighbor treatment and an effective
medium outside the shell. Structural variation changes transfer integrals
and the local density of states (DOS). The count of contracted neighbors
is not total coordination. Exchange variable ξ, thermal mean moment and
moment amplitude differ (Eqs. 2.6–7). With thermal brackets and structural
average indexed by s, Fig. 16 distinguishes frozen order and amplitude:

$$
Q=\sqrt{[\langle m\rangle^2]_s},\qquad
A=\sqrt{[\langle m^2\rangle]_s}.
$$

The spin glass has nonzero Q but zero spatial mean of the thermal
moments. Q disappears at freezing on heating; A stays substantial.
Neither is a saturation moment or a magnetic entropy. Fig. 14 and p. 9218
associate 12 contracted neighbors with no stable local polarization,
6 with small moments and antiferromagnetic coupling, and 0 with large
moments and ferromagnetic coupling. These are environments within one
disordered structure, not populations of separate thermodynamic phases.

Pp. 9215–19: seven d electrons per atom, exchange 0.059045 Ry calibrated
to the BCC ground-state moment 2.216 μB. Transfer varies as inverse
distance to power 3.8. Relative RMS neighbor-distance spread 0.06 gives
a computed susceptibility cusp at **92 K**; 0.07 gives **129 K**.
The 0.067 comparison uses peak widths from simulated Fe [40] and
experimental Fe–La [41], not a direct pure-Fe density measurement.
See [Yamamoto & Doyama](Yamamoto1979-Fe.md) for the original Fig. 1b
profile behind Fig. 2 and limitations of inferring an RMS width.
Neither spread specifies mean density. The approximate 100 K in the
abstract and conclusion summarizes this calculation and an extrapolation
from Fe-rich alloys [17,18,30]. It is neither a measured unary transition
nor a ferromagnetic Curie point. No stable uniform ferromagnetism was
found in this model. The single-site comparison misses the cusp.

The discussion compares Fujiwara's relaxed 1500-atom model [7,52] and
Krey's periodic 54-atom tight-binding model [34]. Using the quoted DOS
at the Fermi level in states/(Ry atom) and Stoner parameters in Ry:

$$
J\rho(E_F)/2=0.068(28.2)/2=0.9588,\qquad
0.082(25.3)/2=1.0373.
$$

These reproduce 0.96 and 1.04. Neither uses the numerical section's
BCC-calibrated exchange. Krey's 1.4 μB at 8.0 g/cm³ may reflect a
0.05 eV/μB field as well as structural and electronic differences.
Do not identify it with the neutron reduction or infer a density
threshold from the two calculations. Compare [Lorenz & Hafner](Lorenz1995-Fe-Zr.md)
for noncollinear static solutions. No measured magnetic heat capacity,
entropy, equilibrium volume, melting anomaly or unary Curie temperature
is supplied here.

## Graphical audit

511 graphical samples and 29 text entries. Render PDF with `pdftoppm
-scale-to 1760 -png` (1360×1760). Default coordinates on a proportional
Pillow thumbnail bounded by 800×1030 (796×1030); named frames are
unscaled crops of the original render. Top-left origin, right and down
positive. JSON `[x0,dx,y0,dy]` gives axis `(pixel_x−x0)/dx` and value
`(y0−pixel_y)/dy`. Scales are pixels per plotted unit. Allow several
pixels for skew, line thickness and crowded markers. Stored digits
preserve calibration, not precision. Samples do not define new runs.

|Frame|PDF page|Crop (left, top, right, bottom)|
|---|---:|---|
|crop2|2|165,140,590,650|
|crop6|9|170,1180,650,1520|
|v9|9|740,1150,1230,1530|
|v10|10|750,1180,1200,1600|
|crop11|11|145,145,1180,610|
|crop12|12|180,1000,590,1530|
|v12|12|190,150,580,600|

- Fig. 1 [30]: selected marker centers, decreasing bulk Fe fraction.
  La open circles, Zr filled circles, Ce triangles, Lu open squares,
  Y filled squares. Solid Curie and dotted freezing branches kept
  separate. Avoid congested Fe-rich convergence and unresolved symbols;
  assignments near crossings provisional. No distinct Y Curie series
  resolved. Check underlying protocols before combining with [15–18].
- Fig. 2: sampled g(R) trace after Yamamoto & Doyama, not a second
  experiment. Figs. 3–5 and 14 are schematic.
- Fig. 6: average input DOS, solid amorphous and dash-dot BCC from
  unpublished [52], dotted FCC [53]. Fig. 7: Stoner branches in trace
  order; do not interpolate across folds or treat the BCC anchor as a
  holdout. Figs. 8–9: selected local DOS traces, noninteracting and
  interacting at 35 K respectively. Labels follow left flanks; branch
  identity near merged peaks is uncertain. Fig. 8 dotted average already
  represented by Fig. 6. Retain ω as plotted without aligning spectra.
- Fig. 10: local-environment versus single-site exchange distributions;
  no explicit temperature in caption. Different variable from Fig. 15
  thermal mean histograms at 35 and 75 K. Selected visible step centers
  only; no bin probability or entropy reconstruction.
- Fig. 11: left order, right inverse susceptibility in printed units;
  SSA dashed. Fig. 12: dependent freezing curve, extrapolated below
  25 K; arrow refers to spread, not observed freezing. Use text values
  over graphical coordinates. Fig. 13: signed negative exchange functional
  left, single-site energy right, both in thousandths of Ry at 35 K;
  outer segments only, near-zero overlap unresolved. Not formation energies.
  Fig. 16: upper amplitudes, lower order; dotted averages. Near-overlap
  of n=8 and 12 limits separation; dotted order repeats Fig. 11.

## Source trail

Printed citations pp. 9219–20; see [Fe](future-sources/Fe.md) and
[Fe–La](future-sources/Fe-La.md) for linked system leads. Crossref
splits [9,13,14,47,53] and omits unpublished [34,52]. [1–10] electronic
structure and reviews; [11] is the single-site paper starting at 11063,
distinct from [33] *Ground state of amorphous iron* at 11059, a candidate
for Lorenz's unresolved 11051 citation. [12–14] functional-integral
background (Crossref spells the second [14] title “Single-Siet”).
[15–18,30–32] glass comparisons; verify [18] versus [30] proceedings
and author order, and Fe–Y scope of [15]. [19–29,35–39,42–51] alloy
models and methods. [40,41] constrain disorder, not equivalent structures.
[53] second paper indexed 1986 rather than printed 1987; private
communication and original DOS arrays unavailable. [54–56] transfer,
susceptibility and band inputs. Book, proceedings and unresolved DOI
leads remain on checklists; metadata alone does not verify source data.
