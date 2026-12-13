# Awbery–Griffiths: drop enthalpy and fusion of seven metals

J. H. Awbery and Ezer Griffiths, [“The latent heat of fusion of some
metals”](https://doi.org/10.1088/1478-7814/38/1/343), *Proc. Phys. Soc.
London* **38**, 378–398, `AwberyGriffithsFusion`. The IOP cover and
catalog citation say 1925; the article says received 28 April 1926 and
McDonald cites 1926. Both identify the same paper. The supplied 22-page
PDF has SHA-256
`807b8088325dd8d871979843baf51949962fab04a8b4e0c1897d96d777ac20d7`.
Printed page 378 is PDF page 2; add 2 pages to the offset from 378.

## Observations and conversion

The authors measured the heat released by hot charges into a closed
water calorimeter, subtracted separately measured crucible blanks, and
reduced each drop to a common solid datum for that metal using approximate
near-room-temperature specific heats (pp. 384–390, PDF pp. 8–14).
The worked 615 °C Al example yields 147.4 cal/g to 20 °C; it is already
row 7 of the Al table. It is one drop. The furnace Pt/Pt–Rh thermocouple
was compared with standards tied to sulphur boiling at 444.5 °C and
Sb, NaCl, Au and Cu freezing at 630, 801, 1063 and 1083 °C. The calorimeter
thermometers were corrected to the hydrogen gas scale. The nominal
furnace-reading accuracy is of order 0.5 °C; the paper does not supply
pointwise calorimetric uncertainties. The hot measurement pressure was
not reported; 101325 Pa is a nominal comparison condition. The Mg
crucible was sealed and its internal pressure is unknown.

The [raw total-heat transcription](AwberyGriffiths-total-heat.csv) preserves
the printed column blocks top-to-bottom, then left-to-right, the measured
repeats (Al 516 °C, Mg 252 °C, Sn 148 °C), and the reference-only zero of
each metal. Figures 2 and 3 (p. 389) use those same drops; the columns in
the table are the numerical source and the curves resolve the undercooling
assignment. In particular, both Al 640 and 650 °C and the Sb 609 °C
drop are on their liquid branches. The order and values are retained even
where heat decreases between runs. For each nominal element \(E\),
the comparison is at the printed Celsius temperature plus 273.15 K:

$$
\Delta H_m=H_{m,\phi}(T,P)-H_{m,\mathrm{solid}}(T_{\mathrm{ref}},P)
         =q_{\mathrm{printed}}\, (4.184\ \mathrm{J/cal})\,M_E.
$$

Here \(q_{\mathrm{printed}}\) is the already reduced total heat in cal/g.
The paper does not specify a calorie definition; the conversion assumes
the thermochemical calorie. \(M_E\) is the nominal element mass in g/mol,
using [CIAAW Al](Al-energy-reference-inputs.md) and the
[CIAAW 2024 abridged table](https://ciaaw.org/abridged-atomic-weights.htm)
for the remaining metals. This is a per-mole-of-nominal-element
conversion, without compensating for impurities or historical
temperature scale. For liquid-only increments, subtract liquid enthalpies
against the same reference; the solid datum cancels. Comparing with an Al
model referenced to 298.15 K still requires subtracting its FCC enthalpy
at 293.15 K for the absolute Awbery–Griffiths drops.

| Element | Printed/PDF drop page | Solid datum (°C) / phase | Specimen freeze (°C) | Solid / liquid drops | \(M_E\) (g/mol) | Specimen and applicability |
| --- | --- | --- | ---: | ---: | ---: | --- |
| [Al](../datasets/1-unary/Al/non-equilibrium-thermochemical) | 390 / 14 | 20 / `FCC_A1` | 656.5 | 6 / 6 | 26.9815384 | Commercial Al with Fe 0.13% and Si 0.15%; two of the six liquid drops are undercooled. The highest drop is 763 °C (1036.15 K). |
| [Sb](../datasets/1-unary/Sb/non-equilibrium-thermochemical) | 392 / 16 | 17 / `RHOMBOHEDRAL_A7` | 630 | 4 / 4 | 121.76 | Cookson & Co., stated 99.95%; one liquid drop is undercooled. The measured value equals the adopted Sb thermocouple fixed point to printed precision. |
| [Bi](../datasets/1-unary/Bi/non-equilibrium-thermochemical) | 392 / 16 | 15 / `RHOMBOHEDRAL_A7` | 269 | 5 / 4 | 208.98 | Johnson, Matthey & Co., chief impurity Ag 0.013%. Liquid drops held: the authors explicitly suspect oxidation; the 279→306 °C pair decreases by 0.93 cal/g and there is no run-level correction. |
| [Pb](../datasets/1-unary/Pb/non-equilibrium-thermochemical) | 393 / 17 | 18 / `FCC_A1` | 326.5 | 4 / 4 | 207.2 | Initially Fe and Cu each 0.002%; after the experiments Fe 0.012% and O 0.0046 wt%. Nominal Pb with no run-specific composition or correction. An electrical-method cross-check is mentioned on p. 383 without independent tabulated values. |
| [Mg](../datasets/1-unary/Mg/non-equilibrium-thermochemical) | 395 / 19 | 16 / `HCP_A3` | 644 | 8 / 3 | 24.305 | Si 0.05%, Fe 0.02%. A welded crucible avoided reaction with air and calorimeter water; equilibration took about 10–15 minutes and a larger calorimeter heat-loss correction was required. |
| [Sn](../datasets/1-unary/Sn/non-equilibrium-thermochemical) | 396 / 20 | 18 / `BCT_A5` (white Sn) | 232 | 4 / 4 | 118.71 | C 0.02%, Pb and Fe traces; Sn 99.98% by difference (p. 395). The 233 °C drop is on the liquid branch, about 1 °C above the reported freeze. |
| [Zn](../datasets/1-unary/Zn/non-equilibrium-thermochemical) | 396 / 20 | 18 / `HCP_A3` | 420 | 4 / 4 | 65.38 | Described as very pure electrolytic zinc, with no numerical assay. |

Of the 71 total-heat entries, seven are datum-only zeros and 64 are
drops. Thirteen `DH` records containing 60 drops are enabled for
phase-resolved, reference-aware use; the Bi liquid record with four drops
is disabled. Stock ESPEI loads these records but does not score the
declared `DH` increments. A consumer must select the stated phase even
for undercooled drops and separately evaluate the solid reference.
Al uses the existing `AL:VA` FCC and nominal unary liquid dataset
configurations; the other records declare unary composition and phase
without assuming a database-specific sublattice model. The assays do not
establish phase compositions for an alloy equilibrium dataset.

## Same-source results kept separate

- The [fusion transcription](AwberyGriffiths-fusion.csv) gives the two
  smoothed enthalpies and their reported difference at each specimen's
  freezing temperature. Those temperatures come from cooling curves
  using the same thermocouple. The results archive the reported fusion
  gaps as seven disabled `DH-SOLID-LIQUID` records. The gaps round the
  branch differences (for example, 56.52 − 32.21 = 24.31 cal/g for Sb,
  printed as 24.3); the original rounded gaps are the JSON values. An
  independent fusion point must not be inferred from the rounded
  abstract or from the visual jump in Fig. 2 or 3.
- The [interval-mean transcription](AwberyGriffiths-mean-specific-heat.csv)
  and 14 disabled `CPM_INTERVAL` records preserve 32 reported means,
  including the small last digits and both interval endpoints. The
  comparison uses molar enthalpy in the stated phase \(\phi\) at the
  same pressure at both endpoints; the mean is in J/(mol·K).

  $$
  \overline C_{p,m,\phi}
  =\frac{H_{m,\phi}(T_\mathrm{hi},P)-H_{m,\phi}(T_\mathrm{lo},P)}
         {T_\mathrm{hi}-T_\mathrm{lo}}.
  $$

  These means reuse the drops. Apart from the Al liquid discrepancy below, the
  Mg solid means print 0.0258–0.0300 cal/(g·K), about a tenth of the
  0.280 cal/(g·K) secant between the first 252 °C drop and 618 °C.
  No decimal correction is adopted. Sn's 150–250 °C solid mean and its
  230–300 °C liquid mean straddle the reported 232 °C freeze. The
  phase extensions of those two intervals are not established.
- The [literature quotations](AwberyGriffiths-literature-quotes.csv)
  record the numeric comparisons separately, with repeated quotations
  cross-referenced. They are locators for primary-source verification
  and do not enter the dataset loader. Page 381's Cd table is a
  sensitivity reduction of Roos's calibration, without new drops.

### Aluminum crosswalk

On p. 390, the smoothed values at the specimen's 656.5 °C freeze
(929.65 K) are 252.6 cal/g for liquid and 160.2 cal/g for solid,
both relative to solid at 20 °C. Their difference, 92.4 cal/g,
is **10.431 kJ/mol** on the nominal Al basis used here.
[McDonald (1967), Table V](McDonald1967-table-V.csv), row 2, quotes
2493 cal/mol (**10.431 kJ/mol** with 4.184 J/cal), consistent with
rounding after using 26.98 g/mol. [Desai (1987), Table VIII](Desai1987-aluminum-thermochemistry.md#fusion-recommendation-and-quotations)
quotes **10.376 kJ/mol** for the same citation. Its approximately
55 J/mol discrepancy with the rendered original remains unresolved.
Desai's **10.580 ± 0.150 kJ/mol** recommendation is a different
quantity: the difference of his evaluated liquid and solid branches at
933.61 K IPTS-68, later adopted by He et al. The original Awbery–Griffiths
fusion temperature is not shifted to either Desai's value or ITS-90.

The printed 657–760 °C liquid mean is **0.66 cal/(g·K)**
(74.51 J/(mol·K)). It implies a rise of 67.98 cal/g over 103 K.
The measured 664→763 °C pair rises only 29.3 cal/g over 99 K
(33.41 J/(mol·K)); comparing the smoothed freezing liquid with the
763 °C drop gives 34.1 cal/g over 106.5 K (36.15 J/(mol·K)).
Those are checks over nearby intervals, not reconstructions of the
missing smoothed endpoints. [McDonald](McDonald1967-aluminum-drop-calorimetry.md)
suggests 0.33 cal/(g·K) (37.25 J/(mol·K)); even that is unverified.
His own 7.59 cal/(mol·K) and Desai's evaluated 31.757 J/(mol·K) are
mutually consistent and distinct from the historical interval claim.
The four above-freeze drops span just 937.15–1036.15 K and
cannot settle the high-temperature liquid slope. The undercooled drops
are retained on the reported branch and should be identified separately
in a comparison. No existing assessment input selection was changed.

## Citation and overlap audit

- Refs. [1–4, 7, 9–13] are historical fusion leads (Rudberg, Person,
  Spring, Pionchon, Robertson, Guinchant, Mazzotto, Roos and Glaser);
  [5] is Richards's reanalysis of Pionchon. Refs. [8, 15] are the
  Greenwood and Laschtschenko leads; [15] is spelled “Lascento” in the
  comparison tables. Mazzotto's prose dates on p. 380 (1910, 1913)
  differ from bibliography entries [10–11] (1882, 1891); reconcile the
  editions before assigning measurements. The Robertson and Person
  Zn values both round to 28.1 in different passages, so follow the
  individual attributions. Ref. [6], `HeycockNeville1897ZnFreezing`,
  derives Zn fusion from alloy freezing-point depression. Ref. [12],
  `Roos1916Fusion`, partly calibrates against the earlier estimates;
  its comparative and calorimetric reductions cannot be treated as
  two fully independent fusion measurements.
- Ref. 14(a) reuses `WustMeuthenDurrer1918HeatContent` (no. 204);
  14(b), no. 241 (1922), remains a separate edition lead. The Al
  and Bi Wüst gaps may involve alloy extrapolation; the Al table quotes
  94 cal/g. Ref. [16] is White's Ni/Monel report and a critique of the
  Wüst apparatus. Ref. [17] is Iitaka, *Sci. Rep. Tohoku Univ.* **8**,
  99 (1919): laboratory drops and literature-adjusted fusion results must
  be separated. The exact corrections cannot be established here.
- Al heat-content references [18–24] include the verified locators
  `Tilden1903SpecificHeatPartII` (proceedings summary, with a
  [full article](https://doi.org/10.1098/rsta.1903.0012)),
  `Schmitz1904SpecificHeat`, `Schubel1914HeatCapacity`, and
  `Schimpff1910HeatCapacity` (spelled “Schimff” in [24]). For Sb and Bi,
  pp. 392–393 also point to Voigt [20], Magnus [22], Behn [23],
  Ewald [28], Gaede [29], and Stucker [30] as applicable. These are
  heat-content leads with no new values reproduced here.
- The p. 391 specific heats quote Jaeger–Diesselhorst [25], Griffiths–
  Griffiths [26], and Nernst–Lindemann [27]. For ref. 26(a), the
  **213**, 119 locator resolves to `GriffithsGriffiths1914Temperature`,
  separate from their **214**, 319 low-temperature full article.
  Ref. 26(b) reuses `GriffithsGriffiths1914LowTemperature`; the quotation
  does not specify the source of each row. [27] lists Nernst alone
  and two locators. Check the original units, intervals, and lineage
  before treating any quoted row as an observation.
- Later citations in [McDonald](McDonald1967-aluminum-drop-calorimetry.md),
  [Desai](Desai1987-aluminum-thermochemistry.md), and
  [Bigdeli](Bigdeli2019-fcc-aluminum.md) reuse the historical evidence.
  The separate `Awbery1938AlFusion` paper remains open for an overlap
  check with the earlier determination.
