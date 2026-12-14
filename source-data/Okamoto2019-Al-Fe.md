# Okamoto, Higashi & Inui (2019) — η″-Fe₃Al₇₊ₓ structure

[Version of record](https://doi.org/10.1080/14686996.2019.1613174),
*Science and Technology of Advanced Materials* **20**(1), 543–556,
`OkamotoHigashiInui2019AlFe`. The supplied PDF covers all 14 printed pages
(`e9341341b33953bc686b0e81b369aa355f04d5a0d066c4878b6db410e4cafed5`,
SHA-256). The separate [supplement from NLM PubMed Central (PMC6566962)](https://pmc-oa-opendata.s3.amazonaws.com/PMC6566962.1/TSTA_A_1613174_SM5085.docx)
includes Figs. S1–S2 and Tables S1–S2
(`879b9894a62fd8061631c384a897b0d23483e7275798189ce0934b819a748fd4`,
SHA-256).

All six [JSON records](../datasets/2-binary/Al-Fe/evaluated/) are disabled:
the paper gives quenched structures, local crystallographic occupancies and
calculations. η″ is a source label pending model selection. ζ is `AL2FE_AP19`;
it occurs as a phase identification without a measured composition here.
Parent η corresponds to `AL5FE2_OC24`; the study's use of a parent framework
does not assign CEF site fractions or change that model.

## Diffraction periods after quenching

The two arc-melted alloys were made from 4N Al and Fe under Ar and sealed
under Ar for heat treatment. Each underwent either 900 °C for one day then
300 °C for 28 days, or 1000 °C for one day, followed by iced-water quenching
(§2, printed pp. 544–545, PDF pp. 2–3). SEM and TEM measurements were ex situ.

| Fig. 2 SEM/TEM/SAED panels | Nominal Fe (at.%) | Quenched from (°C) | Phases after quench | Approx. fringe spacing (nm) | SAED period, \(M\) |
| --- | ---: | ---: | --- | ---: | ---: |
| a/e/i | 30.0 | 300 | η″ | 6 | 15 |
| b/f/j | 30.0 | 1000 | η″ | 6 | 15 |
| c/g/k | 31.0 | 300 | η″ + ζ | 8 | 19 |
| d/h/l | 31.0 | 1000 | η″ + ζ | 8 | 19 |

In §3.1 (printed pp. 545–546, PDF pp. 3–4), splitting of superlattice
reflections yields periods of about 6.3 and 8.0 nm. \(M\) counts repeats
of the parent `Cmcm` \(c\)-axis. For the nominal 30.0 at.% Fe, 300 °C quench,
the STEM image shows twin domains about 3.16 nm thick, each 7.5 parent
repeats (§3.3.1, Fig. 5 and Fig. S1). Fig. S2 places the measured SAED
patterns beside the calculated \(M=15\) and \(M=19\) patterns. These
observations cannot locate the phase at the annealing temperatures, or
establish a 30–31 at.% Fe equilibrium solvus. They do not supply `ZPF`
rows. See [Hamada's quench checks](Hamada2021-Al-Fe.md#dsc-boundaries-and-held-events).

## Local single-crystal refinement

Table 2 (printed p. 550, PDF p. 8) and [Table S1 transcription](Okamoto2019-table-S1.csv)
describe **one η″ crystal**, sampled from nominal 31.0 at.% Fe quenched
from 300 °C and measured by SXRD at 300 K. The refinement gives `Pmcn`
(a setting of `Pnma`), \(a,b,c=0.76603(2), 0.64285(1), 8.01655(24)\) nm,
volume 3.9477 nm³, and Fe₂₀.₇₄Al₅₀.₂₆ per formula unit with \(Z=4\).
The reported Fe fraction is 29.2 at.%; diffraction did not measure a
bulk composition of 31.0 at.% Fe. The refined cell is `oP284`, specific
to \(M=19\). Its printed \(c\) is close to \(19(0.42184)=8.01496\) nm;
§3.3.2 calls the two lengths exactly equal. Keep both source cells.

Table S1 gives 52 distinct sites (19 Fe and 19 Al framework sites plus
14 channel sites). The channel sites are `4c`, and the refinement assumes
full occupancy of modeled positions, allowing Al/Fe exchange. The
dagger marks Al21–Al25 (parent Al2 equivalents); the double dagger marks
Al31–Al39 (parent Al3 equivalents). The Fe occupancies are complements
of the Al occupancies; only the Al entries carry printed e.s.d.s.
The 14 site fractions reproduce Table 2 without treating the group
averages as independent data:

$$
N_{\mathrm{Fe}}=76+4(1.391+0.349)=82.96,\qquad
N_{\mathrm{Al}}=284-N_{\mathrm{Fe}}=201.04,\qquad
x_{\mathrm{Fe}}=\frac{82.96}{284}\simeq0.29211 .
$$

Here \(N_i\) is an occupancy-weighted count of atoms per conventional
cell; 76 Fe and 152 Al are fixed framework counts. The two sums are
from Al2- and Al3-equivalent sites, respectively. From the printed
occupancies, the group means and sample spreads are 27.82 ± 11.87%
Fe for Al2-equivalent sites and 96.12 ± 6.54% Al for Al3-equivalent
sites. Keep §3.3.2's 27 ± 12% and 96 ± 7% as published. Al25, the
nearest site to the twin boundary in the authors' interpretation,
has 21.2% Fe; Al23 has still less (11.7%). Setting Al25 or every
Al3-equivalent site to Al-only is a model assumption. Fig. 7 STEM-EDS
locates Fe in the projected channel independently of SXRD, but gives
no independent site fractions. Table S1's fractional coordinates
and printed displacement numbers are preserved; the `pm²` heading
and displacement scale need verification before conversion or use.

## Comparison with Becker and Leineweber

Both descriptions stack parent cells along \(c\) and have a similar
mean spacing between occupied chain atoms. The refined Okamoto sequence
within each twin is `Al2/Al3/Al3`; near the twin boundary the sequence
changes. The [Becker–Leineweber](BeckerLeineweber2018-Al-Fe.md#ordered-composites)
powder refinements use an incommensurate composite and constrain the
channel Fe fraction from the disordered parent. Their rational
approximants have a wider range of local distances and lack Okamoto's
repeating occupied-site sequence within the twin.

| Table 3 column, printed p. 553 (PDF p. 11) | \(M\) | Mean ± reported spread (nm) | Min.–max. (nm) | Composition label and its scope |
| --- | ---: | ---: | ---: | --- |
| Okamoto SXRD | 19 | 0.29 ± 0.01 | 0.268–0.307 | 31.0 at.% Fe nominal alloy |
| Becker \(q=6/13\) approximant | 13 | 0.29 ± 0.02 | 0.256–0.323 | 29.3 at.% Fe; Becker's alloy and parent η are both 70.7 at.% Al |
| Becker \(q=10/21\) approximant | 21 | 0.29 ± 0.05 | 0.217–0.354 | 29.4 at.% Fe refers to the parent η at 70.6 at.% Al in a 68.5 at.% Al alloy |

The Becker values are reused, not new diffraction measurements in
Okamoto. The possible powder averaging of several discrete periods is
Okamoto's explanation for the disagreement, and remains a hypothesis.
Neither the local commensurate result nor the powder approximants
establish a single structure across the equilibrium η″ field. A direct
test would compare local and bulk diffraction on the same assayed
specimens with controlled quench history.

## Calculated period series

[Table 4](Okamoto2019-table-4.csv) (printed pp. 553–554, PDF pp. 11–12)
assumes pure Al at Al3-equivalent sites and at the nearest
twin-boundary Al2-equivalent sites, and 50:50 Al:Fe on other occupied
Al2-equivalent sites. The assumed Fe₃Al₇ motif and Fe₃Al₈-like boundary
give

$$
x_{\mathrm{Fe}}(M)=\frac{9M-3}{30M-2}.
$$

The atomic fraction of Fe here uses \(15M-1\) atoms per
modeled cell. The table lists 28.85–29.65 at.% Fe for odd \(M\) from 7
to 23. At \(M=19\) it gives 29.58 at.% Fe, versus 29.2 from the actual
SXRD refinement. At \(M=15\) it gives 29.46 at.% Fe, with no local SXRD
composition for that period. The footnotes associate periods with
specimens or earlier approximants; they do not turn the nine calculated
compositions into observations or establish equilibrium widths.

## Calculated motif

Table 1 (printed p. 548, PDF p. 6) reproduces Burkhardt's parent
structure and uses its coordinates to construct an unrefined `C2/m`
motif. [Supplementary Table S2](Okamoto2019-table-S2.csv) instead gives a
relaxed **calculated** `P2/m` Fe₃Al₇ motif. This DFT model localizes Al
and Fe on distinct `1a` and `1e` positions of the former `2a` pair,
breaking the base-centering translation by assumption. Site counts
give 9 Fe and 21 Al atoms. The supplementary method specifies VASP,
PAW/PBE, a 480 eV plane-wave cutoff, and a force threshold of
10⁻⁴ eV/Å. The relaxed cell volume (0.4055 nm³) is about 2% below
the transformed Table 1 geometry (0.4144 nm³). The supplement does
not give a formation energy or an independently measured motif
volume. The motif, the long-period SXRD cell and the idealized period
series are separate records.

## Citation audit and follow-up

- [15–24]: the Table 1 parent input is
  `BurkhardtGrinEllnerPeters1994AlFe`; [16] is
  `MihalkovicWidom2012AlFe` (calculated η/ζ evidence).
  [17] is `ZienertEtAl2016AlFe` (η-family Cp); [18–19]
  are [Stein–Palm](SteinPalm2007-Al-Fe.md) and [Han](Han2016-Al-Fe.md)
  (`SteinPalm2007AlFe`, `HanOhnumaKainuma2016AlFe`; [19] splits/misspells
  Ohnuma and Kainuma's names). [20] is Kubaschewski's historical chart;
  the Al–Fe citation elsewhere locates pp. 5–9, so check [20]'s p. 87
  against the edition. [21] is `LiScherfHeilmaierStein2016AlFe`.
  [22–24] are `BeckerAmirkhanyanKortusLeineweber2017AlFe`,
  `BeckerLeineweber2018AlFe` and `OkamotoOkumuraHigashiInui2017AlFe`.
  Review [22,24] as separate η′ refinements and check [22]'s reused
  parent data before counting independent evidence.
- [1–6,9–14] concern coating and mechanical applications. The
  Richards review [1], phase/defect studies [9,11–13], growth experiment
  [10] and coating leads [2,4,14] are tracked in
  [Al–Fe](future-sources/Al-Fe.md), [Al–Fe–Mg–Si](future-sources/Al-Fe-Mg-Si.md),
  [Al–C–Fe](future-sources/Al-C-Fe.md),
  [aluminized P91](future-sources/Al-C-Cr-Fe-Mo.md) and
  [Al–Fe–Zn](future-sources/Al-Fe-Zn.md).
  Reference [3] also covers the effect of Si and is tracked with the
  [carbon-steel coating studies](future-sources/Al-C-Fe-Si.md).
  References [5,6] describe coating performance; [7,8] concern
  resource supply. Takata [10] and [11] are distinct papers
  (`TakataEtAl2015AlFeMgSi`, `TakataEtAl2015AlFe`).
- [25–31] compare icosahedral packing and structural methods in
  [Fe–Zn](future-sources/Fe-Zn.md) and [Al–Fe–Zn](future-sources/Al-Fe-Zn.md).
  The PMC citation links for [25] and [26] repeat the same DOI;
  the correct keys are `OkamotoTanakaYasuharaInui2014FeZn` and
  `OkamotoYasuharaInui2014FeZn`, respectively. The Γ₂ structure [27]
  is `OkamotoInuiYasuharaYamaguchi2015AlFeZn`.
- [39–41] supply [Au–Cu](future-sources/Au-Cu.md) long-period diffraction
  analogues; [42–43] supply [Re–Si](future-sources/Re-Si.md) structure
  and displacement comparators. [32–38] and supplement [1] describe
  simulation, crystallographic tools and DFT methods; they do not
  add measurements of η″. There are no original results for another
  chemical system in the paper or the supplement.

## Validation

Checked the printed panel labels and Tables 1–4, the S1/S2 site
transcriptions, and the conversion from occupancy and multiplicity to
the SXRD composition. The S2 motif counts and monoclinic cell volume
match its tabulated stoichiometry and volume. All nine Table 4
site counts and Fe fractions match the site-count formula to printed
precision. `espei --check-datasets datasets` passes; the six new
records load with disabled records included and none enter default
selection. No fitting was performed.
