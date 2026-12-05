# Kawamoto, Goto and Kobatake (2024): levitated Fe, Ni and Co

[*ISIJ International* **64**, 1155–1161](https://doi.org/10.2355/isijinternational.ISIJINT-2024-053).
The final [publisher PDF](https://www.jstage.jst.go.jp/article/isijinternational/64/7/64_ISIJINT-2024-053/_pdf/-char/en)
has SHA-256 `0f80e50e00fb1a27bf3328355e66ec0c2db9d113fd11c698998d76ddd74af564`.
Use `KawamotoGotoKobatake2024`.

## Observations and reduction

Separate 24–26 mg wire specimens, sourced from Nilaco, were Fe (99.996%),
Ni (>99%) and Co (99.995%). The closed aerodynamic levitator used flowing
Ar–3 vol% H₂ at normal pressure, with oxygen partial pressure kept below
10⁻²² Pa. No exact total pressure is printed. The two-color pyrometer
sampled every 0.1 s. The melting plateau calibrated its spectral
emissivity ratio; Fe Fig. 3 labels the adopted 1811 K. The exact Ni and Co
temperature anchors are not printed. These are not new melting-point
observations. Mass loss averaged less than 1%.

Fig. 5 (p. 1158, PDF p. 4) relates nucleation undercooling ΔT below the
calibrated plateau to the post-recalescence plateau duration Δt. The
[digitization](Kawamoto2024-fig-5.csv) retains readable marker centers
in the embedded 1017×880 raster (`pdfimages -f 4 -l 4 -j`, image object 22).
Calibrate x from pixels 226.5 and 970.5 (0 and 500 K); y from pixels
711.5 and 23.5 (0 and 1.4 s; increasing upward). Round ΔT to 0.1 K and
duration to the 0.1 s acquisition increment. Allow about two pixels
in picked centers (roughly 1.4 K horizontally). Overprinted Ni/Co symbols
that cannot be unambiguously resolved were skipped; the retained subsets
must not be used to reconstruct their regressions. The text describes
a 0.1 s vertical error bar; half the sampling step, 0.05 s, is the
indicated half-width. Figs. 3–4 show example Fe traces; Fig. 6 repeats
the Fe points and adds regression bands. None adds separate observations.

Eq. (4) uses Δt = (ΔH_f − C_p ΔT)/α for constant heat loss rate α during
the melt plateau. The fitted intercept at Δt = 0 gives ΔT_hyp and Eq. (3)
uses ΔH_f = C_p ΔT_hyp. The regression coefficients in Eqs. (8–10) are
rounded; preserve the reported limits, not their recomputed zero crossings.

| Element | Table 2 ΔT_hyp [K] | Borrowed liquid C_p [J/(mol K)] | Table 2 ΔH_f [kJ/mol] | Expanded uncertainty, k=2 [kJ/mol] |
| --- | ---: | ---: | ---: | ---: |
| Fe | 280 | 45.4 ± 3.2 | 12.7 | 2.2 |
| Ni | 414 | 40.8 ± 5.0 | 16.9 | 5.6 |
| Co | 360 | 41.2 ± 1.9 | 14.8 | 2.8 |

Table 2 (p. 1159, PDF p. 5) prints the estimates; Section 5.1 and Table 3
(p. 1160, PDF p. 6) give the uncertainties. Fe ΔT_hyp has standard
uncertainty 16 K; Ni and Co components are not itemized. The abstract
reports expanded uncertainties, whereas the conclusion uses combined
standard uncertainties and drops Co's uncertainty numeral. Use the
Section 5.1 values with explicit coverage factor. Section 5.1 also
miscites refs. 28–30 for C_p uncertainty; Section 4.2 and Table 2
independently identify refs. 34–36. No new independent C_p is measured.

The three sets of timing points and three hypercooling limits are
disabled kinetic/reduction evidence. The fusion values are disabled
comparisons: they depend on those same runs, on an externally measured
liquid C_p taken as constant down to the hypercooling limit, and on an
adopted melting calibration. Exact Ni and Co melting anchors are
unresolved. These records carry no assessment weight.

## Source overlap and follow-up

- Refs. 34–36: [Sugie et al. (2011), Fe](https://doi.org/10.1143/JJAP.50.11RD04),
  [Watanabe et al. (2017), Ni](https://doi.org/10.1007/s10853-017-1122-6)
  and [Watanabe et al. (2018), Co](https://doi.org/10.1016/j.jct.2018.02.004)
  are the primary C_p inputs. Recover measurement windows, pyrometer and
  heat-loss corrections, and evaluate any extension into undercooled liquid.
- [Kang et al. (2014), ref. 33](https://doi.org/10.1021/cg401597p):
  recover separate Fe and Ni timing and extrapolation ranges. The
  comparison uses 357 K and 444 K, respectively, but those are secondary
  values here. [Jeon et al. (2019), ref. 32](https://doi.org/10.1016/j.jct.2019.06.001)
  is the [Cr–Fe–Ni](future-sources/Cr-Fe-Ni.md) method precedent; check
  whether it contains unary calibration runs.
- Table 1 and Fig. 7 reprint older comparisons. The 13.8 kJ/mol Fe entries
  reuse [Ferrier–Olette](FerrierOlette1962-iron-drop-enthalpy.md) and
  [Morris](Morris1966-iron-drop-enthalpy.md); 15.3 kJ/mol is
  [Pattison–Willows](PattisonWillows1956-iron-enthalpy.md). The Braun/Vollmer
  row combines related publications. The author-date mismatch for the
  14.1 kJ/mol row (1975 in the table, 1972 report ORO-2907-92 in ref. 23)
  is unresolved, as is its overlap with Treverton–Margrave (1971).
  Table 1's 16.2 kJ/mol grouping cites Umino and Pattison–Willows,
  who already summarize Umino. JANAF is an evaluated comparison,
  and Fig. 7's recast values are not independent data. See the
  [Fe](future-sources/Fe.md), [Ni](future-sources/Ni.md) and
  [Co](future-sources/Co.md) checklists for source recovery.
