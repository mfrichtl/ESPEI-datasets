# Mori, Aketa, Ono and Sugita (1960): graphite saturation in liquid Fe alloys

*Tetsu-to-Hagané* **46**(11), 1429–1437, Japanese text with an English
synopsis and figure/table captions. [DOI](https://doi.org/10.2355/tetsutohagane1955.46.11_1429)
· [Publisher PDF](https://www.jstage.jst.go.jp/article/tetsutohagane1955/46/11/46_11_1429/_pdf/-char/en).
The supplied nine-page scan has SHA-256
`8766c40a6993605d900e4d67c959001974f75fb6ba85f5662d7e8ee225bc357f`.

## Measurement and reference basis

The authors used graphite crucibles, dehydrated Ar for equilibration, and
water-quenched samples drawn into 4 mm opaque silica tubes. The vacuum
described in §II was used in making the starting alloy, not specified as
the pressure of the equilibrations. Nominal pressure is 101325 Pa;
no numeric pressure is reported. The immersed Pt–PtRh thermocouple was
calibrated at the melting point of electrolytic Ni. The reported
temperature was 1550 ± 10 °C; encode 1823.15 K and preserve the stated
tolerance, distinct from assay uncertainty. Carbon was determined by
combustion gravimetry on 0.2 g of sample; Mo, W and Cu by
spectrophotometry (§III). Individual measurement uncertainties are not
reported. Graphite buffers unit carbon activity relative to solid
graphite; no separate graphite endpoint was assayed, so its composition
is left `null` in the phase-boundary records.

## Binary reference and feed

Section IV.1 (p. 1430 / PDF p. 2) reports **5.28 wt% measured C** at
1550 °C in a separate melt. The mother alloy contained **0.11 wt% Si**;
the authors corrected carbon upward to **5.31 wt%** (\(N'_C=0.207\) as
printed), citing refs. [6–7]. They say the reported wt% C and mole
fractions of carbon in the subsequent results were also corrected.
No row-specific Si assays or exact correction expression are supplied.
Use the corrected concentration once as a
[nominal binary ZPF](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Mori1960-sec-IV-1.json),
with \(X_C=(5.31/12.011)/[(5.31/12.011)+(94.69/55.845)]=0.20681046402248\).
The [uncorrected assay](../datasets/3-ternary/C-Fe-Si/zpf/C-FE-SI-ZPF-LIQUID-GRAPHITE-Mori1960-sec-IV-1-held.json)
is held with the raw wt% in metadata; the equilibrated liquid Si was
not reported, so neither ternary mole fraction is assigned. The zero-addition
symbols in Figs. 2–4 and the 5.31 wt% adopted by
[Ueda et al.](Ueda1975-liquid-effusion.md#graphite-saturation) share the
same binary reference. Ueda's 1630 °C saturation measurement is separate.

Table 1 (p. 1429 / PDF p. 1) prints the starting alloy's chemistry in
wt%. C 4.23–5.28; Si 0.11; Mn trace; P 0.010; S 0.007; Cu 0.017;
Ni 0.022; Cr 0.007; Mo 0.004; W 0.003; soluble Al 0.002; insoluble Al
0.0008; H 0.0002; O 0.0067; N 0.0013. These are feed assays. The authors
report graphite separation during feed casting and variation with assay
location. The feed range is not a set of graphite solubilities, and
the feed impurity values are not liquid-phase endpoints.

## Ternary figures

Figs. 2–4 (p. 1431 / PDF p. 3) plot \(\log_{10}N_C\) versus
the alloying element's mole fraction \(N_j\) in the full melt. Filled
circles follow additions of Mo, W or Cu to Fe–C; open circles follow
dilution with Fe–C. The arrows show whether C changed up or down on
approach to equilibrium; their tips are not observations or error
bars. The marks at zero alloying content are the §IV.1 reference.
Crosses are equilibration-time heats; triangles and dashed lines are
from [8–9], not the 1550 °C series. Some symbols touch other symbols,
their arrows or the line. In Fig. 3, one open circle adjacent to the
cross is preserved as a held approximate pick because its assignment
cannot be resolved cleanly. The Fig. 2 low-Mo open and solid circles, and
the Fig. 4 lowest-Cu pair, have distinguishable centers on enlargement.
The paper limited Cu additions to avoid separation into two liquids
(§II gives about 5 wt% Cu); there is no liquid–liquid tie line here.

The [marker CSV](Mori1960-graphite-ternary.csv) retains pixel centers
from the upper-left of crops of the 4198×6000 page-3 raster (`pdfimages
-f 3 -l 3 -png`, then crop without rescaling). The following corners
are in cropped pixels; axis bounds are from the figure grid:

| Fig. | Crop `width×height+x+y` | Top L / R | Bottom L / R | \(N_j\) right (left = 0) | \(\log_{10}N_C\), top / bottom |
| --- | --- | --- | --- | --- | --- |
| 2 (Mo) | `1530×1060+460+1950` | (145,66) / (1484,66) | (142,966) / (1479,968) | 0.09 | −0.640 / −0.700 |
| 3 (W) | `1110×855+2470+1960` | (135,70) / (1060,73) | (131,805) / (1056,811) | 0.05 | −0.660 / −0.700 |
| 4 (Cu) | `1040×1420+2540+3110` | (43,55) / (965,55) | (43,1348) / (967,1350) | 0.05 | −0.670 / −0.740 |

Use the left edge to obtain the vertical fraction at the selected y,
interpolate both side positions there, then use the resulting horizontal
fraction \(f\) to get \(X_j=fN_{j,\max}\) and interpolate the y positions
of the top and bottom frames. Interpolate \(\log_{10}N_C\) between
those y positions and exponentiate to obtain \(X_C\); Fe is the
balance. Six decimal places make the reduction reproducible; they do
not represent analytical precision. No trend lines or comparator
values were digitized as observations.

Enabled: 13 [Mo](../datasets/3-ternary/C-Fe-Mo/zpf/C-FE-MO-ZPF-LIQUID-GRAPHITE-Mori1960-fig-2.json),
11 [W](../datasets/3-ternary/C-Fe-W/zpf/C-FE-W-ZPF-LIQUID-GRAPHITE-Mori1960-fig-3.json)
and nine [Cu](../datasets/3-ternary/C-Cu-Fe/zpf/C-CU-FE-ZPF-LIQUID-GRAPHITE-Mori1960-fig-4.json)
states. Table 3 lists 14, 13 and 10 ternary heats respectively but does
not tabulate their compositions or map heat IDs to the figures. These
counts are consistent with the visible symbols when the control heats
and the Fig. 3 overlap are included. No heat-ID assignment was inferred.

The [Fig. 1 control CSV](Mori1960-graphite-hold-time.csv) preserves the
17 time stations with separate filled C and open solute marker picks.
Crop `730×1570+3080+680` of the native 4200×6000 page-2 raster.
Times are read from the printed 30 min increments. The three paired
panels, top to bottom, are C/Cu, C/W and C/Mo, with units of wt%.
The plotted approach-to-equilibrium series includes the control heats
marked as crosses in the ternary figures. These are held as source
coordinates; samples at different hold times are not independent
saturation states. The authors judged C and solute stable after
1.5 h for Mo and W and 0.5 h for Cu after stirring, then adopted
2.5 and 1.5 h, respectively. Table 2 explicitly specifies 2.5 h for
each higher-order melt.

## Higher-order heats

[Table 2 transcription](Mori1960-graphite-table-2.csv), p. 1431
(PDF p. 3), preserves all nine heat IDs and both composition bases.
The ZPF records use the printed alloy mole fractions and Fe by
difference. Cu0 means no deliberate Cu addition; the first three
heats have 0.015–0.016 wt% residual Cu, comparable with the 0.017 wt%
in the feed. Its printed \(X_{\rm Cu}=0.00012\) is retained in the
CSV and omitted in the explicitly nominal C–Fe–Mo–W records.

For cross-checking, convert \(X_i=(w_i/M_i)/\sum_k(w_k/M_k)\) using
atomic masses C 12.011, Fe 55.845, Mo 95.95, W 183.84 and Cu 63.546
g/mol, with Fe the mass-percent balance and Cu included as printed.
Allowing half a printed digit on both bases, two heats remain out
of agreement:

| Heat | Conflicting fields | Disposition |
| --- | --- | --- |
| Mo5 W2 Cu0 | 5.25 wt% C, 5.24 wt% Mo and 1.99 wt% W convert to \(X_C\approx0.21119,\ X_{\rm Mo}\approx0.02639,\ X_W\approx0.00523\); the printed fractions are 0.212, 0.0265 and 0.00529. | [Held](../datasets/4-quaternary/C-Fe-Mo-W/zpf/C-FE-MO-W-ZPF-LIQUID-GRAPHITE-Mori1960-table-2-held.json) pending original assays or a documented correction. |
| Mo2 W2 Cu2 | 5.03 wt% C converts to \(X_C\approx0.20227\); the printed fraction is 0.203. | [Held](../datasets/5-quinary/C-Cu-Fe-Mo-W/zpf/C-CU-FE-MO-W-ZPF-LIQUID-GRAPHITE-Mori1960-table-2-held.json) with both bases preserved. |

Seven other states are enabled: two
[C–Fe–Mo–W](../datasets/4-quaternary/C-Fe-Mo-W/zpf/C-FE-MO-W-ZPF-LIQUID-GRAPHITE-Mori1960-table-2.json),
one [C–Cu–Fe–Mo](../datasets/4-quaternary/C-Cu-Fe-Mo/zpf/C-CU-FE-MO-ZPF-LIQUID-GRAPHITE-Mori1960-table-2.json),
one [C–Cu–Fe–W](../datasets/4-quaternary/C-Cu-Fe-W/zpf/C-CU-FE-W-ZPF-LIQUID-GRAPHITE-Mori1960-table-2.json)
and three [C–Cu–Fe–Mo–W](../datasets/5-quinary/C-Cu-Fe-Mo-W/zpf/C-CU-FE-MO-W-ZPF-LIQUID-GRAPHITE-Mori1960-table-2.json).

## Derived comparisons and overlap

The [Table 3 transcription](Mori1960-graphite-table-3.csv) preserves all
46 calculated \(\Delta a_C\) pairs, with heat IDs in printed order.
These are dimensionless differences from 0.996, the paper's rounded
binary model value at \(N'_C=0.207\), rather than measured carbon
activities. At 1550 °C the printed Eq. (7) binary function is
\(B(x)=2.437(2x-x^2)-0.223\) for \(\log_{10}\gamma_C\). Using the
authors' saturation approximations, Eq. (12)′ gives
\(\log_{10}\gamma_C=B(X_C)-1.39X_{\rm Mo}-0.57X_W+2.07X_{\rm Cu}\);
Eq. (21)′ gives \(B(0.207)-0.49X_{\rm Mo}-0.20X_W+0.73X_{\rm Cu}\).
In both cases \(a_C=X_C\gamma_C\) is graphite-relative. Coefficients
are printed literature or source-derived values, with no optimization
here. The first-order expansions assume sufficiently small changes
around the reference composition; the authors note larger errors in
the Cu and higher-order melts. Re-evaluation of the rounded Table 2
fractions does not reproduce every Table 3 residual. The residuals
are kept as printed and cannot repair a disputed composition.

Eq. (10)'s saturation derivatives of \(\ln\gamma_C\) with respect to
solute mole fraction at fixed \(X_C=0.207\) are −3.20 (Mo), −1.31 (W)
and +4.77 (Cu). They result from the Fig. 2–4 slopes and Rist–Chipman's
binary equation; these are not independent activity measurements or
the infinite-dilution derivatives in Table 4. In particular the W
mass-percent coefficient in Eq. (27) has the opposite sign to the
mole-fraction derivative: the conversion also changes the concentration
basis and normalization. Tables 4–5 and Figs. 5–6 compile, interpolate
or recalculate current and cited results, including a Cr reanalysis of
Richardson–Dennis Fig. 4. Neither the derived points nor the straight
lines connecting dilute and saturation limits add primary measurements.
The Cr saturation slope on p. 1435 is −1.15 in the prose and −1.25
in Table 5, both citing [6]; the discrepancy remains open.

## Citation audit

| Ref. | Role and follow-up |
| --- | --- |
| [1] | Sawamura–Mori–Kobayashi–Miyashita (1959), *Suiyō Kaishi* **13**, 771–774, earlier As/Sn additions; Table 4's P entry also cites [1] but is parenthesized (estimated). Verify P scope before assigning it. |
| [2–5] | JIS G1211 (1953), G1218/G1220/G1219 (1954); assay procedures, no new thermodynamic points. |
| [6–7] | Sanbongi–Ohtani–Toita (1956), *Senken Ihō* **12**(2), 97–106, and Chipman–Alfred–Gott et al. (1952), *Trans. ASM* **44**, 1215–1230. Sources for the Si correction and related Mn/Cr saturation comparisons. No independent silicon assay for the equilibrated Mori melt. |
| [8] | Koros–Chipman (1956), *J. Metals* **8**, 1102–1104; Fig. 4 inverted triangles at 1600 °C. Recover their original Cu measurements rather than using the replot. |
| [9] | Fuwa–Fujikura–Matoba (1960), [conference proceedings starting p. 235](https://doi.org/10.2355/tetsutohagane1955.46.3_235), contribution pp. 235–237; also committee report 19-5430 (1959). Figs. 2–4 comparison series are 1450 °C; Table 5 additionally cites Mn, Co, Ni and Sn. Verify shared runs across releases. |
| [10–11] | `RistChipman1956FrenchLiquidFeC` is Eq. (7)'s evaluated binary basis; check overlap with the other Rist–Chipman versions and Richardson–Dennis. Wagner, *Thermodynamics of Alloys* (1952), p. 51 gives the dilute formalism, separate from these high-C experiments. |
| [12–14] | Turkdogan–Leake (1955), *JISI* **179**, 39–43; Turkdogan–Hancock (1955), **179**, 155–159; Turkdogan et al. (1956), **183**, 69–72. Trace the original P, S and Mn/Co/Ni saturation data, respectively, and verify how Mori recalculated slopes. |
| [15–16] | Fuwa–Chipman (1959), *Trans. TMS-AIME* **215**, 708–716, dilute-carbon activities and derived derivatives, including the compiled high-carbon Nb/V slopes; Chipman (1955), *JISI* **180**, 97–106, secondary guide/compilation for Mo and Si dilute coefficients. |
| [17–18] | Chipman/Floridis (1955), *Acta Metall.* **3**, 456–459, and Mori (1956), *Suiyō Kaishi* **13**(3), 139–141, Al activity/interaction leads; verify [17]'s author order and distinguish activity reciprocity reductions from direct saturation. |
| [19–20] | Ward (1956), *JISI* **184**, 52–57, Mn comparison/discussion; Schichtel–Piwowarsky (1929/30), *Arch. Eisenhüttenw.* **3**, 139–147, Co/Ni/Si/P saturation comparisons. Trace source data before pooling. |
| [21–23] | `Richardson1953` and the EMF papers `Ohtani1956LiquidFeCrC` and `Ohtani1957LiquidFeMnC`. The Fig. 5–6 Cr reduction uses earlier evidence, and the Ohtani Cr reduction was omitted from the plots because of scatter. |
| [24] | Mori–Ogasawara–Hasegawa–Hatakeyama–Yamada (1960), [conference proceedings](https://doi.org/10.2355/tetsutohagane1955.46.10_1138), contribution pp. 1147–1150. Separate Ni, P, S and Sn results; check overlap with [1] and this paper's shared laboratory baseline. |

## Validation

Checked source coordinates, table cells, mass-to-mole conversions,
heat IDs, flags, links, and both ESPEI load modes. The full
`espei --check-datasets datasets` check passed.
