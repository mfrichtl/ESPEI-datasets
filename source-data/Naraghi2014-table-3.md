# Naraghi–Selleby–Ågren (2014), Table 3

Assessed parameters, not observations. Transcribed from the rendered
table on p. 153 (PDF p. 6), [doi:10.1016/j.calphad.2014.03.004](https://doi.org/10.1016/j.calphad.2014.03.004).
See the [source audit](Naraghi2014-Fe-C.md) for the PDF and supplement
hashes and differences between them. These are not installable
parameters or a recommendation to transfer individual coefficients.

The table specifies SI and \(R=8.31448\) J/(mol K) for the published
model. \(T\) is in K, logarithms are natural, and CEF energy and
interaction parameters are on the formula-unit basis of the listed
sublattices unless explicitly identified otherwise. Unary carbon is
per mol C. The article presents the energy functions at 1 bar. The
table prints open temperature ranges as transcribed below; it does
not give a separate exact-breakpoint rule for the unary polynomials.

## Graphite and diamond, \((\mathrm C)_1\)

| Phase | Printed \(T\) range (K) | Printed Gibbs expression (J/mol C) |
| --- | --- | --- |
| Graphite | \(0.01<T<298.15\) | \(-28725-1.786\times10^{-3}T^2-2.1662\times10^{-5}T^3+3.0953\times10^{-11}T^5+GEIN(2219.2)\) |
| Graphite | \(298.15<T<6000.00\) | \(-17368.441+170.73T-24.3T\ln T-4.723\times10^{-4}T^2+2562600T^{-1}-2.643\times10^8T^{-2}+1.2\times10^{10}T^{-3}\) |
| Diamond | \(0.01<T<298.15\) | \(-18646+1.807\times10^{-3}T^2-1.3059\times10^{-5}T^3 + +\,1.9750\times10^{-11}T^5+GEIN(1571.63)\) |
| Diamond | \(298.15<T<6000.00\) | \(-16359.441+175.61T-24.31T\ln T-4.723\times10^{-4}T^2+2698000T^{-1}-2.61\times10^8T^{-2}+1.11\times10^{10}T^{-3}\) |

The doubled `+` is printed in the diamond row. The supplement
retains a **positive** \(T^5\) coefficient but uses a different
Einstein temperature; see the audit rather than silently replacing
the printed value.

## Disordered solutions and martensite

For all rows below the table prints \(0.01<T<6000.00\) K. The
paper's BCC and FCC \(G_{\mathrm{Fe:C}}\) lines are copied as printed;
they are **additions** to lattice references in the actual supplement,
not complete endmember Gibbs energies.

| Phase and site ratios | Printed terms | Magnetic settings |
| --- | --- | --- |
| BCC \((\mathrm{Fe})_1(\mathrm C,\mathrm{Va})_3\) | \(G_{\mathrm{Fe:C}}=162505+184.465T;\quad L^0_{\mathrm{Fe:C,Va}}=150000-290T\) | \(T_C=1043,\ \langle\beta\rangle=2.22,\ p=0.37\) |
| FCC \((\mathrm{Fe})_1(\mathrm C,\mathrm{Va})_1\) | \(G_{\mathrm{Fe:C}}=72729-15.212T;\quad L^0_{\mathrm{Fe:C,Va}}=-30532\) | \(T_N=67,\ \langle\beta\rangle=0.7,\ p=0.25\) |
| Liquid–amorphous \((\mathrm{Fe,C})_1\) | \(L^0_{\mathrm{Fe,C}}=-102958+18.236T;\quad L^1_{\mathrm{Fe,C}}=87869-34.089T;\quad L^2_{\mathrm{Fe,C}}=111085-50.533T\) | Not listed for the liquid in Table 3. |

The bct rows use \((\mathrm{Fe})_1(\mathrm C,\mathrm{Va})_a(\mathrm C,\mathrm{Va})_b\).
Let \(G_{CV}\) and \(G_{VC}\) denote the mixed interstitial endmembers
\(\mathrm{Fe:C:Va}\) and \(\mathrm{Fe:Va:C}\); write \(G_C,G_V,L\)
for the corresponding **BCC** \(\mathrm{Fe:C}\), \(\mathrm{Fe:Va}\)
and \(L^0_{\mathrm{Fe:C,Va}}\) functions, and \(A=c+dT\).
Each row sets \(G_{\mathrm{Fe:C:C}}=G_C\); Eq. (8) also gives
\(G_{\mathrm{Fe:Va:Va}}=G_V\). \(L_2,L_3\) denote the regular
interaction on the indicated interstitial sublattice, the other
being wildcarded. Both rows use \(T_C=1043,\ \langle\beta\rangle=2.22,\ p=0.37\).

| Ordering | \(a,b\) | \(A\) | \(G_{CV}\) | \(G_{VC}\) | \(L_2,L_3\) |
| --- | --- | --- | --- | --- | --- |
| Zener | \(1,2\) | \(1146502-2911.105T\) | \(G_C/3+2G_V/3+2L/9-A\) | \(G_V/3+2G_C/3+2L/9-A\) | \(L/9+A,\ 4L/9+A\) |
| \(\alpha''\) | \(1/8,23/8\) | \(28797-52.983T\) | \(G_C/24+23G_V/24+23L/576-A\) | \(G_V/24+23G_C/24+23L/576-A\) | \(L/576+A,\ 529L/576+A\) |

## Iron carbides

For all three rows the table prints \(0.01<T<6000.00\) K. The
Table 3 cementite line **does not show** the factor of four on the
nonmagnetic thermal bracket in Eq. (10); the supplement explicitly
applies it. The formula below is the printed line, **not** the
resolved cementite equation. The forms for \(\chi,\eta\) use
the ferromagnetic ground-state contribution \(G_m^{fm,\theta}\),
not total cementite \(G_m\) (otherwise magnetism would be counted
twice).

| Phase | Printed Gibbs expression | \(T_C\) (K), \(\langle\beta\rangle\), \(p\) |
| --- | --- | --- |
| \(\theta\), \((\mathrm{Fe})_3(\mathrm C)_1\) | \(-1900-2.808\times10^{-3}T^2+GEIN(320.91)+GMDO(\infty)+GMO\) | \(485,\ 2.44,\ 0.25\) |
| \(\chi\), \((\mathrm{Fe})_5(\mathrm C)_2\) | \((5/3)G_m^{fm,\theta}+(1/3)G_m^{gra}+GMDO(\infty)+GMO+2554\) | \(520,\ 6.839,\ 0.25\) |
| \(\eta\), \((\mathrm{Fe})_2(\mathrm C)_1\) | \((2/3)G_m^{fm,\theta}+(1/3)G_m^{gra}+GMDO(\infty)+GMO+3904.8\) | \(663,\ 1.278,\ 0.25\) |

The \(\chi,\eta\) magnetic moments are rounded derived parameters
in Table 3: the supplement evaluates
\((1+\langle\beta\rangle_\theta)^{5/3}-1\) and
\((1+\langle\beta\rangle_\theta)^{2/3}-1\) (with printed TDB rounding
in the exponents), respectively. These are formula-unit model
parameters, not the measured or computed per-Fe moments in Table 1.

## Printed auxiliary functions

\[
GEIN(\Theta_E)=\tfrac32R\Theta_E+3RT\ln(1-\exp(-\Theta_E/T)),
\qquad
GMDO(\infty)=-R\ln(1+\langle\beta\rangle)
\left(T-\frac{0.38438376\,T_C}{pD}\right),
\]
\[
D=0.33471979+0.49649686(1/p-1),
\quad GMO=RT\ln(1+\langle\beta\rangle)f(\tau),
\quad \tau=T/T_C.
\]
\[
f(\tau)=
\begin{cases}
1-\left[0.38438376\,\tau^{-1}/p+
0.63570895(1/p-1)(\tau^3/6+\tau^9/135+\tau^{15}/600+\tau^{21}/1617)\right]/D,
&\tau\le1,\\
-(\tau^{-7}/21+\tau^{-21}/630+\tau^{-35}/2975+\tau^{-49}/8232)/D,
&\tau>1.
\end{cases}
\]

\(\Theta_E\) is an Einstein temperature in K, \(\langle\beta\rangle\)
is the dimensionless moment parameter on the specified basis, and
\(p\) is the dimensionless structural factor. These are the
article's modified Inden/Hillert–Jarl expressions. The TDB supplies a
magnetic type declaration for `GMO`, not an explicit copy of this
series. Backend parity with the print convention is untested.
