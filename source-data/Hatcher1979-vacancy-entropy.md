# Hatcher–Zeller–Dederichs (1979): vacancy entropy and diffusion

R. D. Hatcher, R. Zeller and P. H. Dederichs, *Phys. Rev. B*
**19**(10), 5083–5093, [DOI: 10.1103/PhysRevB.19.5083](https://doi.org/10.1103/PhysRevB.19.5083),
`Hatcher1979VacancyEntropy`. The supplied 11-page scan agrees with
the publisher citation (PDF page 1 is printed p. 5083). SHA-256:
`62d21b5b67628c721687b8447e79ee723386e669d285358c53ef4d589cacf768`.

## Fe interpretation and overlap

Section III, p. 5089 (PDF p. 7), gives \(S_1/k_\mathrm B=2.1\),
\(\omega^*/2\pi=34\times10^{12}\ {\rm s^{-1}}\), isotope factor
\(\Delta K=0.89\), and tracer diffusion prefactor
\(\widetilde D=0.16\ {\rm cm^2/s}\) for an isolated **α-Fe**
monovacancy. The entropy is a classical harmonic, relaxed
pair-potential result. It has no printed uncertainty, temperature
series, explicit magnetic-state decomposition, or separate electronic,
anharmonic or δ-Fe term. In a vacancy CEF it is evidence about the
nonconfigurational entropy per vacancy, additional to the ideal
site-mixing term. A constant imposed on paramagnetic or δ BCC would
be a sensitivity assumption. It cannot determine a temperature law.

This is [Matter et al. ref. 13](Matter1979-positron-angular-correlation.md#two-state-reduction-and-its-limits),
cited there as “in press.” The calculation is independent of
positron capture. Matter's reported capture rate and melting fraction
reuse \(2.1k_\mathrm B\); those derived quantities cannot independently
validate it. The calculated \(\widetilde D\) is a tracer prefactor
containing both vacancy formation entropy and a migration attempt
factor, not a positron trapping frequency. It is 6.25 times smaller
than the 1.0 cm²/s Hettich–Mehrer–Maier comparator quoted in §V.
The authors flag possible potential and saddle-point limitations.
The original fit interval and exact Hettich publication for that
comparison still need verification.

## Models, reference and numerical checks

In Eqs. (1), (2), (5), (8) and (23)–(27), the dilute monovacancy
concentration is \(c_1=\exp(S_1/k_\mathrm B-E_1/k_\mathrm BT)\);
\(c_2=(z/2)\exp(S_2/k_\mathrm B-E_2/k_\mathrm BT)\) counts pairs
per host site for the stated pair geometry. \(T\) is in K, \(E_i\)
is energy per defect event, and \(S_i\) is entropy per event. The
approximation \(H_i\simeq E_i\) is for normal pressures when
\(p\Delta V\) is small. A removed atom is transferred to the bulk
reservoir represented by incorporation at a step or kink, so the
two reference systems have equal atom count. The configurational
concentration prefactors are outside the vibrational calculation.
In the classical harmonic limit,
\(S_i=\tfrac12k_\mathrm B\ln(\det\phi^0/\det\phi)\), with
atom-count normalization before taking the difference; \(\phi\)
and \(\phi^0\) are defect and perfect force-constant matrices.
The authors scale the perfect log determinant by \((N-i)/N\)
for \(i\) missing atoms from an \(N\)-atom reference. They allow
static relaxation in an outer region of about 5000 atoms with a
smaller dynamical region (about 100–500 atoms), extrapolate the
finite dynamical region, and apply a force-free image correction.
The asymptotic guide is \(S(N)/k_\mathrm B=S(\infty)/k_\mathrm B+
\mathrm{const}/N\) with shell fluctuations; the authors use
envelopes rather than one fit through all markers.

With the printed FCC geometry,
\(\widetilde D_1=a^2 f_1 e^{S_1/k_\mathrm B}\omega^*/(2\pi)\)
and \(\widetilde D_2=4a^2 f_2 e^{S_2/k_\mathrm B}\omega^*/(2\pi)\).
\(a\) is the lattice parameter, \(f_1=0.781,\ f_2=0.468\) are
FCC tracer correlation factors, and \(\omega^*\) is the effective
angular attempt frequency. The frequency ratio in Eq. (25) uses
stable saddle modes only, excluding the unstable mode; \(\Delta K\)
is the squared normalized tracer amplitude in that mode. The
diffusion coefficient also contains the activation exponential for
formation plus migration energies; a tabulated prefactor is not
a diffusivity at a specific temperature. With \(a=3.603\) Å and
the printed rounded Morse data these equations give about 0.172
and 3.58 cm²/s (1V and 2V) versus the printed 0.12 and 3.7.
The 1V mismatch is retained; the article does not provide the
full internal calculation. The illustrative §I claim of \(0.7k\)
from 0.1 eV at 1000 K also differs from
\(0.1/(k_\mathrm BT)=1.16\) with \(k_\mathrm B\) in eV/K.
Neither discrepancy has been used to correct the source.

The Fe potential is a smoothed modification of Chang–Graham
[16–17,21], adopted because the Johnson spline produced irregular
force constants. Eq. (34) uses \(r\) in Å and \(V\) in eV:

| Range | Coefficients in descending powers \(r^4,\dots,r^0\) |
| --- | --- |
| \(r\le2.40\) Å | `14.2674,-137.650,499.723,-809.804,494.557` |
| \(2.40<r<3.3894\) Å | `-0.15614,0.815729,1.24594,-12.2405,16.0187` |

The authors describe continuity through the third derivative.
The printed rounded polynomials differ at 2.40 Å by roughly
0.0020 eV in \(V\) and \(0.0027\) eV/Å² in \(V''\). The
cutoff continuation is not given by these two branches. The
published numerical result is archived as a comparison; the
rounded polynomial alone is insufficient for exact relaxation
replay. No numerical simulation or thermodynamic fit was performed.

## Cu calculations and figure

The [calculation transcription](Hatcher1979-calculated-values.csv)
contains Table I and the primary numerical results from §§III–IV,
including the Cu monovacancy Born–Mayer (1.6), Morse (2.3),
nearest-neighbor Morse (2.0), and Morse divacancy (4.0) entropies,
all in \(k_\mathrm B\) per event, plus frequencies, isotope factors
and tracer prefactors. Blanks in Table I remain absent. Parenthetical
2.35 and 2.08 are Green-function alternatives repeated in Eqs.
(46) and (45), not additional observations. The comparison between
relaxed and unrelaxed Cu is 2.35 versus 2.28 for Morse, and 1.32
versus 2.52 for Born–Mayer; 1.32 is truncated at the sixth shell
with a correction estimated comparable to the value. The exact
nearest-neighbor \(2.08k_\mathrm B\) applies to that restricted model
only. Cu divacancies are nearest-neighbor pairs in FCC, with
binding entropy \(2S_1-S_2\); the Morse result is \(0.6k_\mathrm B\)
per pair. The abstract repeats selected Table I/§III numbers.
In §III the Born–Mayer potential \(V(r)=A e^{-Br}\) uses
\(A=22563\) eV and \(B=5.1020\) Å⁻¹, with external pressure
required for equilibrium. The Morse form
\(V(r)=D[e^{-2\alpha(r-r_0)}-2e^{-\alpha(r-r_0)}]\) uses
\(D=0.17999\) eV, \(r_0=0.71346a\), and
\(\alpha=8.35526/a\), with \(a=3.603\) Å and smooth cutoff
at \(1.2a\). It was fitted to previous Cu formation energy
as well as lattice constant and bulk modulus. The nearest-neighbor
variant instead sets \(r_0=a/\sqrt2\) at the neighbor distance.

[Figure 1](Hatcher1979-fig-1-pixels.csv) is a Cu Born–Mayer
**finite-size calculation**, before the image correction. Retain
the 14 labeled centers; do not sample the two extrapolation
guides or invent missing shell labels. On the 2550×3300
`pdftoppm -r 300 -f 6 -l 6 -gray -png` page (printed p. 5088),
use crop `(354,403,1147,1144)`, coordinates zero-based, y down.
Fit printed \(1/N\) against `45,231,419,607` px for
`0,.01,.02,.03`; fit \(S/k_\mathrm B\) against
`134,320,506.5,695.5` px for `2,1.5,1,.5`, both unweighted
linear calibrations. Round to 0.00001 and 0.001 respectively;
the latter is digitizer precision only. \(N\) counts dynamically
active atoms; shell labels are distinct from \(N\). Fig. 2 is a
geometry schematic. Figs. 3–4 show calculated local frequency
spectra; only \(\omega_{\max}\) is marked and there is no recoverable
numerical ordinate scale, so the shapes are qualitative comparisons
with no absolute spectral JSON or fabricated thermochemical rows.

The [comparison transcription](Hatcher1979-comparisons.csv) is
secondary, explicitly associated with the references rather than
new observations. These rows locate source reductions and are
not used to validate any assessment. The original Fe and Cu
calculated quantities are archived as disabled records: stock
ESPEI has no defect-entropy, diffusion-prefactor, dynamic-shell
or saddle-mode likelihood. Defect labels in `source` distinguish
1V and 2V without claiming a native vacancy configuration.
\(T=-1\) and \(P=-1\) index calculated aggregates without a
specified thermodynamic state. Diffusion prefactors are converted
by \(10^{-4}\) from cm²/s to m²/s; formation/binding entropy is
stored as \(S/k_\mathrm B\) per event (\(S/R\) on a molar event
basis). Saddle energy gaps are kept in eV, as printed.

## Citation and overlap audit

- [1–5,23–28]: [Bourassa–Lengeler](https://doi.org/10.1088/0305-4608/6/8/003)
  uses a conditional melting concentration; [Mantl–Triftshäuser](https://doi.org/10.1103/PhysRevB.17.1645)
  (`MantlTriftshauser1978DefectAnnealing`) combines positrons and
  resistivity. Hehenkamp–Lüdecke [3] reuses
  [Simmons–Balluffi](https://doi.org/10.1103/PhysRev.129.1533) [23];
  Hehenkamp–Sander [4] is a separate unpublished thesis lead.
  [Weithase–Noack](https://doi.org/10.1007/BF01677768) [5]
  (`WeithaseNoack1974CopperDiffusion`) combines
  primary and earlier diffusion work. Lucasson et al. [24] and
  [Airoldi et al.](https://doi.org/10.1103/PhysRevLett.2.145) [25]
  inform Brudnoy [26]; recover the original irradiation/quench
  reductions rather than using the review range as independent.
  Kraftmakher–Strelkov [27] is a calorimetry lead. Hettich et al.
  [28] is unpublished as cited: [1977 Scripta](https://doi.org/10.1016/0036-9748%2877%2990078-3)
  and the [1978 microsectioning paper](https://inis.iaea.org/records/q2b45-tcz25)
  are candidates to crosswalk, not verified identities for 1.0 cm²/s.
- [6–11,29]: prior entropy calculations. [Huntington–Shirn–Wajda](https://doi.org/10.1103/PhysRev.99.1085)
  (Shirn is misread as “Shim” in the supplied scan's text layer),
  [Schottky–Seeger–Schmid](https://doi.org/10.1002/pssb.19640040219),
  [Wynblatt](https://doi.org/10.1016/0022-3697%2869%2990145-0),
  McLellan, [Dobrzyński](https://doi.org/10.1016/0022-3697%2869%2990062-6),
  [Burton](https://doi.org/10.1103/PhysRevB.5.2948)
  (`Burton1972VacancyEntropy`), and
  Stripp–Kirkwood. [8] and [10] both print p. 2395;
  publisher metadata locates Wynblatt at pp. 2201–2211 and
  Dobrzyński at pp. 2395–2398. Do not combine the different
  relaxation, surface, and shell approximations as measurements.
- [16–17,19–21,30–31]: [Chang–Graham proceedings](https://nvlpubs.nist.gov/nistpubs/Legacy/MP/nbsmiscellaneouspub287.pdf)
  and [journal paper](https://doi.org/10.1002/pssb.19660180110)
  (`ChangGraham1966IronPotential`) underlie the Fe spline;
  Schober's modification [21] is private
  communication. Johnson's 1973 short-range comparison [19] and
  [1964 Fe potential](https://doi.org/10.1103/PhysRev.134.A1329)
  [20] are distinct. [Dederichs et al.](https://doi.org/10.1016/0022-3115%2878%2990243-X)
  [30] reviews lattice defect models, and Cotterill–Doyama [31]
  supplies the longer-range Morse comparison. [12–15,18,22,32]
  provide lattice dynamics, elastic, transition-state, Green-function
  and numerical methods, without extra primary Fe/Cu data here.
