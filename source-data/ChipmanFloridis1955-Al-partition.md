# Chipman–Floridis (1955): Al partition and Ag–Al calibration

[J. Chipman and T. P. Floridis, *Acta Metallurgica* **3**(5), 456–459, September 1955](https://doi.org/10.1016/0001-6160(55)90135-8);
`ChipmanFloridis1955AlActivity`. The supplied four-page version of record
has SHA-256 `291e8328d7ea6b4e5005b8efb798cf00f4d0e23c4643d1e4021b2c550a9aa672`.
The tables and figure labels were checked against the rendered pages.

## Primary paired assays: Table II

The [transcription](ChipmanFloridis1955-table-II.csv) preserves the seven
printed assay columns (at.%), including dashes, and all 27 heat IDs in
printed order. The `series_assignment` column is an audit annotation.
The charge used 50 g each of electrolytic iron and silver with varying
Al, graphite and Si. The induction melts were held for 45 min at
\(1600\pm10\ ^\circ\mathrm C\) under Ar before both layers were drawn with
a silica tube. The standard crucible was alundum; a graphite-crucible
series established carbon saturation. Table II gives no per-heat
temperature, absolute pressure or assay uncertainty. The JSON uses
1873.15 K and nominal 101325 Pa without a pressure correction. The
temperature tolerance describes bath control, not assay precision.

| Table II block (p. 458, PDF p. 3) | Assignment check | JSON scope |
| --- | --- | --- |
| 2, 3, 4, 6, 7, 21, 29, 30 | Fig. 2 open circles and line A. The open triangles are Chipman (1934), not additional heats in this table. | [Ag–Al–Fe](../datasets/3-ternary/Ag-Al-Fe/zpf/AG-AL-FE-ZPF-LIQUID-ChipmanFloridis1955-table-II-carbon-free.json), 8 pairs. |
| 8, 9, 11, 12, 13, 31, 32, 34 | Fig. 2 filled circles and line C, with the saturated series in Fig. 4 and the Table II Al/C pairs in Fig. 6. In particular, heat 12 is the point above the Fig. 6 line near \(x_{\rm Al}=0.26\). | [Ag–Al–C–Fe](../datasets/4-quaternary/Ag-Al-C-Fe/zpf/AG-AL-C-FE-ZPF-LIQUID-GRAPHITE_A9-ChipmanFloridis1955-table-II.json), 8 pairs with graphite. |
| 16, 18, 20, 22, 24, 25, 33 | Fig. 2 line B, marked about 1% C, and Fig. 4 open circles. The mean of the seven printed Fe-layer C assays is 4.15 at.%, agreeing with the text. | Same Ag–Al–C–Fe JSON, 7 pairs without an assigned graphite endpoint. |
| 35–38 | Fig. 5 Si series, with Si in both layers in every heat. | [Ag–Al–C–Fe–Si](../datasets/5-quinary/Ag-Al-C-Fe-Si/zpf/AG-AL-C-FE-SI-ZPF-LIQUID-ChipmanFloridis1955-table-II.json), 4 pairs. |

Each `LIQUID` vertex refers to a distinct composition of the same phase.
The archive uses measured bulk atom fractions, each printed at.% value
divided by 100. Ag is the dependent component of the Ag-rich layer and Fe
of the Fe-rich layer; the paper does not give those solvent columns. A
dash is preserved in the CSV; it does not signify a measured zero.
Ag-rich C has no printed column. In the carbon-bearing sets, ESPEI's
loader only accepts an incomplete ZPF vertex when all coordinates are
null, so the Ag-rich vertex is null and the available assay columns remain
in `source.Ag_rich_partial_assays_at_pct`, aligned by heat ID. The
`GRAPHITE_A9` entries represent the pure carbon reference phase of the
graphite crucible, without implying an assay of the solid.

All three Table II records are held. The native LC-steels `SUBG` liquid
admits Al, C and Fe, and the seed contains `GRAPHITE_A9`, but the seed has
no Ag or Si. The Zienert–Fabrichnaya Al–Fe and Lim–Rossiter–Tibballs Ag–Al
comparators are binaries. `get_zpf_data` selects zero of the archived
rows on each of the three databases because required elements are absent.
The eight complete carbon-free pairs require a covering ternary liquid with a
miscibility gap. Before using its ZPF residuals, verify both
composition sets against unrestricted pycalphad equilibria and test the
residual response to perturbing each branch and its interactions. The
stock driving-force implementation treats an unknown vertex via a
phase-wide search; with two vertices both called `LIQUID`, such a search
does not constrain the unknown vertex to the Ag-rich branch or use its
partial assay. Recover Ag-rich C or check a residual that compares the
reported coordinates of separately identified liquid branches. For the
saturated heats, include graphite equilibrium in the Ag-bearing system.

Fe-layer Ag spans 0.01–3.93 at.% and Ag-layer Fe 0.74–5.74 at.%. Treating
the graphite-saturated Fe layers as Ag-free would discard a measured
component; Fig. 6's correlation for \(x_{\rm Al}\leq 0.36\) reuses the same
measurements:

$$
\log_{10}x_{\rm C}=-0.68-1.17x_{\rm Al}.
$$

Its extrapolated intercept, the finite-concentration graphite-saturation
slope, and the dilute Al–C interaction parameter reported from Fig. 4
are distinct. Fig. 5's Si coefficient also subtracts the authors' C
correction and may reflect Si in the Ag-rich liquid (up to 7.82 at.%).
No study-specific correlation, binary activity proxy or Ag-free graphite
tie was entered as an observation.

## Table I and Fig. 1 calibration

The [Table I transcription](ChipmanFloridis1955-table-I.csv), p. 457
(PDF p. 2), keeps the four 820 K solid-cell EMFs, temperature coefficients
as printed (\(10^2\,dE/dT\), with \(dE/dT\) in mV/K), and the calculated
1052 K solid values and three liquidus rows. The 642–820 K range is
corroborated by the abstract of [Hillert–Averbach–Cohen (1956)](https://doi.org/10.1016/0001-6160(56)90106-7);
Chipman–Floridis also says “up to 527°C” in prose. The records use the
explicit 820 K table heading. The four terminal Ag-rich solid solutions
and the pure solid Al reference map to `FCC_A1`. For the positive reported
emf \(E\), the cell transfers three electrons per Al atom:

$$
RT\ln a_{\rm Al}^{\rm solid}
=\mu_{\rm Al}^{\rm FCC\_A1}-\mu_{\rm Al}^{\circ,\rm FCC\_A1}
=-3FE.
$$

Here \(E\) is in V after dividing the printed mV by 1000, \(T=820\) K,
\(F=96485.33212331\) C/mol and \(R=8.3145\) J/(mol K). This gives four
dimensionless [enabled `ACR_AL` values](../datasets/2-binary/Ag-Al/activity/FCC_A1/AG-AL-ACR_AL-FCC_A1-ChipmanFloridis1955-table-I-820K.json).
The source gives rounded EMFs and no experimental uncertainty. These
values are a secondary transcription of Hillert's measurements; check
run overlap with the thesis and the 1956 paper before selecting data.

For Fig. 1, the authors first extrapolated the emf linearly to 1052 K
for the solid (line A). They used solid/liquid equilibrium and converted
from pure solid to pure liquid Al:

$$
\ln a_{\rm Al}^{({\rm liquid\ ref})}
=\ln a_{\rm Al}^{({\rm solid\ ref})}
+\frac{\mu_{\rm Al}^{\circ,\rm solid}-\mu_{\rm Al}^{\circ,\rm liquid}}{RT}.
$$

At the stated 1052 K peritectic, the inferred \(a_{\rm Al}=0.0116\) on
the solid standard is common to the solid (\(x_{\rm Al}=0.175\)) and
liquid (\(x_{\rm Al}=0.212\)). On the liquid standard it becomes 0.0134
(\(\log_{10}\gamma_{\rm Al}=-1.20\)). The other liquidus compositions
assume a straight-line diagram (line B). The paper then scales
\(\log_{10}\gamma_{\rm Al}\) in inverse absolute temperature (line C
at 1873 K), omitting Kawakami's liquid calorimetry because of possible
Al oxidation by oxygen dissolved in the Ag. Fig. 1 shows line C only
to about \(x_{\rm Al}=0.24\); some Table II Ag-rich endpoints go beyond
that. Lines A–C, the peritectic reduction and limits E/F do not add
independent measured activities.

## Comparison with Belton–Fruehan

Al equilibrium gives the following equality for the two sampled liquids
at the same \(T,P\), with a common pure-liquid Al reference:

$$
a_{\rm Al}=\gamma_{\rm Al}^{\rm Ag\text{-}rich}x_{\rm Al}^{\rm Ag\text{-}rich}
=\gamma_{\rm Al}^{\rm Fe\text{-}rich}x_{\rm Al}^{\rm Fe\text{-}rich}.
$$

Using a binary Ag–Al calibration for the actual Ag-rich liquid introduces
a separate approximation. Chipman–Floridis used the Hillert-based line C
and the observed ratios. Their reported dilute Fe-rich relation is
\(\log_{10}\gamma'_{\rm Al}=-1.51+2.60x_{\rm Al}\) to \(x_{\rm Al}=0.20\),
where the prime denotes their apparent binary result.
[Belton–Fruehan](BeltonFruehan1969-liquid-activities.md), p. 117 (PDF p. 5),
reused the partition experiment with Eq. 6 from their own Ag–Al
measurements at 1613.15 K, a \(1/T\) extrapolation and the approximate
partition ratio \(x_{\rm Al}^{\rm Ag\text{-}rich}/x_{\rm Al}^{\rm Fe\text{-}rich}=3/4\)
(Eqs. 7–8). For example, extrapolating the stated Ag–Al peritectic result
at \(x_{\rm Al}=0.212\) to 1873.15 K gives \(\gamma_{\rm Al}\approx0.212\);
scaling Belton–Fruehan Eq. 6 to that same \(T,x\) gives about 0.230.
These are two extrapolations, not measured values at 1873.15 K.

One unresolved composition discrepancy matters away from infinite
dilution: their printed Eq. 9 uses \(x_{\rm Fe}^2=(1-x)^2\), with
\(x=x_{\rm Al}\) on the apparent binary Fe-rich basis. Eqs. 6–8 instead
give a square of the implied Ag-rich binary solvent fraction:

$$
\begin{aligned}
\ln\gamma_{\rm Al}^{\rm Fe\text{-}rich}\big|_{\rm Eq.\,9}
 &= -4.82(1-x)^2+1.24,\\
\ln\gamma_{\rm Al}^{\rm Fe\text{-}rich}\big|_{\rm Eqs.\,6\text{--}8}
 &= \frac{1613.15}{1873.15}\left[-5.60(1-\tfrac34 x)^2+1.77\right]+\ln(\tfrac34).
\end{aligned}
$$

Both give about 0.028 for \(\gamma_{\rm Al}\) at infinite dilution
(Chipman–Floridis gives 0.031). At \(x=0.20\), the printed Eq. 9 gives
0.158 (paper: 0.159), but literal substitution gives 0.106, close to
Chipman–Floridis's 0.102. Keep Eq. 9 as printed and do not infer a corrected
series. Vachet–Desré–Bonnier's independent partition assays and
mutual-solubility corrections remain to be recovered; Belton–Fruehan
explicitly did not apply them. Wilder–Elliott's Ag–Al EMF series is new
evidence for Ag–Al, but their Fe-rich recalibration shares partition data.
The Phan/Zheng replots are literature comparisons, not additional runs.

## Validation

`espei --check-datasets datasets` passes. The four files load with disabled
records included, and the default loader selects only the 820 K activity
file. Its four points give finite stock ESPEI residuals on unchanged
[Lim–Rossiter–Tibballs `AgAl-95Lim-LB.tdb`](https://orchid-project.org/data/databases/sgte-binary/AgAl-95Lim-LB.tdb)
(SHA-256 `50d3ba34c63e1b8b6e5de02031794cf0830a185f34d33df3a3be2f6597dda704`).
Each sample gives one `FCC_A1` composition set with the full comparator
phase set. Direct pycalphad chemical potentials with a separate unary
`FCC_A1` reference and the \(-3FE\) term reproduce the ESPEI residuals
within \(7\times10^{-7}\) J/mol. No optimization was performed.

## Citation and follow-up audit

| Ref. | Evidence lineage and follow-up |
| --- | --- |
| [1] Chipman (1934), *Trans. ASM* **22**, 385 | Older 1600 °C partition points in Fig. 2A. Original assays and separate ideal-Ag reduction still open in [Ag–Al–Fe](future-sources/Ag-Al-Fe.md) and [Al–Fe](future-sources/Al-Fe.md). |
| [2a,b] Chou (1947) thesis; Chou–Elliott unpublished | Indirect Ag–Pb/Ag–Al–Pb estimate leading to Fig. 1E and an Fe-rich reduction. Check the thesis and later joint publication before counting any recalculations. See [Ag–Al](future-sources/Ag-Al.md), [Ag–Al–Pb](future-sources/Ag-Al-Pb.md) and [Ag–Pb](future-sources/Ag-Pb.md). |
| [3] Lorentz–Erbe (1929), *Z. Anorg. Chem.* **183**, 311–339 | Primary silver partition in Al-rich and Pb-rich liquids, already queued in [Ag–Al–Pb](future-sources/Ag-Al-Pb.md). |
| [4] Hillert (1954), MIT master's thesis | Primary Ag–Al emf source, with the likely overlapping 1956 publication `HillertAverbachCohen1956AgAl`. Full primary tables still needed. |
| [5] `Hansen1936`, pp. 1–4 | Binary diagram guide for the solidus/liquidus construction. Resolve which points are measured versus Chipman–Floridis interpolation. |
| [6] Kawakami (1930), starting p. 521 | Primary Ag–Al calorimetry they rejected for the temperature extrapolation. The paper cites vol. 16; [McAlister (1987)](https://doi.org/10.1007/BF02879428) gives vol. 19, pp. 521–549. Verify from the original and check oxidation and other alloy series separately. |
| [7] Floridis (1954), MIT master's thesis | Fig. 1F recalculation of the Chou/Elliott result. Recover the exact extrapolation and check the thesis for overlap with the 1955 heats. |
| [8] Chipman–Alfred–Gott et al. (1952), *Trans. ASM* **44**, 1215 | Prior binary C–Fe graphite-saturation baseline used only for a Fig. 6 intercept comparison. See the [C–Fe](future-sources/C-Fe.md#high-temperature-and-invariant-checks) checklist. |

Later partition and calibration leads are linked from
[Ag–Al–Fe](future-sources/Ag-Al-Fe.md), including the Ag–Fe binary
miscibility-gap evidence needed for a ternary comparator.
