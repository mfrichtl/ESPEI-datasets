# Woolley–Elliott (1967): solution calorimetry in liquid iron

Frank Woolley and John F. Elliott, “Heats of Solution of Aluminum, Copper, and
Silicon in Liquid Iron,” *Transactions of the Metallurgical Society of AIME*
**239**, 1872–1883, December 1967 (`WoolleyElliott1967`). The
[OneMine record](https://www.onemine.org/documents/part-xii-december-1967-papers-heats-of-solution-of-aluminum-copper-and-silicon-in-liquid-iron)
indexes the article under December 1967 but displays January 1968; the printed
issue date governs. Supplied 12-page issue scan, SHA-256
`32ee8b6a73232fabc33d6e160a5187b531a7959b44466071d04f3f531b5ab6c4`.
[Table VI transcription](WoolleyElliott1967-table-VI.csv) preserves all 16
printed rows and blank cells (p. 1880, PDF p. 9).

## What the calorimeter measured

At a nominal 1600 °C (1873.15 K), sequential additions into an inductively
stirred liquid bath of roughly 60–100 gram-moles were typically 0.25–0.5
gram-atoms. Fe additions calibrated the thermal equivalent initially and about
every fourth or fifth drop; bath sampling and addition/withdrawal mass balance
constrained composition (estimated uncertainty 1.5% relative). Pressure was
slightly above 1 atm in the purged Ar–H₂ enclosure; 101325 Pa is a nominal
evaluation pressure. The bath-temperature accuracy is estimated at about 5 °C
(±7 °C in the rough uncertainty calculation), and drop-temperature accuracy
at about 3 °C for cold and 10 °C for hot drops (pp. 1872, 1875–1878;
PDF pp. 1, 4–7).

Table III (p. 1875/PDF p. 4) gives feedstock assays, distinct from bath
compositions. Its two iron assay values per impurity are retained in printed
order, with no run-level assignment.

| Feedstock | Supplier and form | Printed significant impurities (wt% unless noted) |
| --- | --- | --- |
| Al | Alcoa; 5 lb ingot, 99.99+% | Ca 0.004; Fe 0.001; Si 0.003 |
| Cu | American Brass Co.; 5/16 in. OFHC rod, 99.99+% Cu | — |
| Fe | Crucible Steel Co.; 3 in. billet, 1/2 in. rod | C 0.01, 0.005; Co 0.005, 0.0006; Cr <0.01, 0.006; Cu 0.006, 0.01; Mn 0.001, <0.0005; Mo 0.01, 0.001; N 2, 8.5 (ppm); Ni 0.02, 0.02; O₂ 7.8, 30 (ppm); P 0.002, 0.003; S 0.005, 0.005; Si 0.006, 0.006 |
| Si for bath alloy | Semi-Elements Inc.; 1/4 to 1 in. lump | Al 0.01; Ca <0.03; Fe 0.38 |
| Si for solute addition | Atlantic Equipment Engineers; 1/2 in. stick, 99.99+% | — |

The chart response is extrapolated to zero time; Eq. (5) removes the enthalpy
needed to bring the added material from its drop state to the pure liquid at
bath temperature. The resulting finite increment per mole of solute approximates
the partial molar **mixing** enthalpy at the midpoint of the before/after bath
compositions. Eq. (7) uses Gibbs–Duhem to update the Fe heat used in alloy-bath
calibration; nominal Fe-drop results and the derived Fe curves are not a second
independent calorimetry series. Table II's Exp. 90-1 and 90-4 test extrapolation,
and Table I describes an apparatus model. The paper does not tabulate individual
addition masses, midpoint assays, temperatures or chart readings for the final
runs; numerical raw-drop reconstruction is therefore unavailable. The plots
show reduced per-drop results, archived below with their plot coordinates.

Table IV (p. 1877/PDF p. 6) gives the literature-based pure-element corrections
near 1600 °C. With \(\theta\) in °C, the published increments \(H^\circ_\theta-H^\circ_{25}\)
in cal/g-atom are: Fe \(11.266\theta+54\), Al \(7.00\theta+2440\),
Cu \(7.50\theta+2030\), Si \(6.13\theta+11996\); the corresponding estimated
uncertainties at 1600 °C (~2σ) are ±100, ±800, ±800 and ±100 cal/g-atom. These
are calibration inputs and shared uncertainties; room-temperature Cp values
are 6.12, 5.82, 5.85 and 4.82 cal/(K·g-atom), respectively. The paper quotes
combined dilute-solute uncertainties of
±0.9 kcal/g-atom for Al and Cu and ±0.3 for Si; the uncertainties grow for
Al above roughly 0.4 and especially Si above 0.3. No per-row integral errors
or covariance are given; do not use those dilute values as independent integral
error bars. The rough error calculation on p. 1878 assumes ±0.02 g in drop mass
and chart-distance uncertainties of ±0.15 in. (cold Fe, Cu and Si) or ±0.25 in.
(cold Al), of which about ±0.05 in. comes from extrapolation. Its low-solute
random-effect estimates are printed as ±0.16, ±0.8 and ±0.32 kcal/g-atom for Al,
Cu and Si. The same page reports β scatter of 0.25 kcal/g-mole for runs 101,
102, 103 and 104 at \(0<X_{Al}<0.32\); 0.4 kcal/g-atom for runs 101 and 104 at
\(0<X_{Al}<0.46\); and 0.5 and 0.6 kcal/g-atom for runs 106 and 99, respectively.
Those labels mix systems (e.g. run 101 is Fe–Si, and run 103 has no plotted
assignment); use the figure legends for run identity. The text says “six of
the last seven runs,” while the legends identify seven distinct run numbers.

## Digitized solute drops

[Drop-symbol archive](WoolleyElliott1967-drop-symbols.csv): 146 identifiable
symbols, plus 14 approximate locations of excluded markers or clusters (the
excluded rows are not drop counts). `run` and `drop_state` identify the printed
series; no original drop sequence numbers are given. Approximate symbol centers
were read by eye on enlarged images with a pixel grid. The coordinates are
in full-page pixels, with origin at the top left, from
`pdftoppm -r 160 -png <pdf> <prefix>` (PDF p. 3: 1358 × 1749 pixels;
PDF p. 7: 1353 × 1748 pixels). Below, \(u,v\) are the CSV pixel coordinates;
the formulas give the plotted mole fraction and partial enthalpy in kcal/g-atom
of solute. Multiply the latter by 4184 for J/mol of solute.

| Figure and branch | Pixel calibration | Archived symbols |
| --- | --- | --- |
| Fig. 3, lower Al branch | \(x=0.6(u-182)/458\), using the 0 and 0.6 ticks; \(h=-6-10(v-863.5)/307.5\), using −6 and −16 ticks on this side of the axis break. | 16 triangles (104) and 28 circles (106). The rightmost read marker is near \(x=0.56\). |
| Fig. 5, upper Cu branch | \(x=0.15(u-197.5)/421\), using top ticks at 0 and 0.15; \(h=12-6(v-292)/169\), using 12 and 6 ticks in the upper panel. | 39 open circles (102 cold), 15 filled circles (99 cold) and 6 squares (99 liquid). All carry the same unresolved initial Si addition. |
| Fig. 6, rising Si branch | \(x=0.7(u-u_0)/482.5\), with \(u_0=174.5+0.009(v-1029)\) from top/bottom tick drift. Interpolate the 0 and −34 tick heights between the left and right axes: \(v_0=1057.5-3.5x/0.7\), \(v_{-34}=1526.5-5x/0.7\); \(h=-34(v-v_0)/(v_{-34}-v_0)\). | 10 squares (100), 9 circles (101) and 23 triangles (105). The crossing with the Fe branch and unresolved outlines are excluded. |

Approximate reading precision is 1–2 pixels in each direction, in addition
to raster and axis distortion and the authors' experimental uncertainty.
The Fe calibration markers, smooth curves and β replots were not sampled.
The archived symbols are comparison evidence for a future partial-molar
workflow and contribute no likelihood here. Disabled `H_<solute>_PARTIAL_MIX`
JSONs follow the `read` rows of the archive in order; compositions are rounded
to four decimals and enthalpies to 100 J/mol solute. The Al-rich run 106
extends past the last enabled Table VI composition; if adding a partial-molar
residual, treat overlap and run-level correlation explicitly. For a homogeneous
binary, the quantity to evaluate is
\(\overline{\Delta H}_{\mathrm{solute}}=\Delta H_{\rm mix}+(1-x)\,d\Delta H_{\rm mix}/dx\),
with a single relaxed liquid branch at fixed T and P.

## Published reductions and dataset selection

Let \(x=x_{\mathrm{solute}}\). The solute quantity is
\(\overline{\Delta H}_{\mathrm{solute}}=(1-x)^2\beta(x)\), with
\(\beta=a+bx+cx^2\) wherever the Table V function applies. Integrating from
the pure-Fe limit gives

$$
\Delta H_{\rm mix}=(1-x)\int_0^x\beta(u)\,du
=x(1-x)\left(a+\tfrac{b}{2}x+\tfrac{c}{3}x^2\right).
$$

The JSONs take the **printed integral** \(H^M\) column of Table VI,
multiplied by exactly 4184 J/kcal, on a per-mole-of-atoms basis relative to
the mole-fraction-weighted pure liquids at the same T and P. The x column is
bulk elemental mole fraction, so the records use `X_` conditions and no fixed
site fractions. The three x=0 entries remain in the CSV: zero integral heat
there is an identity, while the finite solute enthalpies are extrapolated
dilute limits. The enabled rows are one correlated series per binary; neither
the partial results nor regressions should add a second contribution to the
same objective. The paper's single temperature constrains enthalpy only.

| System | Primary drop evidence | Table V enthalpy coefficients and printed range (kcal/g-atom) | Dataset decision |
| --- | --- | --- | --- |
| Al–Fe | Figs. 3–4 (pp. 1874/1877, PDF pp. 3/6): runs 104 and 106, cold Al; prior 0.15 pct Al addition. Fig. 3 triangles/circles; Fig. 4 squares/circles. Published measured range to \(x_{Al}\) near 0.56. | −15.35, −17.26, −10.28; \(0<x_{Al}<0.46\). Abstract says <0.42, Fig. 4 says <0.43 and omits the leading minus on 15.35; signs agree between abstract, Tables V/VI and plotted branch. All used integral rows lie within all three bounds. | Four enabled `LIQUID/HM_MIX` rows, \(x_{Al}=0.10,0.20,0.30,0.35\). The archived Al-drop symbols extend beyond this range. |
| Cu–Fe | Fig. 5 (p. 1878, PDF p. 7): run 99 cold (filled circles) and liquid (squares); run 102 cold (open circles). Fig. 5 β and the published reduction use only improved run 102. About 0.5 wt% Si was initially added to the bath (p. 1879, PDF p. 8), without residual dissolved Si assays or a documented Cu–Si heat correction. | +11.37, −16.10, no quadratic term; \(0<x_{Cu}<0.15\). Abstract prints +11.27; Fig. 5 and Tables V–VII support +11.37. | Three disabled apparent binary integral rows. Do not infer a Cu–Fe–Si composition from nominal initial Si or assume all Si was removed by deoxidation. |
| Fe–Si | Figs. 6–7 (p. 1878, PDF p. 7): runs 100 (squares), 101 (circles), 105 (triangles), cold Si; prior ~0.5 wt% Si is within the binary. Smoothed curves extend to about 0.6 and higher-Si uncertainty increases. | −31.43, −55.10, no quadratic term; \(0<x_{Si}<0.14\). Do not extrapolate this low-Si polynomial to the high-Si part of Table VI. | Four enabled integral rows. Table VI row 5 is held as printed at 0.60: its partials (−12.07, −7.04) and integral (−9.05) imply \(x_{Si}\approx0.3996\) by the molar sum, consistent with its place in the table and Fig. 6, but no corrected source endpoint is assumed. Row 7 at 0.60 is internally consistent and held as an evaluated endpoint. The summary says \(x_{Si}<0.58\), whereas the rightmost assigned Fig. 6 marker is near 0.59 and the abstract gives 0.6. |

The free-energy and entropy columns of Table VI, the 1 wt% Henrian standard
in Table VII (with separate pure-liquid-based infinite-dilution activity
coefficients), and the interaction coefficients of Table VIII are secondary
reductions. Al combines Chipman–Floridis and Wilder–Elliott, Cu adjusts
Morris–Zellars activities to 1600 °C using this calorimetry, and Si folds in
several activity studies and reaction-equilibrium estimates (Fig. 9). These
are preserved as source context, not enabled as Woolley–Elliott observations.

Secondary Table V rows (p. 1879/PDF p. 8), in `(a, b, c)` order and
kcal/g-atom; dashes indicate blank or dash entries, not additional parameters:

| Solute | Gᵉ coefficients and x range | TSᵉ coefficients and x range |
| --- | --- | --- |
| Al | (−10.38, —, —), (0, 0.35) | (−2.65, −9.12, −5.49) × 10⁻³T, (0, 0.35) |
| Cu | (8.07, −4.30, —), (0, 0.22) | (1.76, −6.30, —) × 10⁻³T, (0, 0.15) |
| Si | (−24.6, −2.14, —), (0, 0.14) | (−3.64, −28.3, —) × 10⁻³T, (0, 0.14) |

Table VII (p. 1880/PDF p. 9), in cal/g-atom for the Henrian \(\Delta G^\circ\)
with T in kelvin, and separate pure-substance-scale \(\log_{10}\gamma^\circ,\gamma^\circ\)
at 1600 °C: Al (−15350 − 5.05T, −1.20, 0.061); Cu (11370 − 11.17T, 0.94, 8.7);
Si (−31430 − 4.12T, −2.87, 0.0013).

Table VIII (p. 1881/PDF p. 10), column order as printed: \(\epsilon,e,\rho,r\) for
\(G^E/RT\), \(\eta,\lambda\) in kcal/g-atom, \(\sigma,\pi\) in entropy units:
Al (5.6, 4.5×10⁻², 2.8, −10×10⁻⁴; 14, 9; −4, 10);
Cu (−5.5, −2.0×10⁻², 4.5, 1.3×10⁻⁴; −39, 44; −10, 14);
Si (12.6, 11.0×10⁻², −5.5, −21×10⁻⁴; 8, 79; −21, 53).

## Validation and LC-steels handoff

ESPEI's equilibrium thermochemical path takes bulk conditions and scores
`HM_MIX` for conventional homogeneous `LIQUID` models. Checked Al–Fe on the
unchanged Zienert–Fabrichnaya `AlFe-18Zie.tdb` (SHA-256
`7be8d8a9158e1e624f9de2185cbfb13684569190b4c9b32b63b4fbd17a8f519a`). Checked
the integral JSONs for all three binaries on single-phase CEF examples with
nonzero unequal pure-liquid enthalpies and known excess enthalpy. The CEF
checks verify cancellation of the pure-liquid terms and retention of the
interaction energy; the Cu–Fe calculation checks format and basis only.
The normal loader selects two files (eight integral values); all eight JSONs
load with disabled data included, and `espei --check-datasets datasets` passes.

The native LC-steels `SUBG` liquid is a separate case. Its `ModelMQMQA`
does not implement `HM_MIX` or `shift_reference_state` via its native model
API. For LC-steels, a subsequent residual must evaluate `HM` for homogeneous
`LIQUID` at the measured bulk composition and subtract the separate pure
liquid values at the same T,P:

$$
\Delta H_{\rm mix}=H_m^{\rm liq}(T,P,\mathbf{x})
-\sum_i x_i H_{m,i}^{\rm liq}(T,P).
$$

Passing a phase name as the only candidate is not sufficient to rule out its
miscibility gap; verify the single composition set and its bulk composition.
The installed liquid covers Al and Fe but lacks Si and Cu. The unchanged
LC-steels XML (SHA-256 `339a7b0f801d7be3c9d4d4cb3ce1100fbc2e1d4bbef1fe2fa5d05d23dc76de5e`)
gives one liquid composition set at each of the four Al–Fe compositions and
both pure endpoints at 1873.15 K. The endpoint `HM` values are 56200.37 (Al)
and 75372.54 (Fe) J/mol atoms; the subtraction yields zero within numerical
precision at all four compositions, consistent with the absent Al–Fe exchange
term. This verifies the evaluation convention on this seed, not an ESPEI
likelihood for the native liquid.

## Citation and overlap audit

- [3–4] `FerrierOlette1962Iron` and `MorrisFoersterSchultzZellars1966`: existing
  [Fe calibration audits](future-sources/Fe.md).
  Ferrier–Olette is the actual Fe reduction; Morris is corroboration. The
  bibliography prints 1966 and “C. R.” for RI 6723; the existing record uses
  the report's authors and date.
- [5–14] Pure-element sources and guides are filed under [Al](future-sources/Al.md),
  [Cu](future-sources/Cu.md) and [Si](future-sources/Si.md). [5] is
  `AwberyGriffithsFusion`; printed “1962” is inconsistent with vol. 38 and the
  original already ingested. [6–9] reuse `Kelley1949`,
  `HultgrenOrrAndersonKelley1963`, `StullSinke1956Elements`, and
  `ElliottGleiser1960`. [10] is a private communication and supplies no new
  observations; do not assume it is identical to any published McDonald series.
- [15–17] Körber–Oelsen and Oelsen–Middel are distinct legacy calorimetry
  sources; [17] is the Eldridge solid-alloy citation, for which author lists
  differ across secondary sources. See [Fe–Si](future-sources/Fe-Si.md) and
  [Al–Fe](future-sources/Al-Fe.md) for follow-up. [18–20] are
  `ChipmanFloridis1955AlActivity`, `WilderElliott1960AlAg` and
  `MorrisZellars1956`; Al–Ag and Cu–Fe source-specific leads are cross-linked.
- [21] `LupisElliott1966InteractionDefinitions` supplies the
  interaction-coefficient definitions. It is not the existing 1965 scale
  conversion paper. [22–31,34] locate the independent Fe–Si heats and activities
  behind Figs. 8–9. [27] is `ChipmanFultonGokcenCaskey1954`, with an independent
  Ag/Fe distribution series and a separate carbon-saturated arm.
- [32–41] are thermochemistry/reaction anchors for the SiC, Si₃N₄ and silica
  routes. Their recalculations in Fig. 9 do not count independently; see
  [C–Fe–Si](future-sources/C-Fe-Si.md), [Fe–N–Si](future-sources/Fe-N-Si.md),
  [Fe–O–Si](future-sources/Fe-O-Si.md) and [Fe–O](future-sources/Fe-O.md).
  [40] is `FloridisChipman1958LiquidOxygen`. [1–2] are apparatus predecessors,
  not additional 1600 °C Fe-alloy runs. Later comparative Fe–Si and Al–Fe
  evaluations are source guides only; check shared Woolley–Elliott lineage.
