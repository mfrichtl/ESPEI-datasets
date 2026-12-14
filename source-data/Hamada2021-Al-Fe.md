# Hamada et al. (2021) — Al–Fe equilibria around η-Fe₂Al₅

Tetsuya Hamada, Masaya Higashi, Kodai Niitsu and Haruyuki Inui, “Phase
equilibria among η-Fe₂Al₅ and its higher-ordered phases,” *Science and
Technology of Advanced Materials* **22**(1), 373–385 (2021), published
28 May 2021, [DOI](https://doi.org/10.1080/14686996.2021.1915691).
The supplied accepted manuscript has SHA-256
`e2956bfeefb03897de0fdd822c723f4395986e8851625feff4668feb6638e6ee`.
Its printed page number is one less than the PDF page number. Tables 2–5
and the reaction assignments were cross-checked against the
[published full text and figures](https://pmc.ncbi.nlm.nih.gov/articles/PMC8168779/)
(PMCID PMC8168779; CC BY 4.0).

| Record | Selection | Rows |
| --- | --- | ---: |
| [Parent η EDS](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Hamada2021-table-4-parent-eta.json) | ζ/η at 800 °C and η/θ at 800 and 1000 °C | 3 |
| [DSC η solidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Hamada2021-table-2-eta-solidus.json) | Assigned single-phase η starts melting | 5 |
| [DSC liquidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Hamada2021-table-2-eta-liquidus.json) | Final disappearance of η into liquid | 15 |
| [DSC η/θ solvus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Hamada2021-table-2-eta-theta-solvus.json) | Single-phase η enters η + θ on heating | 8 |
| [Ordered η EDS](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Hamada2021-table-4-ordered-eta-held.json) | Disabled pending models for the ordered branches | 5 |
| [Qualified EDS](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Hamada2021-table-4-qualified-held.json) | Disabled: possible third phase or bulk/endpoint discrepancy | 3 |
| [Held DSC](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DSC_EVENT_T-Hamada2021-table-2-held.json) | Disabled ordered-variant events/intervals and unresolved or invariant melting onsets | 43 entries and interval bounds |

The specimens are binary Fe–Al. The authors arc-melted 99.99 wt.% Fe
and 99.99 wt.% Al under Ar, homogenized at 900 °C for one day, then
water-quenched. Fragments were annealed at 250–1000 °C for 0.5–60 days
in Ar-backfilled quartz and quenched again. The paper does not state the
absolute experimental pressure; the JSONs use nominal 101325 Pa without
pressure correction. Convert temperatures by \(T/\mathrm K=t/{}^\circ
\mathrm C+273.15\) and nominal or measured composition by
\(x_\mathrm{Al}=(\mathrm{at.\%\,Al})/100\), as appropriate.

| Source label | LC-steels ID | Zienert–Fabrichnaya ID |
| --- | --- | --- |
| ε | `CU5ZN8_D82` | `AL8FE5_D82` |
| ζ | `AL2FE_AP19` | `AL2FE` |
| η | `AL5FE2_OC24` | `AL5FE2` |
| θ | `AL13FE4_MC102` | `AL13FE4` |
| L | `LIQUID` | `LIQUID` |
| η′, η″, η‴, ηₘ | Source labels only; model definitions pending | No covering phases |

The solid endpoints are bulk phase compositions; no site fractions are
inferred in the initial CEF descriptions (ε 5:8, ζ 2:1, η 5:2 and θ
13:4). The primary standalone phase specification omits `LIQUID`
because LC-steels supplies the native liquid in its seed.

## EDS tie lines

[Table 4 transcription](Hamada2021-table-4.csv) preserves all 11 rows
and their nominal bulk compositions, anneals, phase order, EDS methods
and footnotes (accepted manuscript p. 25, PDF p. 26). Section 3.3
describes phase identification by selected-area electron diffraction
and the EDS profile averages illustrated in Fig. 7. Fig. 2 and Fig. 7
reuse these observations. No per-endpoint composition uncertainty is
reported.

- Rows 2, 10 and 11 represent parent η coexisting with ζ or θ. The
  measured endpoints bracket nominal bulk composition. The temperature
  assigned to the endpoints is the anneal, though the assay was ex situ.
- Rows 1, 4–6 and 8 are resolved pairs involving distinct ordered
  variants. The phase differences can be small (row 4 spans 0.11 at.%
  Al). Keep the as-reported precision and review uncertainty before
  choosing weights.
- Row 7 (`η‴ / θ (/ η′)`) reports η‴ at 72.69 and θ at 75.40 at.% Al.
  No composition is given for possible η′; the two assays neither prove
  a two-phase assemblage nor fix a three-phase invariant.
- Row 3 gives ζ at 66.00 and η at 68.86 at.% Al for nominal 69.0 at.%
  Al, 1000 °C. Row 9 gives η at 73.15 and θ at 76.10 at.% Al for
  nominal 73.0 at.% Al, 500 °C. The endpoints miss the nominal alloy
  compositions by 0.14 and 0.15 at.% Al, respectively. The values
  appear in both versions and the two ties are shown in Fig. 2(b).
  Hold them pending an independent bulk assay or clarification of the
  EDS uncertainty or specimen state.

## DSC boundaries and held events

[Table 2 transcription](Hamada2021-table-2.csv) preserves the 50 entries
in printed order (accepted manuscript pp. 21–23, PDF pp. 22–24).
All are heating assignments on material equilibrated at 250 °C.
Low-temperature DSC used 5 K/min to 500 °C; high-temperature DSC used
10 K/min to 1250 °C. Table 2 does not specify a uniform onset/peak
reduction or uncertainty for the whole table. It explicitly uses
approximation marks for five η‴ → η humps. For the selected boundary
rows, the nominal composition refers to the single-phase side of the
boundary, and the unmeasured partner composition is `null`.

- **Solidus:** use the lower ends of the five intervals at 70.0–71.2
  at.% Al explicitly assigned to `η → η + L → L`. The 69.0 at.% Al
  cell prints two lines (`ζ → η + ε → L` and `η + L → L`) in both
  versions. Its lower end conflates reactions and fixes no individual
  solid endpoint. At 71.4 at.% Al, Table 2 also identifies entry into
  `η + θ` at 1135 °C before the nominal η melting interval. The record
  does not document a return to single-phase η before the 1146 °C onset.
  Hold that lower end along with the eight θ-related onsets at
  71.5–73.0 at.% Al, where the specimen composition does not give a
  θ, η or liquid endpoint of the inferred reaction.
- **Liquidus:** use the upper end of all 15 melting intervals, including
  the separately printed final step at 69.0 at.% Al. Fig. 3(c) shows
  the lower and final effects separately at 72.6 at.% Al and labels the
  final effect `η + L → L`. These are nominal-bulk liquid endpoints;
  the source does not assay the residual solid.
- **η/θ solvus:** eight distinct `η → η + θ` temperatures, 1135 to
  900 °C at 71.4–72.6 at.% Al, are assigned in §3.1 and plotted as
  squares in Fig. 2(b). They give the η limit, without a measured θ
  endpoint.
- **Ordered reactions:** preserve all repeats and interval bounds.
  At 312 °C the authors assign `η′ → ηₘ + η‴` on heating; at 343 °C
  they assign `ηₘ → η + η″`. The 331 °C entry is a weaker, partly
  overlapped effect inferred to be `ηₘ + η‴ → η` (abstract, Table 2,
  §§3.1/3.4 and Fig. 2(a)). Section 5 instead says that η decomposes
  to ηₘ + η′ on cooling, in both versions. The rest of the paper and
  the topology of Fig. 2 favor η‴; the η′ wording is retained as a
  source inconsistency. The 250–343 and 312–331 °C entries describe
  intervals, and the η″/η‴ humps can bypass narrow two-phase regions.
  None of these temperatures measures the phase compositions of an
  invariant or the endpoints of the corresponding two-phase field.

For nominal 70.4 at.% Al, in-situ XRD in Fig. 8 shows superlattice
reflections at 350 °C that nearly disappear at 450 °C. Ex-situ patterns
after quenching from 450 and 800 °C show diffuse η″-like reflections.
Fig. 9's successive measurements reuse one specimen. These results
support phase assignments and partial ordering during quenching; they
cannot locate both sides of a narrow equilibrium boundary. Figure 2 is a
synthesis of the DSC, diffraction and EDS evidence, with guided curves,
so it supplies no additional independent points.

## Structural and calculated evidence

Table 1 is a structural summary from earlier work, with no new
equilibrium compositions. η′ is listed as monoclinic `mC44`. η″ is
modulated; the `oP284` entry applies specifically to the \(M=19\)
supercell refined by [Okamoto et al.](Okamoto2019-Al-Fe.md#local-single-crystal-refinement).
η‴ is incommensurate, and the ηₘ formula and Pearson symbol
are unresolved. These distinctions matter for choosing the phase models;
they do not specify a unique thermodynamic sublattice model.

Table 3 (accepted manuscript p. 24, PDF p. 25) gives lattice parameters
from **room-temperature ex-situ XRD**, referred to the orthorhombic parent
cell, including for ordered specimens. `WQ` denotes water quench from the
listed anneal. The last column is calculated parent-cell volume, not
volume per mole or a volume measured at the annealing temperature.
The 72.6 at.% Al / 250 °C specimen is explicitly multiphase (Fig. 4).

| Nominal at.% Al / anneal | a (nm) | b (nm) | c (nm) | Parent-cell volume (nm³) |
| --- | ---: | ---: | ---: | ---: |
| 70.4 / 250 °C-WQ | 0.7655 ± 0.0002 | 0.6417 ± 0.0002 | 0.4216 ± 0.0001 | 0.2071 ± 0.0002 |
| 71.4 / 250 °C-WQ | 0.7656 ± 0.0002 | 0.6414 ± 0.0001 | 0.4218 ± 0.0001 | 0.2071 ± 0.0002 |
| 71.4 / 800 °C-WQ | 0.7659 ± 0.0002 | 0.6412 ± 0.0002 | 0.4221 ± 0.0001 | 0.2073 ± 0.0002 |
| 72.6 / 250 °C-WQ | 0.7658 ± 0.0004 | 0.6412 ± 0.0003 | 0.4222 ± 0.0002 | 0.2073 ± 0.0003 |
| 72.6 / 800 °C-WQ | 0.7659 ± 0.0003 | 0.6412 ± 0.0002 | 0.4223 ± 0.0002 | 0.2074 ± 0.0002 |

A later molar-volume comparison would need the actual atoms per
parent-equivalent cell at the measured composition and state, including
channel occupancies; nominal `oC24` is not that denominator.

Table 5 (accepted manuscript p. 26, PDF p. 27) tabulates **calculated**
nominal at.% Al within η″ for a model of its antiphase boundaries
(APBs). \(M\) counts parent-cell repeats and \(\delta\) is the boundary
width in units of the parent repeat \(c\). The calculation assumes a
boundary of stoichiometric η composition and an abrupt change to the
η″ domain; the two limiting compositions are Fe₂Al₅ and Fe₃Al₇.
[Okamoto's calculated series](Okamoto2019-Al-Fe.md#calculated-period-series)
instead models a Fe₃Al₈-like boundary with different site-count
assumptions. Treat both series as model comparisons.
Blank cells below are blank in print.

| \(\delta/c\) \ \(M\) | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 71.43 | 70.71 | 70.48 | 70.36 | 70.29 | 70.24 | 70.20 | 70.18 |
| 3 | | | 71.43 | 71.07 | 70.86 | 70.71 | 70.61 | 70.54 |
| 5 | | | | | 71.43 | 71.19 | 71.02 | 70.89 |

Fig. 12 combines these calculations with diffraction-derived modulation
periods and a rough APB width estimate (~2.8 parent repeats, ~1.2 nm).
Section 4.2 points to Fig. 7(c) for the 70.8 at.% Al specimen; the
Fig. 7 caption locates it in (a), consistent with Table 4. The width
estimate is not an independent composition or equilibrium target.
Tables 3 and 5 remain here as structural and model provenance; any
quantitative future use requires its own validated comparison JSON.

## Validation and handoff

All 11 EDS rows and all 71 printed single temperatures or interval bounds
were checked against the source and accounted for once in the corresponding
JSON subset. `espei --check-datasets datasets` passed. The unchanged
[Zienert–Fabrichnaya comparator](Li2016-Al-Fe.md#validation-and-handoff)
was read with its recorded SHA-256 and the above phase crosswalk applied
in memory. Native ESPEI selected all 31 enabled rows and returned 31 finite
hyperplanes, 62 finite vertex driving forces and a finite likelihood.
Pycalphad issued its warning about the partitioned magnetic term of
`B2_BCC`. This preflight checks data selection and evaluability. Check
endpoint sensitivity and calculated phase boundaries separately once the
detached LC-steels candidate covers these phases, and keep the comparator
outside the fit objective.

## Citation audit and follow-up

Reference numbers below follow the published version. In the manuscript,
published [20–22] were [25–27], [24–31] were [28–31, 20–22, 24] in
that order, and [23] was [23]. Use the primary refinements for site
assignments: Burkhardt [12] and [Becker–Leineweber](BeckerLeineweber2018-Al-Fe.md) [17]
(`BeckerLeineweber2018AlFe`) for the parent channels and η″/η‴;
Okamoto [18–19] (`OkamotoOkumuraHigashiInui2017AlFe`,
`OkamotoHigashiInui2019AlFe`) and Becker [23]
(`BeckerAmirkhanyanKortusLeineweber2017AlFe`) for η′ and η″. The
published [18] citation inserts an extra prime on the parent η formula
in the title; the bibliography entry uses the original title. Becker's
conference poster [30] is the lead for ηₘ; the paper does not resolve that
structure. Neighboring-phase structure references [28, 29, 31] are
Stein, Vogel and Eumann (ε), Chumak et al. (ζ) and Grin et al. (θ).

The comparisons [13–16] cite Kattner–Burton
(`KattnerBurton1993AlFe`), Han, Li (`LiScherfHeilmaierStein2016AlFe`)
and Zienert–Fabrichnaya. Recover Han's own θ reaction and endpoints
before using it as an independent check. The papers by Zienert [21] and
Rank [22] contain their own η XRD and calorimetry; trace phase/order
states and avoid treating Hamada's discussion of those data as new
observations. References [1–3] are Fe-rich alloy reviews; [6] compares
magnetism and local disorder at interfaces. References [8–11] point to
coating reviews and primary interface evidence, with separate
[Al–Fe–Zn](future-sources/Al-Fe-Zn.md),
[Al–C–Fe](future-sources/Al-C-Fe.md) and
[Al–C–Fe–Si](future-sources/Al-C-Fe-Si.md) scopes. Hamada reports no
experiments in those systems. References [24–27] are APB analogies from
other alloy systems; their widths and segregation are not evidence for
Al–Fe. See the [Al–Fe checklist](future-sources/Al-Fe.md) for remaining
primary data and model comparisons.
