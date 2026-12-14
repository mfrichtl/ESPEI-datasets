# Han, Ohnuma and Kainuma (2016) — Al-rich Al–Fe equilibria

K. Han, I. Ohnuma and R. Kainuma, “Experimental determination of phase
equilibria of Al-rich portion in the Al–Fe binary system,” *Journal of
Alloys and Compounds* **668**, 97–106 (2016),
[DOI](https://doi.org/10.1016/j.jallcom.2016.01.215). The supplied accepted
manuscript has SHA-256
`0a14cfe8b4efddf8aea695858a89845b7280a3db671a168a5097e10573f02034`.
Manuscript pp. 1–11 are PDF pp. 2–12; the appended tables and figures use
the PDF page numbers below. Publication metadata and indexed text for
the key discrepancies in §3.3 and Table 4 were checked against the
[publisher record](https://www.sciencedirect.com/science/article/pii/S092583881630216X).
The full version of record was unavailable; the supplied PDF is the
transcription source.

| Record | Selection | Rows |
| --- | --- | ---: |
| [Table 2 diffusion interface](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-2-diffusion-interface.json) | B2/ε at 1150 °C | 1 |
| [Table 2 solid boundaries](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-2-annealed.json) | B2/ζ, ζ/η, η/θ and ζ limits adjacent to ε | 24 |
| [Table 2 θ/liquid](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-2-theta-liquid.json) | Valid θ assays from 700–1100 °C; liquid assays at 700 and 800 °C | 5 |
| [Table 3 B2 limits](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-3-b2-limit.json) | Unbracketed B2 assays adjacent to ε | 3 |
| [Table 4 solidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-4-solidus.json), [liquidus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-4-liquidus.json) and [solvus](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-4-solvus.json) | Assigned single-phase limits from DSC heating | 13 + 18 + 4 |
| [Table 2 single-phase assays](../datasets/2-binary/Al-Fe/evaluated/AL-FE-ANNEALED_PHASE_X_AL-Han2016-table-2-single-phase-held.json) and [600 °C row](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Han2016-table-2-below-eutectic-held.json) | Disabled: phase presence or unresolved Al-rich assignment below the eutectic | 8 + 1 |
| [Table 3 quenched lamellae](../datasets/2-binary/Al-Fe/evaluated/AL-FE-QUENCHED_EUTECTOID_X_AL-Han2016-table-3-eutectoid-held.json) | Disabled: bracketed assays of the quench products | 5 |
| [Table 4 held DSC](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DSC_EVENT_T-Han2016-table-4-held.json) | Disabled: invariants without phase assays and an unresolved reaction | 22 |
| [Table 5 summary](../datasets/2-binary/Al-Fe/evaluated/AL-FE-EVALUATED_PHASE_DIAGRAM_T-Han2016-table-5-invariant-and-congruent-held.json) | Disabled: derived comparisons | 7 |

## Phase and composition basis

| Source label | LC-steels dataset ID | Published TDB ID used in preflight |
| --- | --- | --- |
| α′-FeAl (B2) | `BCC_B2` | `B2_BCC` |
| ε-Fe₅Al₈ | `CU5ZN8_D82` | `AL8FE5_D82` |
| ζ-FeAl₂ | `AL2FE_AP19` | `AL2FE` |
| η-Fe₂Al₅ | `AL5FE2_OC24` | `AL5FE2` |
| θ-Fe₄Al₁₃ | `AL13FE4_MC102` | `AL13FE4` |
| (Al) | `FCC_A1` | `FCC_A1` |
| Liquid | `LIQUID` | `LIQUID` |

Table 1 (PDF p. 13) and the text identify ε as Cu₅Zn₈-type Fe₅Al₈; Tables
2 and 3 print ε-Fe₃Al₈. The raw tables preserve that spelling; the
phase identity follows Table 1 and the cited ε neutron studies. Table 1
uses the centered symbols `oS24` and `mS102` for η and θ; these are
the orthorhombic `Cmcm` and monoclinic `C2/m` phases already labeled
`AL5FE2_OC24` and `AL13FE4_MC102`. Its ζ prototype is listed as Fe₅Al₁₂
alongside formula FeAl₂; this source alone does not change the selected
ζ description. No site fractions or vacancy occupancies are inferred.
Each composition is an Al atom fraction \(x_\mathrm{Al}\), obtained
by dividing the reported at.% Al by 100. \(T/\mathrm K =
t/{}^\circ\mathrm C+273.15\). Absolute pressure was not stated; use
nominal 101325 Pa without adjustment.

## Anneals and diffusion couple

[Table 2](Han2016-table-2.csv) and [Table 3](Han2016-table-3.csv) (PDF
pp. 14–15) preserve all 39 and 5 rows in order, including specimen
compositions, holds and flags. The authors melted 99.99% Al and 99.9% Fe
under Ar, annealed in Ar-backfilled quartz with alumina separators and
quenched in iced water. The sealed Ti sheet for the diffusion couple
was a separate oxygen getter; it does not supply a ternary observation.
WDS assays (20 kV, 10 nA) averaged eight of ten points per phase after
dropping the extrema; the authors report 0.06–0.13 at.% Al scatter.
The post-DSC WDS checks differed from nominal composition by less than
0.3 at.% Al. These are method-level observations, not per-row fit weights.

Section 2.3 calibrates the area EDS mole fractions by

$$
x_\mathrm{Al}^{\mathrm{cal}}=0.2889(x_\mathrm{Al}^{\mathrm{EDS}})^3
-0.8591(x_\mathrm{Al}^{\mathrm{EDS}})^2+1.5701x_\mathrm{Al}^{\mathrm{EDS}}.
$$

Use the authors' already calibrated values where marked `*`; applying
Eq. (1) again would bias the endpoints. `[-]` denotes a phase present
but not reliably assayed and becomes a null endpoint. `(no phase)`
is separate phase-presence evidence and does not become an endpoint.

- **B2/ε:** at 1150 °C, extrapolated B2 and ε compositions are 53.2
  and 59.4 at.% Al from Fig. 7 and §3.2. The ε-side areal analyses
  covered 60 µm × 40 µm to average post-quench B2 precipitates and
  lamellae. The original ε near the interface is reconstructed from
  this local average and its gradient. Table 2 prints starting alloys
  47.0/66.0 at.% Al and a 2 h hold. Sections 2.2/3.2 and Fig. 7
  show 47.3/66.0, 12 h diffusion bonding and a terminal 1 h anneal
  at 1150 °C. Retain both accounts and one composition pair.
- **Quenched ε:** Table 3's bracketed assays are eutectoid lamellar
  compositions after quenching. Its three unbracketed B2 measurements
  in 56.0 at.% Al alloys constrain only the B2 side; the source's
  micrographs distinguish primary B2 from finer quench precipitates.
  Its ζ values 64.7 and 65.1 at.% Al repeat Table 2 rows 4 and 2 at
  the same anneals. The `eutectic` wording in the Fig. 6 caption
  conflicts with §3.1 and Table 3 identifying the lamellae as eutectoid.
- **θ/liquid:** retain the measured θ solid endpoints at 900, 1000 and
  1100 °C with liquid unknown. The authors rejected liquid composition
  measurements in this region because the quench structure was too
  coarse. The authors endorse calibrated area EDS liquid endpoints
  98.7 and 96.8 at.% Al at 700 and 800 °C. The unstarred 98.9 at.%
  Al cell at 600 °C lies below their Al-side eutectic. Hold the
  as-printed `θ / Liquid` row and do not infer equilibrium liquid or
  reassign that assay to FCC. Fig. 13's top image reads 1100 °C while
  the caption says 1000 °C/10 d; its 800 °C caption gives 15 d instead
  of Table 2's 720 h. Use tabulated holds for the composition rows and
  do not score the micrographs as additional points.

## DSC heating boundaries

[Table 4](Han2016-table-4.csv) (PDF p. 16) preserves 57 temperatures,
the left then right columns, with the `*` (He) and `#` (invariant)
flags. DSC used the Netzsch DSC-404C at 1–10 K/min with flowing
Ar or He, alumina sample/pan lids, and an oxygen trap. Calibration
used high-purity Al/Au/Ni; Au and Fe were reference-stage signals in
individual heating runs. The reported melting onset is the sudden
endothermic fall and completion is the tail. Individual rates are
unavailable for most rows. Fig. 9 shows Ar runs at 5 or 10 °C/min and
Fig. 10 shows He runs at 1 °C/min. The 66.5 at.% Al example in
Fig. 10 has no He star in Table 4; both labels are preserved without
assuming that the plotted and tabulated runs have identical metadata.
The labels within Figs. 9(c) and 10(d) agree with Table 4 (62.5 and
75.5 at.% Al), rather than their captions (64.0 and 77.5).

Use the nominal composition for the side where a single phase is about
to enter or has just left coexistence. The other endpoint is unmeasured.
The 52.0 at.% Al onset is labeled as B2 melting, close to the
B2/ε/liquid peritectic and within the scale of the nominal composition
uncertainty of the inferred branch join. The 53.0 at.% Al melting
arrest is assigned to ε → α′ + liquid despite lacking a `#`; it
supplies no phase endpoint. At 68.7 at.% Al the table says `η → ε + η`
at 1158.2 °C (also in the publisher's indexed Table 4), above the
reported ε–η eutectic. Fig. 11 places the marker near the η solidus.
Without the original run assignment, this event remains unresolved.
The ε branch solvus events and B2 solvus at 53.0 at.% Al have explicit
single-phase sides. Invariant arrests, including the 74.0 at.% Al
θ-related onset, remain in the comparison archive with their original
bulk compositions and flags.

## Invariant and congruent summary

[Table 5](Han2016-table-5.csv) (PDF p. 17) consolidates seven
author-derived diagram results. At the B2/ε/liquid peritectic it prints
51.9 at.% Al for liquid and 58.9 at.% Al for B2. The branches in
Fig. 8 give the opposite assignments (B2 on the Fe-rich side);
retain the printed pair in the archive pending confirmation. The ε
eutectoid composition 60.7 at.% Al is the intersection of the inferred
B2 + ε/ε boundary with the 1095.2 °C eutectoid isotherm, not a direct
ε assay. Li et al. estimated 60.9 at.% Al. The Al-side eutectic has
unknown liquid and FCC compositions in this table.

**θ formation.** Han reports liquid + η → θ on cooling at 1151.2 °C,
supported by separately resolved heating effects at 1150.9 and 1151.4
°C for Fe–71.5Al and Fe–72.7Al, and by four θ solidus observations
below the invariant (1150.3, 1146.2, 1146.1 and 1136.5 °C for
74.5–75.5 at.% Al). The single-phase θ micrographs at 1130/1145 °C
for Fe–74.0Al and the independent η/θ tie assays in Table 2 constrain
the Fe-rich θ edge. For the Fe–74.0Al heating event, Table 4 gives
1151.3 °C while §3.3 prints **1051.3 °C** and describes it as nearly
identical to 1151.2 °C. The publisher's indexed text retains the prose
value. The tabulated 1151.3 °C is retained as the arrest; the prose
value is a likely typographical error, not an additional event.
The Table 5 estimates of 71.4 (η), 74.3 (liquid), and 73.8 (θ) at.%
Al are diagram estimates, not assays at the invariant.

Han's η/θ tie at 800 °C is 72.6 / 75.5 at.% Al, versus Hamada's
72.20 / 75.21 and Li's annealed 72.8 / 75.6. At 1000 °C, Han gives
71.8 / 74.4, versus Hamada's 72.32 / 74.49 and Li's 72.5 / 74.6.
Retain the independent assay differences for a whole-source comparison.
Han's measured shift in phase widths does not establish a vacancy
mechanism. The Gibbs curves in Fig. 14 are schematic, and the citation
offered for vacancies, [28], concerns a Ti-bearing θ-type compound.

## Validation and follow-up

`espei --check-datasets datasets` passed. The
[Zienert–Fabrichnaya TDB](Li2016-Al-Fe.md#validation-and-handoff)
selected all 68 enabled rows, with finite target hyperplanes. It could
not evaluate the two θ vertices at 76.7 at.% Al (Table 2 rows 35–36):
the θ model's composition ceiling is 76.5 at.% Al. The unchanged
[Rank–Franke–Seifert TDB](https://orchid-project.org/data/databases/sgte-binary/AlFe-19Ran.tdb)
from the SGTE collection, SHA-256
`7b14112fd3ae4d9c28eeaf82bd014bac2dc7d01240864e033355e170ba74fb9e`,
allows substitution on both θ sublattices. With the in-memory crosswalk
above, native ESPEI returned 68 finite hyperplanes, 136 finite vertex
driving forces and a finite joint likelihood. Pycalphad warned about
the partitioned magnetic term in `B2_BCC`. This is an evaluability check.
Before using the data downstream, check endpoint sensitivity on a
covering LC-steels candidate and keep Han together if using it as a
whole-source holdout.

References [1] and [15] are the earlier
[Kattner–Burton evaluation](KattnerBurton1993-Al-Fe.md)
(`KattnerBurton1993AlFe`) and [Stein–Palm experiments](SteinPalm2007-Al-Fe.md)
(`SteinPalm2007AlFe`), which are replotted in Figs. 5, 8 and 11.
Gwyer–Phillips [2], Isawa–Murakami [3], Ageew–Vher [4], Osawa [5],
Black [6], Lee [7], Honda–Horikawa [8], Schürmann–Kaiser [9],
Lendvai [10] and Griger et al. [23] are earlier primary sources;
the [Al–Fe checklist](future-sources/Al-Fe.md) tracks their distinct
scope and possible reuse. Han's [5] citation is a different edition or
article from the 1933 Osawa entry cited by Li; check for a shared series.

Burkhardt [11], Grin [12], Stein et al. [14, 19], Vogel et al. [20]
and Chumak [21] are structural or alloy-system follow-up; keys for [19]
and [20] are `SteinVogelEumannPalm2010AlFe` and `VogelSteinPalm2010AlFe`.
[22] is Novák et al.'s in-situ diffraction study of phase formation
(`NovakEtAl2013AlFe`). Use
Ikeda [13] for the Fe-rich ordering evidence and [16–18] for the
Du, Sundman and Jacobs–Schmid-Fetzer model comparisons rather than
duplicate primary rows. Follow the separate
[Al–Fe–Si](future-sources/Al-Fe-Si.md) and
[Al–Fe–Zr](future-sources/Al-Fe-Zr.md) scopes for [16] and [14].
Coating studies [24–27] guide follow-up in
[Al–C–Fe](future-sources/Al-C-Fe.md) and
[Al–C–Fe–Si](future-sources/Al-C-Fe-Si.md) as well as the binary.
Yanson [28] (`YansonEtAl1995AlFeTi`) is a
[ternary structure lead](future-sources/Al-Fe-Ti.md); its substitutional
variant is not a binary vacancy measurement.
