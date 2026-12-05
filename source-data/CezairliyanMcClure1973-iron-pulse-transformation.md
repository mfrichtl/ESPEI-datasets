# Cezairliyan–McClure (1973): pulse-heating measurements across Fe γ→δ

**Source:** A. Cezairliyan and J. L. McClure, “A Subsecond Pulse Heating
Technique for the Study of Solid-Solid Phase Transformations at High
Temperatures: Application to Iron,” chapter 3 of *Thermodynamics of
Chemical Species Important to Rocket Technology*, NBSIR 73-281, 1 July
1973, pp. 37–59 ([NIST report, PDF pp. 51–73](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir73-281.pdf#page=51);
[report DOI](https://doi.org/10.6028/nbs.ir.73-281)). All 23 chapter
pages were extracted as `CezairliyanMcClure1973-subsecond-pulse-heating-iron.pdf`.
Page numbers below are printed; add 14 for the full PDF or subtract 36
for the chapter extract.

| Snapshot | SHA-256 |
| --- | --- |
| Full NIST report | `933d4852d6f8d5019adf589c2e17285995f234ae91c632db6730bad4b09ce5dd` |
| 23-page chapter extract | `db2d8e9627653224d655e7da67c973954975fbe7cb4efbca6be623d25c503949` |

The archived records cite `CezairliyanMcClure1973Iron`. The same-titled
1975 *High Temperature Science* **7**, 189–196 edition
(`CezairliyanMcClure1975IronTransition`) is identified through
[Haas–Chase](https://pubs.usgs.gov/of/1989/0138/report.pdf); its full text
and changes from the report are unverified. The 1974 Fe heat capacity
paper and the 1975 653 nm Fe strip paper are distinct publications.

## Specimens and conditions

Table 1 (p. 40) is preserved in the [impurity transcription](CezairliyanMcClure1973-table-1.csv),
including the printed totals, limits and dash. The table labels the basis
only as ppm. Ferrovac E is commercial vacuum-melted electrolytic iron;
SRM 734 is NBS electrolytic iron. Both contain several trace impurities.
The authors suggest the impurity profiles might contribute to the
different arrests but did not isolate an element or establish a
composition correction. The nominal unary `X_FE = 1` is a record index;
the assays do not constitute Fe–C or other binary phase-boundary data.
There are no separate non-Fe thermophysical observations in this chapter.

Table 2 (p. 41), dimensions in mm:

| Geometry | Specimens | Material | Nominal dimensions |
| --- | --- | --- | --- |
| Tube | T-1, T-2 | Ferrovac E | Length 89; outside diameter 6.4; wall 0.5; sighting hole 0.5 × 1 |
| Tube | T-3, T-4, T-5 | SRM 734 | Same |
| Rod | R-1, R-2, R-3 | Ferrovac E | Length 89; diameter 3.2 |
| Rod | R-4, R-5 | SRM 734 | Same |

Resistance heating began at room temperature. Current, voltage and
pyrometer output were recorded with a system capable of sampling every
0.4 ms at a full-scale resolution of 1 part in 8000. Tube pulses lasted
500–900 ms and rod pulses 800–1900 ms. The tube-wall hole approximated
a blackbody. Rod values are apparent surface temperatures at the
effective wavelength 650 nm (10 nm bandwidth). All temperatures retain
IPTS-68; no scale shift is applied. Nominal vacuum was approximately
\(10^{-5}\) torr, stored as 0.0013332237 Pa by unit conversion; no
individual pressure readings or pressure corrections are implied.

## Observations, shared evidence and eligibility

[Tables 3–5 transcription](CezairliyanMcClure1973-tables-3-5.csv) keeps
the printed row order. The six disabled JSON records in
`datasets/1-unary/Fe/evaluated/` contain 27 values:

| Locator | Quantity | Values | Reason held |
| --- | --- | ---: | --- |
| Table 3, p. 51 | Tube γ→δ arrest temperature, K | 6 | Rapid-heating plateau averages with no equilibrium or zero-rate extrapolation |
| Table 4, p. 51 | Rod γ→δ radiance temperature, K | 5 | Optical brightness, with individual true temperatures unreported |
| Table 4, p. 51 | Rod melting radiance temperature, K | 5 | Optical brightness, with individual true temperatures unreported |
| Table 5, p. 54 | γ→δ normal spectral emittance, dimensionless | 5 | Derived from related tube and rod observations; no ESPEI property |
| Table 5, p. 54 | Melting normal spectral emittance, dimensionless | 5 | Derived from the same rods and adopted tube melting temperature; no ESPEI property |
| p. 53 | R-4 γ→δ pulse transformation energy, J/mol Fe | 1 | Provisional single-run integration, with no verifiable reduction to equilibrium enthalpy |

The listed γ→δ phases are FCC_A1 → BCC_A2; melting is BCC_A2 →
LIQUID. These labels identify the heating events. Where the actual
temperature is absent, disabled JSON uses `T = 298.15 K` only to index
values; this has no physical meaning. The melting-emittance series has
the authors' adopted **1808 K** as its reference. The apparent
temperatures are retained as outputs, never used as thermodynamic
conditions.

Table 3 has five tubes and six runs: T-5 (low) reached 1710 K, T-5
(high) reached melting, and the attempted second run of T-1 failed.
The authors report tube group means of 1673 K (Ferrovac E) and
1683 K (SRM 734; the row mean is 1682.5 K when both T-5 runs are
counted), rod transition radiance means of 1555 and 1562 K, and a
rod melting radiance mean of 1667 K. These means reuse the
corresponding rows. For the melting radiance data the text
gives 0.4 K as the maximum difference from the reported 1667 K mean
(the unrounded row mean is 1667.08 K). This is between rods; the
maximum deviations in Tables 3 and 4 are **within** transition
plateaus. The reported error estimates
(p. 55) are 10 K for tube transition temperature, 5 K for radiance
temperature, 10% for transformation energy and 5%/3% for transition/
melting emittance. They are distinct from within-run deviations and are
not specified as standard deviations or independent per-row weights.

Table 5 relates the rod radiances to the tube temperatures at each
event. The per-specimen emittances give transition means 0.36767
(Ferrovac E) and 0.361 (SRM 734); p. 53 instead assigns 0.361 and 0.368,
respectively. The archive preserves the table's specimen labels and
values, with the prose discrepancy unresolved. The reported mean melt
emittance of 0.355 comes from those same five Table 5 rods. The
chapter adopts the [1974 paper's](Fe-solid-calorimetry-crosswalk.md#cezairliyan-and-mcclure-1974)
1808 K true melting temperature for that reduction.

The **890 J/mol Fe** for R-4 is the reported energy from integrating
absorbed power over the γ→δ plateau, whose duration was inferred from
the temperature profile. R-4 is SRM 734 at a reported 1200 K/s just
before the transition. The source does not publish the power samples,
integration window, loss correction or measured true temperature of R-4.
Its **1561.0 K** is the rod radiance reading. The energy is archived as
printed, without a calorimetric reference shift or assignment to
\(H_{\delta}(T)-H_{\gamma}(T)\) at an inferred temperature.

### Figures and 1974 overlap

- Fig. 1 (p. 42) is a representative oscilloscope radiance trace with
  two plateaus and a time bar, without a radiance calibration or run key.
- Figs. 2–3 (pp. 44–45) plot time in ms. Fig. 2 identifies both T-5
  runs and labels 1683.1, 1683.8 and 1808.6 K; Fig. 3 labels R-4
  radiance plateaus at 1561.0 and 1667.4 K. The latter values repeat
  Table 4. Neither figure supplies the synchronous power records.
- Figs. 4–7 (pp. 47–50) show the same transition runs near the plateaus,
  on an arbitrary time coordinate of 0.833 ms per unit. Most traces
  show roughly 2–5 K initial overshoot. The plotted windows and plateau
  annotations do not establish a zero-rate or reverse transition.
  Fig. 8 (p. 52) replots Tables 3–4 by specimen number.
- **T-5 (high) at 1808.6 K** agrees with the value and heating-to-plateau
  trace of specimen 2 in the 1974 paper, §3 and Fig. 1; that paper's Fig.
  2 shows the two specimens' plateaus. The report and paper share the
  authors, SRM material, apparatus and temperature scale. The 1808.6 K
  plateau is treated as shared with the [existing 1974 melt record](../datasets/1-unary/Fe/evaluated/FE-MELTING_ARREST_T-BCC_A2-LIQUID-Cezairliyan1974-figure-2.json).
  No run log maps the other transition traces to the 1974 Cp specimens
  or resolves broader overlap with that acquisition. No figure trace
  samples were turned into additional observations.

## Table 6 and citation audit

Table 6 (p. 54) is a secondary literature comparison. The authors say
the temperatures are corrected to IPTS-68 but do not show the
individual scale reductions. Values and years below are as printed
and are kept here for source tracing, not duplicated as observations.

| Investigator | Ref. | Year | Transition, K | Energy, J/mol | Source crosswalk |
| --- | ---: | ---: | ---: | ---: | --- |
| Bristow | 6 | 1939 | 1663 | — | *Iron Steel Inst. Spec. Rep.* **24**, 1–8; primary pages and original scale open. Cited for melting by the 1974 paper too. |
| Boulanger | 7 | 1956 | 1667 | — | `Boulanger1956Fe`; compare the 1955 communication and the 1962 Ferrier–Olette adopted temperature. |
| Pattison and Willows | 8 | 1956 | 1675 | 870 | `PattisonWillows1956Iron`; primary drops and heat reduction open. Haas–Chase repeat this source and list 865 J/mol; verify the original units and rounding. |
| Olette and Ferrier | 9 | 1958 | 1675 | 1170 | `OletteFerrier1959` (1958 meeting, 1959 publication); primary paper 4H and its run crosswalk to 1962 remain open. |
| Ferrier and Olette | 10 | 1962 | — | 1100 | `FerrierOlette1962Iron`; [existing audit](FerrierOlette1962-iron-drop-enthalpy.md) covers the related 263 ± 70 cal/mol reduction at Boulanger's adopted temperature. |
| Dench and Kubaschewski | 11 | 1963 | 1666 | 837 | `dench_1963`; the chapter misprints Kubaschewski's initial. Primary calorimetry and reduction still to verify. |
| Braun and Kohlhass | 12 | 1965 | — | 850 | `braun_1965_spezifi-warme-von`; see [Braun–Kohlhaas audit](BraunKohlhaas1965-calorimetry.md#fe-heat-capacity-and-transformations) for the verified value and uncertainty. |

Other chapter references:

- [1] `Cezairliyan1971PulseApparatus` and [2] `Foley1970OpticalPyrometer`
  describe the apparatus and optical response. These are calibration
  leads, not independent Fe values.
- [3] `Cezairliyan1970Mo` is the related Mo instrumentation/error
  precedent, *J. Res. NBS* **74A**, 65–92. Its primary Mo data are a separate
  [checklist item](future-sources/Mo.md), not values in the Fe study.
- [4] `IPTS1968` is the scale source. [5] `Cezairliyan1974` was in
  press when cited and supplies the shared melt reduction above.
- [13] The chapter cites Bidwell's “Radiation from solid and molten
  iron,” *Phys. Rev.* **1**, 482–483 (1913). The 653 nm Fe strip paper
  (`CezairliyanMcClure1975IronRadiance`) gives **3**, 439–449 (1914) for
  that title, where APS lists “A Comparison of Actual and Black-Body
  Temperatures” (`Bidwell1914BlackBody`). The relationship between these
  citations and the origin of the quoted melt emittance 0.38 remain open.
- [14] `BurgessWaltenberg1915Emissivity` is quoted for 0.360 at about
  1800 K and 0.370 near the transformation; verify the original wavelength,
  material labels and temperatures. [15] `WahlinKnop1948Emissivity`
  is cited for an approximately 4.5% change across the transformation.
  The authors estimate a corresponding 6 K radiance increase at 1675 K
  but do not see it in Figs. 6–7. The earlier paper also has separate
  [Co](future-sources/Co.md) evidence; no Co data are reproduced here.

Open source priorities are tracked in the [Fe checklist](future-sources/Fe.md):
Sale–Normanton, Dench–Kubaschewski and Pattison–Willows for independent
γ→δ evidence, and the 1975 edition to check changes to the pulse results.
