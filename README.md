# ESPEI datasets

Datasets to be used with ESPEI.

## Using the data

See [espei.org](https://espei.org) for an example of using these datasets with ESPEI to automatically generate and fit CALPHAD models with pycalphad.

## Steps to contribute new datasets

Anyone is invited to use and contribute to this repository. Unsolicited contributions are welcome!

By contributing your data to this repository, you agree to license that data as [Creative Commons Attribution 4.0 (CC-BY-4.0)](https://creativecommons.org/licenses/by/4.0/).

1. Clone this repository and start working in a new branch
2. Follow the [paper-to-dataset workflow](AGENTS.md) for source verification, provenance, and validation.
3. Organize each dataset in a folder for that system (see the Organization structure section below).
4. For each dataset, put a BibTeX citation key in `"bibtex"` and your name in `"author"`. Reuse or add the corresponding entry in `references.bib` without duplicating keys.
5. Commit your work, push to your fork and open a Pull Request.

## Organization structure

The organization structure is _for humans_.
When ESPEI loads datasets from a directory, all of the datasets are flattened and read at the same level.

`datasets/<number components>/<elements (alphabetically sorted)>/<data type>/<optional data type specific organization>/<JSON files>`

### Examples:

- `datasets/1-unary/Al/non-equilibrium-thermochemical/HM/<JSON files>`
- `datasets/2-binary/Al-Ni/zpf/<JSON files>`
- `datasets/2-binary/Al-Ni/equilibrium-thermochemical/SM/<JSON files>`

## Potential future sources for Fe-C

These are leads from the [cementite source audits](source-data/C-Fe-cementite.md)
and related bibliography searches, not approved targets. Inspect the primary
papers and check for shared evidence before adding data.

- **Fe–C assessment comparisons:** The [Naraghi–Selleby–Ågren
  audit](source-data/Naraghi2014-Fe-C.md) records the 2014 evaluation,
  its publisher supplement, and five temperature-only model benchmarks.
  The [Jacob et al. (2023) audit](source-data/Jacob2023-Fe-C.md) documents
  the Fe–C parameters in Appendix A and MatCalc's release for later
  low-temperature BCC/FCC and \(T_0\) comparisons. See also
  [Hallstedt–Djurovic (2009)](https://doi.org/10.1016/j.calphad.2008.09.013)
  for BCC interstitial extrapolation, and
  [Bhadeshia–Chintha–Lenka (2019)](https://doi.org/10.1080/02670836.2019.1625526)
  for a direct critique of the inferred Hägg/eta phase fields. These
  use overlapping evidence; read the [audit's follow-up list](source-data/Naraghi2014-Fe-C.md#most-useful-follow-ups)
  for the primary FCC, ferrite, and eutectic sources to request next.
- **Low-temperature ferrite checks:** Jacob et al. used
  [Jiang–Carter (2003)](https://doi.org/10.1103/PhysRevB.67.214103) and
  [Hristova et al. (2011)](https://doi.org/10.1016/j.commatsci.2010.11.006)
  for the 0 K DFT energy scale. Verify the carbon reference, magnetic
  state, and the stress-free bulk configurations in the primary papers
  before use as separate comparisons. For graphite-suppressed ferrite
  solubility, audit [Dijkstra (1949)](https://doi.org/10.1007/BF03398106)
  alongside the Hasebe and Lindstrand sources in the Jacob audit.
  Distinguish inferred solubilities from precipitation kinetics and
  check overlap with Chipman's evaluation.
- **Cp intervals and extra calorimetry:** Näser (1934), *Mitt.
  Kaiser-Wilhelm-Inst. Eisenforschg.* **16**, 207–210 (Hallstedt Ref. 12;
  Dick Ref. 49), is the priority for recovering the actual temperature
  intervals and sample corrections. Check Seltz–McDonald–Wells (1940),
  *Trans. AIME* **140**, 263–278, and Andes (1936), *Iowa State Coll.
  J. Sci.* **11**, 26–28, against the existing records before adding
  anything. Check the [Umemoto et al. companion paper](https://doi.org/10.1007/s11661-001-0024-y)
  (Ref. 5) for exact Cp conditions, sample characterization, and overlap
  with Fig. 3(d). Dick's calculated Cp can guide a sensitivity in the
  20–68 K and high-temperature gaps, but is not new calorimetry.
- **Formation Gibbs energy and entropy:** The
  [Browning–DeWitt–Emmett (1950) audit](source-data/Browning1950-cementite.md)
  (Chipman Ref. 50; Meschel–Kleppa Ref. 32) separates the primary
  Fe₃C equilibrium constants from their evaluated formation functions.
  The [methane reference audit](source-data/methane-formation-gibbs.md)
  archives tabulated formation-Gibbs values bracketing the runs and
  documents the historical 1-atm and NIST-JANAF 1-bar conventions.
  Other primary gas-equilibrium leads are Watasé (1933), *J. Chem.
  Soc. Japan* **54**, 110–132 (Chipman Ref. 49),
  [Schenck (1927)](https://doi.org/10.1002/zaac.19271640111)
  (reported disagreement; verify reaction/phase interpretation),
  [Maxwell–Hayes (1926)](https://doi.org/10.1021/ja01414a005) (Watasé
  Table 1), and the related [Yap–Liu (1932)](https://doi.org/10.1039/tf9322800788).
  Verify gas references and carbide identity, and separate primary
  equilibria from Chipman's and Meschel–Kleppa's secondary summaries and
  the [Darken–Gurry (1951) evaluation](source-data/DarkenGurry1951-cementite.md).
  Other leads are Näser (1934), vol. 16, p. 1 (formation enthalpy, not his
  p. 207 calorimetry); [Schwarz–Ulich (1936)](https://doi.org/10.1002/srin.193600794)
  (check overlap with Näser); and [Lee–Simkovich (1988)](https://doi.org/10.1007/BF02645214)
  (check method, reference states, and use of Browning et al.).
  Kelley's Bulletin 407 (1937) is a shared thermal input, not a new
  independent constraint. Before using the archived **Fe₂C** table,
  check historical carbide identity against Hägg and Hofer et al.
  (Browning refs. 2b and 18), and check overlap with the earlier
  Kummer–Browning–Emmett reduction (ref. 15).
- **Historical formation-energy checks:** [Roth's longer 1929 paper](https://doi.org/10.1002/srin.192901296)
  may resolve the Roth–Doepke reference temperature and product
  corrections; check overlap with the short paper. Other leads from
  [Watasé's Table 1](source-data/Watase1930-cementite.md#citation-audit)
  are Campbell (1901), *J. Iron Steel Inst.* **59**, 211–228;
  [Schenck–Semiller–Falcke (1907)](https://doi.org/10.1002/cber.19070400268);
  [Baykoff (1911)](https://doi.org/10.1051/metal/191108040315);
  Ruff–Gersten ([1912](https://doi.org/10.1002/cber.19120450112),
  [1913](https://doi.org/10.1002/cber.19130460158)); Brodie–Jennings–Hayes
  (1926), *Trans. Am. Soc. Steel Treat.* **10**, starting p. 615; and
  Yermilov (1911) and Schenck (1926) as cited by Watasé. A secondary
  quote or “no measurable heat” is not a point target.
- **Solid-phase solubilities and carbon activities:** The
  [BCC Fe–C audit](source-data/Lobo1976-ferrite.md) replaces the Lobo–Geiger
  ferrite digitization for audited use with Table I data and distinguishes
  gas-imposed graphite saturation from measured ferrite–austenite
  endpoints. The [C–Fe–Mo audit](source-data/Lobo1976-ferrite-C-Fe-Mo.md)
  extends it to the ferrite-side ternary measurements. Check the distinct
  [Lobo–Geiger austenite paper](https://doi.org/10.1007/BF02658821)
  (ferrite paper Ref. 18) for binary and ternary FCC activities and
  austenite-side limits. Audit shared methane calibration and extrapolated
  limits before treating companion results as independent. For independent
  BCC evidence, check the originals of
  [Dunn–McLellan (1971)](https://doi.org/10.1007/BF02664239) (gas quotients,
  reference and any supersaturation), [Stanley (1949)](https://doi.org/10.1007/BF03398933)
  (ferrite-side carbon profiles), and Schürmann–Schmidt–Tillmann (1967)
  (Lobo–Geiger Ref. 8; phase and reference assignment). Compare with the
  source overlap in Lobo–Geiger rather than their re-reduced values.
  [Smith (1946) audit](source-data/Smith1946-carbon-activities.md)
  separates primary BCC/FCC gas quotients, direct graphite
  calibrations, and derived quantities; it documents problems
  with the legacy default activity files. The
  [Gurry (1942) audit](source-data/Gurry1942-graphite-solubility.md)
  separates three sealed-tube graphite-saturation measurements from
  the toluene experiments. Explicitly exclude the legacy `gurry142`
  file from a new audited graphite fit. Next check Wells (1938) for the
  738 °C graphite eutectoid and 840 °C solvus point rather than
  using Gurry's replot. Check [Söhnchen–Piwowarsky (1931)](https://doi.org/10.1002/srin.193101154)
  for the graphite series in Gurry's Fig. 3; verify the phase
  assignments and overlap with the differently cited legacy
  `piwowarsky1929` series before using it. Other leads include the
  Smith (1948, 1953, 1962), Heumann–Große-Wördemann (1959), and
  Smith–Darken (1959) sources cited in the
  [Smith citation audit](source-data/Smith1959-cementite-solubility.md)
  and Chipman and Swartz references. Other leads are
  Gurry–Christakos–Stricker and Dijkstra (Swartz citations), and
  Schenck–Kaiser (1960), *Arch. Eisenhüttenw.* **31**, 227–235.
  Verify activity conventions, precipitate stress, graphite versus
  cementite equilibrium, and use of the Smith eutectoid calibration.
  For independent gas/solid activity evidence check
  [Dünwald–Wagner (1931)](https://doi.org/10.1002/zaac.19311990132),
  [Bramley–Lord (1932)](https://doi.org/10.1039/JR9320001641),
  Johansson–von Seth, Becker, Takahashi and
  [Schenck–Kurzen–Wesselkock](https://doi.org/10.1002/zaac.19312030118)
  (Smith refs. 9, 12, 14–17). Audit the original quotients, pressures,
  and phase assignments rather than reusing Smith's replots; check
  the methane study for overlap with earlier Schenck work. Audit
  [Wagman et al. (1945)](https://doi.org/10.6028/jres.034.004)
  for the methane and CO/CO₂ calibration over Smith's full set
  of temperatures, and check overlap with Rossini's later tabulation.
  The Darken–Gurry Table IV graphite column samples a curve based on Wells,
  Gurry and Smith; the paired cementite solvus and activities are calculated
  and should not be counted as independent measurements.
- **Cementite heat content:** Check Umino (1926), series 1, **15**, p. 331,
  and Umino (1935), series 1, **23**, p. 665, *Sci. Repts. Tohoku Imp.
  Univ.*, for high-temperature quench enthalpies and their alloy corrections.
  Kelley, U.S. Bureau of Mines Bull. 476 (1949), and Darken–Gurry reuse
  Umino and Näser; check their source overlap rather than counting another
  Cp series. Check Andes (1936), Iowa State College **11**, p. 26 as cited,
  against the existing thesis evidence. Darken–Smith (1951) and Rossini
  et al., NBS Circular 461 (1947), are leads for the unary energy references
  used in this evaluation, not new cementite data.
- **High-temperature equilibria:** Benz–Elliott Table IV (austenite
  solidus); Adcock (1937), *J. Iron Steel Inst.* **135**,
  281; von Neumann–Schenck (1959), *Arch. Eisenhüttenw.* **30**, 477;
  and Richardson–Dennis (1953), *Trans. Faraday Soc.* **49**, 171–180.
  Verify the actual phases and distinguish measured solidus or
  liquid/graphite evidence from evaluated extrapolations. Do not
  treat Benz–Elliott's sketched liquid–cementite branch or Gurry's
  1135 °C eutectic extrapolation as observations.
  Check Ruer–Goerens (1917), *Ferrum* **14**, p. 161, and Kasé (1930),
  *Sci. Repts. Tohoku Imp. Univ.* series 1, **19**, p. 17 (Darken–Gurry
  Table II; also discussed by Epstein, 1936), for paired eutectic
  temperatures, compositions, and heating versus cooling. The preliminary
  Darken–Filer result has no resolved primary citation.
- **Theoretical and magnetic checks:** Dick Table I Refs. 8, 12, and 33
  ([Jang et al.](https://doi.org/10.1016/j.commatsci.2008.08.022),
  [Henriksson et al.](https://doi.org/10.1063/1.3026175),
  [Fang et al.](https://doi.org/10.1103/PhysRevB.80.224108)) can be checked
  on matching carbon-reference and zero-point conventions. Dick
  Figs. 1–2 cite [Wood et al.](https://doi.org/10.1107/S0021889803024695),
  [Vočadlo et al.](https://doi.org/10.1016/S0012-821X(02)00839-7),
  [Reed–Root](https://doi.org/10.1016/S1359-6462(97)00438-7), and
  [Duman et al.](https://doi.org/10.1063/1.1803634) for structural
  or magnetic checks, not Cp targets. Verify sample composition and
  applied field for magnetic measurements.
