# Urbain & Übelacker (1967) — magnetic balance measurements

[Advances in Physics 16 (63), 429–438](https://doi.org/10.1080/00018736700101535),
`Urbain1967`. Publisher cover and Crossref match; 2006 is online publication.
Supplied SHA-256 `2ee58966b9477c221c93dbab564412f0d3c752447b0dcaeb47ae8492e615bb3e`.
PDF 1 is the cover. [Raw transcription](Urbain1967.csv) joins by filename and
one-based row to `datasets/{1-unary/{Fe,Co,Ni,Ge,Sn,Te},2-binary/Fe-Si}/evaluated/*Urbain1967*.json`.
51 disabled datasets: 413 graphical readouts and 37 tabulated/text entries.
No fitting. Magnetic observables lack a supported likelihood; reductions and
secondary comparisons are dependent. Transition labels are context, not new
independently established phase boundaries. Empty unary ZPF endpoint lists
encode pure elements. T=0 only indexes records without a single temperature.

## State and observable

pp. 429–431 (PDF 2–4), Figs. 1–2: IRSID null balance, about 1 g, alumina,
purified argon (P not stated, 101325 Pa index), Mo heater, 7 kOe, Pd balance
reference; Pt–Rh 10/40 thermocouple calibrated with Sn, Zn, Au, Pd. ±1 °C near
1000 °C and ±2 °C at 1800 °C; ±0.2% reproducibility for susceptibility of order
10⁻⁶ cgs, sensitivity about 10⁻⁹. Neither specification is a digitization error
or a pointwise uncertainty. Add 273.15 to °C for measurement T. In Figs. 3–4
χ is per mass (force proportional to sample mass times χ). Retain ordinate
10⁻⁴/χ; invert as 10⁻⁴ divided by plotted value for cm³/g, not cm³/mol.
χA is cgs per gram-atom; χAEL is its electronic component. Table 1 example
IRSID ingot before/after wt.% O 0.003/0.008 and C 0.002/<0.001. The after-test
limit is not an equality. No individual run assignment. Ni and Co spectroscopic
purity, Johnson Matthey. Source-only `URBAIN_INGOT` and `URBAIN_SOLID_TE` tags
are not implemented phases.

## Liquid Fe cross-check

Table 2 p. 434 (PDF 7) gives effective Curie–Weiss moments and **paramagnetic
intercepts**, not ordered moments or transition temperatures. Preserve printed
°C including the tentative −2000 °C γ intercept. γ is explicitly nonlinear;
the authors cannot separate antiferromagnetism from a constant Pauli term.
δ: 3.3 ± 0.1 μB, 780 ± 20 °C. Liquid above 1535 °C: 4.38 ± 0.05 μB,
−127 ± 20 °C (146.15 K). The 4.4 in [Waseda Table 2](Waseda1970-Fe.md) and
[Gambino §III.C](Gambino2020-Fe.md) is rounded reuse, not independent evidence.

Check `FE-{SUSCEPTIBILITY_MOMENT,PARAMAGNETIC_CURIE_TEMPERATURE}-LIQUID-Urbain1967-table2.json`
against `FE-INVERSE_MASS_SUSCEPTIBILITY-LIQUID-Urbain1967-fig3.json`. Use the
conventional approximate cgs molar Curie constant μeff²/8, numerical moment in
μB, molar mass 55.845 g/mol and t, θp both in °C, without background subtraction:

$$
y=10^{-4}/\chi_{\rm mass}\simeq 10^{-4}\,8(55.845)(t-\theta_p)/\mu_{\rm eff}^2.
$$

Maximum absolute fractional readback difference relative to this line is 0.59%
or less for 13 above-melt points, 0.31% or less for eight cooling crosses
at about 1293–1508 °C. The latter are an **extrapolation check** outside the
Table 2 interval. Branch identity inferred from Fig. 3 connectivity and cooling
arrow; no explicit phase-purity, arrest or time history there. The dashed path
ends near 1293 °C; do not infer a measured undercooling limit. Fig. 4 repeats
Fe. These comparisons are internal consistency checks on the same experiment.
No independent microscopic weights, magnetic Cp or Gibbs splitting follow.

pp. 431–433 (PDF 4–6): no anomaly found near **1650 °C**, not 1650 K.
One unplotted series had higher susceptibility than the line at 1750–1800 °C.
No point values available. Coordination 10–11 is interpretation, with private
Ruppersberg X-ray comparison. The 1391 °C plot label and 1390 °C Table 2
range boundary are retained separately. Co shares one moment/intercept pair
across a small melting discontinuity. Ni is nonlinear with no resolved jump.

## Digitization and limits

Manual resolved marker centers (selected strokes for curves). Poppler `pdftoppm`
PNG at 320 dpi, pixel origin top left **of crop**, except Fig. 6 full page at
160 dpi. Use `-x -y -W -H` in the following order. Each JSON gives
[x₀, px/°C, t₀, y₀, px/unit, v₀]; use t=t₀+(x−x₀)/(px/°C), v=v₀+(y₀−y)/(px/unit).
Allow scan tilt, overlap and marker widths; precision records the conversion.
Skip ambiguous marks, legends and repeated traces. Series grouped by symbol,
not reconstructed acquisition order. Never integrate across missing coverage.

|Fig.|page/PDF|crop|readout|
|---|---|---|---|
|3|432/5|600 970 1080 940|Fe left; Fe–2.8 at.% Si right, bulk X(Si)=0.028. Circles heating, crosses cooling. Sloped transition segments not tie lines or phase compositions.|
|4|433/6|620 1130 1090 940|Ni left upper, Co right, dots heating/crosses cooling; split at source labels. Co upper extension provisional.|
|5|434/7|780 1680 670 765|Ge left atomic axis, preserve crosses separately. Printed 985 ±1 °C verified in enlargement, but step near 956 °C using 600–1000 ticks. No correction.|
|6|435/8|full page|Te overview left atomic axis, overlaps Fig. 7.|
|7|435/8|570 1850 1160 977|Te left axis, dots heating, crosses cooling, numbered points separate.|
|8|436/9|655 1440 980 670|Te specific volume left vs °C bottom, 19 selected bar centers with extents, comparison lines and square separately.|
|9|437/10|665 990 965 745|Sn left mass axis, dots heating/triangles cooling, vertical points separately.|

Ge jump +13 from −8 to +5, electronic estimate 12 (10⁻⁶ cgs). Te pp. 434–436:
5.8 = 17.8 − 12 on the same scale; electronic limit around 900 °C, ionic term
attributed to Risi & Yuan above 900 °C. Do not assign 5.8 to melting. Points
1–4 stable for 20 min each, 5–6 rapid response (2–6 min) at 451 ±0.5 °C,
6–7 about 20 min. Transposed curves not equilibrium. Fig. 8 units inferred
from reciprocal density axis; confirm bar ownership, units and pressure in
Lucas before converting cm³/g × molar mass × 10⁻⁶ to m³/mol. Reported +4.9%
volume change combines liquid and solid sources. Sn 13.08 calculated vs 12.39
experimental electronic estimate is distinct from negative total liquid χ;
no ionic correction reconstructed. Preserve hysteresis.

## Citation audit (p. 438/PDF 11)

`Kohlhaas1965Susceptibility` verified; no other publisher reference DOIs supplied.
Body Nakagawa vs printed Nakawana 11, 853: see [855–863](Kohlhaas1965.md#citation-audit).
Retain Vertman & Samarin
1960 and 1962 separately. Wachtel 1962, Wachtel–Urbain 1962 and Wachtel–Übelacker
1965 need originals for calibration/data lineage. This work is part of Übelacker’s
Orsay doctorate, not independent of it. See [Fe](future-sources/Fe.md).
Bonnier–Hicter–Aleonard, Klemm, Lucas–Urbain (text Lucas), Risi–Yuan and
Fig. 8 Smith–Spitzer (absent from bibliography) remain unverified; see
[Te](future-sources/Te.md). Brözel thesis pending for [Sn](future-sources/Sn.md).
