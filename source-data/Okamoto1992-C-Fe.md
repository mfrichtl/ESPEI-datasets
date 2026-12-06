# Okamoto (1992): assessed iron–carbon phase diagrams

H. Okamoto, “The C-Fe (Carbon-Iron) System,” *Journal of Phase
Equilibria* **13**(5), 543–565 (1992),
[doi:10.1007/BF02665767](https://doi.org/10.1007/BF02665767).
The publisher and Crossref identify the October 1992 issue; the later
online date is not a new edition. Use existing key `Okamoto1992CFe`.
Inspected the rendered 23-page supplied scan (printed pp. 543–565;
SHA-256 `706014e31bb5c04fa6269f0b296cd3e5a630bf0eafc6276f3d2260b688122cb3`).
The lower part of the last page starts a [separate Ir–Ru article](Okamoto1992-Ir-Ru.md).
This review searched literature through 1989. It is distinct from
[Okamoto et al. (1982/1983)](Okamoto1983-carbon-partition.md), the primary
FCC/liquid partition study.

## Assessed and calculated points

[Table 1 (p. 543, PDF p. 1)](Okamoto1992-table-1.csv) preserves all 11
rows in print order, with compositions in reaction order. The
[six binary records](../datasets/2-binary/C-Fe/zpf/) use the stable
graphite or metastable cementite scope of the table. They encode the
following assessed values:

| Invariant | °C | C in each phase (at.%) | Model lineage |
| --- | ---: | --- | --- |
| Peritectic | 1493 | liquid 2.43, δ 0.40, γ 0.74 | Schürmann–Schmid |
| Graphite eutectoid | 740 | γ 2.97, α 0.096, graphite 100 | Ohtani et al. |
| Graphite eutectic | 1153 | liquid 17.1, γ 9.06, graphite 100 | Schürmann–Schmid |
| Cementite eutectoid | 727 | γ 3.46, α 0.104, cementite 25 | Ohtani et al. |
| Cementite eutectic | 1147 | liquid 17.3, γ 9.23, cementite 25 | Schürmann–Schmid |
| Congruent cementite melting | 1252 | liquid and cementite 25 | Schürmann–Schmid and Ohtani et al. (p. 550); metastable calculation |

`BCC_A2` represents both δ and α; the reaction and temperature
distinguish them. Keep graphite and graphite-suppressed comparisons
separate. Convert printed °C to K by adding 273.15 and divide at.% by
100 on an atom basis. `P = 101325 Pa` represents the paper's 1 atm
scope. No historical scale offset is applied. Okamoto estimates about
±2 °C and ±0.1 at.% C agreement with experiment over the iron-rich
diagram; these are diagram-level estimates, not uncertainties on the
individual rows. Above 25 at.% C and away from 1 atm the paper describes
the diagram as less certain.

The 1536/1392/911 °C pure-Fe selections from [Hultgren, E] are numerically
identical to the [existing Benz–Elliott Table V comparisons](../datasets/1-unary/Fe/zpf/FE-ZPF-BCC_A2-FCC_A1-LIQUID-Benz1961-fixed-points.json).
The raw table preserves this review's separate attribution; the three
points reuse the existing numeric record. The parenthetical
1538/1394/912 °C figure labels are alternate recommendations
([Massalski2]/[82Swa]); the 1535 °C IPTS-68 secondary reference in the text
is a third melting selection. None was used to adjust the table. The
[Fe boiling](../datasets/1-unary/Fe/zpf/FE-ZPF-GAS-LIQUID-Okamoto1992-table-1-boiling.json)
and [graphite sublimation](../datasets/1-unary/C/zpf/C-ZPF-GAS-GRAPHITE_A9-Okamoto1992-table-1-sublimation.json)
entries from [Massalski2] are historical comparisons. The graphite value
does not specify the vapor species or partial pressures; it is not an
atomic-carbon vapor-pressure datum.

[Table 2 (p. 545, PDF p. 3)](Okamoto1992-table-2.csv) preserves all
33 temperature/composition pairs under the three printed model labels.
H/J/B are δ/γ/liquid at the peritectic; E′/C′ and E/C are γ/liquid
at the two eutectics; P′/S′ and P/S are α/γ at the two eutectoids.
The Schürmann–Schmid peritectic is identical to Table 1 and is stored
once. The rest of their column and the Gustafson column have separate
disabled ZPF archives: listed endpoints only, with `null` for an
unlisted third phase composition. Retain Gustafson's **19.87 and
20.04 at.% C** liquid values as printed; their difference from the
other models warrants checking the original before adopting them as
Gustafson model benchmarks. The Ohtani column republishes the five
[already archived primary-model invariants](Ohtani1984-C-Fe-Co-Ni.md#extracted-observations-and-calculated-comparisons)
with rounded atomic compositions in place of the original figures'
mass basis. The two Ohtani eutectoids are also selected in Table 1.
These rounded presentations share evidence; they are not additional
observations. Okamoto's Fig. 5 joins Ohtani's S′ to Schürmann–Schmid's
E′; it is not the direct output of a single assessment.

## Figures and evidence overlap

| Figures / text (printed pages) | Disposition |
| --- | --- |
| Figs. 1–2, pp. 544–545 | Combined and graphite-allowed diagrams. The Fig. 1 caption says “0 to 25 at.% Fe”; the axes and table define **C**, with Fe at the origin. Curves are model/diagram results and many markers repeat across figures. Existing primary records include [Ruer–Biren](RuerBiren1920-liquid.md), [Ruer–Goerens](RuerGoerens1917-iron-carbon.md), [Benz–Elliott](Benz1961-austenite-solidus.md), [Chicco–Thorpe](Chicco1982-1983-austenite-boundaries.md), and [Mori (1963)](Mori1963-graphite-saturation.md). |
| Fig. 2 and gas discussion, pp. 545–546 | 2380 °C gas–liquid–graphite arrest summary from Vertman et al., five underlying thermal analyses. The dashed gas boundaries and question-mark gas endpoint do not give measured phase compositions or absolute pressures. Okamoto cautions that the highest Ruer–Biren and Cahill points may be at higher pressures. Recover the primary conditions; this is not another liquid-saturation or vapor dataset. |
| Fig. 3, p. 546 | Grigorovich's approximate short-range-order regions and Filippov et al.'s density/conductivity anomaly interpretation. These are useful model leads, not quantitative pair fractions or evidence for multiple equilibrium liquid phases. |
| Fig. 4, p. 547 | δ region. All plotted experimental symbols are attributed to Buckley, Benz–Elliott, or Chicco–Thorpe. Reuse the primary boundary records, especially [Buckley's δ liquidus and solidus](Buckley1960-liquidus.md#complete-table-i); the plotted marks cannot recover missing conjugate endpoints. Okamoto says some HN (δ-side) and JN (γ-side) points are not distinguishable; keep Buckley heating and cooling δ–γ arrests separate. |
| Figs. 5–8, pp. 548–550 | γ and small α fields, separately for graphite and cementite. Several ferrite markers are shown on both diagrams; a plot location does not assign a graphite or cementite partner. Reuse [Smith](Smith1946-carbon-activities.md), [Hasebe et al.](Hasebe1985-carbon-solubility.md), [Wells](Wells1938-graphitization.md), [Gurry](Gurry1942-graphite-solubility.md), [Heumann](Heumann1959-stable-metastable-equilibria.md), and [Scheil et al.](Scheil1961-gas-equilibria.md) with their original assignments. The text cautions about Fe₂C in the Borelius–Berglund series and grain-size dependence in Lagerberg–Josefsson. It identifies a historical FCC solidus group roughly 100 °C below the accepted one at 5 at.% C; recover the original method before treating a solidus replot as equilibrium. |
| Fig. 9, pp. 551–552 | Schürmann–Schmid's extrapolated ferrite equilibria with FCC absent; 1102 and 1057 °C labels are model predictions for different phase scopes. There are no complete tabulated tie compositions in the reproduction. Distinct from the actual δ peritectic and from off-eutectic liquid–cementite experiments; the latter are not provided by this review. |
| Figs. 10–13, pp. 552–554 | Fig. 10 redraws Vereshchagin et al. in historical kg/cm²; check pressure calibration and the equilibration criterion in the original. The 80 and 130 kbar diagrams and metastable ambient diamond diagram combine/reprint other studies. The “Fig. 12 is modified” sentence follows an 80 kbar discussion even though Fig. 12 is labeled 130 kbar, and Fig. 12 prints Fe₇C₆ while the text names Fe₇C₃. Leave these assignments unresolved and do not digitize drawn boundaries as primary tie lines. |

Okamoto quotes Adcock [37Adc] at 1493 °C with H/J/B =
0.46/0.74/2.33 at.% C across pp. 546–547. This is a secondary
crosswalk for the original, not proof of individually measured
compositions or a new assessment record. The adopted 1493 °C comes
from [79Sch1]. [Buckley (1960)](Buckley1960-liquidus.md#thermal-arrests-and-invariants)
and [revised Elliott–Benz (1961)](Benz1961-austenite-solidus.md#august-discussion)
remain separate evaluations (1494 and 1496 ± 2 °C respectively).
Okamoto attributes a possible 1.5 °C high bias in the *April* Benz–Elliott
1499 °C value to [62Buc], the [June 1962 AIME discussion on p. 625](Buckley1962-AIME-discussion.md).
The inspected primary page confirms the objection to the conversion
tables but gives no size for the correction. The only 1.5 °C figure in
the exchange is the stated ±1.5 °C uncertainty in Benz and Elliott's own
data. Their reply gives 1494–1498 °C as an open bracket. The separate 1962
*JISI* discussion is explicitly referenced and remains unverified.

## Structure, lattice parameters, and magnetism

- [Table 3](Okamoto1992-C-Fe-crystal-structures.csv) (p. 554, PDF p. 12)
  preserves the reported structure labels and composition ranges. These
  ranges describe the assessed fields or nominal formulas, not independent
  solubilities. Neither the binary diagrams nor the structures establish
  equilibrium fields for the transition carbides in ordinary Fe–C.
- [Tables 4 and 5](Okamoto1992-C-Fe-lattice.csv) (pp. 555, 557, PDF
  pp. 13, 15) preserve 49 and 53 rows respectively. The binary
  FCC and cementite columns and unary Fe and C values are disabled
  structural comparisons. Table 5 prints a single 25 at.% heading for
  the cementite group, not individual assays. Blank b/c values in the
  tables are unreported. Lattice axes remain in nm and the published
  setting; no cubic/tetragonal symmetry values or cell volumes are
  imputed. Figs. 14 and 16 share table points and retain fitted lines
  separate from measurements. Martensite and other transient carbide
  rows remain in the raw table because the specimen heat treatments,
  measured states, or correspondence of cell settings require the
  primary sources. Table 5 footnotes: (a) Senateur's other studies give
  slightly different parameters; (b) actual structure is orthorhombic;
  (c) monoclinic distortion.
- The seven Table 4 [70Rid] values marked “From graph” are kept as
  such; they have no stated measurement temperature in the table.
  Fig. 15 separately shows Ridley–Stuart's high-temperature FCC data.
  Recover their original values and the derivation of the Table 4
  intercepts before combining them. The pure Fe Table 5 ε-Fe value
  retains 13 GPa (= 13×10⁹ Pa); no temperature is specified.
- On p. 555 the reported Gachon–Schmitt [71Gac] relations are
  \(d(T)=d_0(1+A T+B T^2)\): for a, b and c respectively
  \((d_0,A,B)=(0.45198,4.11\times10^{-6},12.1\times10^{-9})\),
  \((0.50845,0.98\times10^{-6},15.3\times10^{-9})\), and
  \((0.67384,13.5\times10^{-6},2.1\times10^{-9})\).
  Length is in nm and \(T\) is in °C, over −200 to 500 °C.
  These are quoted fits; no sampled data or thermodynamic constraints
  were inferred. Petch's quench-dependent lattice shifts are another
  reason to verify specimen history before a volume comparison.
- The p. 558 Curie-temperature discussion is a secondary summary:
  α-Fe 770 °C [82Swa], and Fe₃C 210, 212 ± 3, 214 and 215 °C
  from several cited techniques. It does not give an independent
  magnetic dataset or a composition dependence. See the primary-source
  leads for sample purity and phase identity.

## Citation audit and follow-up

| References in the paper | Crosswalk and open issues |
| --- | --- |
| [79Sch1], [79Sch2], [84Oht], [85Gus], [79Agr] | `SchuermannSchmid1979Mixing`, `SchuermannSchmid1979PhaseLines`, `OhtaniHasebeNishizawa1984`, `Gustafson1985`, and `Agren1979FeCFeN`; model lineage only. [85Has] is the subsequent primary Hasebe paper, not another version of [84Oht]. Ågren also informs [Fe–N](future-sources/Fe-N.md); the reprinted invariant table is only Fe–C. |
| [32Goe], [36Eps], [Hansen], [Metals], [82Kub], [86Ban], [Massalski2], [Hultgren, E/B], [Melt], [82Swa], [King1/2] | Treat as guides to earlier diagrams, unary fixed points and crystal data. [Metals] is likely the handbook already tracked via Chipman (1973); verify the exact handbook section. [King1/2] and [Melt] are shared-reference codes not expanded in the supplied Fe–C pages. They need the issue's general bibliography before assignment to editions. |
| [14Rue]/[14Ruf], [60Buc]/[62Buc], [17Rue]/[20Rue]/[21Rue] | These are separate papers: Ruer–Klesper, Ruff–Bormann, `BuckleyHumeRothery1960` and `BuckleyHumeRothery1962AIME`, and three distinct Ruer publications; the latter share some arrests/legacy measurements. Use the [primary audit index](future-sources/C-Fe.md#high-temperature-and-invariant-checks). |
| [59Hsu]/[59Syu], [72Yav], [68Mor], [64Sch], [68Poi] | [59Hsu] and [59Syu] have identical issue/pages with different author transliteration: one lead. [72Yav] has the same no. 3, pp. 33–40 and English starting page 24 as the 1971 vapor lead, but the year differs. [68Mor] cites 363–372 in the Kyoto volume; the supplied primary Kyoto paper is 327–344 and repeats the Japanese heats. [64Sch] prints Wegener (later Schürmann gives Wagener). [68Poi] is a reanalysis despite Okamoto's “Experimental” tag. |
| [29Sch], [31Soh], [52Chi], [55Tur], [69Kra] | Distinct alloy series are tracked under [Al](future-sources/Al-C-Fe.md), [Mn](future-sources/C-Fe-Mn.md), [Ni](future-sources/C-Fe-Ni.md), [P](future-sources/C-Fe-P.md), and [Si](future-sources/C-Fe-Si.md). Their own assays and phase assignments are needed; the Fe–C diagrams contain no separate alloy-composition rows. |
| [31Dun], [42Mar], [52Kit], [55Mat], [61Sch2], [63Loe], [64Bun], [66Nak], [71Wad] | The cited experiments include separate [C–Fe–O](future-sources/C-Fe-O.md), [C–Fe–S](future-sources/C-Fe-S.md), [C–Fe–Mn–S](future-sources/C-Fe-Mn-S.md), [C–Cr–Fe](future-sources/C-Cr-Fe.md), [C–Cu–Fe](future-sources/C-Cu-Fe.md), [C–Fe–Sn](future-sources/C-Fe-Sn.md), [C–Fe–Sb](future-sources/C-Fe-Sb.md), [C–Fe–Ni](future-sources/C-Fe-Ni.md), and [C–Ni](future-sources/C-Ni.md) scopes. Verify the primary assays and shared zero-addition references. |
| [46Jac], [49Dij], [50Jac], [55Lag], [81Tan] | Structure and precipitation leads for [Fe–N](future-sources/Fe-N.md), [C–Fe–N](future-sources/C-Fe-N.md), and [C–Fe–Mn](future-sources/C-Fe-Mn.md). Verify original specimen treatment and assignments. |
| [14Sal], [17Tsc], [23Kon], [29Sat], [30Har], [37Meh] | Primary solid-boundary leads in the [C–Fe checklist](future-sources/C-Fe.md#fcc-activities-and-solid-boundaries). Check heating/cooling and local versus bulk composition before using an arrest or solvus. [37Meh] is `Mehl1937`; audit the two legacy JSONs and the reuse of those observations before adding points. |
| [1897Rob], [1899Rob] | `RobertsAusten1897` and `RobertsAusten1899`. Both are in the [high-temperature checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks); check overlap in the original arrests before treating the reports as independent. |
| [27Hon1–3], [29And], [35Umi], [64Fis], [68Fis] | The [high-temperature checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks) distinguishes the three Honda–Endo citations; common specimens are plausible but unverified. Check Andrew–Binnie's alloy assays and thermocouple extrapolation, and use Umino's original heat intervals to distinguish measured calorimetry from inferred phase lines. Fisher's 1964 liquidus thesis and 1968 calorimetry thesis are separate leads. |
| [34Häg1], [37Tra], [40Lip], [42Hum], [61Stu], [63Sen], [66Hof], [66Jac] | The [cementite](future-sources/C-Fe.md#cementite-calorimetry-and-formation) and [transition-carbide](future-sources/C-Fe.md#transition-carbides-and-tempering-separate-from-the-solution-fits) leads distinguish the primary diffraction and magnetic studies from Okamoto's Table 5 and p. 558 summaries. Verify the carbide identity, composition, and sample treatment in the originals, including `Haegg1934` and `JackWild1966`. |
| [85Gus], [71Har], [74Bas] | The [comparison checklist](future-sources/C-Fe.md#secondary-guides-and-comparator-assessments) includes Gustafson's 1984 report TRITA-MAC-0237, identified in the SGTE documentation, and Bechter's later assessment (`Bechter2022`) as a source guide. The original Gustafson report and 1985 paper still need checking against Okamoto's Table 2 eutectic compositions. |

For [23Ber] (`Berliner1923`), the [NBS scan](https://nvlpubs.nist.gov/nistpubs/ScientificPapers/nbsscientificpaper484vol19p347_A2b.pdf)
(SHA-256 `92fdb937e25b68f06d55a1d09d60b138b97e4d5afab5fd93b6bde382679bc9e6`)
separates the [Mn-bearing alloys](future-sources/C-Fe-Mn.md#open)
in Table 1 (p. 348, PDF p. 2) from the [nominal iron control](future-sources/Fe.md#other-sources)
(p. 352, PDF p. 6), which reused wire stock from Burgess–Scott.
The eight alloy assays also report Si and S, and specimen 8 has no stated
Mn value. Berliner reports substantial decarburization when the same wire
was used for heating and cooling. The run-to-assay crosswalk and the
separation of finite-rate traces from equilibrium estimates remain open.

The review supplies no atom-resolved liquid structure, direct liquid mixing
enthalpy, or independently measured alloy-liquid heat capacity.

## Validation

All 27 archived JSON files are comparison-only: ten equilibrium-point
archives (eight Table 1 selections and two Table 2 model series)
and 17 lattice archives, including the separate Ir–Ru excerpt. Structural `conditions` use −1
for an unspecified temperature (K) or pressure (Pa) because ESPEI
casts these fields to float when loading. This is an archive index
only; the CSV uses blanks and the record comments carry this convention.
The transcriptions and file contents can be checked with
`python source-data/generate_okamoto1992.py datasets --check`.
The resupplied scan matches the archived SHA-256 above. All 27 files
replayed byte-identically, passed `check_dataset`, and were excluded by
default and loaded with `include_disabled=True` in a scoped ESPEI load.
`espei --check-datasets datasets` passed. No source selection changed.
