# Lu, Selleby and Sundman (2005): volume and pressure source audit

| Short name | Edition | Supplied PDF SHA-256 |
|---|---|---|
| Atmospheric (`05LUA`) | [Calphad 29(1), 68–89](https://doi.org/10.1016/j.calphad.2005.05.001) | `d02a81320c6d63c539879ea5760d1d4872fb09883920c71fa88f6092e01c0572` |
| Pressure (`05LUB`) | [Calphad 29(1), 49–55](https://doi.org/10.1016/j.calphad.2005.04.001) | `29cce0dab307ad68f6f3262f39247c8677b930c83154f3451f11f55dbf5f6d8b` |

## Recorded evidence

- [Atmospheric Table 1](Lu2005-atmospheric-table-1.csv), p. 69 (PDF p. 2):
  all 31 rows for 27 elements, with both magnetic footnotes. Dashes mean
  omitted terms; the JSON stores them as `null`. The Ni footnote is
  keyed to Ni even though the marker next to the element is missing.
  The fcc Co prefactor is 6.74979, distinct from hcp Co's 6.59035 in
  the scaled units. These are assessed coefficients.
- [Pressure Tables 1 and 2](Lu2005-pressure-tables-1-2.csv), pp. 52–53
  (PDF pp. 4–5): all Fe bcc, fcc, hcp and liquid rows, and the solid
  MgO row. Expressions are preserved as printed; the atmospheric and
  pressure Fe alternatives have separate file names and provenance.
- [Values in the discussion](Lu2005-atmospheric-text.csv): quoted physical
  values, associated uncertainties where printed, and distinctions such
  as calculated versus measured Cu density, austenite alloy extrapolations,
  and retained-austenite strain. Room temperature without a numerical
  value is kept as an unknown temperature. Temperatures mentioned only
  as qualitative ranges, sample purities and other discussion context
  are not standalone thermophysical observations.
- [Marker transcriptions](Lu2005-figure-markers.csv) and [calibrations](Lu2005-figure-axes.csv):
  individually distinguishable portions of the atmospheric Figs. 2–30
  and pressure Figs. 1–2, 4–7. The marker records distinguish handbook
  values, replotted observations, alloy extrapolations, phase boundary
  markers and secondary comparisons. The paper converts many lattice
  determinations to volume; those plotted points are labeled
  lattice-derived. Fig. 12's two explicitly identified Zr-bearing Hf
  specimens are under [Hf–Zr](future-sources/Hf-Zr.md) at the reported
  compositions. MgO is under [Mg–O](future-sources/Mg-O.md), per mole of
  MgO formula units, using the descriptive archive label `MGO_SOLID`.
  `FE_SOLID_UNASSIGNED` retains Watanabe's solid Fe density series without
  inferring the phase of each point from the nearby calculated curves.

### Figure extraction and open portions

Pixel coordinates are in the full Poppler greyscale page render
(`pdftoppm -gray -scale-to-x 1163 -scale-to-y -1`), measured from the
upper-left corner. The two labeled axis ticks per dimension in the
calibration CSV define a linear transform. Marker centers were read from
the rendered pages and assigned with the legends. Pixel reading and
marker shapes limit typical accuracy to several pixels; stored rounding
is reproducibility of the digitization, not an uncertainty estimate.
Raw page images and PDFs are not stored in the repository.

The archive is **complete for the three parameter tables and not an
exhaustive transcription of the plotted data**. Merged, cropped,
unresolved or remaining untranscribed series still need the primary
sources or further digitization. High-priority examples are the
low-temperature clusters and insets in atmospheric Figs. 2–5, 9 and
11; Fe Curie-region overlap in Figs. 10–11; the remaining pure-Hf
symbols in Fig. 12; the Ni magnifications in Fig. 17; and crowded or
purity-dependent series in Figs. 23–30. The lower Nb overview in
Fig. 16 labels the ordinate on a different decimal scale from its
inset; the inset is directly usable and the overview scale is left
open. Al Fig. 3(c) uses a printed percent scale approximately ten
times the expansion indicated by integrating Fig. 3(a); `LINEAR_EXPANSION_PRINTED_PCT`
retains the pixel-reconstructed printed numbers without asserting a
physical strain or correcting them. Fig. 29's caption says Zr, but
the plot title, scale, and associated section identify Zn.

In the pressure paper, the dense low-pressure Fe cluster in Fig. 1 and
some intersecting Fe transition markers in Fig. 4 remain open. The
lower Fig. 4 panel labels Boehler as [11] but ref. [11] is Inden. The
markers are preserved under the printed legend as a disabled comparison;
their primary publication is unresolved. Ref. [21] is the Boehler paper
used for the upper panel, and is a lead for checking the lower panel.
No independent Fe bulk-modulus table appears; section 7 describes its
use in the assessment without publishing the input values. The fitted
curves in all figures, the atmospheric Fig. 1 overview and the
pressure Figs. 3 and 8 entropy predictions are model results. Regenerate
model curves in a review run rather than adding them as measurements.
The high-pressure entropy curves also depend on base Gibbs functions
that the paper does not tabulate.

## Units, reference and reproducibility

The JSON converts plot volume to \(\mathrm{m^3/mol}\) (multiply
plotted \(10^{-6}\ \mathrm{m^3/mol}\) by \(10^{-6}\)), expansivity
to \(\mathrm{K^{-1}}\) (\(\times10^{-6}\)), GPa to Pa
(\(\times10^9\)), and ordinary percent linear expansion to a fraction
(\(\times0.01\)). The unreconciled Al plot is the exception described
above. The discussion densities convert \(\mathrm{g/cm^3}\) to
\(\mathrm{kg/m^3}\) (\(\times10^3\)); lattice lengths convert Å to
nm (\(\times0.1\)). Honor phase-specific and compound bases; do not
divide MgO volumes by two until comparing to an atom-normalized
implementation. Atmospheric pressure is indexed at 101325 Pa, with
no inferred pressure correction; the pressure tables and the MgO
bulk-modulus series use the paper's 100000 Pa reference.

The [Thermo-Calc Data Optimisation User Guide v4.1,
pp. 55–56](https://thermocalc.com/wp-content/uploads/Documentation/Archive/2007-2014/V4-1/2014-v4.1-data-optimisation-user-guide-for-thermo-calc.pdf)
confirms the `V0`/`VA`/`VK`/`VC` mapping and gives a BCC Fe setup
example. In the atmospheric paper, integrate \(3\alpha\) from Eq. (2):
\(A(T)=aT+bT^2/2+cT^3/3-d/T\). A TDB interval lower bound does
not implicitly subtract \(A\) at that temperature. If centering `VA`
at \(T_r\), multiply the unshifted prefactor by \(\exp A(T_r)\)
while subtracting \(A(T_r)\) from `VA` to keep the same curve. In the
pressure paper `VA` is **already integrated**, including the MgO
constant and logarithm. The two papers' tabulated reference prefactors
do not supply a numerical reference temperature per entry. The
disabled T=-1 condition indexes coefficients or prose without a
defined numerical T; do not evaluate it.

The pressure equation was checked independently using
\(V_r=V_0\exp(VA(T))\), \(c=VC(T)\), \(\kappa_0=VK(T)\) and
the positive-volume root of
\(E_1(V/c)=E_1(V_r/c)+(P-100000)\kappa_0\exp(-V_r/c)\),
where \(E_1\) is `scipy.special.exp1` (the paper's definition in
Eq. (6)). No optimization was performed. Examples agreeing with the
drawn curves at their resolution:

| Source curve | Independent calculation |
|---|---:|
| Pressure Fig. 1, hcp Fe at 298 K and 100 GPa | \(5.0719\times10^{-6}\ \mathrm{m^3/mol}\) |
| Pressure Fig. 1, hcp Fe at 1250 K and 100 GPa | \(5.1957\times10^{-6}\ \mathrm{m^3/mol}\) |
| Pressure Fig. 2, bcc Fe at 298 K and 20 GPa | \(6.4523\times10^{-6}\ \mathrm{m^3/mol}\) |
| Pressure Fig. 5, MgO at 1000 K and 1 bar (\(B=1/\kappa_0\)) | \(141.523\ \mathrm{GPa}\) |
| Pressure Fig. 6, MgO at 298 K and 100 GPa | \(8.2342\times10^{-6}\ \mathrm{m^3/mol\ MgO}\) |
| Pressure Fig. 7, MgO at 2000 K and 80 GPa (\(d\ln V/dT\) at fixed P) | \(14.124\times10^{-6}\ \mathrm{K^{-1}}\) |

This is documentation and equation/figure verification. No
Thermo-Calc executable was available. The installed pycalphad
`0.12.0+twostate.981af50` reproduced numerical quadrature of the
nonmagnetic expansivity for all 31 atmospheric parameter pairs,
both before and after shifting the reference to 298.15 K, at
298.15 K and 350 K. Isolated volume models using all five pressure
rows reproduced the atmospheric-volume function on its stated basis.
For example, BCC Fe gives \(7.090994\times10^{-6}\ \mathrm{m^3/mol}\)
at 298 K; MgO at 298 K requires multiplying the atom-basis `VM`
by two for the formula basis. The same run confirmed that the
nonzero `VK` entries do not activate compression in this build. See
the [pycalphad integration guide](https://github.com/mfrichtl/librecalphad-databases/blob/HEAD/docs/molar-volume.md)
for reference shifts, magnetic \(T_c(P)\), `mf-volume.tdb` mismatches,
and the separate volume versus \(\partial G/\partial P\) checks.

## Citation and overlap audit

[`Lu2005-cited-references.csv`](Lu2005-cited-references.csv) indexes
both papers' numbered short citations as printed and identifies known
repository keys where verified. It is not a primary data audit of the
underlying papers. The [system checklists](future-sources/README.md)
record the affected phases and follow-ups.

- The atmospheric plots mix the TPRC, AIP, and Ho evaluations with
  primary measurements. Repeated symbols or the same study across
  magnifications are correlated. The atmospheric paper's TPRC reference
  [10] prints a different editor list from the verified 1975 volume-12
  catalog; the short citation is kept as printed and the BibTeX key
  points to the cataloged edition. The atmospheric paper identifies
  Miiller and Cezairliyan [204] as reused in [148] and White and Roberts
  [225] as reused in White and Minges [108]. The Mo/Nb/Ta/V/W curves
  from Wang and Reeber [150] are evaluated model comparisons.
- Reuse the existing `BasinskiHumeRotherySutton1955` ([112]) and
  `Dinsdale1991` ([201]) citations. The Fe extrapolations in [121–125]
  should be traced to the Fe–C, Fe–N and Fe–Mn sources before use as
  independent observations. The Hf, Ti, V and Zr discussion also
  identifies composition dependencies that can shift values in
  ostensibly pure specimens.
- The MgO figures compare the pressure model against data and
  evaluations from the Jacobs–Oonk and Jacobs–de Jong assessments
  ([3], [4], [13]) and their cited underlying studies. Trace the
  pressure and elastic-modulus convention and check which quantities
  in Figs. 5 and 7 have been reduced or extrapolated.

All records are disabled: the assessed parameters, alternate
reductions and secondary comparisons are not independent fit targets;
the native ESPEI fitting workflow does not use the volume, expansivity
or compressibility observations, and the Fe pressure-dependent phase
boundaries require the missing pressure Gibbs-energy model. Validate
the transcriptions using `python source-data/generate_lu2005.py datasets --check`,
both `load_datasets` modes and `espei --check-datasets datasets`.
