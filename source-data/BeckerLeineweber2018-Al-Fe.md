# Becker & Leineweber (2018) — channel occupation in Al–Fe η phases

Hanka Becker and Andreas Leineweber, “Atomic channel occupation in
disordered η-Al₅Fe₂ and in two of its low-temperatures phases, η″ and
η‴,” *Intermetallics* **93**, 251–262 (2018),
[DOI](https://doi.org/10.1016/j.intermet.2017.09.021),
`BeckerLeineweber2018AlFe`. The supplied 12-page Elsevier article-in-press
snapshot has SHA-256
`39555002991eeaf9b596fad3944720f98b237ad0f8a721172c6ec59c81084641`.
The printed and PDF page numbers coincide in this snapshot. The issue
metadata are listed by the [authors' institution](https://tu-freiberg.de/en/fakult5/iww/publications/publications-2018)
and [publisher](https://www.sciencedirect.com/science/article/abs/pii/S0966979517307975).

| Source | Archived structural comparison | Coverage |
| --- | --- | --- |
| [Table 1](BeckerLeineweber2018-table-1.csv), p. 4 | [Parent η occupancy JSON](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CHANNEL_FE_OCCUPIED_FRACTION-BeckerLeineweber2018-table-1.json) | All six refinements of two diffraction patterns |
| [Tables 3–4](BeckerLeineweber2018-tables-3-4.csv), p. 7 | [η″ modulation JSON](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CHANNEL_MODULATION_Q-BeckerLeineweber2018-table-3.json) and [η‴ modulation JSON](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CHANNEL_MODULATION_Q-BeckerLeineweber2018-table-4.json) | All five specimen columns: alloy and parent-η compositions, phase assemblages and volume fractions, both subsystem periods and modulation components. Atomic coordinates, displacement amplitudes and profile diagnostics in these two tables were not digitized. |

The records are disabled because these crystallographic observables have
no stock ESPEI likelihood or LC-steels channel-site mapping. The paper
reports binary experiments only. It supplies neither direct
thermochemistry nor measured equilibrium endpoint pairs. Figure 9
combines phase identifications of quenched specimens with schematic field
edges; the authors flag chemical inhomogeneity and strain as possible
causes of multiphase patterns. The edges and the 750/350/250 °C annealing
levels are not additional boundary temperatures. Figures 2, 7 and 8 are
not digitized: they illustrate diffraction refinements and derived
structures, distances and volumes rather than independent experiments.

The compact alloys were homogenized at 1000 °C for 120 h and 750 °C
for 48 h. Milled powders were stress-relieved at 750 °C for 24 h in
evacuated silica and water-quenched; later treatments were 350 °C
for 332 h and 250 °C for 624 h, followed by water quenching. Section 2.1
describes Ar adjusted to normal pressure at the target temperature for
the heat treatments, with the stated evacuation for powder stress
relief. These conditions describe specimen preparation. The reported
P-XRD and SAED are ex situ and no exact diffraction measurement
temperature or pressure is given. `T = -1` and `P = -1` are archive
indices. The source reports atomic and volume percentages; only the
composition index `X_AL` is divided by 100 in the JSONs.

## Disordered parent eta

The authors retain the Cmcm Al₂Fe framework and refine its partly
occupied Al(2) and Al(3) channel sites. Table 1's heading calls 70.6 and
73.0 at.% Al “alloy composition,” but §3 and its footnote 2 identify
these as *parent η phase* compositions from Ref. [28], with bulk alloys
at 68.5 and 73.2 at.% Al containing ζ and θ, respectively. The
refinements reuse diffraction patterns and compositions from [28];
the 71.2 at.% Al pattern was excluded for insufficient crystallite
statistics. Neither Table 1's constrained inputs nor their recovery
by refinement constitute new phase assays.

The free-composition Al-only model yields 73.9 and 73.4 at.% Al. At
70.6 at.% Al, fixing that model to the known composition worsens
the profile residual from 11.19 to 17.27, whereas including channel Fe
at the same fixed composition gives 11.05. At 73.0 at.% Al, the
corresponding residuals are 11.25, 11.34 and 11.15. The evidence for
mixed occupation is stronger at the Fe-rich end. The mixed refinement
ties the Fe fraction on **occupied** sites to the same value on both
site types: 0.1379(6) and 0.0170(7), respectively. Zero in the four
Al-only rows is an imposed model assumption. Table 1 prints `[at.%]`
under α₁, but §3 defines α₁ as a fraction and uses it as such in
Eq. (1); the reported 0.1379 means 13.79% of occupied sites are Fe.

For the framework formula Al₂Fe, there is one Al(2) candidate position
and there are two Al(3) candidate positions. With the two reported
occupied fractions \(\delta_2,\delta_3\) and the common fraction
\(\alpha\) of Fe among occupied sites, the composition check is

$$
n=\delta_2+2\delta_3,\qquad N=2n,\qquad
x_{\mathrm{Al}}=\frac{2+(1-\alpha)n}{3+n}.
$$

Here \(n\) counts occupied channel sites per Al₂Fe framework unit and
\(N\) is the number of channel atoms per channel over one conventional
parent-cell repeat. The two mixed rows give \(N=1.494\) and \(1.494\)
from the printed occupancies, and \(N\alpha\approx 0.206\) and \(0.025\)
channel Fe atoms per repeat. This recovers both assigned mixed-model
compositions to the printed precision. The first, free Al-only row
gives about 73.84 at.% Al from the tabulated occupancies versus 73.9 as
printed; retain the published cell. The paper gives 1.47–1.50 for \(N\) across
the wider series. Section 3's expressions for \(N,N_{\mathrm{Al}}\)
and \(N_{\mathrm{Fe}}\), and the Table 1 footnote, accidentally repeat
the Al(2) label; the second term uses Al(3) as shown by the site
multiplicities, model formula, and Eq. (1). The density or molar
volume derived from the refinements in Fig. 2(c) is not an independent
density measurement; Eq. (14) counts \(4(3+N/2)\) atoms per
conventional parent cell.

## Ordered composites

Table 2 and §§4.1–4.2 identify two distinct incommensurate
framework/channel structures. Phase labels for the ordered members
below are source labels; only parent η, ζ and θ have assigned
LC-steels IDs.

| Source phase | Framework and channel superspace groups | Refinement and composition basis |
| --- | --- | --- |
| η″ | `Xmcm(00g)0s0` / `Immm(00g)0s0` | Orthorhombic parent metric; q along \(c^*\). Alloys 68.5/70.7 at.% Al contain η″ + ηₘ, with ζ (`AL2FE_AP19`) also in the first. Parent η compositions are 70.6/70.7 at.% Al. |
| η‴ | `P21/c(0b0)00` / `P21/c(0b0)s0` | Monoclinic setting of a pseudo-orthorhombic metric; q along \(b_m^*\). Alloys 72.7/72.8/73.2 at.% Al contain η‴ + η′, with θ (`AL13FE4_MC102`) also in the last. Parent η compositions are 72.7/72.8/73.0 at.% Al. |
| η′ | Monoclinic C2/c (prior literature) | Commensurate Al₈Fe₃ structure with 1.33 Al per channel per parent-cell repeat. Becker & Leineweber's test refinements of Ref. [28] do not require channel Fe for η′. |
| ηₘ | `C2/m11` distortion consistent with splitting of parent reflections | Some samples have additional satellites that are not assigned to the other variants. The structure and composition remain unresolved. |

The modulation measures channel **number density**: \(N=1+q_{13}\)
for η″ and \(N=1+q_{12}\) for η‴. These are approximately 1.46–1.48
and 1.42–1.43, respectively. Neither ordered refinement distinguished Al
from Fe in the channels; it used the parent-phase Fe fraction as a
constraint. Figure 3 captions the Al-rich foil as 73.0 at.% Al; §2.2
and Table 4 distinguish its 73.2 at.% Al **alloy** from the 73.0
at.% Al **parent η**. Neither number is a measured η‴ endpoint.
Section 4.2.2's reference to Table 3 and η″ is a carryover; the η‴
values are in Table 4. The written parent-to-monoclinic vectors in
Eq. (8) make \(a_m\) and \(c_m\) parallel as printed; Fig. 4 and the
index mappings distinguish the directions. Keep the refined metric
and the stated q basis; verify the setting from a CIF before using
a transformation matrix.

The article gives η″ commensurate approximants \(6/13\) and \(10/21\)
(CSD-433489 and CSD-433490), and η‴ approximants \(14/33\) and
\(20/47\) (CSD-433491 for the latter). Figure 6 illustrates η‴ with
a smaller \(3/7\) repeat for legibility. These are representations
of the diffraction patterns; they do not define unique Pearson
symbols or line-compound stoichiometries for the incommensurate phases.
The supplements and deposited CIFs were not part of the supplied PDF.

[Okamoto et al. (2019)](Okamoto2019-Al-Fe.md#comparison-with-becker-and-leineweber)
compare the η″ \(6/13\) and \(10/21\) approximants with their local
commensurate refinement. The mean spacing is similar; the sequence of
occupied channel sites and the basis of the Fe occupancy are different.

The authors note η″/η‴ ordering can begin during an inefficient
750 °C quench; their similar channel densities make ordering by
short-range rearrangement plausible. They argue η′ formation requires
longer-range diffusion because it changes channel filling. This
supports the caution in the [Hamada audit](Hamada2021-Al-Fe.md#dsc-boundaries-and-held-events)
about assigning ex-situ order to the annealing state. In particular,
the Becker data do not resolve Hamada's 331 °C assignment or warrant
enabling the held ordered-η ties.

## Validation

The transcribed cells for all six Table 1 refinements and five specimen
columns in Tables 3–4 were checked against the PDF. The JSON checks
reconciled composition indices, modulation components, phase fractions
and reported uncertainties with the transcriptions. The mixed parent
occupancies reproduce the assigned Al fractions, and the ratios of
the two ordered subsystem repeat lengths agree with \(1+q\).
`espei --check-datasets datasets` passes; all three records load with
disabled records included and none enter the default selection.

## Citation audit and follow-up

- [23–28]: Burkhardt [23] (`BurkhardtGrinEllnerPeters1994AlFe`) is the
  older Al-only refinement; Schubert [24] (`SchubertEtAl1953AlFeStructure`)
  is the original structural lead (the cited p. 34 is p. 437 in the
  publisher record). Okamoto [25] is
  `OkamotoOkumuraHigashiInui2017AlFe`. [Han](Han2016-Al-Fe.md) [26]
  and [Li](Li2016-Al-Fe.md) [27] give earlier η widths.
  [28], `BeckerAmirkhanyanKortusLeineweber2017AlFe`, supplies the
  reused patterns and compositions and remains the primary η′ powder
  refinement. The 72.8 at.% Al alloy was supplied by the Li group.
- [29–31]: Van Alboom et al. [29] (`VanAlboomEtAl2017AlFe`) used atom probe on a coating and
  reported higher Al than the bulk studies; confirm the local assay,
  coating/substrate chemistry and state before using it as a cross-check.
  Zienert et al. [30] (`ZienertEtAl2016AlFe`) supplies η-family calorimetry with a separate
  ordering question. The [ηₘ poster](https://www.researchgate.net/publication/319008264_Ordering_strains_in_Al5Fe2)
  [31] (`BeckerZienertWetzelLeineweber2016AlFe`) is indexed, but its full
  refinement evidence was not verified.
- [32–36]: The calculations in [32–34] give alternative order/defect
  structures rather than measured populations (Klaver et al. [34] also
  covers [Fe–Zn](future-sources/Fe-Zn.md) and [Al–Fe–Zn](future-sources/Al-Fe-Zn.md)).
  The Ellner–Mayer [35] (`EllnerMayer1992AlFe`) pattern is a primary rapid-quench comparison;
  Becker & Leineweber's assignment to η″ reuses that pattern. Li's
  microscopy book [36] is a source lead for earlier diffraction, with
  sample provenance still to recover.
- [18–21, 48–51]: Springer [18] used steel couples; the reassignment
  of its Fig. 6(c) to η‴ is a phase-identification comparison, not
  a new binary assay. The coating studies [19–20] need bath and
  substrate checks; [21] is a binary diffusion growth experiment.
  [48–50] are primary refinements of neighboring θ, ζ and metastable
  Al₆Fe, respectively. The Al₆Fe distance comparison from Barlock–
  Mondolfo [51] needs its original multicomponent specimen attribution
  before use; the source concerns [Al–Fe–Mg–Mn–Si](future-sources/Al-Fe-Mg-Mn-Si.md).
- Fig. 2's Biltz line uses historical pure-Al and pure-Fe lattice
  references [41–42]. It is a construction for the volume trend;
  recover the original measurement conditions before a quantitative
  [Al](future-sources/Al.md) or [Fe](future-sources/Fe.md) volume check.

See the [Al–Fe source checklist](future-sources/Al-Fe.md) for the remaining
η-family inputs. Prioritize the independent η″ single-crystal work
(Okamoto et al. 2019), the competing η-parent description
(Ilatovskaia et al. 2023), and the ηₘ poster or a later refinement.
