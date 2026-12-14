# Li et al. (2016) — Al-rich Al–Fe phase equilibria

Xiaolin Li, Anke Scherf, Martin Heilmaier and Frank Stein, “The Al-Rich
Part of the Fe-Al Phase Diagram,” *Journal of Phase Equilibria and
Diffusion* **37**(2), 162–173 (2016), [DOI](https://doi.org/10.1007/s11669-015-0446-7).
Published online 19 January 2016. The inspected [MPI-hosted publisher PDF](https://www.mpie.de/3572096/2016-01-19_phase_equilibria_and_diffusion_the_al-rich_part_of_the_fe-al_phase_diagram.pdf)
is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); SHA-256:
`2ce7f37cffdff6bac7c028c56ad21b59fe4a33c8463a1a208924c29b311703f4`.
PDF p. 1 is printed p. 162. The original experiments are all binary:
the Ti filings in the diffusion-couple setup are separate oxygen getters.

| Record | Scope | Rows |
| --- | --- | ---: |
| [Table 7 HT](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Li2016-table-7-annealed.json) | Annealed bulk alloys; two EPMA endpoints per tie line | 11 |
| [Table 7 DC](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Li2016-table-7-diffusion-interfaces.json) | Local solid–solid interfaces in diffusion couples at 800 and 850 °C | 5 |
| [Table 6 DTA](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Li2016-table-6-melting-boundaries.json) | Nine assigned liquidus points and an η solidus; one known endpoint each | 10 |
| [Fig. 3 DTA](../datasets/2-binary/Al-Fe/zpf/AL-FE-ZPF-Li2016-fig-3-epsilon-region.json) | Seven liquidus, seven ε solidus and six ε solvus markers; one known endpoint each | 20 |
| [Held DTA](../datasets/2-binary/Al-Fe/evaluated/AL-FE-DTA_EVENT_T-Li2016-held.json) | Unassigned liquidus points and invariant temperatures without measured endpoints | 16 |

In these records FeAl is ordered `BCC_B2` and (Al) is `FCC_A1`.
The four Al-rich compounds use the LC-steels phase IDs:

| Source phase | Dataset and LC-steels ID | Zienert–Fabrichnaya TDB ID |
| --- | --- | --- |
| ε-Fe₅Al₈ | `CU5ZN8_D82` | `AL8FE5_D82` |
| ζ-FeAl₂ | `AL2FE_AP19` | `AL2FE` |
| η-Fe₂Al₅ | `AL5FE2_OC24` | `AL5FE2` |
| θ-Fe₄Al₁₃ | `AL13FE4_MC102` | `AL13FE4` |

The phase IDs do not assign sublattice site fractions to these bulk
compositions. Use \(x_\mathrm{Al}=(\mathrm{at.\%\,Al})/100\)
and \(T/\mathrm K=t/{}^\circ\mathrm C+273.15\). Preparation,
heat treatment and DTA used Ar; the pressure in JSON is nominal
101325 Pa with no pressure correction.

## Specimens and protocols

Table 4 (p. 166, PDF p. 5) reports the 19 analyzed alloys below. VIM =
vacuum induction melting; LM = levitation melting; AM = arc melting.
The listed hold times identify specimens and do not identify
separate composition measurements when Table 7 reports an average.
All alloys were also examined as cast; those phase identifications and
Fig. 2/4/5 micrographs are supporting evidence for reaction paths.

| Bulk EPMA at.% Al | Melt | Additional anneals (°C/h) |
| ---: | --- | --- |
| 57.3 | VIM | — |
| 59.0 | VIM | 1000/216 |
| 59.7 | VIM | 900/168 |
| 60.9 | VIM | 800/48; 1000/36 |
| 61.2 | VIM | — |
| 62.6 | VIM | 1000/6 |
| 63.6 | VIM | 800/500; 600/1856 |
| 64.4 | AM | — |
| 66.8 | LM | 900/840 (single phase ζ) |
| 68.0 | VIM | 600/5000; 800/200; 1000/100; 1100/50 |
| 69.4 | VIM | 800/200; 1000/100 |
| 70.3 | AM | — |
| 71.7 | LM | — |
| 72.9 | AM | — |
| 74.2 | VIM | 600/5000; 800/200; 1000/100; 1100/50 |
| 74.5 | LM | — |
| 74.9 | VIM | 800/200; 1000/100 |
| 76.7 | AM | — |
| 78.9 | AM | — |

Table 5 (same page): the Fe-50Al/pure-Al couples were annealed at
620 °C/5 h (solid–solid, observed B2/η/θ/Al), 800 °C/48 h
(solid–liquid, observed B2/ζ/η), and 850 °C/2 h (solid–liquid,
observed B2/ζ/η/θ/Al). All were furnace-cooled. WDS EPMA used pure
element standards, 15 kV and 20 nA, and diffusion profiles used
1 μm steps. DTA used alumina crucibles, 1, 5 and 10 °C/min heating and
at least two heating/cooling cycles per sample. Reported calibration
accuracy was ±1 °C; a per-marker rate is not given for Fig. 3.

## Table 7 phase limits and tie lines

As printed on p. 170 (PDF p. 9), in at.% Al; `—` indicates no
reported endpoint. The table gives ±0.5 at.% accuracy and publishes
averages when there is more than one value for the same condition.

| Row | °C | Method | B2 rich | ζ lean | ζ rich | η lean | η rich | θ lean | θ rich | Al |
| ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1100 | HT | — | — | 66.4 | 69.2 | — | — | — | — |
| 2 | 1000 | HT | 51.8 | 64.9 | 66.7 | 70.0 | 72.5 | 74.6 | — | — |
| 3 | 900 | HT | 51.5 | 65.3 | — | — | — | — | — | — |
| 4 | 850 | DC | 50.9 | 65.5 | 66.8 | 70.2 | 72.9 | 76.5 | 76.9 | — |
| 5 | 800 | HT | 51.8 | 65.9 | 66.8 | 69.9 | 72.8 | 75.6 | — | — |
| 6 | 800 | DC | 51.7 | 65.6 | 66.9 | 70.1 | — | — | — | — |
| 7 | 620 | DC | 49.2 | — | — | 69.9 | 72.5 | (76.4)(a) | (76.5)(a) | 99.8 |
| 8 | 600 | HT | 52 | 65.2 | 66.7 | 70.7 | 73.1 | 76.3 | — | — |

(a) Very thin diffusion layer.

The 620 °C B2/η contact bypasses slow-growing ζ and is not a stable
tie line. Both θ bounds in this couple are marked as thin-layer
measurements and their 0.1 at.% difference is well below the quoted
accuracy. Hold that entire couple as raw interface evidence. At
850 °C the θ-rich bound lacks a measured in-run liquid counterpart;
the Al region photographed after furnace cooling supplies no
high-temperature liquid assay. Preserve this loose endpoint in the
transcription. For the three interior solid interfaces at 850 °C,
use Table 7 rather than overlaying the individual Fig. 9 profile
(which labels B2 51.6/ζ 65.8, ζ 67.3/η 70.2, η 73.1/θ 76.5,
and θ-rich 76.9 at.% Al). These are local equilibria in one couple.

Table 8 (same page) reports illustrative powder-XRD results on the
already identified annealed specimens. Keep its EPMA values alongside
the structural measurements; they are not additional ties on top of
Table 7. XRD measurement temperature is unreported; the temperatures
below are prior holds. Cell lengths are in nm, angles in degrees,
and volumes in nm³.

| Bulk at.% Al; °C/h | Phase | Phase at.% Al | a, b, c | α, β, γ if stated | Cell volume |
| --- | --- | --- | --- | --- | --- |
| 62.6; 1000/6 | B2 | 51.7(5) | 0.2906(4), —, — | — | 0.245(1) |
| 62.6; 1000/6 | ζ | 65.0(2) | 0.4850(4), 0.6463(5), 0.871(1) | 88.20(5), 74.36(5), 82.99(6) | 0.2610(2) |
| 69.4; 800/200 | ζ | 66.8(2) | 0.4872(6), 0.6520(6), 0.874(1) | 87.19(5), 74.28(7), 83.20(6) | 0.2653(3) |
| 69.4; 800/200 | η | 70.3(1) | 0.7647(3), 0.6414(3), 0.4208(2) | — | 0.2064(1) |
| 74.2; 800/200 | η | 72.8 ±0.2 | 0.7657(2), 0.6404(2), 0.4229(1) | — | 0.20739(6) |
| 74.2; 800/200 | θ | 75.8 ±0.1 | 1.5496(5), 0.8052(6), 1.2477(8) | —, 107.69(4), — | 1.483(1) |

The B2 volume is retained as printed; the cubic length implies
approximately 0.02454 nm³. Do not use the printed volume as a target.
Table 1 is a structure summary from refs. [4–9], not new XRD results.
Fig. 8 corroborates the ζ/η phase assignment on annealed Fe-69.4Al.

## Table 6 and the invariant arrests

Table 6 (p. 169, PDF p. 8), in printed alloy order. Parentheses give
the stated accuracy in °C. The authors used tangent-onset temperatures
for arrests and combined heating/cooling analysis for liquidus
temperatures. Fig. 6 (p. 168, PDF p. 7) shows 1 °C/min heating
examples; individual rates are not assigned to all Table 6 entries.

| Row | Bulk at.% Al | ζ ⇌ η + ε | L ⇌ η + ε | L + η ⇌ θ (tentative) | L ⇌ θ + Al | Liquidus | Other |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 66.8 | 1145(1) | 1156(2) | — | — | 1167(4) | |
| 2 | 68.0 | 1145(1) | 1155(1) | — | — | 1159(3) | |
| 3 | 69.4 | — | 1155(1) | — | — | 1158(4) | |
| 4 | 70.3 | — | — | — | — | 1158(2) | 1156(1): η ⇌ L + η |
| 5 | 71.7 | — | — | 1150(1) | — | 1157(3) | |
| 6 | 72.9 | — | — | 1151(1) | — | 1154(4) | |
| 7 | 74.2 | — | — | 1150(1) | — | 1153(4) | |
| 8 | 74.5 | — | — | 1150(1) | — | 1153(4) | |
| 9 | 74.9 | — | — | 1149(1) | — | 1152(4) | |
| 10 | 76.7 | — | — | — | 653(1) | 1150(3) | |
| 11 | 78.9 | — | — | — | 654(1) | 1136(3) | |

The 70.3 at.% Al entry printed under the ε–η eutectic is explicitly
assigned to η melting onset. The Fe-68.0Al and Fe-76.7Al liquidus
points lie near different branch joins in Fig. 7 and are held.
At 71.7–74.9 at.% Al the liquidus is on the authors' η branch;
the arrest below it is separate. The θ peritectic near 1150 °C
is favored by the Fe-72.9Al as-cast dendrites and matrix, but a
near-congruent alternative is within thermal resolution (§3.2).
None of these arrests identifies the three phase compositions.
The Fe-69.4Al absence of the ζ peritectoid peak brackets the η
endpoint with the Fe-68.0Al result; it supplies no measured endpoint.

Table 2's “this work” column gives, in order, **1231**, **~1158**,
**1155**, **1150**, **1145**, **1095**, and **654 °C** for ε
formation, η congruent melting, the ε–η eutectic, θ formation, the
ζ peritectoid, the ε eutectoid, and the Al-side eutectic. The
conclusion instead gives an estimated η congruent point of
1159 °C at 71.4 at.% Al. Preserve both estimates in this audit.
The Table 2 summaries and Fig. 7/10 labels do not add observations
to the individual measurements. The other Table 2 columns are
literature evaluations; Table 3 is four CALPHAD comparisons
(its Du et al. θ value assumes congruency, and Jacobs–Schmid-Fetzer
list two ε eutectoid predictions). Fig. 1 is a Kattner–Burton
diagram with literature observations, Fig. 7 reuses Table 6, and
Fig. 10 combines primary results into interpreted curves. No
additional measurements were extracted from these figures.

## Figure 3 DTA of the epsilon field

Fig. 3 (p. 167, PDF p. 6) has DTA markers for transitions into
and out of single-phase ε and liquid. Digitize only the resolvable
blue marker centers, grouped by branch and ordered by increasing
composition. The [pixel transcription](Li2016-fig-3-dta.csv) uses
`pdftoppm -f 6 -l 6 -r 420 -x 425 -y 2500 -W 1270 -H 1150 -png`
with the PDF above. Pixel coordinates start at the crop's upper left.
Linear axis calibration: x = 18 and 1207 px at 56 and 66 at.% Al;
y = 78 and 995 px at 1260 and 1080 °C. Round the recovered
temperatures to the nearest °C and compositions to 0.1 at.% Al
(matching Table 4). The plotted horizontal bars are about ±0.5 at.%;
vertical bars vary by marker and should not be replaced with the
digitizing resolution or treated as fit weights.

The 59.7 at.% liquidus marker at about 1229 °C is close to the
1231 °C peritectic join. Skip it, the nearby marks merging with the
1231 °C arrest, and the cluster by the 64.4 at.% upper ε boundary
where symbols overlap. Use the two study-level invariant
temperatures (1231 and 1095 °C) in the held archive rather than
reading horizontal arrest series off the plot. The fully lamellar
Fe-60.9Al specimen gives the paper's inferred ε eutectoid
composition (60.9 at.% Al), a direct challenge to the old
`~71` printed cell in [Kattner–Burton](KattnerBurton1993-Al-Fe.md).
It is a bulk/microstructure inference rather than an in-situ phase
assay. Fig. 2(d) reuses the authors' ref. [35]. The extrapolated ε
width is 56.0–64.5 at.% in §3.1 and 56.0–64.4 in the
conclusions; neither width is encoded as a measured tie line.

## Validation and handoff

The PDF hash, row counts and order, units, null endpoints, digitizing
calibration and bibliography were checked. All five files load with
`include_disabled=True`; the usual loader selects four.
`espei --check-datasets datasets` passed. The LC-steels ID update changed
only the phase lists and `ZPF` endpoint names; the observations and
eligibility flags were verified against the original JSONs.

The active ZPF records were checked with ESPEI's native `get_zpf_data`
and `calculate_zpf_error` using the published
[Zienert–Fabrichnaya TDB](https://orchid-project.org/data/databases/sgte-binary/AlFe-18Zie.tdb)
from the SGTE/ORCHID archive (SHA-256
`7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`),
with the compound IDs mapped using the table above and `BCC_B2` mapped
to `B2_BCC` in memory. The binary phase
scope was `LIQUID`, `FCC_A1`, `A2_BCC`, `B2_BCC`, `AL2FE`,
`AL5FE2`, `AL13FE4`, `AL8FE5_D82`. All 46 two-phase rows were
selected and had finite target hyperplanes, two finite driving
forces each, and a finite joint likelihood. This checked the
schema and likelihood path on a covering database; repeat the
sensitivity and phase mapping checks on the detached LC-steels
candidate. pycalphad warned about partitioned B2 magnetic energy
in this TDB. The held temperatures need a separate event-temperature
comparison with explicit reaction hypotheses. No assessment selection
or weight was set. Use Han et al. for an independent check of
θ formation and homogeneity; use Hamada et al. to resolve the
low-temperature η-family scope.

## Cited evidence and follow-up

The [Al–Fe checklist](future-sources/Al-Fe.md) tracks the primary,
review and assessment leads. Ref. [14] is `GwyerPhillips1927AlSiFe`,
with [Al–Si](future-sources/Al-Si.md) and
[Al–Fe–Si](future-sources/Al-Fe-Si.md) records to trace.
Ref. [26] is `KattnerBurton1993AlFe` (Li prints 1992); the supplied
chapter edition was verified separately. Ref. [29] is
`SteinPalm2007AlFe` and is already incorporated in parts of ref. [28].
Ref. [36] uses `HoehneEtAl1990DSCTemperatureCalibration`; the printed
title adds “Differential” to the indexed title.
Refs. [5] and [6] may share ε neutron evidence; compare runs before
counting independent occupancies. Ref. [16] is A. Osawa (1933),
distinct from Isawa–Murakami [13]. Ref. [23] is *J. Mater. Sci.
Lett.* **5** (the paper omits “Lett.”); ref. [30] spells the
author Seierstein, while the SGTE index lists Seiersten. Ref. [17]
gives pp. 53–65 versus pp. 53–63 in Kattner–Burton; verify the final
page from the original. Ref. [34] also has the DOI `10.3139/146.017985`
in the publisher's reference list; use the current publisher DOI
`10.1515/ijmr-2004-0096` for the same article.
Ref. [35] cites the same microstructure campaign and sometimes
different wet-chemical assays on other specimen pieces; avoid
pooling those compositions with Li's EPMA values as independent
tie lines. Ref. [37] is `Hoehne1991DSCCalibration`.

Cross-system leads: [Al–Fe–Ni](future-sources/Al-Fe-Ni.md) [17],
[Fe–P](future-sources/Fe-P.md) [21], [Al–Fe–Si](future-sources/Al-Fe-Si.md)
[31], [Al–Fe–Zr](future-sources/Al-Fe-Zr.md) [34] and
[Al–Co](future-sources/Al-Co.md) [38] (the cited liquidus-analysis
method and separate CoAl observations). Gwyer's survey [11] and the
compound isolation study [20] cover separate binary alloys, tracked
under [Al–Cd](future-sources/Al-Cd.md), [Al–Co](future-sources/Al-Co.md),
[Al–Cu](future-sources/Al-Cu.md), [Al–Mg](future-sources/Al-Mg.md),
[Al–Ni](future-sources/Al-Ni.md) and [Al–Pb](future-sources/Al-Pb.md).
Their primary data are absent from this paper. No verified
measurement in another system was available to extract here.
