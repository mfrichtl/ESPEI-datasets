# Bellissent et al. (1993) — neutron diffraction on amorphous iron powder

[Phys. Rev. B 48, 15797–15800](https://doi.org/10.1103/PhysRevB.48.15797).
Title, authors, year and pages match Crossref and existing `Bellissent1993Fe`.
Supplied PDF SHA-256 `cdcd6a4053374b3e8185540a77c2b58008a1b61a577b3a162422e03fa8292854`;
printed page = PDF page + 15796. [CSV](Bellissent1993-Fe.csv) joins by file
and one-based row to `datasets/1-unary/Fe/evaluated/FE-*-Bellissent1993-*.json`.
24 disabled files: 44 text/table entries and 361 graphical samples. No
supported diffraction or magnetic-moment likelihood. All plotted reductions
share one pattern; quotations are not independent observations.

## Specimen and chronology (PDF 1–2)

Sonochemical Fe(CO)₅ powder [2], 500 mg under inert gas in a sealed vanadium
cylinder. Saclay Orphée 7C2, wavelength 0.7 Å, stated q range 0.3–16 Å⁻¹.
The **initial** 30 °C (303.15 K) pattern lacks sharp peaks. Listed runs:
30, 100, 170, 220 and again 30 °C. Crystalline features started during
the 170 °C run, associated with a first DSC peak; predominantly crystalline
after 15 h at **200** °C in prose. Keep 200 distinct from 220. No DSC area,
equilibrium transition, Curie temperature, bulk density or Cp determined.

Bulk H/C/O = 2/3/1 wt.%. If the remaining 94 wt.% were Fe, dividing each
mass by its atomic weight and normalizing would give about **50 at.% H**,
not the “few atomic percent” on PDF 2. The refined hydrogen content is
unreported. Neither this check nor the fitted background defines a homogeneous
composition. [Long](Long1998-Fe.md) reports a different assay (0.1 wt.% H);
do not assume identical specimens. X_FE=1 indexes nominal Fe. `LIQUID` is
the solid amorphous reference except for `*-liquid` quotations. `BCC_A2` is
the α comparator. `BELLISSENT_*` are archival specimen labels. Pressure
unreported (101325 Pa index); T=0 only indexes unavailable conditions.

## Magnetic reduction (PDF 2–4)

Absorption [5], multiple scattering [6], incoherent hydrogen [7] and magnetic
form factor [4] enter the reduction. H contribution about 7000→2000 counts
over 0.5–16 Å⁻¹ in prose; adjusted for constant mean S(q) at 6–16 Å⁻¹.
The stated 1% refers to intensity correction. Magnetic subtraction about
500 counts at q→0 assumes S(q) near zero at 1.5–2 Å⁻¹; small-angle
scattering at 0.3–1 Å⁻¹ attributed to 10–100 Å clusters. Neither fitted
component is an independent scan.

`FE-NEUTRON_MOMENT-LIQUID-Bellissent1993-table1.json`: **1.4 μB/Fe**,
estimated uncertainty 5–10% (0.07–0.14 μB, no confidence level). The
authors question resolution against liquid 1.2 [3]. Do not equate this
estimate with the 20 kOe and corrected saturation values 1.6 and 1.7 [21],
Long's hyperfine conversion, a susceptibility moment or an entropy parameter.
No temperature series of moments or direct constraint on exchange ordering.
Polarized scattering would help separate the magnetic contribution.

## Tables I–II (PDF 3) and graphical checks

- Printed powder S(q) peaks 3.05, 5.22, 7.71 Å⁻¹ vs Fig. 2 readback
  ~3.68, 5.83, 8.31. Fig. 1a also peaks near 3.69. The discrepancy is
  roughly additive but its origin is unknown. Do not shift axes or combine.
- Powder g(r) peaks 1.93, 2.56, 4.34, 4.96 Å vs Fig. 3 ~1.96, 2.63,
  4.38, 5.00. The zeroth peak increases on heating, tentatively Fe–O
  (Fe(III)–O 1.86±0.06 Å [8]) or Fe–C. Only 1.93 and 2.56 are directly
  traceable here among Long's paired neutron comparisons. The split second
  peak gives 4.34/2.56 = 1.695 and 4.96/2.56 = 1.938, consistent to
  rounding of inputs with printed 1.69 and 1.94 vs film 1.67 and 1.96.
  Compatible with dense random packing, not a unique lattice identification.
- The coordination line literally reads `8.7^ 0.5` beneath `9.5^`.
  The caret denotes liquid, star powder. Long attributes 8.7 to this
  powder, but the second token has no legible operator. Keep both tokens
  unresolved; do not infer ±0.5 or use as a coordination constraint.
- [Waseda & Suzuki](Waseda1970-Fe.md) [3], 1620±10 °C: primary Table 1
  gives 2.97, **not** Bellissent's 2.07 Å⁻¹; 5.48 and 7.95 agree.
  Coordination 9.5 selects method B among 9.0/9.5/10.3. The quoted
  2.58 and 5.07 Å are radial peaks weighted by r², not plain g(r)
  (first maximum ~2.51 Å). Their ratio 1.97 does not reproduce Table II
  liquid 1.83; keep that separate. No extra weight for quoted values.

Render PDF 2 with `pdftoppm -r 160 -f 2 -singlefile -png` (1360×1760).
CSV pixels from upper left. Selected visible trace centers, using column
medians of grayscale <128 within each band and manual picks for steep
or sparse symbols. Omit clipped, obscured and baseline-overlapping tails.
Repeated x can represent several markers. For JSON calibration
`[x0,dx,y0,dy]`, axis = (x−x0)/dx, value = (y0−y)/dy. Allow several
pixels for symbol width and scan skew, not the stored decimal precision.

|Fig.|axis endpoints (px)|ordinate endpoints (px)|samples|
|---|---|---|---|
|1a,b,c|0–16 Å⁻¹ (214–604)|0–15000 counts (708–188)|43 intensity, 38 H, 27 magnetic **as displayed ×10**|
|2|0–16 Å⁻¹ (773–1160)|0–2 (715–190)|103 corrected S(q)|
|3|0–10 Å (788–1176)|0–3 (1529–1011)|150 Fourier g(r)|

## Citation audit (PDF 4)

Use printed numbers (Crossref omits [8]). [1] Se–Te glass background;
[2] Suslick1991Fe preparation; [3] Waseda1970; [4–7] Fe–B–Si,
cylindrical absorption, BlechAverbach1965 and Tb–Cu methods. [8] verify
handbook coordination. [9,10] Ichikawa DOI metadata confirmed during the
[1995 audit](Bellissent1995-Co-Fe.md); primary film comparison pending.
[11] Chen review. [12–19] [Fe–B](future-sources/B-Fe.md) glass discussions
span 9–28 at.% B, with a reported maximum around 17 at.% in some studies.
These are narrative ranges, no alloy point series. Linear and parabolic
zero-B extrapolations differ; [19] reuses earlier work. Verify [17] author
spelling and [18] incomplete formula in Crossref. [20] discharge powder
structure, [21] Grinstaff1993Fe magnetometry. See [Fe](future-sources/Fe.md)
for primary checks. Bellissent 1995 explicitly reuses the Fe pattern
in Fig. 2 and the moment on p. 82. Batch identity for Fig. 1a is open.
