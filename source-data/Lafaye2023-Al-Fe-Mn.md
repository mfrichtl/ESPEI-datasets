# Lafaye, Oishi & Harvey (2023): θ calorimetry and Mn substitution

[J. Alloys Compd. **944**, 169054](https://doi.org/10.1016/j.jallcom.2023.169054),
PII `S0925838823003572`. [PolyPublie accepted manuscript](https://publications.polymtl.ca/10800/1/2023_Lafaye_Comprehensive_study_thermodynamics_Al13Fe4_solid.pdf),
SHA-256 `669d58918e469dda14f66b3cdb387988af2d8f9cf385d6b2f3c8323dad486c7e`.
The table and figure pages cited below have the same printed and PDF
page numbers in this snapshot. No numerical supplement or individual
alloy Cp scans were recovered. The disabled tabular archives retain
the printed column order: where several fields share a composition,
the JSON repeats that composition for each field and names the fields
in `source` metadata. This layout is for retrieval, not equilibrium
fitting.

## Heat capacity

Section 2.2 describes continuous heating at 5 K/min with a Setaram
Labsys Evo pseudo-Tian–Calvet 3D-Cp sensor, sapphire sensitivity
calibration, and 410 ± 20 mg of crushed synthesis powder in a capped
alumina liner and platinum crucible. The paper states that the three runs
per composition were averaged, the maximum run-to-run deviation was 5%,
and the maximum reported relative deviation of the fit from the data was
3%. The authors claim roughly 5% relative accuracy above 600 K based on
checks with Al powder and solid Al₂O₃. No pointwise uncertainties,
covariance, scan-specific masses or distinct assay of the measured
powders are given. No Cp correction for residual Al is described.
Each composition is nominal \(x\) in \(\mathrm{Al}_{13}\mathrm{Fe}_{4-x}\mathrm{Mn}_x\),
so \(X_{\rm Al}=13/17\), \(X_{\rm Fe}=(4-x)/17\), and \(X_{\rm Mn}=x/17\).
The ordinate explicitly uses J/(mol atoms·K); no molar conversion is
made. Ambient pressure is indexed as nominal 101325 Pa.

| Nominal \(x\) | Acquisition (K) | Dotted mean readout (K) | Points | Dataset role |
| --- | --- | --- | ---: | --- |
| 0 | 473–1223 | 600.2–1220.6 | 107 | [Enabled direct Cp, nominal `AL:FE` 13:4](../datasets/2-binary/Al-Fe/non-equilibrium-thermochemical/AL13FE4_MC102/AL-FE-CPM-AL13FE4_MC102-Lafaye2023.json) |
| 2/3 | 473–1150 | 600.3–1131.7 | 84 | [Held bulk Cp trace](../datasets/3-ternary/Al-Fe-Mn/evaluated/AL-FE-MN-CPM_PLOT_TRACE-x2over3-fig-8-Lafaye2023-held.json) |
| 4/3 | 473–1110 | 600.5–1105.6 | 77 | [Held bulk Cp trace](../datasets/3-ternary/Al-Fe-Mn/evaluated/AL-FE-MN-CPM_PLOT_TRACE-x4over3-fig-8-Lafaye2023-held.json) |

The ternary plots describe bulk specimens with known residual Al in the
synthesis products. Hold them as specimen traces until a Mn-bearing θ
model and a defensible treatment of the phase fractions are available.
The binary powder has no separate assay in the paper; its active record
is a nominal stoichiometric comparison, with no inferred site fractions.
The readouts are samples of averaged measurement traces, with no claim
that the display dots are individual instrument acquisition points or
statistically independent repeats. Use whole-source comparisons; do not
pool the dots as 107 independent calibration experiments.

### Digitization and cross-checks

The [Cp transcription](Lafaye2023-figs-7-8-cp.csv) retains centroids
in the 288-dpi Poppler PNGs (2448 × 3168 pixels, origin upper left,
integer pixel indices from zero). Fig. 8 tick centers are 761/1753 px
at 600/1200 K and 1837/903 px at 23/34 J/(mol atoms·K); Fig. 7 uses
678/1836 px at 200/1400 K and 1837/943 px at 14/36. Convert each axis
linearly, rounding to 0.1 K and 0.01 J/(mol atoms·K) for storage.
Select the separate eight-connected colored cores of the dotted
mean traces: Fig. 8 green `(102,255,102)`, orange `(255,179,102)`,
red `(255,102,102)`; Fig. 7 uses the same green. The CSV retains the size
of each selected core. Ignore legend swatches, solid fit and other
overlays, and skip obscured dots where the core is indistinct. No points
were inserted at acquisition endpoints. Fig. 7 gives 56 independent
*readouts of the same binary trace*, within 0.06 J/(mol atoms·K) of
linear interpolation on Fig. 8. It is a digitization cross-check only.
Fig. 8 starts near 26.14, 27.15 and 28.17 J/(mol atoms·K) for the three
specimens, so the prose claim of a maximum difference below 1 is not
true of the plotted raw averages near 600 K. The Fig. 8 labels and
readouts are preserved.

Fig. 7 labels the Illeková overlay “Ilekova2004” but cites the
[2002 Thermophysics paper](Joubert2023-Illekova2002-cp.md).
It also labels the Rank markers as a Maier–Kelley fit and cites the
[Rank pooled measurements](Rank2018-Al-Fe.md) as the underlying study.
The [Zienert 2017](Zienert2017-Al-Fe.md) overlay is another reused
series. None is counted as new calorimetry. The new Fig. 8 binary
trace agrees with the Rank Table 6 series near 600 K and is about
2.8 J/(mol atoms·K) higher near 1000 K at matched temperatures.
The difference warrants review using the independent θ formation and
heat-increment evidence and the differences in method/specimen. Agreement
with an enthalpy construction using the same Cp does not settle the
calibration question. The 600–1323 K integral discussed in §3.1
extends beyond the reported 1223 K binary Cp measurement window.

### Published curves

The [Fig. 8 curve transcription](Lafaye2023-fig-8-cp-models.csv)
samples the drawn solid fit strokes on a 20 K grid and the separate
black NKR dash centers near that spacing. These are disabled comparisons.
The elemental functions used for the dashed NKR line are not specified.
The accepted-manuscript abstract prints

$$
C_p(T)=23.97+8.18\times 10^{-2}T-7.63\times 10^5T^2 .
$$

With \(T\) in K the expression is inconsistent with the plotted scale
and the stated Maier–Kelley form. The interpretation below reproduces the
binary solid-line samples within 0.06 J/(mol atoms·K) over the plotted
600–1223 K window; it is an inferred reading, pending a corrected formula
from the authors or the version of record.

$$
C_{p,\mathrm{inferred}}(T)=23.97+8.18\times10^{-3}T-7.63\times10^5 T^{-2}.
$$

Table 5 instead gives a separate assessed Gibbs function per 102-site
cell, with the printed digits and column multipliers retained in the
[coefficient transcription](Lafaye2023-table-5-model-parameters.csv).
For the binary, \(A=-3.7182\times10^6\) J/mol cell and
\(B=1.2246\times10^4\) J/(mol cell·K). On that cell basis, the
remaining terms give

$$
G_{\theta,\mathrm{Table\,5}}(T)
=A+BT-2219T\ln(T/\mathrm K)-0.5049T^2+1.5610\times10^7 T^{-1}.
$$

$$
C_{p,\theta,\mathrm{Table\,5}}(T)
=\frac{-T\,G_{\theta,\mathrm{Table\,5}}^{\prime\prime}(T)}{102}
=\frac{2219+1.0098T-3.1220\times10^7T^{-2}}{102}.
$$

The coefficients carry the powers of K implied by the corresponding
terms; both Cp functions are on the mol-atom basis. Within the overlapping
binary trace the Table 5 function differs from the plotted Maier–Kelley
fit by up to about 0.22 J/(mol atoms·K). The \(T^{-2}\) functions are
not valid physical near-zero limits. The source does not provide full
Gibbs function validity ranges or a quantified optimization objective or
weights. The paper's parameters and plotted curves are stored as model
evidence; this ingestion did not optimize a model or select coefficients.

## Synthesis enthalpy and structure

The §2.1 synthesis uses 3N elemental powders and a type-S plate rod at
5 K/min. The authors report one exotherm starting near 918 ± 1 K,
onset 920 ± 1 K, width 12 ± 1 K and integration over 910–930 K, with
the remaining Al mass subtracted in the formation-enthalpy reduction.
The [Table 3 transcription](Lafaye2023-table-3-heats.csv) preserves
all eight individual formation enthalpies and both printed means
(−24.04 and −22.76 kJ/mol atoms at nominal \(x=2/3\) and \(4/3\)).
The formed compound's composition was not independently assayed;
references are pure fcc Al, bcc Fe and A12 Mn at the reaction temperature.
Multiplication by 1000 gives J/mol atoms in the
[held calorimetry record](../datasets/3-ternary/Al-Fe-Mn/evaluated/AL-FE-MN-HM_FORM_SPECIMEN-table-3-Lafaye2023-held.json).
The means use those same four repeats each. The authors' upper bound
from their regression in Fig. 5 is not an uncertainty assigned to the
individual synthesis runs. The reported 40.3 and 37.6 J/mol atoms across
the integration window are estimated from Cp, not additional heats.
The [Fig. 1 signals](Lafaye2023-fig-1-dsc.csv) are dependent qualitative
process evidence; the run IDs and baselines needed to reintegrate Table 3
are unavailable. The 288-dpi axes use x = 630/1784 px at 400/1100 K and
y = 966/616 px (top), 1553/1203 px (bottom) at 0/500 mW. Sampling keeps
visible isolated stroke centers and the apex separately; steep unresolved
columns are left out.

The [Table 2/Figs. 2–3 XRD transcription](Lafaye2023-table-2-xrd.csv)
records both \(C2/m\) lattice refinements with as-printed last-digit
uncertainties and θ/Al mass fractions of 97.2(5)/2.8(1) and
98.1(4)/1.9(1) wt%. Derived conventional cell volumes are 1488.804 and
1492.633 Å³; these are distinct compositions, so their difference is not
thermal expansion. The labeled Cu diffraction patterns embed XRD
intensity and Rietveld contributions with no raw counts table or
specified intensity units/transformation in the axes. The numerical
archive uses the refinements and does not assign raw intensities or
elemental occupancies from those plots. No elasticity or thermal
expansion data are reported. [Table 1](Lafaye2023-table-1-grin-coordinates.csv)
reprints 20 fractional positions from Grin et al. [49]
(`GrinEtAl1994AlFe`), including four `4i` and one `8j` Fe sites.

The 2023 binary formation quote (−26.8 kJ/mol atoms) and the binary
marker in Figs. 4–5 are the **same** 2022 DSC experiment [22], now
archived as a disabled citation. The [2022 repository entry](https://publications.polymtl.ca/10365/)
and indexed Table 3 identify three DSC repeats (−26.71, −26.84,
−26.73; mean −26.76 kJ/mol atoms, 920 K, fcc Al and bcc Fe).
The indexed refinement assigns 99.9 wt% θ to the binary sample and
attributes the explicit 2.9 wt% Al subtraction to sample #2 (Co-bearing).
The 2022 PDF page images could not be retrieved from PolyPublie,
ScienceDirect, or SSRN in this batch. Those indexed details remain a
lead, not a primary 2022 record. Verify the rendered Tables 2–3,
the residual Al and DSC reference reduction before using the 2022 anchor.

## DFT and calculated ordering

[Table 4](Lafaye2023-table-4-dft.csv) stores 32 ordered configurations
in Fe(1)…Fe(5) order (4:4:4:4:8 with 78 Al sites), including the two
binary endpoints, all static total energies, and formation enthalpies at
0 K. Reference energies use fcc Al, bcc Fe and α-Mn (A12). The all-Fe
row, −31.335 kJ/mol atoms, matches the 2022 binary DFT value; avoid
counting it twice. The all-Mn θ endpoint is a hypothetical endmember
in [Al–Mn](future-sources/Al-Mn.md). The 30 intermediate structures
and the endpoints are partitioned by actual component systems and
held. No new site-resolved phase model is asserted. The Fig. 6 mixing
reduction subtracts the composition-weighted endpoint enthalpies; the
minimum from the printed table is −0.538 kJ/mol atoms at \(x=4/3\),
occupying the Fe(5) site group with Mn. Fig. 4 and Fig. 6 re-use the
Table 4 data.

Figs. 9–11 report **Mn** site fractions at 300/920/1173 K despite the
prose referring to Fe site occupation factors. Fig. 12 gives the
dependent configurational entropy and an ideal comparison. The
[model readout](Lafaye2023-figs-9-12-model-traces.csv) samples the
labeled \(x=2/3,4/3,6/3,8/3,10/3\) ticks where the stroke is
unambiguous. Calibration is 0/1 at y = 1861/876 px (9–11), and 0/1.8
at y = 1838/854 px (12). Shading changes the line colors; overlapping
labels, obscured curves and gaps between ideal dashes are omitted.
The ideal entropy for a single transition-metal site pool of size 4
per 17 atoms, with \(z=x/4\), is

$$
S_{\rm ideal}=-\frac{4R}{17}\big[z\ln z+(1-z)\ln(1-z)\big].
$$

At \(x=4/3\) the Fig. 12 calculated entropy rises from about 0.686 at
300 K to 1.146 at 920 K and 1.183 at 1173 K, versus ideal 1.245
J/(mol atoms·K). The shaded homogeneity region is cited to Balanetskyy
et al. [23], not measured by Lafaye. It cannot be turned into new ZPF
points or used to assert that the whole hypothetical θ section is
stable.

## Appendix controls and citation trail

[Figs. 13–14](Lafaye2023-figs-13-14-controls.csv) supply 24 Al
and 33 Al₂O₃ readouts from two plotted runs each, distinct from the
fits and the shaded ±5% bands. Centers are selected at labeled or
intermediate temperature positions where the dotted raw trace can be
separated, and the CSV records the pixel coordinates. Fig. 13 uses
687/1908 px at 500/900 K and 1661/677 px at 10/40 J/(mol atoms·K);
Fig. 14 uses 687/1909 px at 400/1400 K and 1861/876 px at 10/32
J/(mol atoms·K). The Al₂O₃ numbers are per mole atoms (multiply by
five for per mole of oxide), and the specimen's polymorph is not
explicitly specified in the caption. These checks, including any
readout below the claimed reliable 600 K limit, are held as apparatus
evidence. Fig. 13 uses the existing Takahashi, Azumi & Sekine
(`TakahashiAzumiSekine1989Al`) and Pochapsky (`Pochapsky1953AlPb`)
series and a Wallace book comparison. Fig. 14 uses Barin's 1995 third
edition, not the earlier `Barin1989` entry.

The [Al–Fe checklist](future-sources/Al-Fe.md) tracks Biltz [34],
Kubaschewski–Dench [35], and the θ structural/DFT comparators [1–2,
31–33, 49]. Verify the primary heat, reaction and reference before
using the quoted historical enthalpies; [32] is a Mössbauer/XRD
study, so do not assume its cited value is a DFT result. The
[Al–Fe–Mn checklist](future-sources/Al-Fe-Mn.md) tracks the
Balanetskyy equilibrium bounds [23] and Pang et al. [4] site-selection
calculation. The Wang et al. citation [26] resolves to an
[Al–Co–W assessment](https://doi.org/10.1016/j.calphad.2017.09.007);
the intended precedent for Mn-bearing θ remains unclear. The 2022
[Co](future-sources/Al-Co-Fe.md)/[Cr](future-sources/Al-Cr-Fe.md)/
[Ni](future-sources/Al-Fe-Ni.md)/[Pt](future-sources/Al-Fe-Pt.md)
comparisons are separate sources. Fang et al. [3]
addresses [Al–Fe–Si](future-sources/Al-Fe-Si.md), with Si on the
Al sites rather than Fe-site substitution. The apparatus references
[36–38, 45–46] describe calibration methods; they supply no new
alloy Cp observations in this study.
