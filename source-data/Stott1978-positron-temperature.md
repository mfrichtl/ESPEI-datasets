# Stott–West (1978): temperature dependence of free-positron annihilation

M. J. Stott and R. N. West, “The positron density distribution in metals:
Temperature effects,” *Journal of Physics F: Metal Physics* **8**(4),
635–650, [DOI](https://doi.org/10.1088/0305-4608/8/4/015),
`Stott1978PositronTemperature`. The supplied IOP PDF has a cover sheet;
printed pp. 635–650 are PDF pp. 2–17. SHA-256:
`c7d5a0543745dba33918a6c83c77cacb83867983eeb4bac4ed2174764cedac18`.

## What was archived

The paper models ten separate elemental solids. The interval is 100→300 K
for [Na](future-sources/Na.md), [K](future-sources/K.md),
[Mg](future-sources/Mg.md), [Zn](future-sources/Zn.md),
[Cd](future-sources/Cd.md), [Al](future-sources/Al.md), and
[In](future-sources/In.md), and 300→800 K for [Cu](future-sources/Cu.md),
[Ag](future-sources/Ag.md), and [Au](future-sources/Au.md).
The phase labels follow the nominal crystal structures: BCC Na/K, HCP
Mg/Zn/Cd, tetragonal In, and FCC Al/Cu/Ag/Au. No specimen purity,
preparation or numerical pressure is assigned by this compilation.

Three CSVs preserve printed order, decimal precision and source
superscripts. The 49 JSONs use `T: -1` and `P: -1` as archive indexes.
An interval belongs to the change and is stored as the ordered pair
`source.temperature_interval_K`; it is never a point at an endpoint
or a midpoint. All records are disabled: the custom observables are
unsupported by stock ESPEI, and the compiled comparisons either reuse
inputs or lack the original measurements and their reduction. A positive
`*_FRACTIONAL_DECREASE` retains the authors' minus sign convention;
the dimensionless value is the printed percentage divided by 100.
The article does not establish the exact normalization of the
privately communicated changes or the nature of their printed ± values.

Figures 1–3 are calculated potential form factors, core-overlap
characteristics and reciprocal-lattice weights, respectively; they
contain no temperature series or measured points to recover. The Pb
discussion (§4) gives only an approximate vibration-to-expansion
effect ratio (4–5) without a temperature interval or tabulated values;
the authors excluded Pb from the tables because the first-order
correction was too large. It remains qualitative.

## Table 1

[Fourteen directional rows](Stott1978-table-1.csv), p. 642 (PDF p. 9).
Ten input records preserve \(\Delta l/l\) as a fraction and the change
in one Cartesian mean-square displacement \(\Delta\langle U_i^2\rangle\)
in squared Bohr radii. The `values` field uses the first printed
direction; `source.structural_inputs` preserves all directions, their
order and origins. The parallel and perpendicular values for Mg, Zn,
Cd and In are relative to the crystal \(c\) axis; each perpendicular
value is for one Cartesian component, with no factor of two. The radii
\(R_0,R_a,r_c\) are in Bohr radii: muffin-tin, atomic cell, and
Ashcroft empty-core radius. Blank continuation cells reuse the metal's
radii; blank \(r_c\) for Cu/Ag/Au means not supplied.

The pseudopotential uses free-atom densities and radial wavefunctions
from Herman–Skillman (1963). For the seven simple metals it uses
Ashcroft pseudopotentials, screening and a local correlation
correction; the authors use neutral-atom Hartree potentials for the
noble metals without those corrections and count all but the outer
\(s\) electron in the core. Room-temperature nearest-neighbor
distances used for \(R_0\) come from Pearson (1958).

| Superscript | Source and role |
| --- | --- |
| a | [Yokoyama et al. (1977)](https://doi.org/10.1080/14786437708232642), reused radii for the seven simple metals, selected via liquid-alloy thermodynamics. These are model inputs, not solid structural measurements. The underlying liquid-alloy data and systems need primary crosswalk before reuse. |
| b | *American Institute of Physics Handbook* (1963), 2nd ed., secondary expansion source for all ten metals. The chapter, tables and original series are unspecified. This is a different edition from the [1972 handbook used by Jackman](Jackman1978-low-temperature-positron.md#baseline-and-limits-of-transfer). |
| c | W. H. Young and M. J. Stott, unpublished pseudopotential/Gibbs–Bogoliubov calculation for Na and K displacements. No underlying numerical series. |
| d | [Watanabe–Iwasaki–Ogawa (1971)](https://doi.org/10.1143/JJAP.10.786), primary X-ray Mg and Cd displacements; also separate [Mg₃Cd](future-sources/Cd-Mg.md) evidence. The dual citations d/e and d/g give no rule for combining or interpolating the originals. |
| e | [Brindley–Ridley (1938)](https://doi.org/10.1088/0959-5309/50/5/312), primary Mg X-ray study at 86 and 293 K; those are not the limits of the tabulated interval. |
| f | [Barron–Munn (1967)](https://doi.org/10.1107/S0365110X67000295), Zn displacement analysis; trace the separate origins of the parallel and basal values. |
| g | [Brindley–Ridley (1939)](https://doi.org/10.1088/0959-5309/51/1/310), primary Cd X-ray study at 86 and 293 K; distinguish the Al comparison powder from the Cd result. |
| h | [James–Brindley–Wood (1929)](https://doi.org/10.1098/rspa.1929.0176), primary Al X-ray study; verify the temperature scale and reduction. |
| i | [Field (1976)](https://doi.org/10.1088/0305-4608/6/5/001), In vibrational amplitudes; the authors flag these values as unusually large and nearly isotropic relative to expansion. |
| j | [Owen–Williams (1947)](https://doi.org/10.1098/rspa.1947.0022), Cu X-ray intensity measurements. The scan's superscript on 0.050 is damaged; read as j from the glyph and the Cu attribution. Verify conversion from the primary intensities. |
| k | [Killean–Lisher (1975)](https://doi.org/10.1088/0305-4608/5/6/012), evaluated Ag and Au Debye–Waller inputs, with Pb also covered in that article. Trace the original X-ray and neutron series rather than treating the evaluation as new measurements. |

## Table 2

[Ten calculated core-rate comparisons](Stott1978-table-2.csv), p. 646
(PDF p. 13). The total is stored once as `values`; `source.contributions`
preserves volume, lattice, their thermal-expansion subtotal, and
vibrations. The first two sum to the subtotal, and the subtotal plus
vibrations gives the total in every printed row. These are components
of the same calculation.

Eq. (21) makes the independent-particle core rate proportional to
\[
[\Omega-\chi(0)]^{-1}
\left(1-\Omega^{-1}\sum_{\mathbf k\ne0}\langle|S(\mathbf k)|^2\rangle
 F(\mathbf k)\right).
\]
\(\Omega\) is volume per atom, \(\chi(0)\) the excluded volume, and
\(F(\mathbf k)\) the core-overlap/pseudopotential weight of Eq. (22),
in the same volume units as \(\Omega\). The dimensionless structure
factor changes through reciprocal-lattice shifts and, in the
Einstein approximation (Eq. 24),
\[
\langle|S(\mathbf k)|^2\rangle=|S_0(\mathbf k)|^2+
(1/N-|S_0(\mathbf k)|^2)[1-\exp(-2W)],\qquad
2W=\sum_i k_i^2\langle U_i^2\rangle .
\]
\(N\) counts ions; \(S_0\) uses the expanded crystal lattice, \(k_i\)
is an inverse length and \(\langle U_i^2\rangle\) has units of length
squared. This \(S(\mathbf k)\) is a crystal structure amplitude,
unrelated to a Doppler central fraction. The three contributions are
increased free volume, shifted reciprocal vectors, and redistribution
of structure-factor weight by vibrations. The vibration term exceeds
the combined expansion terms for eight metals, with Na and K the
exceptions. This is an interval calculation with published inputs;
no fitting or digitization of temperature curves was performed here.

## Table 3

[Ten rows, nine observed changes](Stott1978-table-3.csv), p. 648
(PDF p. 15). Separate records preserve:

- **Measured inputs reused by Eq. (30):** total annihilation rate
  \(\lambda\) in ns⁻¹ and long-slit angular-distribution broad area
  \(A_c\) in `source.A_core`. No specific temperature is given for
  either input. The superscripts are column-specific: a = P. D. Fellows,
  b = B. T. A. McKee (private communications); remaining unmarked
  measured inputs are credited to [Manninen et al. (1975)](https://doi.org/10.1103/PhysRevB.12.4012),
  `Manninen1975MetalVacancies`. The latter is a source crosswalk to
  verify, not a second dataset. For example, Ag has b on both inputs
  whereas Au and Cu have b on \(A_c\) alone.
- **Calculated total rate changes:** Eq. (30) outputs and their
  valence components. The core column repeats Table 2 exactly, so
  it is preserved in the raw transcription without a second core
  record. The authors assume \(\Delta\lambda_v^0/\lambda_v^0=
  -\Delta\Omega/\Omega\) (valence sensitivity to volume alone).
- **Observed total rate changes:** nine separate, attributed
  comparisons. All nine are private communications; no primary
  spectra, individual temperature points or specimen crosswalk
  are supplied. Mg's printed `?` has no uncertainty or source mark
  and yields no observed record.

The printed equation, in fractional units, is
\[
\left.\frac{\Delta\lambda}{\lambda}\right|_{\rm th}
=\frac{\lambda-\lambda_p}{\lambda}
\left[(1-A_c)\frac{\Delta\lambda_v^0}{\lambda_v^0}+
A_c\frac{\Delta\lambda_c^0}{\lambda_c^0}\right].
\]
The \(v,c\) superscript-zero rates are independent-particle valence
and core rates; \(A_v+A_c=1\). Eq. (29) assumes equal fractional
changes of the two many-electron enhancement factors. The prefactor
is fixed by the measured \(\lambda\) and \(\lambda_p\simeq2.3\)
ns⁻¹ from Eq. (26); no adjustment to Table 3 was made. The prose
below Eq. (30) writes the reciprocal prefactor, but the equation,
its derivation and the magnitude of the tabulated values support
\((\lambda-\lambda_p)/\lambda\).

With the rounded printed inputs and \(\lambda_p=2.3\) ns⁻¹,
Eq. (30) reproduces nine of ten theoretical decreases to their
printed tenth of a percentage point. Zn gives 2.5867% versus
the printed 2.5%; the difference is compatible with rounding
of the inputs (the low corner of their last-digit intervals gives
about 2.54%). The archive keeps 2.5% as printed. The largest
theory-minus-observed deviations using printed values are
\(-2.7\) percentage points for Cd and \(+3.6\) for Au. The
pattern is a comparison of interval changes, with no inference
of statistical significance from undocumented error bars.

## Citation and overlap audit

- [Jamieson–McKee–Stewart (1974)](https://doi.org/10.1007/BF00884157)
  is the §4 predecessor: model comparison and primary lifetime
  changes for Al, Cu, Ag and Au at 100–300 K. Only Al's interval
  matches Table 3. Check whether the privately communicated Al
  value reuses this work; the noble-metal ranges cannot be equated.
- §1 cites [Lichtenberger–Schulte–MacKenzie](https://doi.org/10.1007/BF00883646)
  (Cd Doppler), [Kim–Buyers](https://doi.org/10.1088/0305-4608/6/3/002)
  (Cd angular correlation), and [Singh–West](https://doi.org/10.1088/0305-4608/6/10/001)
  (Cd lifetime). Singh–West is printed as **L627–70**; publisher
  metadata identify **L267–L270**. The cited Cd onset near 180 K
  refers to a pre-vacancy lineshape change, not the higher trapping
  onset or an independent Table 3 observation. Trace the lifetime
  overlap with Fellows before combining.
- §1 contrasts [Seeger's self-trapping model](https://doi.org/10.1007/BF00884216)
  with expansion corrections in [Connors–Crisp–West (1971)](https://doi.org/10.1088/0305-4608/1/4/307)
  for Cd, [Triftshäuser–McGervey (1975)](https://doi.org/10.1007/BF00883748),
  and [Fukushima–Doyama (1976)](https://doi.org/10.1088/0305-4608/6/5/011).
  The latter two are already queued for Cu and the corresponding
  [Au](future-sources/Au.md), [Ag](future-sources/Ag.md),
  [Cu–Ga](future-sources/Cu-Ga.md), [Cu–Mn](future-sources/Cu-Mn.md),
  and [Cu–Si](future-sources/Cu-Si.md) work. No reused spectrum
  is identified from those citations. West (1971), *Solid State
  Commun.* **9**, 1417–1420, is the model antecedent for Eq. (25).
- Secondary sources useful for traceability include Pearson's
  *Handbook of Lattice Spacings and Structures of Metals and Alloys*
  (1958), the 1963 AIP handbook, Killean–Lisher's evaluation, and
  [West's trapping and annihilation review](https://doi.org/10.1080/00018737300101299).
  Seeger (1973), *J. Phys. F* **3**, 248–294, and Doyama–Hasiguti
  (1973), *Crystal Lattice Defects* **4**, 139–163, are cited as
  vacancy/defect reviews, without a specific tabulated input.
  Maradudin et al. (1971), *Theory of Lattice Dynamics in the Harmonic
  Approximation*, 2nd ed., is the structure-factor method source.
  The McKee–Kerr private communication on p. 649 is a qualitative
  statement about linearity, not a further measurement series.

## Implications for iron

The paper provides a mechanism for a temperature-dependent
delocalized positron signal before vacancy trapping. It neither
rules out self-trapping nor quantifies the nonlinear high-temperature
baseline: the authors explicitly caution that higher-order lattice
correlations near melting fall outside their first-order theory.
It is a plausible published counterpart to the communication cited
by [Jackman et al.](Jackman1978-low-temperature-positron.md#citation-and-overlap-audit),
but contains no Fe, V or Ni calculation and no detector-window
mapping to their \(S(511)\) or to the [high-temperature Fe/V data](Schulte1978-positron-annihilation.md).
An angular-distribution broad-area fraction \(A_c\) is neither a
Doppler-window response nor a vacancy fraction. There is no
independent \(\delta\)-Fe formation thermochemistry, capture rate,
or free/trapped response to use in a vacancy fit.
