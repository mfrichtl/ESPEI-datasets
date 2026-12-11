# Wells (1938): solid Fe–C graphitization and the graphite boundaries

Cyril Wells, [“Graphitization in High Purity Iron-Carbon Alloys”](https://archive.org/details/sim_american-society-for-metals-asm-transactions-quarterly_1938-06_26_2/page/n4/mode/1up),
*Transactions of the American Society for Metals* **26**(2), 289–344,
June 1938 (`Wells1938`). The byline and printed pagination were checked;
the paper was presented in October 1937. The supplied 56-page snapshot
has SHA-256 `95994fab6c0d761008a04e33f3fc2ca2b3c4e6babccad3164d3b2a877d8106e9`;
its PDF page number is printed page minus 288. Discussion starts on p. 344;
use the [issue scan](https://archive.org/details/sim_american-society-for-metals-asm-transactions-quarterly_1938-06_26_2/page/n59/mode/1up)
through p. 357 (leaf `n72`) for the rest and the author's closure. Do not
attribute discussants' data or interpretations to Wells's experiments.

## Fe–C solid boundaries

| Result | What establishes it | Treatment |
| --- | --- | --- |
| **840 °C / 0.96 wt% C** FCC–graphite | On p. 314 (PDF p. 26), Wells adopts one endpoint from dissolution/precipitation temperatures in alloys 7 and 8 extrapolated from finite rates (Figs. 17–18). | [One enabled partial `ZPF`](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-Wells1938-FCC_A1-GRAPHITE-solvus.json), not two measurements or a direct FCC assay. At complete dissolution the adopted alloy carbon is the FCC endpoint; the unassayed graphite endpoint is `null`. |
| **738 ± 3 °C** graphite eutectoid | Alloy 9 (2.98 wt% *bulk* C) gave evidence of prior austenite after 50 h at 742 °C, but none after the reported 20 h and later 150 h holds at 738 °C (p. 314 and method on p. 299). | [Experimental temperature estimate](../datasets/2-binary/C-Fe/evaluated/C-FE-STABLE_EUTECTOID_T_K-Wells1938-stable-eutectoid-temperature.json), archived separately from the composition. Disabled for stock ESPEI (temperature-only invariant); useful for explicit invariant-temperature review. Neither a phase fraction nor a symmetric statistical error is inferred. |
| **0.69 wt% C** FCC at 738 °C | Fig. 49 (p. 331 / PDF p. 43) and p. 333: S′ is the intersection of the experimental temperature with the assumed common GS/GS′ α/γ boundary from the earlier work. | Disabled comparison. No new ferrite or austenite phase assay. The author gives ±0.015 wt% C in the closure (p. 353, leaf `n68`), versus Schwartz's ~0.03 wt% estimate (p. 345, leaf `n60`); neither captures the whole common-boundary assumption. |

For the 840 °C estimate, Wells held both alloys at 875 °C for at least
1 h before cooling, restricted graphite growth, and used 2, ½ and ⅛ K/min
ramps (pp. 312–314). Fig. 18's extrapolated intersections are not simply
the slowest-rate arrest or an independently measured point at zero rate.
The author's stated accuracy is **“± 5 degrees Cent. or 0.01 per cent
carbon”**; this is not a set of independent standard deviations or fit
weights. The higher-carbon alloy is referred to as 0.97 wt% in the
text, but [Table II](Wells1938-table-II.csv) gives the post-test average
0.972 (`D`), from 0.968 and 0.976, and 0.95 `D` for alloy 7. The closure
refers to “Table I” for these assays, but the rendered alloy table is II.
Wells's general accuracy statement for the differential dilatometer
is ±5 °C at 2 K/min and ±2 °C at ⅛ K/min (p. 297); do not substitute
either for a pointwise scatter estimate. Schwartz accepted the 840 °C
point but questioned deriving the rest of the line from one neighborhood;
Wells's closure explains why the 0.75 wt% alloy in Fig. 10 is not a
second solvus experiment (heterogeneity, overlapping transformations,
and larger graphite). Do not digitize the S′B interpolation or BE′
extrapolation as observations.

The 738 °C estimate is the highest tested temperature at which the
microscopic method found no evidence of reaction; Wells explicitly
allowed a slight low bias (p. 299). Figs. 13 and 15 and the 734 °C hold
in Fig. 50 support it but do not provide independent eutectoids. Fig.
13B mixes **commercial alloy heating** with **binary alloy cooling**;
Wells discusses a possible 6–8 °C shift of the commercial branch
(pp. 311–312). Do not use the mixed-rate fit or a corrected branch as
a second measurement. Fig. 16 shows overlap with the carbide eutectoid
and different outcomes with different starting microstructures. The
**723 °C / 0.80 wt% C** metastable S in Fig. 49 and its α/γ and
FCC–cementite branches are inherited from Mehl–Wells, not new Wells
equilibria. The separate metastable finite-rate observations are kept
as non-equilibrium features only.

## Liquid assignments and cementite

On alloy 9, the 1120 ± 10 °C / 200 h vacuum test produced considerable
graphite, while a rapid no-hold control gave no microscopically
detectable graphite (pp. 318–319, Fig. 23). The 1125 ± 10 °C / 150 h
hydrogen–dipentene–benzene run also formed graphite and left the
specimen somewhat ellipsoidal (Fig. 24, pp. 319–322). Wells **suggested** it
may have approached or exceeded incipient melting; he did not observe
a melting arrest or assay liquid. The gas mixture could also have
affected nucleation. Fig. 22 is as-cooled starting microstructure,
and Fig. 39 relates to the Fig. 24 treatment, not a replicate. The
1120/1125 °C tests are neither stable or metastable eutectic temperatures
nor liquid–cementite solubilities; 2.98 wt% C is the bulk alloy. Wilson's
stronger interpretation on p. 349 is discussion, not new evidence.

Figs. 25–38 show that time, initial graphite nuclei, and heat-treatment
history strongly affect graphitization. For example, Figs. 27–30 compare
the same 1050/950/850/750/675 °C schedule (72/24/24/48/96 h) in vacuum
and protective gas, with microscopy only after the full sequence.
The last stage is not a stand-alone solvus or a measured zero cementite
fraction. Fig. 37's 48 h at 700 °C plus 250 h cycling at 700–740 °C
and Fig. 38's multi-stage treatment ending in 72 h at 733 ± 2 °C
likewise do not quantify phase fractions or phase compositions.

The ~1200 °C crossover in pp. 337–338/Figs. 51–52 results from
extending two solvi outside the observed range; the proposed `L+C`
field is hypothetical. The ~1480 K / 1207 °C quoted in the closure
is a Kelley standard-state formation-energy zero for FCC Fe + graphite
→ cementite, not an observed crossover or a liquid tie line. The
paper supplies **no liquid endpoint, measured eutectic arrest, activity,
or quantitative cementite formation datum**. No gas composition or
quotient was measured for a Fe–C–H or C–H assessment.

## Commercial Fe–C–Mn specimen

Alloy 10 is the previously graphitized steel credited to Kinzel–Moore.
[Table II](Wells1938-table-II.csv) reports **0.15 wt% C, 0.49 wt% Mn,
0.02 wt% Si, 0.023 wt% S, 0.015 wt% P**. Those minor elements are kept
in the assay; nominal ternary archive coordinates use Fe balance after
C and Mn. They are not phase compositions. Two 50 h microscopy tests
at 730 and 734 °C (Figs. 19–20; cooling at 6 K/min) bracket a change
in microstructure. Wells reports **730 ± 3 °C** as the *apparent*
graphite eutectoid for this particular steel (p. 316); archive the two
observations and the estimate separately. The illustrative ~8 °C
depression is a comparison with the binary, not an isolated
Mn derivative or evidence that Si, S, and P have zero effect.

Figs. 13–14 report rate- and history-dependent transformations.
Fig. 14B prints **855** where its arrow is near **755 °C** on the
axis; the raw row retains 855 and is excluded from numerical records
pending confirmation. In Fig. 53, the initial graphitized steel
was held at 795 °C for 3 h and at 1000 °C for ¾ h (A); reheating
from 750 °C (B) and later from 650 °C (C) each gave a reported
\(A_{c3}=852\,^\circ\mathrm C\) at 2 K/min, with different prior
carbon sources. The closure says they agree within 1 °C, not that
they are two exact equilibrium tie lines. The assay, two hold
observations, finite-rate features, and apparent temperature are
separate disabled [C–Fe–Mn](future-sources/C-Fe-Mn.md) records.

## Raw data, conversions, and scope

- [Table I](Wells1938-table-I.csv) preserves the two feed-iron
  assays, including blanks and upper bounds; [Table II](Wells1938-table-II.csv)
  preserves all ten alloys, replicate assays, and `D` (sampled after
  dilatometry). Unreported entries are not zeros. Neither feed assay is
  unary Fe thermochemistry; trace elements in binary specimens do not
  establish independently varied alloy systems.
- [Printed finite-rate readings](Wells1938-finite-rates.csv) preserve
  labelled features; [hold observations](Wells1938-holds.csv) preserve
  times, stated atmospheres, and microscopy descriptions. These are not
  independent equilibrium points. The qualitative micrographs and
  offset dilatation traces are not quantitative phase fractions, nor do
  they establish an absolute, single-phase equilibrium expansion curve.
- [Fig. 18](Wells1938-fig-18.csv) records the centers of the resolvable
  open symbols, top to bottom within each rate and branch. Render PDF
  p. 23 at 300 dpi, grayscale, with crop `1225x640+530+1760`;
  coordinates are relative to the crop (y down). Read local y ticks
  at 860/840/820/800 °C: A `170/303/435/573`, B
  `172/304/437/571`. Interpolate between adjacent ticks and round to
  1 °C, a read resolution, not precision. Use the printed x-rate
  groups, not a linear rate calibration. Where circles overlap
  so their centers cannot be separated (notably at 2 K/min near
  809 °C in A), do not invent replicates; use Fig. 17 for the
  exact 810 °C reading. The six labelled Fig. 17 values and the
  plotted panel A are linked evidence, not additive observations.
- Convert \(T=t+273.15\). With each \(w_i\) in wt%,
  \(X_i=(w_i/M_i)/\sum_j(w_j/M_j)\), with \(M_C=12.011\),
  \(M_{\rm Fe}=55.845\), and \(M_{\rm Mn}=54.938044\) g/mol.
  No site-fraction or historical temperature-scale correction
  is inferred. The methods report vacuum of order 1 micron Hg
  (~0.133 Pa) for differential dilatometry and microscopy (pp. 297,
  299, 322), not a runwise pressure series. The dataset's 101325 Pa
  is nominal only; no pressure correction is applied.

## Citation audit and overlap

| Source | Role and next check |
| --- | --- |
| [1], [7], [12], [23–28] | `Epstein1936`, Archer/ASM Handbook (1936), Honda (1929), Sauveur (1916), Hatfield (1928), and Hanson (1927) are diagram/source guides here. Fig. 52 adapts Epstein with a hypothetical field. Hanson is specifically an Fe–Si–C source; follow its original alloys separately, not as data in Wells. |
| [2], [8], [10–11], [15a–c] | Yap (1932, `https://doi.org/10.1039/TF9322800788`), Körber–Oelsen, Honda–Iwase–Sano, Becker (1925, JISI no. 2 p. 239, distinct from Becker 1930), `BramleyLord1932` and Chipman's discussion of Schwartz are competing thermodynamic reductions or their underlying gas sources. The excerpt contains no usable runwise gas data. |
| [3], [13–14], [17–22] | `Schwartz1935Cementite`, `KinzelMoore1935` (1934 preprint in [14], same sample family), [Ruer (1921)](Ruer1921-iron-carbon.md#what-the-thermal-arrests-establish), `Mehl1937` (June 1937 preprint in [19]), `RuerIljin1911`, `Soehnchen1931`, and `Gutowsky1909`. Wells cites Ruer's finite-rate double eutectoid, not a new 736 °C observation. Wells's Fig. 51 squares/dots replot Söhnchen–Piwowarsky/Gutowsky, with only selected Gutowsky rows; check originals, particularly the quenched combined-C basis and potential decarburization. In Söhnchen–Piwowarsky the title also identifies Ni, Si, Al and P additions. Do not infer those alloy results from this figure. |
| [29–35], [41], [45], [54], [56] | Schwartz and coauthors' resistivity, differential-dilatometer method papers (`WellsAckleyMehl1935` [32]; Walters–Gensamer Fe–Mn [35]), `Austin1934Fe` [41], Schwartz–Van Horn–Junge's cementite microscopy, Boyles's cast-iron freezing, and [Esser–Müller's lattice work](Esser1933-lattice-expansion.md). Fig. 21H explicitly replots Austin, not unary Wells measurements. The **3.675 to 3.689 Å** comparison at 900 °C (p. 339) combines an Esser–Müller baseline and Wells's dilatometric estimate; the 850 °C estimates in the closure are likewise not in-situ Wells XRD. |
| Discussion, pp. 344–357 | Schwartz quotes unpublished Nusbaum values at about 850 °C, **3.6410 ± 8 Å** and **3.6734 ± 16 Å** as printed, without the underlying measured compositions, procedure, or an explicit uncertainty scale. Do not rescale the suffixes or use these as equilibrium structural targets. Diederichs cites Hays–Flanders–Moore (1924) on commercial thermal arrests; Austin and Wells cite secondary thermochemical comparisons, including `Kelley1937` p. 45. Wells cites Gröber–Hanemann (1937) for carbide/graphite morphology at high carbon; neither the quoted comparison nor the proposed high-temperature claims in the closure are new melting measurements. |

`Gurry1942` Fig. 3 replots Wells's point and uses the 738 °C / 0.69 wt%
anchor; Gurry's [three sealed-tube measurements](Gurry1942-graphite-solubility.md)
are separate, later and at higher temperatures. `Mehl1937` shares the
alloy-preparation/thermometry lineage and supplies the metastable
boundaries Wells used. It explicitly avoided graphitization in
its boundary work and announced this separate investigation. Keep
its primary endpoints, not another copy digitized from Fig. 49.
Likewise, `Smith1946` Table IV adopted solubilities, `DarkenGurry1951`
Table IV curve values, and later replots (e.g. Ban-ya 1970 Fig. 4 and
Hawkes–Morris Fig. 6) are not independent Wells checks. The independent
Heumann–Große-Wördemann XRD isotherms remain separate; their extrapolated
735 °C / 0.77 wt% C is not a measured counterpoint to Wells's inferred
0.69 wt%. No existing dataset flags, assessment selections, or
installed model changed.

Replay with `python3 source-data/generate_wells1938.py --check datasets`
and validate with `espei --check-datasets datasets`. See the
[C–Fe](future-sources/C-Fe.md), [C–Fe–Mn](future-sources/C-Fe-Mn.md)
and [unary Fe](future-sources/Fe.md) checklists for remaining sources.
