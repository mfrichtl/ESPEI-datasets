# Sabiryanov, Bose & Mryasov (1995) — exchange in disordered Fe and Co

[Physical Review B 51, 8958–8973](https://doi.org/10.1103/PhysRevB.51.8958),
1 April 1995, `Sabiryanov1995FeCo`. Supplied APS scan, printed page = PDF
page + 8957, SHA-256 `bae834817cfb0298977cd2c54eec743b45da24f530936c0fdffa23984dd3856c`.
[Readings](Sabiryanov1995-Fe-Co.csv) name the 127 disabled `*Sabiryanov1995*`
JSONs (1314 entries, 1245 graphical) in the evaluated folders for
[Fe](../datasets/1-unary/Fe/evaluated), [Co](../datasets/1-unary/Co/evaluated),
[Co–P](../datasets/2-binary/Co-P/evaluated) and [Fe–Zr](../datasets/2-binary/Fe-Zr/evaluated).
Static theory, model inputs and dependent comparisons only. `LIQUID` indexes
solid glasses. T=0 and P=101325 are placeholders, never evaluation conditions.
No optimization or change to a phase description.

## Structural inputs and electronic calculation

Sections II–IV: 64 and 600 atoms, Metropolis MC, reparametrized Johnson
potential [20,21] fitted originally to BCC elasticity. Co obtained by scaling
Fe to a diffraction peak; this is not a second independent packing model.
No experimental glass density, quench rate or thermal history. The small
supercell uses spin-polarized LMTO-ASA with local self-consistency and 64
irreducible k points (1661 for crystals); the large cluster uses recursion.
The authors explicitly reject the latter's off-diagonal Green-function
exchange results due to surface errors (p. 8961), retaining DOS and moments.
Use **64 sites only** for glass exchange. Constrained collinear states.

- The nominal 7.6 g/cm³ cited by [Liebs & Fähnle](Liebs1996-Fe.md) is
  compatible with rounding either p. 8959 value. The chosen number density
  0.0821 atoms/Å³ follows [22] and alloy extrapolation. Its reciprocal is
  12.180 Å³ per atom; multiplying by 55.845/0.602214076 gives 7.613 g/cm³,
  versus printed 7.56 (12.266 Å³). Preserve both. Co 8.89 g/cm³ is scaled;
  [24] concerns boron glasses, so the precise experimental parent needs checking.
- Fig. 3: ~17% near-icosahedral and ~12% near-cubic by the area-weighted
  orientational invariant, not magnetic or liquid fractions. Printed
  icosahedral interval starts at **+0.075** and ends at −0.17, overlapping
  cubic if taken literally. Fig. 18 shading instead ends near −0.075.
  Fig. 4 uses different topological classes. Digitized listed bars total
  ~57.7%, vs 54.5% implied by printed others; one pixel is ~0.13 percentage
  points per row. No renormalization or exact atom counts inferred.
- The largest reversed Fe moment in Fig. 17a is about −0.82 μB at
  13.47 Å³, well **above** average. Small volume alone cannot explain sign.
  Use the first RDF minimum for N1 per captions and p. 8967, not the
  earlier “first peak” wording. Contracted counts use 2.75 Å, not the
  earlier 2.6 Å; p. 8968's Figs. 14(d)/15(d) refer to 16(d)/17(d).

## What the exchange data measure

Equations 4 and 6, p. 8961, with the printed double sum and no added half:

$$
H_{\rm eff}=-\sum_{ij}J_{ij}\,\mathbf S_i\cdot\mathbf S_j,\qquad
J_0=\sum_{i\ne0}J_{0i}.
$$

The pair interaction and site sum are in mRy (1 mRy ≈ 13.606 meV).
Neither is the local d-band center splitting in Ry. A through-origin
ratio of summed moment-times-splitting to summed squared moment for the
selected Fig. 13 dots gives ~0.93 eV/μB, close to
[Turek & Hafner](Turek1992-Fe-Co.md)'s 0.95. This graphical check does
not recover the full site regression.

Both 64-site means are printed as 1.637 μB. Approximate histogram means
are 1.70 Fe and 1.64 Co, using bin centers and heights rounded to multiples
of 1/64, splitting equal-height plateaus. The Fe bins are broad. Interpolating
Turek's `fig3-LSDA` between 7.46 and 7.92 gives 1.86 or 1.78 μB at 7.56
or 7.613 g/cm³; different preparation, cells and methods preclude an exact
density calibration. Fig. 20 shows both small and large site sums for Fe
moments above 2 μB. The authors report **~40% negative near-neighbor pairs**
in Fe versus ~9% in Co, not 40% reversed sites, frustrated loops, or lost
entropy. Fig. 25 even shows opposite signs near the same Fe separation.
The 32% cubic model result [47] is not a glass criterion. Neither a unique
noncollinear ground state nor a pressure transition follows.

## Can Table I be reconstructed?

Table I (p. 8972) says the authors averaged all 64 site sums but gives no
explicit mean-field prefactor. Diagnostic only: take unit spins and ordered
pairs in Eq. 4, with Boltzmann constant in mRy/K:

$$
T_{\rm MF}=\frac{2\langle J_0\rangle}{3k_{\rm B}}
\simeq (105.258\ {\rm K/mRy})\langle J_0\rangle.
$$

Read Fig. 19 steps at approximately 1.07 mRy (Fe) and 0.666 mRy (Co)
spacing. Round 64 times displayed heights to nearest integers, splitting
the double-width Fe plateau. These are *checks* of the probability
interpretation, not recovered site records.

|Glass|Implied counts, increasing coupling|Sum|Center mean over displayed counts (mRy)|Diagnostic K|Table I K|
|---|---|---:|---:|---:|---:|
|Co|1,5,9,13,17,9,4,3,2,1|64|15.53|1635|1634|
|Fe|2,3,4,8,9,8,5,2,4,4,1|50|5.52|581|466|

The Fe discrepancy is unresolved. Dividing the displayed first moment by
64 instead of 50 gives ~454 K but implicitly assigns zero to missing mass.
That is unsupported. The 55 isolated Fe symbols in Fig. 20 already sum to
~305 mRy versus ~283 mRy required for 466 K over 64 sites under this
convention. Fig. 22 extends slightly below zero. Obtain the original site
list, bin normalization and mean-field implementation before inferring a
correction. Do not replace 466 K. Even BCC theory gives 1270 versus 1040 K;
the two listed BCC orbital contributions are not a complete exchange sum.

**200 K** is credited to Heiman & Kazama [50] (Fe–La/Lu/Y/Zr), 300 K to
Chien [51], and zero Curie temperature with 150 K magnetic freezing to
[3]. The authors explicitly call these alloy extrapolations. [3] bundles
Fe91Sc9 with a Ryan chapter; allocation unresolved. This is not a direct
pure-Fe determination or proof of the provenance of a later assessment.
Keep the existing 200 K effective Xiong control and 100/302 K sensitivity
plans separate from 466 K theory. No structural arrest constraint.

## Crystal and DOS checks

- Figs. 5–8: FCC Fe local ferromagnetic instability at 2.595 Å is distinct
  from the global energy comparisons [40,41b]. For FCC the atomic volume
  in Å³ is the cube of the nearest-neighbor distance divided by √2.
  Thus 2.595 Å implies **7.505**, not 7.77 g/cm³; 7.77 corresponds to
  2.565 Å, near the coupling minimum. Neither is an amorphous threshold.
  The stated 2.47 Å nonmagnetic limit gives 2.580 bohr Wigner–Seitz
  radius, consistent with p. 8963; retain p. 8962's separate 2.52 Å.
  FCC Co's claimed minimum near 2.508 Å (p. 8968) lies outside the sampled
  points; Fig. 7b has a local minimum near 2.57 Å. Do not shift axes.
- Figs. 9–11 distinguish FCC Fe's sensitive t2g contribution from BCC
  eg dominance. Keep s and p contributions near the instability. Figs.
  23–24 scan the integration endpoint for selected sites, not temperature.
- Fig. 12 Fe at the dashed Fermi marker gives roughly 10.2 up and 10.3
  down states/(Ry atom spin), or ~1.51 states/(eV atom) summed. The
  independent-electron low-temperature estimate with Avogadro constant
  and consistent energy units is

$$
\gamma_{\rm band}=\frac{\pi^2}{3}N_{\rm A}k_{\rm B}^2
[D_\uparrow(E_F)+D_\downarrow(E_F)]
\approx 3.6\ {\rm mJ\,mol^{-1}K^{-2}} .
$$

This is a broadened, static 600-site glass DOS on a steep slope. It is
not measured Cp, a many-body enhancement or a liquid coefficient. Do
not add it to an effective background already carrying electronic entropy.

## Reproduction and source audit

Render with `pdftoppm -scale-to-x 1360 -scale-to-y 1760 -gray`. Top-left
pixels `(u,v)` and per-series `[a,b,c,d]` give `(u-a)/b`, `(c-v)/d`.
Fig. 4 uses horizontal bars and categorical indices as documented in JSON.
Approximate precision several pixels. Sample visible curve features and
step left edges (14,15,19 close with final zero); comparison RDF once per
element; omit obscured dashed Fig. 3a. Lower DOS reflected; energy zero
as plotted, not necessarily EF. Fig. 10 lower DOS has its own scale.
Selected points are not integration meshes. Figs. 15–22 use isolated
8-connected components below gray 145 with panel labels excluded, midpoint
of bounding box (3–6 px dots or 9–13 px diamonds; 4–6 px in Fig. 18),
supplemented by visual readings. No matching of site identities or inference
of overlap multiplicities. Fig. 25 includes selected extrema and a separate
Co guide. Fig. 8 repeats 5–7; 14–22 are related projections; alloy hyperfine
replots are not pure-element moments. Do not pool as independent evidence.

[Bibliographic crosswalk](Sabiryanov1995-references.csv): 51 printed
references, 57 rows, 50 mapped using existing keys, Crossref and OpenAlex.
Unresolved: [3b] Ryan, [5] Krompiewski (Crossref points to unrelated
ferrofluids L1), [15] abstract/forthcoming paper, [27,30,31] chapters,
[51] Chien. [6] Hafner starts at 285, not Yu's 352 [9]; [12b] volume
136, [35] volume 12, [40] C. S. Wang, [44] Ryan & Ren, [47] Thomson.
[24] cannot establish pure Co diffraction from its title. See the
[Fe](future-sources/Fe.md) and [Co](future-sources/Co.md) checklists for
parents, including [21,22] electronic inputs and [32b,33] conventions.
