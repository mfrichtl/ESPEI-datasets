# Bhadeshia, Chintha and Lenka (2019): transition carbides in binary Fe–C

H. K. D. H. Bhadeshia, A. R. Chintha and S. Lenka, *Materials Science
and Technology* **35**(11), 1301–1305,
[doi:10.1080/02670836.2019.1625526](https://doi.org/10.1080/02670836.2019.1625526),
`BhadeshiaChinthaLenka2019`. The supplied five-page version of record
matches the publisher/Crossref citation (use volume 35, not 39 as
listed on the [authors' landing page](https://www.phase-trans.msm.cam.ac.uk/2019/Transition.html)).
SHA-256 `3d2aacc6d697f628bb42b03540e49b818c960e7600547a3ed72159a96f1ef8a5`.
All locators below are from the rendered paper.

## Primary observations: two specimens from one melt

§4, p. 1304 (PDF p. 4), and Figs. 4–5, p. 1303 (PDF p. 3).
The authors chemically analyzed a 60 g arc melt of electrolytic Fe and
C as Fe–1.60 wt.% C, divided it into two samples, austenitized both in
sealed quartz at 1120 °C for 1 h, quenched in water, and cryogenically
treated them in liquid nitrogen. Before tempering, the phases detected
were martensite and retained austenite. Diffraction used Ni-filtered Cu
Kα, \(2\theta=25\)–70°, 0.03° step and 15 s dwell, with Rietveld
refinement. The specimens were reanalyzed after tempering; the
measurement temperature, tempering pressure and quantitative detection
limits are not supplied.

| Specimen | Liquid N₂ (h) | Before temper: retained FCC volume fraction | Temper (°C, h) | Printed Larson–Miller parameter | After temper: cementite volume fraction | Diffraction notes |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| A | 27 | 0.11 ± 0.01 | 400, 406 | 15216 | 0.237 ± 0.001 | Fig. 5(a,c); no retained FCC or χ detected; small peak at \(2\theta=62.5^\circ\) left unassigned. The text specifies a sealed glass tube for A. |
| B | 36 | 0.11 ± 0.01 | 300, 295 | 12875 | 0.24 ± 0.002 | Fig. 5(b,d); no retained FCC or χ detected. Do not infer a sealing pressure. |

Keep the reported `±` values without interpreting them as standard
deviations or inverse-variance weights. The specimens share the melt
and preparation, but have different tempering histories. The
reported Larson–Miller values are reproducible to the printed integers
with \((T_{^\circ\mathrm C}+273)[\log_{10}(t/\mathrm h)+20]\);
keep them as printed. Figure 3 is a time–temperature summary with
the same new specimens, not another experiment.

The [disabled phase-fraction record](../datasets/2-binary/C-Fe/processing/CEMENTITE_D011/VOL_FRAC_AFTER_TEMPERING/C-FE-VOL_FRAC_AFTER_TEMPERING-CEMENTITE_D011-Bhadeshia2019.json)
stores the two post-temper observations as **volume fractions**.
Indexing `T` is the tempering temperature, not XRD temperature.
Indexing `X_C` is the bulk atomic fraction from the measured
1.60 wt.% C, using 12.011 g/mol for C and 55.845 g/mol for Fe;
it is not a phase endpoint. The archive uses nominal `P=101325`
Pa only because the ESPEI format requires numeric pressure; no
pressure was inferred or corrected. The pre-temper fractions
remain in the primary table above; the paper reports a processing
history, not a single measurement state for those observations.

In both samples ferrite and cementite were indexed after tempering
and χ was **not detected**, not measured to be zero. The authors
compare to **0.239** from a calculation restricted to α and θ for
both tempering temperatures. This is not a third measurement, a
test allowing χ to compete, or a license to replace the observed
phase fractions with molar fractions. The study argues against
the modeled χ field; it does not establish a numerical Gibbs
inequality, an equilibrium tie line, or reversibility from an
α+θ starting mixture. Its discussion of η and ε relies on
literature, not additional new runs. No XRD intensities were
digitized and no model was replayed or fitted.

## Secondary material (not duplicated as datasets)

- **Fig. 1** (p. 1302, PDF p. 2) is a calculation with Naraghi's
  parameters supplied by Ågren, not a measured diagram. The axes
  are °C and carbon **mass fraction**. It illustrates the proposed
  α+χ and α+η fields; the dashed line is a conditional clustering
  limit, not an observed boundary. The topology shown is not a
  graphite-enabled stable binary equilibrium check. Naraghi's
  two carbide models borrow the ferromagnetic ground-state
  cementite term, not its total Cp unchanged; see the
  [Naraghi audit](Naraghi2014-Fe-C.md#reading-the-model-with-the-supplement).
- **Fig. 2** (same page) is labeled \(\Delta F\) for cementite versus
  α-Fe and graphite, from Hallstedt, not a measurement or an
  independent static DFT anchor. Do not treat the caption's \(F\)
  notation as a new Helmholtz dataset; use the primary assessment
  to establish the thermodynamic potential and normalization in a
  later comparison.
- **Table 1** (same page) lists approximate compositions and structure:
  θ Fe₃C `Pnma`, ε Fe₂.₄C `P6₃/mmc` or `P6₃22` depending on
  composition, χ Fe₂.₂C `C2/c`, and η Fe₂C `Pnnm`. The printed χ
  composition here differs from the Fe₅C₂ label in Table 2. Preserve
  both; do not assign a fixed stoichiometry or relabel an old “Fe₂C”
  result from this summary.

### Table 2 as printed (p. 1302, PDF p. 2)

The compilation describes \(\Delta U=[U_{\rm Fe_nC_m}-nU_{\rm Fe}
-mU_{\rm C}]/(n+m)\) at 0 K and zero pressure, in kJ/mol atoms.
It does not resolve the actual Fe/C reference, corrections,
or structural/magnetic state in each original paper. Values here
are source-tracing notes, not adopted formation-enthalpy targets.

| Carbide | \(\Delta U\) | Ref. |
| --- | ---: | --- |
| θ Fe₃C | 5.38 | [7–9] |
| θ Fe₃C | 5.89 | [10] |
| θ Fe₃C | 5.60 | [11] |
| θ Fe₃C | 5.21 | [11] |
| θ Fe₃C | 2.51 | [12] |
| ε Fe₂.₄C | 6.23 | [13] |
| ε Fe₂.₂C | 4.26 | [14] |
| η Fe₂C | 126.1 | [15] |
| η Fe₂C | 4.00 | [14] |
| η Fe₂C | 1.68 | [12] |
| χ Fe₅C₂ | 152.6 | [15] |
| χ Fe₅C₂ | 2.45 | [12] |

The authors exclude [15] due to outlying energies and concerns about
the printed θ space group and η cell dimensions. [7–9] share a single
compiled row, not three independent energies. [10]'s **5.89** is not
Hallstedt's graphite-corrected static DFT result (**+2.0 kJ/mol atoms**);
keep the distinct sources and interpretations. An isolated carbide
energy per atom at one composition does not rank carbide+ferrite
assemblages at a common bulk composition. The paper's 57 °C statement
comes from Fang [17]'s finite-temperature calculations, not a measured
α+η/α+θ transition.

### Table 3 as printed (p. 1302, PDF p. 2)

Bulk steel carbon in wt.% (trace impurities neglected), treatment as
printed, and the secondary assignment. The low-carbon entries start
from quenched allotriomorphic ferrite. A semicolon separates treatments
and does not specify a sequence of steps for the same sample.

| Carbide | Fe–C, wt.% C | Tempering | Ref. |
| --- | ---: | --- | --- |
| χ | 1.22 | 300 °C, 350 °C, 1 h | [18] |
| χ | 1.5 | 277 °C, 48 h | [19] |
| η | 1.13 | 120 °C, 1–100 days | [20] |
| η | 1.22 | 125 °C, 16 h | [21] |
| ε | 1.3 | 120 °C, 960 h | [22] |
| ε | 0.8 | 204 °C, 1 h; 260 °C, 1 h | [23] |
| ε | 1.80 | 73 °C, 240 h | [24] |
| ε | 0.81 | 125 °C, 1 h | [25] |
| θ | 0.02 | 250 °C, 15–250 min | [26] |
| θ | 0.014 | 150 °C, 170 h; 260 °C, 3–10 min | [27] |
| θ | 0.8 | 316 °C, 1 h | [23] |
| θ | 0.8 | 427 °C, 1 h | [23] |
| θ | 1.30 | 350 °C, 21 d | [22] |

## Citation audit and follow-ups

| Refs. | How to use them |
| --- | --- |
| [1–2] | [Dirand–Afqir](https://doi.org/10.1016/0001-6160(83)90205-5) reports low-alloy tempering and is not clean binary evidence. `JackJack1973` is a **secondary** guide to naming and diffraction assignments; trace the primary papers and check reuse of Jack [22]. |
| [3–6] | `Chipman1972` and the 1973 handbook entry [4] are evaluations, not independent gas measurements. [Browning1950](Browning1950-cementite.md#other-carbide-do-not-map-table-i-to-cementite) used butane to **prepare** most specimens; the equilibrating gas was CH₄/H₂. Keep the reported historical “Fe₂C” separate from modern η and χ assignments pending phase verification. [Naraghi2014](Naraghi2014-Fe-C.md) is the Fig. 1 comparator, not new evidence. |
| [7–11] | [Jang et al. (2009)](https://doi.org/10.1016/j.commatsci.2008.08.022), [Jang et al. (2010)](https://doi.org/10.4028/www.scientific.net/MSF.638-642.3319) and [Kim et al. (2010)](https://doi.org/10.4028/www.scientific.net/MSF.654-656.47) need a shared-calculation check. `Hallstedt2010` is already represented and Fig. 2 reuses its assessment. [Konyaeva–Medvedeva](https://doi.org/10.1134/S1063783409100151) studies binary and Cr-bearing carbides; verify which cases produced the two printed values. |
| [12–17] | `FangVanHuisZandbergen2011` and `FangEtAl2010Cementite` are the priority **primary calculations** for consistent phase, reference and finite-T comparisons; check overlap across the papers. [Jang et al.](https://doi.org/10.1016/j.scriptamat.2010.03.026) treats ε in alloy steels, [Liu et al.](https://doi.org/10.1021/acs.jpcc.7b06104) is in a catalysis context, and [Faraoun et al.](https://doi.org/10.1063/1.2194118) is excluded by this assessment. `Bhadeshia2020Cementite` [16] is a **review**, online in 2019 but published in vol. 65 (2020); use it to trace Cp, magnetism and formation-energy sources without double-counting Hallstedt. |
| [18–21] | `MaEtAl1983Chi` and `NakamuraMikamiNagakura1985` are primary χ/θ leads. Ma's publisher abstract distinguishes TEM and Mössbauer assignments and notes coexisting θ at the higher temperature. Check overlap with Nagakura (1983), not just separate citations. [Hirotsu–Nagakura](https://doi.org/10.1016/0001-6160(72)90020-X) and [Williamson et al.](https://doi.org/10.1007/BF02811991) are primary η indexing leads. |
| [22–27] | Jack (1951) and Austin–Schwartz (1952) each supply both ε and θ conditions; check individual samples. [Okamoto–Oka](https://doi.org/10.1007/BF02670425) and [Murphy–Whiteman](https://doi.org/10.1007/BF02811763) are ε leads. `Langer1968Carbide` and `LeslieFisherSen1959` are the priority very dilute ferrite studies; verify detection limits and transformation history before use. |
| [28–31] | [28] is the Larson–Miller method; [29] is aluminum creep context and [31] die-steel softening. `CanaleEtAl2008Tempering` [30] is a **secondary** guide to when time–temperature parameters are useful, not a new Fe–C series or a criterion for equilibrium. |

The [C–Fe checklist](future-sources/C-Fe.md#transition-carbides-and-tempering-separate-from-the-solution-fits)
tracks the open source audits. These observations and follow-ups are
separate from the dilute BCC/FCC fits and do not change the detached
cementite selection.
