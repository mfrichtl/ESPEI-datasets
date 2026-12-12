# Bigdeli et al. (2019) — FCC aluminum assessment and source audit

[Calphad **65**, 79–85](https://doi.org/10.1016/j.calphad.2019.02.008),
`BigdeliEtAl2019Al`. The supplied publisher PDF (SHA-256
`463c076471eecdd004883c44ae621bba595efca10e492106d601f4782f4952f3`)
and [Appendix A's author-supplied TDBs](https://ars.els-cdn.com/content/image/1-s2.0-S0364591618301718-mmc1.zip)
were inspected. The main paper does not report new calorimetric
measurements or assess a liquid Gibbs energy. Both archived records
describe assessed models of pure FCC Al on one Al site per mole of atoms
at 100000 Pa. They are disabled for dataset selection, including direct
`CPM` fitting. The comparison reads their model coefficients explicitly.

## Model records and numerical conventions

| Published model | Archived model and supplement | Scope |
|---|---|---|
| Table 2, p. 83 / PDF p. 5, Fig. 5 curve I | [Table 2 record](../datasets/1-unary/Al/evaluated/AL-GIBBS_MODEL_EINSTEIN_TEMPERATURE-FCC_A1-Bigdeli2019-table-2.json), `Al_II.TDB`, \(\theta_E=281\) K, branch at 1200 K | Authors' preferred comparison. Section 5 describes subtracting the calculated vacancy contribution before parameterization; above melting the continuation uses extrapolated DFT-based evidence. |
| Table 1, p. 80 / PDF p. 2, Fig. 1 black / Fig. 5 curve II | [Table 1 record](../datasets/1-unary/Al/evaluated/AL-GIBBS_MODEL_EINSTEIN_TEMPERATURE-FCC_A1-Bigdeli2019-table-1.json), `Al_I.TDB`, \(\theta_E=287\) K, branch at 933.47 K | Companion comparison for a bulk calorimetry fit. Desai's recommendations informed the fit; the upper continuation is constrained by a high-temperature liquid \(C_p\) target, but it describes FCC. |

Match the supplement to the table by its Einstein temperature and
breakpoint: the filenames' Roman numerals are **opposite** to the curve
labels in Fig. 5. Both coefficient sets are stored in each record. Use
`source.supplement` for the benchmark. The `1` before `+GFCCL#` in the
TDB `G` parameter is the first temperature bound in K. The equation
in the text uses \(\exp(-\theta_E/T)\);
the tables omit the minus sign. Eq. (1)'s schematic \(T^4\) term is not
the actual \(T^3,T^5\) form in either table or the supplement.

With \(T\) in K and \(R=8.3145\) J/(mol·K) for the pycalphad check,
the evaluated supplementary equation is

\[
G(T)=\tfrac32R\theta_E+3RT\ln[1-\exp(-\theta_E/T)]
       +\sum_n c_nT^n+LT+MT\ln(T/1\,\mathrm K).
\]

Here \(c_n\) is `powers[n]`, in J/(mol Al·K\(^{n}\)); \(L\) is the sum
of `linear` entries and \(M\) is `t_log_t`, both in J/(mol Al·K), zero
where absent. The upper branch starts at the breakpoint, and the range stops
before 6000 K. Calculate \(S=-G'\), \(H=G+TS\), and \(C_p=-TG''\)
within each branch. All coefficients are fixed; the reproduction
uses no optimization, objective or weights. Values below 298.15 K
extend the supplement's lower-branch formula analytically in the
spirit of the paper's \(T>0\) range. The supplement declares
`GFCCL`, `GFCCH` and `THETA` from 298.15 K (the outer `G` starts at
1 K). Direct pycalphad import omits the `GFCCL` polynomial below
298.15 K. Do not interpret that behavior as the authors' Fig. 1
low-temperature model or move source observations to the TDB cutoff.

After omitting the reference-list text (which pycalphad cannot parse),
independent evaluation of the two supplementary TDBs from 298.15 to
5999 K agreed with the analytic replay to \(9\times10^{-11}\) J/mol
for \(G,H\) and \(3\times10^{-14}\) J/(mol·K) for \(S,C_p\) on the
checked temperatures, including both sides of the knots. Independently
differentiating the low branch symbolically also reproduced the analytic
extension at checked temperatures down to 0.5 K. At the
Table 2 knot the supplementary upper-minus-lower differences are
about \(+0.0204\) J/mol in \(G\), \(-36.36\) J/mol in \(H\),
\(-0.03031\) J/(mol·K) in \(S\) and \(+0.0000231\) J/(mol·K) in
\(C_p\); at the Table 1 knot they are about \(-0.00565\),
\(-3.343\), \(-0.00357\) and \(+0.0000567\), respectively.
These values describe the reproduced equations, not measurement
uncertainties. The printed coefficients give different branch residuals.
Retain the jumps and the printed high-temperature variation in \(C_p\)
even though §5 describes keeping it constant instead of forcing it
toward liquid. The `ELEMENT AL` enthalpy and entropy metadata are
recorded separately; do not apply them as affine offsets to these
expressions. For matched enthalpy comparisons use the same temperature
increment in both models or declare the reference conversion.

## Evidence and citation crosswalk

| Locator | Lineage and usefulness |
|---|---|
| Fig. 1 main panel and inset | Replots Desai [83], Giauque–Meads [12], Maier–Anderson (1934), Downie–Martin [19] and Kramer–Nölting (1972); the inset also labels Hopkins (1962), Kok–Keesom [11] and Berg [18]. The three unnumbered legend sources are identified in [Desai's bibliography](https://doi.org/10.1007/BF00503647) [23], [61] and [6], respectively. Use the original records; Desai's recommendations reuse experimental evidence. Fig. 1's SGTE curve below 298.15 K is explicitly an out-of-range extrapolation. |
| §2, refs. [10]–[21], [24]–[26] | Primary calorimetry, fusion and source leads in the [Al checklist](future-sources/Al.md#additional-leads-from-bigdeli-et-al-2019). [10] Eastman–Williams–Young belongs to high-temperature calorimetry despite §2's grouping, and [13] Pochapsky has separate Pb data. [24] Leadbetter Part II is a reduction of Part I. Verify DTA reference standards and fusion integrations from the originals. |
| §2, refs. [22]–[23], [27]–[60], [76], [80]–[82] | Expansion, elastic, vacancy, pressure and volume leads under [Al volume and physical inputs](future-sources/Al.md#volume-elasticity-and-vacancy-leads-from-bigdeli). Existing Lu citations that recur here include Wilson, Ellwood–Silcock, Kochanovska, Smakula–Kalnajs, Figgins, Otte, Cooper, Delf, Cornish–Burke and Bandyopadhyay–Gupta. [38] Gibbons is not an Al expansion study; it measures [Si](future-sources/Si.md), [Ge](future-sources/Ge.md), and [InSb](future-sources/In-Sb.md). |
| Figs. 2–3 and §4, [59], [61] | Below melting use the original Grabowski thermodynamic calculations and Glensk vacancy calculations. Fig. 2 overlays combinations of QHA, explicit anharmonic, electronic and vacancy contributions. Fig. 3 is calculated equilibrium volume; above melting both figures extrapolate from the stable range. No new experimental \(C_p\) or `VM`. |
| Figs. 4–5 and §§4–5 | Fig. 4 is a rejected high-curvature continuation. Fig. 5 marks Desai in red and labels the black markers “Grabowski et al., 2009”; its caption instead gives [61] (Glensk). The text uses both calculations; leave marker-by-marker assignment unresolved and use the original sources. Do not count those markers, the Desai replot and the model curves as independent data. |
| §§4–5, [84]–[91] | EAM superheating simulations give a potential-specific 819 K melting point and 1039 K collapse; the selected 1200 K is an approximate rescaling, not a measured fixed point. [89] traces more modest overheating of oxide-coated particles; [90] concerns ultrafast electron diffraction and unusually driven material. [91] is a separate core–shell model. None establishes a near-atmospheric equilibrium melting observation. |
| §§1, 3, 5–6 | Chen–Sundman [1] is the model framework and Dinsdale [8] the legacy comparator. Ref. [6] in the conclusion points to a Co paper, not SGTE; the text/figures identify [8]. The phonon-validation citation range [76]–[78] actually lists an Al pressure experiment and melting simulations. Use directly identified dispersion studies, such as Stedman–Nilsson, instead. |

Bibliography keys used for the model and source handoff include
`ChenSundman2001` [1], `Dinsdale1991` [8], `EastmanWilliamsYoung1924`
[10], `KokKeesom1937Al` [11], `GiauqueMeads1941AlCu` [12],
`Pochapsky1953AlPb` [13], `HiranoManiwaTakagi1955AlCu` [14],
`DixonEtAl1965Calorimetry` [17], `Berg1968Al` [18],
`DownieMartin1980Al` [19], `BrooksBingham1968Al` [20],
`DoschWendlandt1970Deltatherm` [21], `AwberyGriffithsFusion` [25],
`SperosWoodhouse1963DTA` [26], `GrabowskiEtAl2009Al` [59],
`GlenskEtAl2014AlCu` [61], `LuSellebySundman2005Volume` [81], and
`Desai1987Al` [83]. `Hopkins1962Al` identifies the Fig. 1 inset lead.

The primary next sources for assessment are Schmidt–Vollmer–Kohlhaas
and McDonald (liquid and fusion), and Ditmars–Plint–Shukla (independent
solid enthalpy). Bigdeli adds Dosch–Wendlandt, the direct electronic and
superconducting calorimetry leads, and Awbery–Griffiths and
Speros–Woodhouse for independent source tracing; see the
[remaining Al sources](future-sources/Al.md).
