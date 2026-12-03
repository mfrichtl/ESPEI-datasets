# Herlach et al. (1977): positron lifetimes and Doppler wings in Cd and Au

D. Herlach, H. Stoll, W. Trost, H. Metz, T. E. Jackman, K. Maier,
H.-E. Schaefer and A. Seeger, *Applied Physics* **12**, 59–67,
[DOI: 10.1007/BF00900069](https://doi.org/10.1007/BF00900069),
`Herlach1977CdAuPositron`. Verified the supplied nine-page PDF
(printed pp. 59–67). SHA-256:
`3b18f5c2e974855383d97379f180e86d467b603fb9fbaf21e923edbc3e33284a`.

## What transfers to Schaefer's Fe experiment

This is [Schaefer et al.'s ref. 12](Schaefer1977-iron-vacancies.md#citation-and-overlap-audit).
On p. 60 (PDF p. 2), Herlach defines \(W=N_{\rm wings}/N_{\rm line}\):
the numerator counts photons with
\(\lvert E_\gamma-511\,\mathrm{keV}\rvert>0.5p_Fc\) in both wings and
the denominator counts the whole annihilation line. Here \(p_F\) is
the Fermi momentum and \(c\) the speed of light. The fraction is
sensitive to core electrons; valence electrons contribute too.
In Cd, a Gaussian plus inverted-parabola decomposition of an
unfolded spectrum gives \(I_G=0.59\) at 100 K and \(W\simeq0.2I_G\).
These are Cd-specific and the latter is approximate; a Gaussian
fraction is not an absolute vacancy or core-annihilation fraction.

The Cd/Au apparatus uses digitally stabilized Ge(Li), a LABEN 8215
8k ADC, digital zero suppression instead of a biased amplifier,
and a reported 1.24 keV FWHM at the \(^{85}\)Sr 514 keV line and
10,000 counts/s. The simultaneous 497 keV \(^{103}\)Ru line monitors
resolution. Only for Cd does the paper explicitly use the line to
unfold the measured Doppler spectra (modified van Cittert iteration
[11, 12]). It gives neither spectra/counts nor numerical \(p_F\),
outer channel limits, full Doppler background prescription, or a
detector response for the later Fe run. Thus the *definition and
apparatus lineage* transfer; the numerical resolution, deconvolution
choice, absolute signal endpoints and capture rate cannot be assigned
to Fe. Do not substitute the Cd Gaussian scaling or combine this \(W\)
with the separately defined [Schulte \(S,W,D\)](Schulte1978-positron-annihilation.md)
or [Matter CCR](Matter1979-positron-angular-correlation.md).

Equation (16)'s \(4\times10^{-5}\,\mathrm{K^{-1}}\) is the fitted
relative slope of the **trapped Au \(W_t\)**, normalized at 1336 K:
\(W_t(T)=W_t(1336\,\mathrm K)[1+(4\times10^{-5}\,\mathrm{K^{-1}})(T-1336\,\mathrm K)]\).
Schaefer borrows this slope for a sensitivity trial. It is not a
measured Fe derivative. Herlach's low-temperature Au capture results
do not resolve a high-temperature Au capture law or constrain δ-Fe
formation entropy or vacancy occupancy.

## Specimens, observations and digitization

Pure-host FCC Au (99.999%) and HCP Cd (99.9999%) were well annealed.
The integrated technique [9] used about 10 μCi \(^{22}\)Na and allowed
both observables on the same material specimen. The surrounding He
gas is mentioned for cryostat runs; measurement pressure is unspecified.
Lifetime spectra use fast–slow coincidence, a digitally stabilized
symmetric spectrum, and routing by 1.28 MeV–511 keV coincidence.
Mean lifetimes come from background-subtracted centroid differences.
Prompt spectra from \(^{60}\)Co sources 30 cm apart calibrated time
increments, but their different gamma energies prevent absolute
time calibration for \(^{22}\)Na. Archive the plotted ps scale and
use lifetime changes, with no absolute free or trapped lifetime
assigned. The suggested \(^{68}\)Ge improvement was not applied.

Fig. 3 explicitly uses a single Au specimen across (i) annealed,
(ii) a 1010 K quench, (iii) a faster 1120 K quench and (iv) irradiation
at 180 K with 2.8 MeV electrons to \(2\times10^{17}\) electrons/cm².
The stable **host** phase remains FCC Au in all records; the
irradiated, quenched and recovery signals are non-equilibrium defect
observations. Fig. 3's annealed Au and Fig. 4's low-\(T\) Cd are
related to the equilibrium work in Figs. 1 and 2, respectively.
The paper gives no pairing key to establish duplication point by point;
do not use the views as independent experiments.

The [pixel transcription](Herlach1977-figures-1-4-pixels.csv) retains
419 readable marker centers. Coordinates are zero-based, local to the
`pdfimages -png` native 2475×3300 page crops listed below, with y
increasing down. A cross-shape and connectivity pass located candidates;
enlarged views were reviewed to distinguish plotted markers from guide
lines and to select and separate the Fig. 3 symbols. Omit inseparable
glyphs near axes, dense low-temperature groups, and overlaps along
model curves or through recovery. Fig. 3 quench-at-1120 K markers
are retained only through the clearly isolated branch; the later
cluster overlaps other branches. No fitted curve, Au expansion proxy
or Cd axial-ratio curve was sampled. No marker-level errors are shown.

| Series | Markers | Plotted T range | Locator |
| --- | ---: | ---: | --- |
| Au mean lifetime | 53 | 28–1303 K | Fig. 1, p. 61 (PDF p. 3) |
| Au \(W\) | 50 | 76–1245 K | Fig. 1 |
| Cd mean lifetime | 57 | 7–573 K | Fig. 2, p. 61 (PDF p. 3) |
| Cd \(W\), unfolded | 47 | 7–570 K | Fig. 2 |
| Au \(W\), quenched from 1120 K | 47 | 8–346 K | Fig. 3, p. 62 (PDF p. 4) |
| Au \(W\), quenched from 1010 K | 36 | 3–431 K | Fig. 3 |
| Au \(W\), irradiated | 30 | 22–358 K | Fig. 3 |
| Au \(W\), annealed detail | 46 | 5–705 K | Fig. 3 |
| Cd \(W\), low-\(T\) detail | 53 | 4–256 K | Fig. 4, p. 63 (PDF p. 5) |

Replay with unweighted linear T-on-x and ordinate-on-y fits. Round
to 1 K, 0.1 plotted ps and 0.0001 \(W\). These are transcription
conventions, not uncertainty estimates; do not snap endpoints to
4.2 K, melting or the nominal range of a prose comparison.
Use the uninterrupted segment of each axis for its observable;
do not interpolate through the broken axes or use the right
expansion axes in Figs. 3–4 for \(W\).

| Fig. | Crop `(left, top, right, bottom)` | \(x\) pixels | \(T\) ticks (K) |
| --- | --- | --- | --- |
| 1 | `315,445,1048,1475` | `109.5,301.5,493.5,685.5` | `200,600,1000,1400` |
| 2 | `1350,445,2128,1475` | `133,257,381,505,630,754` | `100,200,300,400,500,600` |
| 3 | `325,445,1322,1475` | `144.5,279.5,414.5,549.5,684.5,819.5,954.5` | `100,200,300,400,500,600,700` |
| 4 | `328,448,1064,1200` | `148,286,425,563,701` | `50,100,150,200,250` |

| Fig. and scale | \(y\) pixels | Ordinate ticks |
| --- | --- | --- |
| 1 lifetime left | `35.5,171.5,302.5,437.5,574.5,707.5` | `220,200,180,160,140,120` ps |
| 1 \(W\) right | `431,623,816,1008.5` | `.26,.28,.30,.32` |
| 2 lifetime left | `15,165,314.5,463.5,613,762.5` | `260,240,220,200,180,160` ps |
| 2 \(W\) right | `353,485,616.5,749.5,882,1012.5` | `.08,.09,.10,.11,.12,.13` |
| 3 \(W\) left | `39,233.5,427.5,621.5,815.5,1009` | `.290,.295,.300,.305,.310,.315` |
| 4 \(W\) left | `37,271.5,503.5,737.5` | `.116,.120,.124,.128` |

## Source reductions and their limits

**Low temperatures.** Below about 50 K the annealed signal shows
longer lifetimes and narrower lines. The authors also see the
narrowing in quenched Au and not in irradiated Au; they suggest
sample escape or channeling. This is not identified thermal-vacancy
trapping. Cd's 100–200 K correction is printed as
\(\mathrm{d}\ln W/\mathrm dT\simeq4.5\,\mathrm d\ln(a/c)/\mathrm dT\)
(Eq. (1)); adjacent prose talks about the reciprocal \(c/a\).
The plotted axial comparator in Fig. 4 is \(a/c\); preserve that
convention. In Au, the Fig. 3 expansion line from Nix–MacNair
is scaled to overlap \(W\) at 270–700 K, fails below 270 K, and
does not supply an independently measured \(W(T)\).

**Intermediate temperatures.** The authors interpret the slopes at
about 270–750 K (Au) and 200–350 K (Cd) as metastable positron
self-trapping. The Au Fig. 1 caption gives 300–700 K for the model
region. These are regimes, not precise trapping onsets. The staged
reduction fits the intermediate baseline first: simultaneous
least squares for expansion, self-trapping and vacancy trapping
was numerically unstable. Eqs. (2), (3a–b) and (5) give

\[
\begin{aligned}
f_f &= 1-f_{\rm st}=[1+AT^{-3/2}e^{-\epsilon_0/(k_BT)}]^{-1},\\
A &= V_A^{-1}\left(\frac{2\pi\hbar^2}{m_+k_B}\right)^{3/2}
       \prod_j\frac{\nu_j}{\nu'_j},\\
\lambda_{\rm nt}&=f_f/\tau_f+f_{\rm st}/\tau_{\rm st},\\
F_{\rm nt}&=\frac{(f_f/\tau_f)F_f+(f_{\rm st}/\tau_{\rm st})F_{\rm st}}
                  {\lambda_{\rm nt}} .
\end{aligned}
\]

Here \(f_f,f_{\rm st}\) are fractions of the non-vacancy-trapped
positron population, \(\tau_f,\tau_{\rm st}\) are lifetimes (s),
and \(F_f,F_{\rm st}\) are their values for the given observable \(F\)
(plotted ps or dimensionless \(W\)). \(\lambda_{\rm nt}\) is the
annihilation rate (s⁻¹); \(\epsilon_0\) is the energy of the
self-trapped **positron** relative to the lowest extended state
(eV per positron), and \(A\) is in K\(^{3/2}\). \(V_A\) is atomic
volume, \(m_+\) the effective positron mass, and \(\nu_j,\nu'_j\)
the free/self-trapped vibrational frequencies. Boltzmann's constant
\(k_B\) is in units matching the energies and \(T\) is in K.
[Table 1](Herlach1977-table-1.csv), p. 64 (PDF p. 6), reports the
two observable-specific baseline fits for each metal. The normalized
amplitude uses \(F_f\) at 4.2 K and \(F_t\) at melting. Cd allows
small temperature variation in \(\tau_f\) and \(W_f\) due to
anisotropic expansion. The fitted \(\epsilon_0\) and \(A\) are
positron baseline parameters, not Fe or host vacancy thermochemistry.

**Equilibrium vacancies.** For initially untrapped positrons the
single-vacancy-trap reduction uses Eqs. (10), (15):

\[
\begin{aligned}
C &= \exp(S^F_{1V}/k_B)\exp[-H^F_{1V}/(k_BT)],\\
b&=\sigma(T)C/(1+\nu_t\tau_t),\\
F(T)&=\frac{\lambda_{\rm nt} F_{\rm nt}+b F_t(T)}
                {\lambda_{\rm nt}+b}.
\end{aligned}
\]

\(C\) is the dilute monovacancy site fraction, \(H^F_{1V}\) and
\(S^F_{1V}\) are formation enthalpy and entropy per vacancy event
in the elemental parent structure, \(\sigma\) is the capture rate
per unit site fraction, \(\nu_t\) the escape rate (both s⁻¹),
and \(\tau_t\) the trapped lifetime (s). \(F_t\) is the trapped
signal. The Au fit settles at \(\nu_t=0\); adding a distinct
divacancy signal of greater contrast did not significantly improve
it. A linear \(W_t(T)\) does improve it (Eq. (16), above).
[Table 2](Herlach1977-table-2.csv), p. 65 (PDF p. 7), reports
two alternatives with similar least-squares fit quality:

| Assumed capture law | \(H^F_{1V}\) (eV/event) | \(\sigma\tau_f\exp(S^F_{1V}/k_B)\) |
| --- | ---: | ---: |
| Fast diffusion, constant \(\sigma\) | 0.88 | \(10\times10^4\) |
| Fast capture, \(\sigma\propto T^{-1/2}\) | 0.92 | \(7\times10^4\) at melting |

The capture law is selected within each fit, not determined by the
Au signal; the prefactor only identifies a product. The authors
prefer 0.92 eV using external quenching and equilibrium work [23].
Their \(S^F_{1V}/k_B=0.6\) is conditional on that comparison and
a small divacancy allowance near melting. No absolute capture
normalization, objective weights, fit covariances or Table 2
uncertainties are printed. No optimization was performed for this
archive. Cd's near-350 K rise is attributed to vacancy trapping,
but the authors explicitly withhold a Cd formation enthalpy
because the high-temperature statistics are poorer.

**Non-equilibrium Au.** Eq. (17) gives
\(\sigma(T)=[W_{i,q}(T)-W_{\rm eq}(T)]/
[\tau_f C(W_t-W_{i,q}(T))]\) for irradiated or quenched \(W_{i,q}\)
compared with annealed \(W_{\rm eq}\), assuming fixed \(\tau_f\),
\(C\) and \(W_t\) below recovery. The unknown \(C\) prevents absolute
capture calibration. The [§3.2 transcription](Herlach1977-section-3-2.csv)
preserves separate 50–270 K changes and power-law exponents:
irradiated \(-(4\pm6)\)% and \(n=-0.03\pm0.04\); quenched
\(+(14\pm4)\)% and \(n=0.09\pm0.02\). The paper gives one
quenched result without mapping it to an individual quench series.
The irradiated result is consistent with zero slope; the positive
quenched result is a distinct reduction despite the abstract's
generalization. For comparison, \(100[(270/50)^n-1]\) gives
−4.93% and +16.39% from the rounded exponents. No values were
changed to force equality between the two summaries. Defect clusters
are suggested for the quench dependence, which cannot be extrapolated
through recovery or into the high-temperature equilibrium regime.

The 20 JSON records archive the above as disabled evidence: stock
ESPEI has no likelihood for these detector observables, positron
model coefficients, or vacancy-event estimates. Series and associated
reductions share their underlying data as documented. Formation
enthalpies use \(1\,\mathrm{eV/event}=96485.33212331002\,\mathrm{J/mol\ events}\).
\(T=-1\) and \(P=-1\) are placeholders for unspecified values or an
aggregate fit rather than physical conditions.

## Citation and overlap audit

- **Doppler and lifetime lineage [1–2, 9–12]:** [Lichtenberger–Schulte–MacKenzie](https://doi.org/10.1007/BF00883646)
  and Lichtenberger's Waterloo thesis provide the predecessor
  Cd/other-metal work. The thesis year is 1974 here; Campbell cites
  1975. Check shared figures and the primary 368±5 K Cd onset
  lineage: Herlach describes a rise at about 350 K and does not
  print that threshold. [Herlach–Maier](HerlachMaier1976-integrated-source.md)
  gives the integrated-source geometry (p. 199 is the last page),
  an Au sectioning assay and a Cd source comparison; this paper is
  its announced Cd/Au follow-up. Exact specimen or spectrum reuse
  is unverified.
  [Crisp–MacKenzie–West](https://doi.org/10.1088/0022-3735/6/12/016)
  gives the lifetime instrumentation. [van Cittert](https://doi.org/10.1007/BF01391351)
  provides the general unfolding method, while Herlach–Ziegler is
  “to be published.” [Jackman–Lichtenberger–Schulte](https://doi.org/10.1007/BF00928137)
  is a separate published unfolding comparator, not an identified
  version of Herlach–Ziegler.
- **Competing baselines [3–8, 13, 15]:** Seeger's [self-trapping](https://doi.org/10.1007/BF00884216)
  and [capture-rate](https://doi.org/10.1007/BF00900321) papers are
  models. McGervey–Triftshäuser [4] is [Cu/Ag](https://doi.org/10.1016/0375-9601%2873%2990957-2);
  their [5] [expanded comparison](https://doi.org/10.1007/BF00883748)
  also includes Au. [Jamieson et al.](https://doi.org/10.1007/BF00884157)
  [6] and [Connors et al.](https://doi.org/10.1088/0305-4608/1/4/307)
  [7] are prior lifetime/expansion comparisons (separate from the
  Au quench paper [14]). [Kim–Buyers](https://doi.org/10.1088/0305-4608/6/3/002)
  [13] gives independent Cd angular correlation, agreeing with a
  *central* low-momentum sum computed by Herlach from the unfolded
  Cd spectra. That sum is not the archived wing fraction. Gemmell's
  [channeling review](https://doi.org/10.1103/RevModPhys.46.129) [15]
  motivates the speculative sub-50 K explanation, with no calibration.
- **Primary expansion [16–18]:** [Nix–MacNair](https://doi.org/10.1103/PhysRev.60.597)
  [16] supplies only the plotted Au expansion here; its Cu, Al, Ni
  and Fe interferometry are separate primary leads. Cd uses
  [McCammon–White](https://doi.org/10.1080/14786436508224923)
  [17] (also Mg and Zn) and [Feder–Nowick](https://doi.org/10.1103/PhysRevB.5.1244)
  [18]. The latter is *Phys. Rev. B* **5**, 1244–1253, 1972,
  also Kraftmakher [207]; an earlier Cd checklist incorrectly
  linked volume 2 and year 1970. The two solid expansion curves
  are rescaled or derived comparisons, with no extra direct
  expansion observations credited here.
- **Trapping, quenching and vacancy thermochemistry [14, 19–26]:**
  [McKee et al.](https://doi.org/10.1103/PhysRevLett.31.634) [14] and
  [Hall et al.](https://doi.org/10.1103/PhysRevB.12.1613) [24] give
  distinct quenched Au lifetime comparisons. Hall also reports
  equilibrium results; do not mix their \(T^n\) ranges. Mantl–Triftshäuser
  [25], *Verhandl. DPG (VI)* **11**, 652 (1976), is an unresolved
  cluster lead. Seeger [23], *Crystal Lattice Defects* **4**, 221
  (1973), is the secondary Au formation/entropy guide. Trace the
  original quench/expansion rows and any overlap with the
  [Schulte Table 1](Schulte1978-positron-annihilation.md#primary-and-secondary-leads)
  **dilatometric** Au comparator of 0.92 eV (different lineage
  from Herlach's fitted Doppler 0.92 eV). Frank–Seeger [19],
  Seeger [20], Goland–Hall [21], Flynn–Stoneham [22] and Hodges
  [26] are model or method sources for trapping, escape and hopping.

Only Au and Cd have original observations in this paper.
The cited Cu, Ag, Al, Ni, Fe, Mg and Zn measurements are leads
to their own papers. No Fe \(W\) points or Fe fit parameters
are inferred from the Cd/Au setup.
