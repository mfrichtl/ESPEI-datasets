# Barth–Joo–Wei–Herlach (1993): undercooled Fe and Ni

[Publisher edition](https://doi.org/10.1016/0022-3093%2893%2990205-C),
*Journal of Non-Crystalline Solids* **156–158**, part 1, 398–401 (2 May
1993), `Barth_1993_Measure-enthalp-specifi`. Printed pp. 398–401 are PDF
pp. 1–4. The supplied publisher scan, including both figures and the
table on p. 400, has SHA-256
`e3079342496674f1225dad4d0dc4089f0fad2aa8d12044f8fd797a35e1ef1067`.

## Drop calorimetry and legacy crosswalk

The specimens are 99.998% Fe and Ni. Section 2.1 describes RF levitation
in a UHV chamber, gas-flow cooling, a two-colour pyrometer (±5 K), and
near-adiabatic drop calorimetry with an approximately 400 g aluminium
block and a Pt 500 resistance thermometer. Too little information is
reported to assign a numeric pressure or gas composition to individual
drops. The 101325 Pa archive convention does not describe the actual
chamber pressure. The authors already account for approximately 10 K
of cooling in free fall; do not apply a second correction.

Equation (2) gives \(H(T)-H_{298}=C_k\delta T/N+
C_p^{298}(T^{end}-298\,\mathrm K)\): the block heat capacity \(C_k\)
times its temperature rise \(\delta T\), divided by specimen moles \(N\),
plus the final-temperature correction using the specimen's molar
room-temperature heat capacity. Fig. 3 plots this increment relative to
the room-temperature solid at **298 K** (α-Fe/BCC or FCC Ni), in kJ/mol
element. Convert by 1000 to J/mol. No fusion subtraction or absolute
enthalpy shift is applied. The reported ~1% calorimeter accuracy is a
series-level instrument limitation, not an independent error per drop.

[Fig. 3 transcription](Barth1993-fig-3.csv): five Fe open squares and
13 Ni filled squares, ordered by ascending plotted \(T-T_m\). Twelve
assigned Ni drops and all five assigned Fe drops are undercooled liquid;
the last Ni drop is above \(T_m\). Portions of both Hultgren lines and
several symbol edges vanish in the bilevel scan. The fragment near
\(T-T_m\approx+178\) K (local pixels around 820,138) intersects the Fe
comparison line and cannot be unambiguously assigned as a separate drop.
It is not included; recover a clearer figure or the underlying data to
establish coverage above the Fe melting point. No Hultgren line samples
are counted as drops.

All 18 digitized enthalpies agree with their legacy counterparts within
0.10 kJ/mol on a one-to-one marker crosswalk (the CSV gives the original
one-based record row). Subtracting the digitized \(T-T_m\) from the
legacy absolute temperatures gives approximately 1809.7–1811.4 K for Fe
and 1727.7–1728.5 K for Ni. Those numbers characterize the old
conversion, not an experimental determination or a bound on Barth's
temperature scale. The paper gives neither absolute \(T_m\) used for the
axes. Retain the legacy four datasets' numeric values, flags and output
labels; provenance now identifies the conversion and the misplaced
`DH` label in the legacy Ni `CPM` file. The new figure records preserve
the verified relative coordinates and are disabled: they lack a
verified absolute-temperature origin, require an explicit solid
reference, and duplicate the legacy drops. Their archived `T` is only
a shape placeholder; `T_minus_Tm` is the actual coordinate.

Schaefers et al. (1995), p. 88, Figs. 3–4 open circles are expressly
labelled “after Barth.” They support marker assignment, with some
overlap in the Fe figure, and show an absolute-temperature rendering.
They omit any assignable above-melt Fe Barth marker. Schaefers uses
1726 and 1809 K in its own Ni/Fe comparison functions; the replot does
not specify which offsets were applied to Barth or provide new drop
tuples. Schaefers's Table 3 and Barth's Fig. 3 remain separate acquisitions.

## Table 1 and hypercooling

[Transcription](Barth1993-table-1.csv) in printed order, Ni then Fe:

| Quantity | Ni | Fe | Evidence |
| --- | ---: | ---: | --- |
| \(H_\ell(T_m)-H_s(298\,\mathrm K)\), kJ/mol | 65.8 ± 0.2 | 72.3 ± 0.1 | Intercept of the drop regression |
| \(C_p^\ell\), J/(mol K) | 41 ± 2 | 47 ± 1 | Slope of the same drop regression |
| \(\Delta T_{\rm hyp}\), K | 410 ± 20 | 370 ± 20 | Extrapolation of the Fig. 4 melt-flux arrest durations to zero |
| \(C_p^{\ell,\mathrm{int}}\), J/(mol K) | 43 ± 2 | 44 ± 2 | Borrowed fusion enthalpy divided by extrapolated \(\Delta T_{\rm hyp}\) |

The printed ± values are preserved without inferring confidence levels.
Neither intercept is a latent heat. Neither slope is a measured point
heat capacity at the legacy 1811/1728.15 K index. Straight-line checks of
the readable Fig. 3 subset recover about 41.0 J/(mol K) for Ni and
50.9 J/(mol K) for Fe; the latter does not reproduce the source reduction.
Retain the authors' table and the readable markers separately; the
original regression membership, weights and possible high-T point are
unresolved.

Fig. 4 is a **different experiment** (1 g sample in Duran flux,
temperature-time profiles, §2.2). Record post-recalescence plateau
duration \(t_a\) in seconds against positive undercooling
\(\Delta T=T_m-T_N\); this is neither recalescence time nor an equilibrium
arrest temperature. The listed phases describe the expected
liquid-to-solid conversion at the plateau; Fig. 4 does not report a
phase identification at each nucleation temperature. The
[Fig. 4 transcription](Barth1993-fig-4.csv) retains
19 Fe and nine individually assignable Ni observations, skipping the
merged rightmost Ni symbol area and all dashed-fit segments. Raw files
order assignable markers by plotted undercooling; chronological order
is unknown. No specimen/run key links these experiments to the drop runs
or to refs. 9–11. Regressing only the readable subsets gives approximate
zero-time intercepts of 374 K Fe and 392 K Ni; do not replace the
authors' limits with these incomplete regressions.

The authors evaluate
\(C_p^{\ell,\mathrm{int}}=\Delta H_m/\Delta T_{\rm hyp}\) over
\([T_m-\Delta T_{\rm hyp},T_m]\), from 17.7 kJ/mol Ni (Schumann [13])
and 16.1 kJ/mol Fe (CRC [14]). Direct division gives 43.17 and
43.51 J/(mol K), consistent with the printed 43 and 44. The input
fusion heats are not measured by Barth; the integral \(C_p\) values
share Fig. 4, those inputs and the assumed linear extrapolation. Neither
a mid-interval \(T\) nor an independently measured heat of fusion can
be inferred. All eight table rows across the two elements are archived
disabled as related reductions; Fig. 4 rows are disabled as kinetic data.

## Digitization replay

Run `pdfimages -f 3 -l 3 -png INPUT OUTPUT_PREFIX` on the inspected
PDF. The extracted p. 400 image is 2400 × 3000 px. The CSVs use
crop-local pixels, measured from the top left of these boxes (right and
bottom excluded): Fig. 3 `(265,1950,1135,2505)`; Fig. 4
`(1330,246,2130,850)`. \(x\) increases rightward and \(y\) downward.
For Fig. 3 use frame/axis anchors \((-300,90)\mapsto(110,25)\),
\((200,90)\mapsto(852,16)\), \((-300,50)\mapsto(116,529)\),
\((200,50)\mapsto(859,521)\), in K and kJ/mol on the plotted axes.
For Fig. 4 use \((0,2)\mapsto(50.5,22)\),
\((450,2)\mapsto(777.5,21.5)\), \((0,0)\mapsto(56.5,530)\),
\((450,0)\mapsto(781,527)\), in K and s. Invert bilinear interpolation
between the four anchors for each figure. Centers are manual estimates
from readable square edges, including distinct squares with enough
outline to locate their centers. Round K to integers, Fig. 3 ordinate
to 0.01 kJ/mol, and Fig. 4 ordinate to 0.001 s to record the
calibration result; these digits do not imply accuracy. Approximate graphical
allowances are ±3 K and ±0.15 kJ/mol for Fig. 3 or ±0.02 s for Fig. 4.

## Citations and unresolved evidence

| Barth citation | Function and overlap |
| --- | --- |
| [1–3] Turnbull, Jones–Chadwick, Dubey–Ramachandrarao | [Turnbull (1950)](https://doi.org/10.1063/1.1699435) and [Jones–Chadwick (1971)](https://doi.org/10.1080/14786437108217064) are cited for general driving-force approximations. `DubeyRamachandrarao1984` supplies the hole-theory model applied to Fe by Sommer below. None supplies additional Barth drops. |
| [4–6] Ivantsov, Nelson–Rubinstein–Spaepen, Kauzmann | Context on crystal growth, short-range order, and glass transition; no printed measurements from these sources are reused as observations here. |
| [7–9] Ohsaka–Gatewood–Trinh; Betz; Herlach–Willnecker–Gillessen | `OhsakaGatewoodTrinh1991` and Betz (TU Berlin, 1979 thesis, title unverified) are apparatus precedents. Ref. 9 is *Containerless undercooling of Ni*, ESA SP-222, pp. 399–402 (`WillneckerHerlachGillessen1984Ni`). The proceedings contents confirm the title and opening page; [DLR](https://elib.dlr.de/21542/) indexes Willnecker first instead of Herlach. Recover the full paper to check the chamber description and pyrometry. |
| [10–11] Schleip–Herlach–Feuerbacher; Barth–Eckler–Herlach | `SchleipHerlachFeuerbacher1990` is the melt-flux precedent; `BarthEcklerHerlachAlexander1991` is a recalescence-method lead, with H. Alexander also credited by the publisher. Check unary calibration and specimen overlap separately from alloy kinetics. |
| [12] Hultgren et al. (1973) | `Hultgren1973`, evaluated Fe and Ni Fig. 3 lines. Trace parent calorimetry and the melt convention in the 1973 edition; the 1963 edition is a separate source. |
| [13–14] Schumann; CRC | `Schumann1982Metallographie` and `Weast1984CRC64` track the editions as identified by Barth. The exact pages behind the adopted fusion enthalpies are unresolved. For CRC the 64th edition is 1983–1984; Barth cites 1984 and prints “Weast.” For Schumann the cited 1982 tenth edition needs confirmation against other citations dated 1980. |
| [15] Perepezko–Paik (1984) | `PerepezkoPaik1984`, primary droplet-emulsion DSC lead for [Bi](future-sources/Bi.md), [Hg](future-sources/Hg.md), [In](future-sources/In.md), and [Sn](future-sources/Sn.md). Barth's prose is a comparative summary without individual tuples; the publisher abstract identifies liquid–crystal \(C_p\) differences but gives no point series. |
| [16] Sommer (1991) | `Sommer1991SupercooledAlloys`, Fe liquid heat-capacity model comparator. Trace Fe curves and input data before testing deviations from constant \(C_p\). |

The same authors presented [a 1992 conference contribution](https://elib.dlr.de/40903/)
on drop calorimetry and levitation. DLR lists no full text; a surviving
abstract or slide set could clarify Fig. 3's origin and marker coverage.
The group and method overlap, so any matching points would need a
run-level crosswalk.

See the [Fe](future-sources/Fe.md) and [Ni](future-sources/Ni.md) queues
for the pyrometer/handbook lineage and independent calorimetry, and
[Fe–Ni](future-sources/Fe-Ni.md) for the separate binary growth and
hypercooling leads. No alloy measurements are printed in Barth (1993).
