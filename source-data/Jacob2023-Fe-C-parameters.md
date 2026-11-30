# Jacob et al. (2023): published Fe–C model parameters

This is an archival transcription and comparison, not a TDB patch or a
set of observations. See the [paper audit](Jacob2023-Fe-C.md) for scope
and evidence reuse. Snapshots:

| Source | SHA-256 and version |
| --- | --- |
| [Publisher Appendix A DOCX](https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000032-mmc1.docx) | `d7ba2f8ee83b1fddc550125e2e2fc2849dc0f4184dfeeeb5eda45000b915851a`; byte-identical to supplied DOCX. The single table's Fe–C block is XML rows 34–40 counting the header. Its equations are native Word math; plain-text export drops them. |
| [MatCalc `mc_fe_bainite_v101.tdb`](https://www.matcalc.at/images/stories/Download/Database/mc_fe_bainite_v101.tdb) | `9db9b4977f7e94a76f3498dbd504834975f78ab7491651e7ba49d0858cc47e10`; title `mc_fe_bainite_v1.01.tdb`, [release dated 2025-02-04](https://www.matcalc.at/index.php/databases/special-databases), Ref. 293 identifies Jacob et al. This is a later release, not proof of the exact 2023 simulation snapshot. |
| [MatCalc `mc_fe_v2.060.tdb`](https://www.matcalc.at/images/stories/Download/Database/mc_fe_v2.060.tdb) | `94f77d242ff55ff317c0af5ff9aa6f74b4d57a71287a783bc982fde7fe780eca`; title `mc_fe_v2.060.tdb`, but the inherited header also says 2.059. This is the inspected public file, not an assertion of identity to the authors' baseline run. |

MatCalc attributes its bainite release to Erwin Povoden-Karadeniz
with updates by Aurélie Jacob; the release header declares
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1.0/) and
[DbCL 1.0](https://opendatacommons.org/licenses/dbcl/1.0/) for the
contents. Original files are linked, not redistributed.

## Appendix A as printed, and comparison with the public base

The table below preserves the appendix's row order and source
attributions. \(A\) denotes the printed `G(Fe:C)` increment, not the
complete endmember. Temperature \(T\) is in K. Constants are in
J/mol of CEF formula units and linear coefficients in
J/(mol of CEF formula units·K), before dividing by the occupied-atom
count; the substitutional liquid has one atom per formula unit.
All seven expressions match the v1.01 parameter entries for the
declared interval 273–6000 K. They are fixed for comparison; no
optimization or numerical replay was performed here.

| Row | Parameter | Appendix A | Appendix source | v2.060 snapshot |
| ---: | --- | --- | --- | --- |
| 34 | FCC \(A\), \(^{0}G_{\rm Fe:C}\) | \(+72729-14.95T\) | Naraghi et al. [37] | \(+77207-15.877T\) |
| 35 | FCC \(L^0_{\rm Fe:C,Va}\) | \(-30532\) | Naraghi et al. [37] | \(-34671\) |
| 36 | BCC \(A\), \(^{0}G_{\rm Fe:C}\) | \(+171505+179.7T\) | Present work | \(+322050+75.667T\) |
| 37 | BCC \(L^0_{\rm Fe:C,Va}\) | \(+138000-283T\) | Present work | \(-190T\) |
| 38 | Liquid \(L^0_{\rm C,Fe}\) | \(-123320+28.5T\) | Present work | \(-124320+28.5T\) |
| 39 | Liquid \(L^1_{\rm C,Fe}\) | \(+19300\) | Gustafson [36] | \(+19300\) |
| 40 | Liquid \(L^2_{\rm C,Fe}\) | \(+49260-19T\) | Gustafson [36] | \(+49260-19T\) |

The release tags the two FCC rows `REF:289` (Naraghi) and the new
BCC and liquid terms `REF:293` (Jacob). The FCC slope is **Jacob's
revision**, despite the inherited Naraghi attribution: Naraghi prints
and supplies \(72729-15.212T\), not \(72729-14.95T\). The original
Naraghi interaction is \(-30532\); see the
[Naraghi audit](Naraghi2014-Fe-C.md#reading-the-model-with-the-supplement).
Liquid orders are for **C,Fe**; preserve that order or reverse the
sign of order 1 when swapping it. The v1.01 file spells the liquid
interaction records `G`, not `L`; their order, species, and
composition prefactor distinguish them from endmember energies.

## Binary release dependencies and basis

The following describes the disordered binary CEF terms, not a
specification of every MatCalc phase or its equilibrium options. For BCC
\((\mathrm{Fe})_1(\mathrm C,\mathrm{Va})_3\) or FCC
\((\mathrm{Fe})_1(\mathrm C,\mathrm{Va})_1\), let \(b=3\) or \(1\),
\(y=y_{\rm C}=x_{\rm C}/[b(1-x_{\rm C})]\) and
\(x_{\rm C}\) be the atomic fraction. The CEF energy per mole atoms is
\[
g=\frac{(1-y)G_{\rm Fe:Va}+yG_{\rm Fe:C}
+bRT[y\ln y+(1-y)\ln(1-y)]+y(1-y)L^0+G_{\rm mag}}{1+by}.
\]
\(R\) is the molar gas constant, \(G_{\rm mag}\) is on the formula
basis in this equation and \(0\ln0=0\). For BCC the file gives
\(G_{\rm Fe:Va}=\texttt{GHSERFE}\) and
\(G_{\rm Fe:C}=\texttt{GHSERFE}+3\,\texttt{GHSERCC}+A\).
For FCC it gives \(G_{\rm Fe:C}=\texttt{GFEFCC}+\texttt{GHSERCC}+A\),
with `G(FCC_A1,FE:VA;0)` given separately. That record agrees
algebraically with `GFEFCC` below 1811 K, but not exactly above it:
the constants differ by 0.870 J/mol when the high branch of
`GHSERFE` is expanded. Preserve both expressions.

Below 1811 K, after stripping the graphite reference and excluding
configurational and magnetic terms, the dilute carbon chemical
potential contribution is \((A+L^0)/b\) in J/mol C. For BCC this is
\((309505-103.3T)/3\) in v1.01 versus
\((322050-114.333T)/3\) in the inspected v2.060; for FCC it is
\(42197-14.95T\) versus \(42536-15.877T\). These are algebraic
combinations of the printed terms, not activities or new fitted values.
An activity measurement at very low \(y\) does not independently
constrain the term proportional to \(y^2 L^0\) that separates the
endmember from the interaction at finite composition.

In liquid, with \(x=x_{\rm C}\), the corresponding energy is
\[
g=xG_{\rm C}^{\rm liq}+(1-x)G_{\rm Fe}^{\rm liq}
+RT[x\ln x+(1-x)\ln(1-x)]
+x(1-x)\sum_{k=0}^{2} L^k_{\rm C,Fe}(2x-1)^k.
\]
The graphite reference is `GHSERCC`. The binary `CEMENTITE` is `(3,1)`;
its `G` is `GFECEM` plus native magnetism, divided once by four
for J/mol atoms. It is **not** `GFECEM` from the Naraghi TDB, which
does not use its function of that name for cementite. MatCalc's
`GFECEM` is Hallstedt et al.'s high branch (Table 1), and the release
does not include their 0.01–43 or 43–163 K cementite branches.

### Source functions and unary entries

Ranges below list source breakpoints in K, not a new claim of
fit validity or an exact-knot policy. `ln` is the natural logarithm.
All terms in this table are identical in the inspected base and bainite
files after whitespace normalization.

| TDB locator | Range (K) | Nonmagnetic expression, using TDB notation |
| --- | --- | --- |
| `GHSERCC` | 273–350 | `-988.25091-7.39898691*T+1.76583*T*LN(T)-0.01706952*T**2` |
| | 350–6000 | `-17368.441+170.73*T-24.3*T*LN(T)-4.723E-4*T**2+2562600*T**(-1)-2.643E+8*T**(-2)+1.2E+10*T**(-3)` |
| `GHSERFE` | 273–1811 | `+1225.7+124.134*T-23.5143*T*LN(T)-0.00439752*T**2-5.89269E-8*T**3+77358.5*T**(-1)` |
| | 1811–6000 | `-25383.581+299.31255*T-46*T*LN(T)+2.2960305E+31*T**(-9)` |
| `GFEFCC` | 273–1811 | `-1462.4+8.282*T-1.15*T*LN(T)+6.4E-04*T**2+GHSERFE#` |
| | 1811–6000 | `-27098.266+300.25256*T-46*T*LN(T)+2.78854E+31*T**(-9)` |
| `G(FCC_A1,FE:VA;0)` | 273–1811 | `-1462.4+8.282*T-1.15*T*LN(T)+0.00064*T**2+GHSERFE#` |
| | 1811–6000 | `-1713.815+0.94001*T+0.4925095E+31*T**(-9)+GHSERFE#` |
| `G(LIQUID,C;0)` | 273–6000 | `+117369-24.63*T+GHSERCC#` |
| `G(LIQUID,FE;0)` | 273–1811 | `+12040.17-6.55843*T-3.6751551E-21*T**7+GHSERFE#` |
| | 1811–6000 | `-10839.7+291.302*T-46*T*LN(T)` |
| `GFECEM` | 273–6000 | `-10195.860754+690.949887637*T-118.47637*T*LN(T)-0.0007*T**2+590527*T**(-1)` |

### Native magnetic declarations

The paper uses the second-generation Inden–Hillert–Jarl form
\(G_{\rm mag}=RT\ln(1+B)f(T/T_c)\) (Eq. 5). The release
declares the function by magnetic type, not by an inline polynomial.
The values below are literal TDB `TC` (K), dimensionless `BMAGN`,
and magnetic type factors; do not substitute Xiong or use a
negative argument directly in the logarithm. The BCC and FCC
endmembers have the same values within each phase, with no separate
binary `FE:C,VA` magnetic interaction found. Both public files
carry these settings.

| Phase | Configurations | `TC` | `BMAGN` | AFM factor, \(p\) |
| --- | --- | ---: | ---: | --- |
| BCC | `FE:VA`, `FE:C` | +1043 | +2.22 | \(-1.0,\ 0.40\) |
| FCC | `FE:VA`, `FE:C` | −201 | −2.1 | \(-3.0,\ 0.28\) |
| Cementite | `FE:C` | +485 | +1.008 | \(-3.0,\ 0.28\) |

The FCC negative parameters correspond to \(T_c=67\) K and \(B=0.7\)
under the conventional divide-by-AFM-factor conversion. The native
declarations are not the magnetic parameters of Naraghi or the working
cementite candidate. Before any numerical replay, establish the
reader's actual magnetic series, gas constant and normalization,
exact-breakpoint behavior, and any MatCalc phase/composition-set
options. The v1.01 header recommends 673–2000 K and \(w(\mathrm C)<0.5\)
wt.% for its multicomponent application; the paper describes an
intended range from room temperature to near the solidus. Neither
claim is equivalent to the 273–6000 K parameter bounds, and neither
supports a 0 K extrapolation or a pressure dependence.
