# Long et al. (1998) — amorphous Fe powder

[Physical Review B 57, 10716–10722](https://doi.org/10.1103/PhysRevB.57.10716),
`Long1998Fe`. Crossref title, authors, pages and year match the supplied scan,
SHA-256 `4598c114fe405be6dd3fb1bd363365e8c6d4bfc8957c665cb381e1ecf304ac36`.
Printed page = PDF page + 10715. [Transcription](Long1998-Fe.csv) joins by
basename and one-based row to `datasets/1-unary/Fe/evaluated/FE-*-Long1998-*.json`.
69 disabled files, 97 table/text entries and 641 graphical samples. Spectral
observables have no supported likelihood. Derived quantities, quoted references,
simulations and sample metadata are comparisons. No thermodynamic fit.

## Material and scope

§II, p. 10717: sonochemical Fe(CO)₅ powder [8], handled under inert atmosphere.
Reported wt.% Fe 100±0.5, C 1.6±0.2, H 0.1±0.2, O and N each 0.0±0.2.
Preserve nonclosure and authors' alternative Fe93C7 and Fe88C7H5 atomic
summaries. Surface carbon is their interpretation. No diffraction detection
of α initially, only α after heating; neither observation excludes nanoscale
inclusions. No alloy or oxide composition assigned. X_FE=1 indexes nominal Fe;
`LIQUID` denotes the **amorphous solid reference** only, not hot melt, an
equilibrium phase assignment or a known internal population. `BCC_A2` is
reference α. `LONG_POWDER`, `LONG_ALPHA_LIKE`, `LONG_OXIDE`, `LONG_FILM` are
source tags only. No pressure reported; nominal 101325 Pa, no correction.
T=0 only indexes absent or nonunique measurement temperatures.

## Mössbauer evidence

Fig. 1, Table I and §§II–III.A, pp. 10717–10719. Same sealed absorber
(26 mg/cm² dispersed in deoxygenated Vaseline), room-temperature ⁵⁷Co/Rh
source, room-temperature α foil velocity/shift reference. Repeats at six
months and about one year showed no significant change. In printed order,
295 K averages three measurements in two labs and 78 K two in one lab.
Errors are spectral analysis estimates, not between-specimen scatter. Broad
Voigtian and sharp Lorentzian sextets: linewidth fixed at 0.24 mm/s and
relative areas 3:x:1:1:x:3. No resolved quadrupole interaction. Preserve the
printed shift–field correlation units and constrained sharp 295 K shift.

- `FE-HYPERFINE_FIELD-LIQUID-Long1998-table1.json`: 25.9±0.3 and 29.1±0.3 T.
  Dividing by the assumed 15 T/μB reproduces 1.7±0.1 and 1.9±0.1 μB to
  printed central precision. Keep reported errors. These are **local** moments
  inferred from fields, not measurements of saturation or bulk ordering.
  The 295 K sextet establishes magnetic splitting on the probe timescale;
  it cannot by itself place the macroscopic Curie point above 295 K.
- The sharp component carries 6±1 and 5±1% of spectral area, not known mass
  fractions. A 95:5 diffraction simulation with 1 nm disordered particles
  could hide 4 nm crystals, not 8 or 16 nm. The authors explicitly leave
  the assignment open. Weak features near −8 and +7 mm/s at 78 K and the
  FT shoulder motivate a separate tentative oxide assignment.
- `FE-MOESSBAUER_{ISOMER_SHIFT,ABSOLUTE_AREA}-LIQUID-Long1998-table1.json`:
  the two secants below reproduce the printed slopes (mm/s/K and K⁻¹).

$$
\frac{0.14-0.27}{295-78}=-5.991\times10^{-4},\qquad
\frac{\ln(16.45/19.52)}{295-78}=-7.885\times10^{-4}.
$$

  The reported 70±5 g/mol effective recoil mass and **377±5 K** Mössbauer
  temperature are linked two-temperature reductions [24], not additional
  295 K observations. Verify the original recoil model and absorber corrections
  before forward comparison. No direct Einstein or calorimetric Debye cutoff,
  low-temperature Cp, magnetic entropy or electronic coefficient follows.

## X-ray absorption and structural checks

§§II–III.C, pp. 10717, 10719–10722. 295 K transmission, inert pellet about
30 mg over 1 cm², Si(311); EXAFS 2 eV steps, 1 s each across 1000 eV, XANES
0.25 eV across 125 eV. Fe foil before/after, derivative maximum 7112 eV.
The Fig. 2 readback maxima are 7132.53 and 7130.97 eV (α and amorphous),
consistent with text 7133 and 7131. Shared shoulder 7117 eV. Similarity near
the edge concerns unoccupied states, not a measurement of DOS at the Fermi
level. Missing ~7140 eV structure interpreted with 15/27/89-atom clusters;
order limited to about three or four shells. Fig. 5 α filter 1.4–3.0 Å;
Fourier coordinates are not corrected pair distances.

Table II on p. 10721: Fe N=10.00(1), R=2.40(1), σ=0.083(1), s=0.52(1) Å
(lengths only). Compare the combined α shells 8 at 2.48 and 6 at 2.87 Å,
weighted mean 2.65 Å, not just eight BCC nearest neighbors. The tentative
Fe–O contribution (N=2.18(5), R=1.99(2), σ=0.23(2) Å, s fixed zero) lacks
a model standard. Formal fit errors do not include assignment uncertainty.
Neither N nor the 71% coordination ratio determines magnetic ordering energy.

**Radial distribution check.** For Fe the exact printed expression on p. 10720
uses statistical width s and Gaussian width σ, r in Å:

$$
P(r)=\frac{N}{2s}\exp\left[-\frac{r-R}{s}+\frac{\sigma^2}{2s^2}\right]
\left[1+\operatorname{erf}\left(\frac{r-R}{\sqrt{2}\sigma}\right)\right].
$$

Numerical integration over 1–50 Å gives 10.258, normalized mean 2.907 Å and
mode 2.517 Å, versus stated area 10, mean R+s=2.92 Å and mode 2.525 Å.
Retain the paper's values separately. Check [35] and possible missing argument
shift before reconstructing Fig. 6c. The oxygen Gaussian is not this s=0 division.

**Density check.** The printed number densities (α 0.180, amorphous 0.096
Fe/Å³) are reproduced by coordination spheres, not bulk mass conversion:

$$
n_{\rm shell}=\frac{3N}{4\pi\bar r^3},\qquad
n_{\rm bulk}=10^{-24}\frac{\rho N_A}{55.845}.
$$

Using N=14,10 and mean radii 2.65,2.92 Å gives 0.17960,0.09589. Using the
printed 8.9 and 6.03 g/cm³ gives 0.09597,0.06503 instead. The latter mass
density matches conversion of the [Bellissent 1995](Bellissent1995-Co-Fe.md)
diffraction normalization [9]; the α value and stated ~75% relative filling
need verification. No VM conversion until material, porosity, temperature,
pressure and density basis are confirmed. Do not count local shell estimates
or reprinted neutron results as new bulk measurements.

## Graphical transcription

Extract `pdfimages -png` objects 000–005 in order. Convert each with Pillow
`convert('L').resize((width//2, height//2))` (bicubic); pixels from top left
of each resulting image. JSON `calibration` = [x₀, dx, a, y₀, dy, b]. Axis
= a+(x−x₀)/dx, value = b+(y₀−y)/dy; units in JSON. Manual selected trace
centers except Fig. 2. Allow several pixels for scatter, overlap, line width
and tilt. Repeated T indexes different axis coordinates. No invented raw
channels, signal deconvolution or independent weight for derived curves.

|Fig./page|image|selection|
|---|---|---|
|1/10717|491×489|Whole absorber transmission symbol bands vs source velocity. Composite fit overlaps; omit isolated sharp fit. Upper energy scale duplicates velocity.|
|2/10719|472×540|Even x from 98 to 354 (both), then 356–406 (α). For 20≤y<450 group intensity <173 by gaps >2 px, take nearest-even rounded median per band. Retain upper display offset.|
|3/10719|492×521|Derivative of same spectra; α baseline displaced by 0.20 eV⁻¹.|
|4/10720|489×473|Dotted α vs solid powder kχ(k); skip ambiguous crossings.|
|5/10720|477×580|Linked FT amplitudes, dotted α vs solid powder.|
|6/10721|393×1021|a filtered trace with fit overlap, b filtered FT squares, c calculated curves only. a and c have no vertical numbers: retain pixel height from frame bottom, not absolute amplitudes.|

## Citation audit (p. 10722)

Crossref metadata checked separately from content. Open leads are in the
[Fe checklist](future-sources/Fe.md) and linked system lists.

- [1–7] Egami review, Chandesris films (printed Chanderis [2], see [Co](future-sources/Co.md)),
  cavitation background [3,4,7] rather than Fe state points, processing [5,6].
  [3] volume/year suspect. [8–11] `Suslick1991Fe`, `Bellissent1995FeCo`,
  `Grinstaff1993Fe`, `Bellissent1993Fe`: similar preparation, not guaranteed
  identical samples. Verify neutron overlap, oxide corrections, density and
  magnetic extrapolation. See [Co–Fe](future-sources/Co-Fe.md).
- [12–16] [Ni](future-sources/Ni.md), [Fe–Ni](future-sources/Fe-Ni.md),
  coatings, size control and review. [17–22] method and glass comparisons,
  specifically [B–Fe](future-sources/B-Fe.md), [Fe–P](future-sources/Fe-P.md),
  [B–Fe–Ni–P](future-sources/B-Fe-Ni-P.md) and [B–Cu–Fe–Nb–Si](future-sources/B-Cu-Fe-Nb-Si.md).
  [21] Crossref-linked candidate starts at 2407, not printed 283; unresolved.
- [23] [Liebs1996Fe](Liebs1996-Fe.md) is static, not at 295 K as quoted;
  [24–27] recoil method and nanocrystalline
  comparisons; [28] unpublished Pankhurst, no numerical spectrum to check.
  [29–33] edge references, [Fe–O](future-sources/Fe-O.md) and methods ([32]
  is molecular); [34] Fe80B20 analogue; [35] required for the asymmetric law.
