# Umemoto et al. (2001): bulk cementite and alloy additions

M. Umemoto, Z. G. Liu, K. Masuyama, and K. Tsuchiya,
*Scripta Materialia* **45**, 391–397,
[DOI: 10.1016/S1359-6462(01)01016-8](https://doi.org/10.1016/S1359-6462(01)01016-8).
Supplied seven-page PDF SHA-256:
`1103c7ec7b5154197bcafebd5c9e03224832927f4d83701e8854c2595ef4f54e`.

## Fig. 3(d): three heat-capacity traces

The authors measured the bulk compacts by differential scanning
calorimetry (DSC) using Cu as a reference (p. 392). The compacts were
mechanically alloyed and spark-plasma sintered at 1173 K for 900 s under
a 50 MPa load. That is a preparation condition, not the DSC pressure;
the JSON uses nominal 101325 Pa, with no pressure correction. These are
digitized samples of continuous experimental traces on p. 395 (PDF
p. 5), not tabulated measurement temperatures or independent replicates.

The ordinate is in cal/(mol formula units·K): Fig. 3's caption explicitly
defines one mole of cementite as three moles of metal plus one of
carbon. The stored value is \(C_{p,\mathrm{atoms}} =
C_{p,\mathrm{formula}}\,(4.184\ \mathrm{J/cal})/4\).
The alloy labels `0.2 Cr` and `0.2 Mn` mean \(y_M=0.2\) on the metal
sublattice, i.e., \(x_M=0.75y_M=0.15\) overall, with \(x_\mathrm{C}=0.25\).
The mixed-metal 3:1 configurations encode nominal composition only,
not measured partitioning, site preference, or new phase definitions.

| Trace | Sampled temperatures (K) | Rows | Review |
| --- | ---: | ---: | --- |
| Nominal Fe₃C | 335–865 | 29 | 20 through 650 K; 9 at 675–865 K flagged for possible decomposition |
| Nominal (Fe₀.₈Cr₀.₂)₃C | 150–300 and 335–975 | 34 | Preserve the gap between trace segments |
| Nominal (Fe₀.₈Mn₀.₂)₃C | 325–960 | 27 | Lower-temperature trace not assigned |

All three full-trace `CPM` records are **disabled for default fitting**. The
undoped and Mn-bearing traces cannot be assigned confidently on both sides
of their low-temperature overlap/break, so their low-temperature portions
were left out rather than assigned by vertical order. No lines were
extrapolated to the axis limits. The undoped trace reaches approximately
32.4 cal/(mol Fe₃C·K) near 483 K. More closely spaced samples there describe
the peak shape, not extra statistical weight. The undoped trace does
not close the 20–68 K gap or provide measurements above 1022 K.

The paper reports partial decomposition of undoped Fe₃C from 853 K
during heating and shows ferrite and graphite in its discussion of
the compacts (pp. 393–394). The authors' later
[review, Fig. 7 and §3](https://doi.org/10.2355/tetsutohagane1955.88.3_117)
replots these traces and attributes the rise in undoped Cp above
400 °C (673.15 K) to partial decomposition to α-Fe and graphite. The
675–865 K samples are therefore retained as **apparent DSC Cp only**,
not intrinsic cementite Cp. This flag is not a measured onset or a
correction. Do not import the review's replot as another dataset.

### Default binary Cp selection

The [enabled subset](../datasets/2-binary/C-Fe/non-equilibrium-thermochemical/CEMENTITE_D011/CPM/C-FE-CPM-CEMENTITE_D011-Umemoto2001-335-650K.json)
copies the 20 undoped samples at **335–650 K inclusive** without changing
their temperatures, values, or order. The [full 29-row archive](../datasets/2-binary/C-Fe/non-equilibrium-thermochemical/CEMENTITE_D011/CPM/C-FE-CPM-CEMENTITE_D011-Umemoto2001.json)
is unchanged and stays disabled because it also contains nine
decomposition-flagged rows. If loading disabled data, do not use the
two records together as fitting evidence. The default binary Cp
selection also includes Seltz (28 rows), Näser (19), and Andes (8),
for **75 rows** total. Completed fits retain their own selections.

Compare residuals by source and check sensitivity to the dense sampling
around 483 K. The two series have similar sampled peak heights but
different peak temperatures (Umemoto: 483 K; Näser: about 460 K), so
agreement with one source alone does not establish the peak location.
Do not add the reported Curie temperatures as separate fit targets.

### Digitization

[Fig. 3(d) transcription](Umemoto2001-fig3d.csv) records the selected
temperatures, 0-based pixel columns and trace centers, converted graph
ordinates before SI conversion, and the decomposition flags. Rasterize
the supplied PDF with Poppler `pdftoppm -f 5 -l 5 -r 600 -x 2240 -y
1850 -W 1640 -H 1620 -png -singlefile INPUT.pdf OUTPUT`. The calibration
uses the 73 and 1273 K ticks at \(x=219.5,\ 1217.5\), and the 0 and 50
cal/(mol formula units·K) axis lines at \(y=1357.5,\ 306.0\).
At a selected \(T\), round \(219.5+(T-73)\,998/1200\) to the nearest
column, then use the midpoint of the dark run belonging to the visually
traced specimen curve. Round \((1357.5-y)/21.03\) to 0.1 in the graph's
units. This is a digitization resolution, not a measurement uncertainty.
Small calibration or stroke differences affect readings most at the peak.
The extra decimal places in the JSON result from unit conversion.

## Curie estimates and other source observations

- The p. 395 thermal-expansion discussion gives **481 K** for undoped
  Fe₃C, while the p. 396 Cp discussion gives **483 K**. Preserve both
  text values without averaging, treating them as independent
  measurements, or treating the nearby digitized peak as a third anchor.
- On p. 396, the stated **320 K** and **150 K** correspond to nominal
  \(y_\mathrm{Cr}=0.10\) and 0.20, respectively. No numerical Mn Curie
  temperature or separate method for determining the Cr values is
  reported. The five JSON files include two disabled custom `TC`
  records. Curie temperatures are outputs in K; `conditions.T=0`
  indexes those outputs and is not a physical state.
- [Table 1 transcription](Umemoto2001-table-1.csv) keeps both printed
  `<481 K` expansion labels, although they do not distinguish opposite
  sides of the transition. Its **125.4 J/(mol·K)** Cp summary lacks a
  temperature; there is no basis to assign 298.15 K, match it to a graph
  coordinate, or treat it as an independent comparison point. The table
  is a summary of the authors' bulk-cementite work; their companion
  paper (Ref. 5) is a lead for checking the original table and any overlap.
- The **about 18 kJ/mol** DSC exotherm, formation upon heating from
  **580 K** for the unalloyed milled powder, and **5 K/%Cr** and
  **1.3 K/%Mn** temperature shifts (p. 393) describe processing, not
  standard formation enthalpy or equilibrium phase boundaries.
  No exact specimen-by-specimen heats, formation reference convention,
  or equilibrium endpoints were assigned. The 30% Cr specimen was
  excluded by the authors from subsequent investigation because it
  formed a different carbide. XRD after aging (Fig. 1) is not `ZPF`
  evidence. Mechanical properties and thermal expansion in Fig. 3(a–c)
  were not digitized for this thermochemical and magnetic review.

## Citation audit

The paper's key is `Umemoto2001`. Verified citation matches for its
references are below; resolving a citation does not import its data.

| Ref. | Bibliography or verification status |
| --- | --- |
| 1 | `WebbForgeng1958` |
| 2, 8 | Drapkin–Fokin at p. 177 in the English journal (also cited in the 2001 companion paper); p. 649 is cited in *Fizika Metallov i Metallovedenie* in the [2022 cementite review](https://doi.org/10.2355/isijinternational.ISIJINT-2022-048). Original title and translation correspondence not verified. |
| 3 | `Kagawa1987` |
| 4, 10 | `Mizubayashi1999` verified for Ref. 10 (p. 773). Ref. 4's p. 73 is unverified and is not treated as a second source. |
| 5 | `Umemoto2001Bulk`, published version of the paper cited as in press. Metadata checked; full text not reviewed. |
| 6 | Printed year 1964 and vol. 18, p. 31 are inconsistent with the [journal archive](https://www.jstage.jst.go.jp/browse/materia1962/18/1/_contents/-char/en); intended paper not verified. |
| 7 | The printed Webb–Forgeng p. 77 citation (with a 1948 *Metals Handbook* attribution) could not be verified; not assigned to Ref. 1. |
| 9 | `Miodownik1994` |
| 11 | `Li1998Cementite` (publisher spells the second author Ishihara) |
| 12 | `Ohira1990CastIron` verifies the proceedings; the specific Yamamoto et al. paper at p. 103 was not verified. |
| 13 | `Mizuno1997` |

The later review that replots Fig. 3(d) is `UmemotoTsuchiya2002`.
No fit, native export, or database installation was performed.
