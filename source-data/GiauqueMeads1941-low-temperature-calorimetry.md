# Giauque–Meads (1941): single-crystal aluminum and copper

W. F. Giauque and P. F. Meads, *J. Am. Chem. Soc.* **63**(7), 1897–1901,
[DOI](https://doi.org/10.1021/ja01852a027), `GiauqueMeads1941AlCu`.
The supplied PDF (SHA-256
`bc51a7cef1c06c7f288cc04b0541b33bc3b6e30d6d84b595599b2a0fa06c9ce0`)
has five pages, in printed order. The measurements date to 1931 (ref. 12).

## Experimental heat capacity

[Tables I–II](GiauqueMeads1941-tables-I-II.csv), p. 1898 / PDF p. 2, give
electrical calorimetry on separate FCC specimens. Each table is transcribed
down its left \(T,C_p\) pair, then down its right pair. `row` restarts in
each pair. The JSON records use `FCC_A1`, `AL:VA` or `CU:VA` on 1:1 sites,
with no contribution from the empty interstitial sublattice to the mole basis.

| Table | Specimen | Measurements | Below 298.15 K |
|---|---|---:|---:|
| [I — Al](../datasets/1-unary/Al/non-equilibrium-thermochemical/FCC_A1/CPM/AL-CPM-FCC_A1-GiauqueMeads1941-table-I.json) | Alcoa Research Laboratory, 99.944% supplier purity, 266.37 g (9.877 g-atoms); directionally solidified and cooled in two days in graphite in an evacuated furnace. The surface carbide was removed; an etched longitudinal strip showed no phase boundaries. | 66, 15.29–301.60 K | 65 |
| [II — Cu](../datasets/1-unary/Cu/non-equilibrium-thermochemical/FCC_A1/CPM/CU-CPM-FCC_A1-GiauqueMeads1941-table-II.json) | Bureau of Standards standard-temperature sample, Lot 45a, stated purity better than 99.96%, 825.24 g (12.982 g-atoms); analogous crystal preparation in nitrogen, with solidification and anneal over five days. | 57, 14.70–300.15 K | 56 |

The copper calorimeter used a gold resistance thermometer and thermocouple
no. 103, checked against the hydrogen triple and boiling points. Helium at
one atmosphere **at room temperature** was introduced to aid equilibration.
This is a fill condition, distinct from the furnace atmosphere and the
unreported pressure at each measurement. The record uses nominal 101325 Pa
without a pressure correction.

The authors print **average** temperatures and report that neighboring
measurements covered contiguous heating intervals. They give no interval
endpoints, heats per step, or explicit finite-step curvature correction.
Use the reported experimental \(C_p\) as tabulated at these temperatures
for direct Cp preparation; a comparison of true interval averages cannot
be reconstructed. Keep adjacent entries such as Al 119.44/119.74 K and Cu
14.70/14.82 K separate. Preserve the authors' scale (0 °C = 273.10 K),
including its 298.1 K reporting convention. No offset or ITS-90 correction
was applied. The paper estimates the accuracy of the *smooth curves* at
0.1–0.2% above 35 K, about 1% at 20 K, and 2–3% at 15 K. These estimates
are not rowwise uncertainties.

One printed gram-atom is one source mole of element (atomic weights 26.97
and 63.57); the values are already molar. The authors define their calorie
as 4.1833 **international** joules. With the US international-to-absolute
joule factor 1.000165 from [NBS Circular 475, §9](https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular475.pdf),
the conversion rounds to **4.184 J/cal** at the source calorie's precision.
The US electrical-unit convention is assumed from the Berkeley provenance;
the paper does not identify its electrical calibration chain.

## Derived thermochemical tables

[Tables III–IV](GiauqueMeads1941-tables-III-IV.csv) on p. 1899 / PDF p. 3
give 34 temperatures each (15–300 K). Both tables are dependent on the
corresponding experimental series. Their six columns are stored in separate
disabled records:

- `CPM`: \(C_p\) sampled from the authors' smooth curves.
- `CVM`: \(C_v\) computed from the smoothed \(C_p\). The source estimates
  \(C_p-C_v=\alpha^2VT/\beta\) at room temperature, with volumetric
  expansivity \(\alpha\), molar volume \(V\), and isothermal compressibility
  \(\beta\). Away from room temperature it uses \(C_p-C_v=ATC_p^2\), with
  \(A=2.23\times10^{-5}\) (Al) or \(1.78\times10^{-5}\) (Cu) gram-atoms/cal,
  \(T\) in K, and \(C_p\) in cal/(gram-atom·K). Its separate volume-change
  correction was found negligible. This is not measured \(C_v\) or volume.
- `CV_OVER_CV_DEBYE`: dimensionless ratio to the authors' Debye references.
  The authors select \(\theta\) at \(C_v=3R/2\) on the reduced curves.
  These reference temperatures are not independent spectroscopic inputs
  or low-temperature limiting Debye temperatures.
- `SM` and `DH`: integrations using the same smoothed \(C_p/T\) and \(C_p\)
  with extrapolation to 0 K. `DH` is \(H_\mathrm{FCC}(T)-H_\mathrm{FCC}(0)\):
  multiply the printed \((H-H_0^\circ)/T\) by the printed \(T\) and by
  4.184 to obtain J/mol. The entropy omits nuclear-spin and isotope
  contributions. The 25 °C summary gives 6.77 (Al) and 7.97 (Cu)
  cal/(gram-atom·K); Table IV prints 7.961 at 298.1 K for Cu. The summary
  is retained as text without replacing that table value or adding a point.
- `NEG_F_MINUS_H0_OVER_T`: the printed free-energy function
  \(-(F-H_0^\circ)/T\), in J/(mol·K) after conversion, with the printed
  sign and the same-phase 0 K reference. It is not a formation energy.

Two Al entries need special care. Table III prints **1.383** for the
160 K free-energy function, whereas \(S-(H-H_0^\circ)/T=1.283\) in its
own units. Its **3.668** for \((H-H_0^\circ)/T\) at 298.1 K implies
mean heat capacities of about 6.14 and 4.30 cal/(mol·K) on the short
intervals from 290 K and to 300 K respectively, against smoothed
values of 5.778–5.826. The 290–300 K increment without that middle
value is consistent with the printed \(C_p\). The printed cells are
retained; exclude the 160 K free-energy value and the 298.1 K enthalpy
and associated free-energy values from quantitative comparison until
reconciled. These issues concern the reductions, not Tables I–II.

## Copper density and specimen comparison

[Table V](GiauqueMeads1941-table-V.csv), p. 1901 / PDF p. 5, compares
mean \(C_p-C_{p,\mathrm{single\ crystal}}\) over 50–300 K. The zero is
definitional. The other \(C_p\) entries are literature comparisons;
Dockerty's measurements end at 194 K and the authors assume the trend
continues to room temperature. The hard-drawn wire entry reads `−.20`;
it is preserved verbatim without inferring a missing digit or scoring it.
The table has one separately reported density on the authors' Cu crystal
(C. G. Maier, personal communication, ref. 17): 8.9528 g/cm³, or
8952.8 kg/m³. The disabled density record has no measurement temperature,
pressure, method, or uncertainty; `T=-1` is an archive index. The
50–300 K heading applies to the Cp comparison only. No `VM(T,P)` point
is assigned. Other densities in that table are secondary copies.

## Citation and overlap audit

| Reference | Use and remaining checks |
|---|---|
| 1–4 | Debye, Born–von Kármán, Blackman and Fine are model background. [Fine](https://doi.org/10.1103/PhysRev.56.355) is a lattice-dynamics lead for [W](future-sources/W.md); no measured W series appears here. |
| 5 | [Meads–Forsythe–Giauque](https://doi.org/10.1021/ja01852a028) is the companion primary paper for separate [Ag](future-sources/Ag.md) and [Pb](future-sources/Pb.md) specimens. |
| 6–8 | The apparatus citation prints *J. Chem. Phys.* **5**, 1 (1937); the matching [Giauque–Egan article](https://doi.org/10.1063/1.1749929) begins at 45 and also reports [CO₂](future-sources/C-O.md) measurements. Ref. 7 is an instrument note. Ref. 8 consists of the [Buffington–Schulze](https://doi.org/10.1021/ja01409a001) and [Johnston–Kelley](https://doi.org/10.1021/ja01409a004) thermocouple calibrations. |
| 9–12 | Rodebush and Rodebush, *International Critical Tables* **5**, p. 87, is an evaluated Al comparison. `KokKeesom1937Al` (ref. 10, Leiden 248e) and `MaierAnderson1934WorkEnergy` (ref. 11) are independent primary leads. Maier–Anderson used hard-drawn and annealed specimens with partly shared Berkeley thermometry. Ref. 12 dates Giauque–Meads's runs; Maier–Anderson's comparison to them is not another copy of the measurements. |
| 13–17 | [Griffiths–Griffiths full paper](https://doi.org/10.1098/rsta.1914.0021), Keesom–Kamerlingh Onnes (Leiden Nos. 143 and 147a), `Eucken1930`, and `Dockerty1937Cu` are Cu primary leads. The `Eucken1930` records already present need their own primary-page verification. Ref. 17 is the personal communication behind the measured single-crystal density. |

[Downie–Martin](DownieMartin1980-low-temperature-calorimetry.md#calibration-figures-and-overlap)
compares both elements with Giauque–Meads in Fig. 3; its own Al Table 1
is a separate experiment. [Bigdeli Fig. 1](Bigdeli2019-fcc-aluminum.md#evidence-and-citation-crosswalk)
replots the Al data, [McDonald Tables IV–V](McDonald1967-aluminum-drop-calorimetry.md#citation-and-overlap-audit)
use them in the solid smoothing, and Ditmars, Desai, JANAF and Gabriel
require lineage checks before counting any derived or republished values.
For Cu, [NBS NSRDS 18](https://doi.org/10.6028/NBS.NSRDS.18), §4.1,
gives the Giauque–Meads data some weight above about 100 K. The evaluation
and its use by Downie–Martin do not add another independent series.

[NBS Report 6484](https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport6484.pdf)
(PDF SHA-256 `d332a17a2c79b2a8700fc375c7ff4590cf5baacb6223da8e874d5e2f7a74e849`),
p. 22 / PDF p. 40, explicitly selects Giauque–Meads and Kok–Keesom for
low-temperature Al analysis. Its Table 2-1 (PDF p. 266) lists
\(C_p=5.821\), \(S=6.777\), and
\(H-H_0=1091.6\) in calorie units at 298.15 K. These do not establish
the exact row lineage of [Wagman Table 29(1)](Wagman1968.md#crystalline-aluminum),
which prints 5.82 cal/(mol·K), 6.77 cal/(mol·K), and 1.094 kcal/mol
at 298.15 K. Giauque–Meads prints 5.817, 6.769, and
\(298.1\times3.668=1093.43\) in calories at 298.1 K; the enthalpy
entry is flagged above. Treat Wagman's three quantities as potentially
shared evaluated evidence, with its exact reduction unresolved.

## Validation

Checked Tables I–V against rendered pages, retaining near-duplicate
temperatures and the flagged printed entries. Verified all 532 JSON
ordinates against the transcriptions, including the molar and enthalpy
conversions, record flags, references, and source hashes. The loader
returns 2 of the 15 new records by default and all 15 with disabled
records included. `espei --check-datasets datasets` passed. The
libreCalphad direct-fit preparation retained all 66 Al and all 57 Cu
experimental rows at the printed temperatures.
