# Matter–Winter–Triftshäuser (1979): Ni, Co and Fe angular correlation

H. Matter, J. Winter and W. Triftshäuser, “Phase transformations and
vacancy formation energies of transition metals by positron
annihilation,” *Applied Physics* **20**, 135–140 (1979),
[DOI](https://doi.org/10.1007/BF00885934), `Matter1979Positron`.
The six-page supplied scan has SHA-256
`8182669858724a24d086de1d19147e37c0b0b86951fd5048e988adb4d2362b92`.
Printed pp. 135–140 correspond to PDF pp. 1–6.

## Measurement and specimen history

Separate nominally 99.999% Ni, Co and Fe samples (no impurity assays
or purity basis reported) were cylinders 8 mm in diameter and 15 mm
high with spherical tops. The authors annealed them for several
hours near melting in purified argon at \(1.2\times10^5\) Pa and
cooled slowly to ambient. Measurement used high-purity argon, with
pressure unreported; the annealing pressure is not a measurement
pressure. A tantalum resistance furnace with ThO₂ insulation and an
internal W/Re thermocouple heated each sample. The paper does not
give a thermocouple calibration or temperature uncertainty.

The observable is the coincidence counting rate (CCR) at the peak of
the long-slit angular-correlation curve (2 mrad geometrical
resolution). The external collimated \(^{64}\mathrm{Cu}\) source was
replaceable. The two NaI detectors selected the 511 keV photopeak;
singles rates corrected sample motion and geometry, and CCR was
corrected for source decay and background. The range was cycled
several times with 1000 s per temperature point. Fig. 2's inset
is explicitly a **separate heating scan** after more than 24 h at about
650 K (near-complete HCP) and cooling to room temperature. The main Co
scan can retain FCC below the transformation and may contain both
structures; its low-temperature points have no individual phase or
scan-direction labels. The high-temperature branch is FCC by the
source's phase description. Ni and Fe likewise lack a pointwise
cycle or direction key. These are angular peak counts, neither a
Doppler lineshape parameter nor a vacancy fraction. “Normalized
peak counts” are transcribed on the plotted scale near 100; the
normalizers and raw counting statistics are not given. In particular,
do not identify the plotted 100 with \(F_0\) in Eq. (2).

## Digitization

[Marker centers and drawn error bars](Matter1979-figures-1-4-pixels.csv)
are in local zero-based pixels, \(x\) right, \(y\) down. To replay,
extract the 2475×3300 embedded images (`pdfimages -png`) from the
verified PDF; crop at (left, top, right, bottom), exclusive right and
bottom. Scale each coordinate independently:
\(v=v_1+(u-u_1)(v_2-v_1)/(u_2-u_1)\). Round \(T\) to the nearest K
and counts and bar endpoints to 0.01 plotted units (ties to even).

| Series | PDF p. | Crop | \((x,T)\) | \((y,\mathrm{CCR})\) | Markers |
| --- | ---: | --- | --- | --- | ---: |
| Fig. 1 Ni FCC | 2 | (212, 840, 1100, 1480) | (194, 600), (821, 1600) | (561.5, 100), (46.5, 120) | 41 |
| Fig. 2 Co cycled | 3 | (1270, 332, 2300, 1154) | (112, 500), (946.5, 1700) | (709, 100), (20, 118) | 37 |
| Fig. 2 Co annealed inset | 3 | (1400, 445, 1765, 787) | (70.5, 500), (303.5, 900) | (298.5, 100), (38, 102) | 10 HCP, 10 FCC |
| Fig. 3 Fe | 4 | (220, 335, 1310, 1165) | (153.5, 500), (971.5, 1700) | (701.5, 100), (28.5, 120) | 79 α, 53 γ, 11 δ |
| Fig. 4 Fe BCC | 4 | (216, 1220, 1020, 2345) | (119.5, 500), (702.5, 1700) | (938.5, 104), (619.5, 120) | 80 α, 12 δ |
| Fig. 4 Fe FCC | 4 | same crop | same labeled abscissa | (397.5, 104), (33.5, 116) | 52 γ |

Markers are ordered left to right within branches. Centers were
reviewed against the original bilevel figure with pixel enlargement.
For the hollow symbols the white center is used, or the visually
resolved center when the border is joined to a line. Filled inset
symbols were centered within their distinguishable dot and the cap
centers recorded separately. Tick midpoints are from the marked
axes. Intermediate ticks show small offsets from the affine scale
from the scan/graphic; do not force marker endpoints to prose
ranges. In particular, Ni §2.1 gives 470–1710 K but the plotted
markers calibrate to about 486–1665 K. This discrepancy exceeds the
visible tick offsets and is unresolved. Rounding reflects replay
precision. Several pixels translate to several kelvin; figure
coordinates near the indicated transitions do not override the
phase indicated by the drawn step or panel. Fig. 4 has one labeled
temperature axis and separate vertical scales. Its internal ticks
and dashed transitions are slightly offset from that bottom axis.
Fig. 3 and Fig. 4 temperatures are independent readings of the
graphics. Near the high-temperature end the Fig. 4 scale runs
higher: the legible δ markers span 1669–1767 K in Fig. 3 and
1685–1785 K in Fig. 4. Use Fig. 3 for temperatures of the
uncorrected measurements; Fig. 4 cannot supply pointwise corrected
ordinates at those same temperatures without a pairing key.

The near-α cluster around Fig. 3 crop \((238,649)\) contains holes
where the fit and squares touch; only defensible centers were
retained. In Fig. 4 several small holes on the plateau near
\((262,1012)\) and \((283,1014)\), at the boundary between
panels near \((105,523)\), and between a circle and the line
near \((452,923)\) could not be read as separate markers.
No trace was sampled from a fitted or transition line. Empty
error-bar columns mean none is recoverable for that marker. Ni's
statistical standard deviation is described as within the symbol
size. The main Co trace and Fe Fig. 3 have only the representative
bars the captions identify (one near the Co point at \(x=371\)
and two Fe bars in α and γ). Fig. 2's annealed inset gives
individual drawn bars. Their endpoints are preserved as drawn;
the inset caption does not give a confidence convention. Typical
bars are not pointwise weights, and no δ uncertainty was copied
from another phase.

**Shared evidence.** Fig. 4 uses the Fe data of Fig. 3 after removing
the thermal-expansion contribution and separating the BCC and FCC
reductions. Both graphics are useful for checking the authors'
reduction, but their points cannot be counted as independent.
The difference in readable counts does not establish added or
discarded experimental observations; no original count table
or pairing key is available. Within Fig. 4 the BCC fit spans α
and δ, with no BCC observations in the intervening γ interval.
The continuing line represents the fit.

## Two-state reduction and its limits

The authors used Eqs. (1)–(3), pp. 135–136:

\[
\begin{aligned}
F(T)&=(1-p)F_f(T)+pF_v, & p&=\frac{\mu c_v\tau_f}{1+\mu c_v\tau_f},\\
F_f(T)&=F_0\left(1+\beta\,\frac{\Delta l}{l}\right), &
c_v(T)&=\exp(S_f/k_\mathrm B)\exp[-E_f/(k_\mathrm B T)].
\end{aligned}
\]

\(F\), \(F_f\), \(F_v\) and \(F_0\) are counting rates for the
observed, free, trapped and 273 K reference signals; \(p\) is the
trapped fraction of positrons. \(\Delta l/l\) is relative linear
thermal expansion, \(\beta\) its scale on the free baseline,
\(\mu\) the trapping rate per unit dilute vacancy fraction
(s⁻¹), \(\tau_f\) the free-positron lifetime (s), and \(T\) is
in K. \(c_v\) is the dimensionless dilute monovacancy
concentration in the elemental parent lattice. \(S_f/k_\mathrm B\)
is per vacancy and \(E_f\) is in eV per vacancy when \(k_\mathrm B\)
is expressed in eV/K. This is an effective Arrhenius reduction over
each stated range, without an explicit separate atomic reservoir.
The temperature series identifies \(A_v=\mu\tau_f\exp(S_f/k_\mathrm B)\)
within this model; it does not separate \(\mu\) from \(S_f\).
The text lists \(F_0,F_v,\mu\exp(S_f/k_\mathrm B),E_f\) as
adjusted in Eq. (1) with imported \(\Delta l/l\) and \(\tau_f\).
\(\beta\) is determined from the low-temperature baseline.
The paper does not report all fitted coefficients, covariances,
objective weights, or a reproducible definition of its reported
\(\chi^2\). The archive transcribes the source; no new optimization
was performed.

- **Ni:** The near-linear baseline below about 970 K gives
  \(\beta=7.1\) with expansion from [6]. Imported
  \(\tau_f=1.73\times10^{-10}\) s ([7]); the fit gives
  \(E_f=1.55\pm0.05\) eV and \(\chi^2=1.29\). No CCR
  discontinuity was resolved at 618 K (below trapping onset).
- **Co:** Main cycled series traps from about 1020 K. Its fit
  uses FCC expansion extrapolated below the structural transition
  and a free lifetime from [7]; the Co lifetime value is
  not printed here. \(E_f=1.34\pm0.07\) eV and \(\chi^2=1.60\);
  the high-temperature saturation signal is poorly determined.
  No CCR change was resolved at 1388 K despite trapping. The
  inset uses Eq. (2) and expansion from [6];
  \(\beta=3.1\) describes both sides of the 693 K step.
- **Fe:** Expansion-only baseline quoted for 450–950 K in the
  discussion, distinct from the near-linear Fig. 3 description
  over 470 to about 970 K. The drop at 1183 K is about 15%
  **of the total trapping effect**, not 15% of CCR. The δ
  branch tends to a plateau and the authors regard BCC saturation
  as well defined. Their single BCC reduction uses α and δ,
  \(\beta=6.6\), \(E_f=1.60\pm0.10\) eV and
  \(A_v=(2\pm1)\times10^6\); no δ-only \(E_f\), \(\tau_f\), or
  trapping-rate calibration is given. For γ, both free and
  saturation endpoints are poorly constrained:
  \(E_f=1.40\pm0.15\) eV and \(A_v=(4\pm2)\times10^4\).
  The Curie transition at 1043 K did not show a detectable
  CCR discontinuity; this does not establish equal vacancy
  energetics below and above it.

The authors import \(S_f/k_\mathrm B=2.1\) from the
[Hatcher–Zeller–Dederichs harmonic calculation for α-Fe](Hatcher1979-vacancy-entropy.md#fe-interpretation-and-overlap)
[13], and \(\tau_f=1.10\times10^{-10}\) s from an
irradiated α-Fe study [14]. They report
\(\mu=(2.2\pm1.1)\times10^{15}\ \mathrm{s^{-1}}\), obtained from
the same BCC prefactor, and \(c_v=2.8\times10^{-4}\) at melting
from Eq. (3) with the same \(E_f\) and the imported entropy.
For illustration Eq. (3) with those rounded inputs gives
\(2.71\times10^{-4}\) at 1800 K and \(2.86\times10^{-4}\)
at 1810 K; no exact calculation temperature accompanies the
reported number, which is preserved. These numbers are conditional
comparisons. There is no direct measurement of \(S_f\), an absolute
δ vacancy fraction, or an independent vacancy \(C_p\) constraint.
The δ plateau independently corroborates the existence of a high-T
trapping signal seen in [Schulte's Doppler counts](Schulte1978-positron-annihilation.md#delta-iron-evidence-and-citation-overlap),
with a different observable and no cross-calibration.

## Tables and shared comparisons

[Table 1](Matter1979-table-1.csv), p. 136 (PDF p. 2), preserves
the authors' context for the structural and magnetic transitions.
Neither a nominal Curie label nor the center of a discontinuity
was read as a new equilibrium temperature. The Fe γ→δ entry
is 1663 K in Table 1, the introduction and the main discussion;
one phrase in §2.3 instead starts the high-temperature BCC
interval “from 1662.” Both readings are preserved; the phase
assignments use the drawn branches.

[Table 2](Matter1979-table-2.csv), p. 139 (PDF p. 5), labels
the BCC formation energy “α-Fe,” whereas §2.3 explicitly fits
both α and δ. There is one \(E_f\) per fitted parent structure
and no established individual evaluation temperature. The
authors give \(E_m=Q_\mathrm{SD}-E_f\). The printed α-Fe
migration energy of 0.85 eV uses the *paramagnetic* 2.45 eV
diffusion activation energy (footnote b), not the ferromagnetic
2.88 eV energy in footnote a. Formation/migration values are
converted with \(1\,\mathrm{eV/event}=96485.33212331002\,
\mathrm{J/mol\,events}\); the reported ± values have no
stated confidence convention. Migration estimates are secondary
reductions from the same \(E_f\) and external diffusion inputs;
their rounding is kept as printed. \(T=-1\) or \(P=-1\) in
disabled records are archival placeholders.

The earlier Ni estimates at 1.73 and 1.45 eV both cite [9].
The bibliographic abstract confirms they are two reductions of
Ni Doppler data (trapping model and empirical threshold
correlation, respectively), not independent Ni measurements
or a misassigned Ag energy. Table 2 omits the abstract's
±0.07 eV for the second value. The two γ comparisons from
[25] are the [same Schulte threshold correlations](Schulte1978-positron-annihilation.md#thresholds-and-energy-comparisons)
already archived. The diffusion value in [31] is shared by
both papers. The CSV preserves all secondary entries as
printed; these are not additional targets.

The 22 JSON records archive 241 original markers, 144 readable
reprocessed Fe markers, the transition labels and the fit and derived
energy summaries. They are disabled: stock ESPEI has no likelihood
for angular CCR or these vacancy reductions, and the transition
temperatures and reprocessed points are context or shared
evidence.

## Citation and overlap audit

| Refs. | Relevance and remaining scope |
| --- | --- |
| [1], [3–5], [16–17], [26] | Triftshäuser's *Positron Studies of Metals* (1975), Brandt's 1967 chapter, Connors–West (*Phys. Lett. A* **30**, 24), Bergersen–Stott (*Solid State Commun.* **7**, 1203), Seeger's two *Applied Physics* **7**, 85 and 257 papers, and [MacKenzie–Lichtenberger](https://doi.org/10.1007/BF00900459) are background and method guides. Baseline and capture models have different calibration requirements; see the [Stott–West audit](Stott1978-positron-temperature.md). |
| [2] | [Triftshäuser (1975)](https://doi.org/10.1103/PhysRevB.12.4634): angular-correlation baseline and trapping precedent; separate In, Pb, Al and Mg experiments. A known source of some Schulte calibration points. |
| [6–7] | Touloukian, Kirby, Taylor and Desai, *Thermophysical Properties of Matter*, vol. 12 (1975), secondary expansion curves. [Weisberg–Berko (1967)](https://doi.org/10.1103/PhysRev.154.249) supplies free-lifetime inputs for Ni/Co. Verify original expansion curve assignments and lifetime specimens before reuse. |
| [8–10] | [Wycisk–Feller-Kniepmeier (1976)](https://doi.org/10.1002/pssa.2210370124) and [1978](https://doi.org/10.1016/0022-3115%2878%2990293-3) primary Ni quench comparisons; check overlap. [Campbell–Schulte–Jackman](https://doi.org/10.1088/0305-4608/7/10/002) needs primary plots and selection of related analyses; some DOI metadata misprints Schulte's initials. [Söffge–Steichele–Stierstadt](https://doi.org/10.1002/pssa.2210420226) is the Ni Curie-region expansion source (Matter spells Steichele “Streichele”); verify the 0.495%/0.537% reference and the 5 K interval from that publication. |
| [11–12] | Edwards–Lipson, *J. Inst. Met.* **69**, 177 (1943); [Owen–Madoc Jones](https://doi.org/10.1088/0370-1301/67/6/302): Co polymorph and grain-size dependence. These do not establish phase purity in the cycled CCR scan. |
| [13–15] | The “In press” Hatcher–Zeller–Dederichs entry is [Phys. Rev. B **19**, 5083–5093](Hatcher1979-vacancy-entropy.md), a classical harmonic α-Fe calculation. [Hautojärvi et al.](https://doi.org/10.1016/0038-1098%2879%2990507-6) supplies the borrowed α-Fe free lifetime. [Schaefer et al.](Schaefer1977-iron-vacancies.md#citation-and-overlap-audit) is the independent Fe Doppler experiment behind the two copied Table 2 enthalpies; both BCC fits combine α and δ, and both BCC migration reductions reuse Hettich. |
| [18–20] | [Rice-Evans–Chaglar–El Khangi](https://doi.org/10.1103/PhysRevLett.40.716) for low-temperature In/Zn/Cd/Au and grain boundaries; [Lichtenberger–Schulte–MacKenzie](https://doi.org/10.1007/BF00883646) for Cd; [Segers–Dorikens-Vanpraet–Dorikens](https://doi.org/10.1007/BF00890720) for In. These are comparative signals under different conditions and detector responses. |
| [21–22] | [Triftshäuser–McGervey](https://doi.org/10.1007/BF00883748) for Cu/Ag/Au and [Hood–Schultz–Carpenter](https://doi.org/10.1103/PhysRevB.14.1503) for Zr/Ti/Ti–Zr. The approximate \(\beta\) analogy is not a common calibration. |
| [23–24] | [23] is “To be published,” with Fe–Ti and Fe–V specimens unspecified beyond a prose slope trend. No phase-resolved alloy CCR or fully specified composition is recoverable here. [24] is the separate [uranium article](https://doi.org/10.1016/0022-3115%2880%2990283-4); the 941/1048 K temperatures in §2.4 are cross-references. |
| [25], [27–31] | [Schulte et al.](Schulte1978-positron-annihilation.md) already archived. Table 2 borrows Ni diffusion from Bakker (*Phys. Stat. Sol.* **28**, 569) and Maier et al. (*Phys. Stat. Sol. (b)* **78**, 689), Co from Mead–Birchenall (*Trans. AIME* **203**, 994), α-Fe from Hettich–Mehrer–Maier (*Scr. Metall.* **11**, 795), and γ-Fe from [Heumann–Imm](https://doi.org/10.1016/0022-3697%2868%2990103-0). These constrain diffusion activation, not formation alone. |
