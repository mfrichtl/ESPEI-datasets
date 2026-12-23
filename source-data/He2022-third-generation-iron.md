# He et al. (2022): third-generation unary Fe comparator

[Publisher article](https://doi.org/10.1007/s11669-022-00961-w), *J. Phase
Equilib. Diffus.* **43**, 287–303, `HeHaglofChenBlomqvistSelleby2022`. The
supplied corrected PDF, whose printed pp. 287–303 are PDF pp. 1–17, has
SHA-256 `2b1eec08adb03c54c4b54e523c8b88be292f1d5eb2e1583539a47ffaab104f38`.
The publisher records a 16 June 2022 update adding the missing
[supplement ZIP](https://static-content.springer.com/esm/art%3A10.1007%2Fs11669-022-00961-w/MediaObjects/11669_2022_961_MOESM1_ESM.zip).

| Supplement | SHA-256 |
| --- | --- |
| ZIP | `d4ee4c47696387d8ed583addfd6dedd80175b2b4b68dac3fe9dbd9ffa5b6a737` |
| `Fe.TDB` | `1b35265f90f0c6f59caa66c741f96b6dabc7753a9ffb7afa4735397cb1d27df2` |
| `Fe-Func.TDB` | `5e73e90e6666a7560ee40c76e1f3ea9934b0f30b976ca872d295da71640604b7` |

## Tables 1–2: adopted evidence and calculated outputs

All temperatures below are the published temperatures. Enthalpies are
J/mol Fe, and entropies and heat capacities are J/(mol Fe K). Read changes
as product minus reactant in the direction printed in each header.
Do not assign the quoted Desai uncertainty to a calculated row.

| Table 1 (p. 289, PDF p. 3) | \(H_\gamma-H_\alpha\), 1185 K | \(S_\gamma-S_\alpha\), 1185 K | \(H_\delta-H_\gamma\), 1667 K | \(S_\delta-S_\gamma\), 1667 K |
| --- | ---: | ---: | ---: | ---: |
| Desai [39], adopted evaluation | 900 ± 40 | 0.759 ± 0.034 | 850 ± 80 | 0.510 ± 0.048 |
| Fernández Guillermet–Gustafson [37], model | 1013 | 0.854 | 826 | 0.500 |
| Chen–Sundman [35], model | 900 | 0.759 | 837 | 0.502 |
| This work, model | 900 | 0.759 | 850 | 0.510 |

| Table 2 (p. 291, PDF p. 5) | \(T_m\) (K) | \(C_p^\ell(T_m)\) | \(H_\ell-H_\delta\) | \(S_\ell-S_\delta\) |
| --- | ---: | ---: | ---: | ---: |
| Desai [39], adopted evaluation | 1811 | 46.632 ± 3.0 | 13810 ± 300 | 7.626 ± 0.160 |
| Fernández Guillermet–Gustafson [37], model | 1811 | 46.00 | 13807 | 7.626 |
| Chen–Sundman [35], model | 1811 | 47.13 | 13807 | 7.63 |
| This work, model | 1811 | 46.61 | 13802 | 7.621 |

The five disabled `*He2022-table-*.json` records preserve the paper's own
calculated rows at the 1 bar reference pressure. Table 1's two records
use FCC minus BCC at both temperatures, so the 1667 K values are negative
in JSON. The reported temperatures index the comparisons; they are not
new measured fixed points. The previously archived Desai
[A4 enthalpy](../datasets/1-unary/Fe/evaluated/FE-DH-FCC_A1-BCC_A2-Desai1986-table-2.json)
already documents its evaluated nature. Tables 1–2 are useful for model
checks; no new observable for direct ESPEI fitting was identified.

## Table 3: reference equation and supplement cross-check

The disabled [liquid and BCC inventory](../datasets/1-unary/Fe/evaluated/FE-ASSESSED_MODEL_COEFFICIENTS-He2022.json)
retains the signed coefficients for fixed replay. Below 298.15 K use only
the analytical Table 3 extension for historical BCC reference temperatures,
not a claim about the native file bounds.
For pure Fe at 1 bar, Table 3 (p. 295, PDF p. 9) gives, per mole Fe,
\[
G_\phi=\mathrm{GEIN}(\theta_\phi)+G_{0,\phi}+M_\phi
    +RT\ln(1+\beta_\phi)f(T/T_\mathrm{mag})
    +\mathbf{1}_{\phi=\ell}\mathrm{G2ST}(\Delta G_d),
\]
where \(\mathrm{GEIN}(\theta)=3R\theta/2+3RT\ln(1-e^{-\theta/T})\),
\(\mathrm{G2ST}(d)=-RT\ln(1+e^{-d/(RT)})\), and the liquid-amorphous
gap is \(\Delta G_d=41854-7.626T-1.150476T\ln(T/\mathrm K)\) in J/mol.
The Einstein term represents harmonic vibrations including zero-point
energy. \(G_0\) is the nonmagnetic polynomial background: the \(T^2\)
term includes electronic and, for solids, low-order thermal terms;
the higher powers represent high-order anharmonicity. \(M_\phi\) is the
tabulated affine magnetic disorder reference, separate from the ordering
term involving \(f\). The liquid gap models translational vs vibrational
states. The FCC branch uses the magnetic ordering term without an FCC
two-state term.

| Phase | \(\theta_\phi\) (K) | \(G_{0,\phi}\) (J/mol) | \(M_\phi\) (J/mol) | \(T_\mathrm{mag}\) (K) | \(\beta_\phi\) (\(\mu_B\)) | \(p\) |
| --- | ---: | --- | --- | ---: | ---: | ---: |
| BCC | 309 | \(-8410.26596-0.0032390815T^2-3.3191338\times10^{-14}T^5\) | \(8927.2831-9.7228331T\) | 1043 (Curie) | 2.22 | 0.37 |
| FCC | 304 | \(-1599.49-0.003581T^2-2.10080173\times10^{-11}T^4\) | \(1370.87261-8.47122T\) | 192 (Néel) | 1.77 | 0.25 |
| HCP | 323 | \(G_{0,\mathrm{FCC}}-2558.5\) | \(1483.989182-5.679615546T\) | 310 (Néel) | 0.98 | 0.25 |
| Liquid | 245 | \(6923-0.001755T^2\) | \(1392.1182-8.2584018T\) | 200 (amorphous Curie) | 1.70 | 0.25 |

With \(T\) in K and \(R\) in J/(mol K), the constant terms are J/mol and each coefficient
of \(T^n\) is J/(mol K\(^{n}\)). \(p\) is the short-range ordering
enthalpy fraction; \(\beta\) inside the log is the numerical moment in
\(\mu_B\). Use \(D=0.33471979+0.49649686(1/p-1)\) and
\[
f(\tau)=
\begin{cases}
1-\big[0.38438376/(p\tau)+0.63570895(1/p-1)
(\tau^3/6+\tau^9/135+\tau^{15}/600+\tau^{21}/1617)\big]/D,&\tau\le1,\\
-(\tau^{-7}/21+\tau^{-21}/630+\tau^{-35}/2975+\tau^{-49}/8232)/D,&\tau>1.
\end{cases}
\]
The rendered Table 3 actually prints \(1/(p-1)\) in the low branch
(while \(D\) prints \(1/p-1\)). Using that literal low branch would cause
a BCC magnetic Gibbs jump of about 3.17 kJ/mol at 1043 K.
The displayed replay uses the [Xiong convention](https://doi.org/10.1016/j.calphad.2012.07.002)
with \(1/p-1\), including the \(\tau^{21}\) term in the same factor.
Both supplements delegate the magnetic form to the engine rather than
transcribing the anomalous printed fraction. Table 3 writes \(T_C\)
in the normalization; the positive \(T_N\) applies to the unary FCC and
HCP AFM phases, as specified by the signed `TC`/`NT` pairs in `Fe.TDB`.

The supplements agree on the tabulated phase coefficients. `Fe.TDB`
uses active magnetic types, `LNTHETA1`/`THETAF1` and `GD`;
`Fe-Func.TDB` expands the Einstein and liquid two-state contributions
into named functions, but its magnetic type declarations are commented
out and its phases use only `%`. In both files many functions begin at 298.15 K even
though the paper discusses the mathematical low-temperature limit;
do not infer engine parity below the file bounds. The BCC model is
described in §5 as the Chen–Sundman low-temperature branch extended upward;
Table 3 labels the BCC equation [37], whereas the supplement marks the
BCC parameters `01CHEN` [35]. The latter agrees with the text.

The local pycalphad `0.12.0+twostate.981af50` parser rejects the raw
multiline `G0FCCFE` expression in both files. Joining wrapped lines
within commands in memory let both parse. At 1185 K the normalized
native `Fe.TDB` yields \(H_\gamma-H_\alpha=898.67988\) J/mol;
`Fe-Func.TDB` yields −456.81937 J/mol with the magnetic contribution
inactive. A liquid \(C_p\) check alone would miss this difference:
both round to 46.61 J/(mol K) at 1811 K.

An independent fixed-coefficient check at the tabulated temperatures
used \(R=\mathrm{float}(\texttt{pycalphad.variables.R})\),
\(S=-\partial_TG\), \(H=G+TS\) and \(C_p=-T\partial_T^2G\).
No optimization or weights were used. At 1185, 1667 and 1811 K the
product-minus-reactant Gibbs differences were −0.00018, −0.00084 and
0.02468 J/mol, respectively, matching the normalized native TDB.
The enthalpy differences were 898.68,
849.83 and 13801.73 J/mol; the corresponding entropy differences were
0.75838, 0.50980 and 7.62104 J/(mol K), and liquid \(C_p\) was
46.61468 J/(mol K) at 1811 K. The roughly 1.32 J/mol A3 difference
versus Table 1 is retained rather than adjusting a coefficient.
The corrected equations give the high-temperature BCC/liquid equal-entropy
crossing at 2893.84 K and the unfiltered Gibbs recrossing at 3631.23 K
(paper: approximately 2900 and 3700 K). The paper applies the
equal-entropy criterion (EEC) to suspend the extrapolated solid above
the entropy crossing. Its unary crossing is not a universal alloy cutoff.

For evidence classification, the authors retained the BCC branch;
adopted the FCC/HCP magnetic inputs from [52]; fitted the FCC
nonmagnetic terms using selected thermal and transformation evidence;
derived HCP lattice stability using the inherited high-temperature
paramagnetic entropy difference −4.309 J/(mol K) and metastable HCP
melting at 1337 K [37]; and retained the amorphous Einstein and
magnetic inputs of [35]. Liquid \(B=7.626\) J/(mol K) and the electronic
coefficient \(3.51\) mJ/(mol K²) were fixed before the remaining liquid
optimization. The paper does not specify a numerical objective or
per-row weights. Figure 1(a) subtracts same-\(T\) BCC Gibbs energy;
Fig. 1(b) uses enthalpy relative to the SER. Neither is an additional
independent observation.

## Overlap and primary-source leads

- **FCC thermochemistry, [39–46, 76].** Fig. 2(a) replots Desai,
  Wallace–Sidles–Danielson and the 1974 Cezairliyan–McClure pulse
  measurements; the Desai evaluation reuses the two primary sources.
  Figs. 2(b–d) show Orr–Chipman and Smith values; the below-stability-range
  Orr–Chipman enthalpy values were a plotted comparison. Smith's values
  derive from Fe–C equilibria, as documented in the
  [Smith audit](Smith1946-carbon-activities.md#legacy-records-and-appendix),
  not direct unary calorimetry. Orr–Chipman [45] use Anderson–Hultgren
  [42], Wallace [40] and Dench [46]. §2.2.1 transposes the names attached
  to [43–44] (the bibliography has Awbery–Griffiths [43], Pallister [44]).
  Dench [46] is the calorimeter paper cited with DOI
  `10.1039/TF9635901279`; it is distinct from the unresolved
  Dench–Kubaschewski *JISI* article. Follow the
  [solid calorimetry crosswalk](Fe-solid-calorimetry-crosswalk.md).
- **Lattice stability, [47–49, 68–69].** Kaufman–Clougherty–Weiss [47]
  combines high-pressure resistance measurements and evaluated
  thermodynamic functions; audit the existing `Kaufman1963` records
  before treating them as observations. Grimvall [48] also evaluates the
  FCC/BCC vibrational and electronic contributions. Pepperhoff–Acet [49]
  is a secondary magnetovolume guide, Herper et al. [68] is a first-principles
  comparator, and Bendick–Pepperhoff [69] is already tracked for its
  calorimetry and extrapolation. The
  [Fe checklist](future-sources/Fe.md#other-sources) distinguishes those roles.
- **Liquid thermochemistry, [54–59, 73].** Fig. 4 shows published
  Ferrier–Olette, Morris, Treverton–Margrave and Pattison points with
  several models; it supplies no individual new drops. [54] names the
  1955 Pattison review, not the
  [1956 Pattison–Willows primary tables](PattisonWillows1956-iron-enthalpy.md);
  the Fig. 4 marker-to-run correspondence remains open. Desai's liquid
  evaluation also uses Vollmer [58]. Treverton–Margrave contains Fe,
  [Ti](future-sources/Ti.md) and [V](future-sources/V.md); the latter two
  thermochemical series have no values in He et al. Ref. [73] supplies
  an electronic heat-capacity expression via a study on Al, not a
  measured Fe liquid electronic coefficient.
- **FCC and HCP magnetism, [2–19, 38, 50–53].** The selected
  \(T_N,\beta\) values are from
  [Haglöf et al. (2021)](https://doi.org/10.1016/j.calphad.2021.102320)
  (DFT and magnetic modeling, covering unary Fe, Co and Ni).
  The parent lattice, magnetic state and assumptions need checking in
  that primary source before tabulating independent targets. The
  earlier bulk FCC calculations by Marsman–Hafner [12],
  Sjöstedt–Nordström [13] and Uhl et al. [51] and the tetragonal
  calculations by Reith et al. [15] are listed separately in the Fe
  checklist. The [Cu–Fe](future-sources/Cu-Fe.md),
  [Co–Fe](future-sources/Co-Fe.md)
  and [Fe–Ni](future-sources/Fe-Ni.md) film, precipitate and alloy
  studies probe strain or composition as well as magnetism. For HCP Fe,
  Bigdeli et al. [38] combined first-principles calculations with the
  Fernández Guillermet–Gustafson [37] transition anchors and the
  [Ohno [53]](https://doi.org/10.1143/JPSJ.31.92) magnetic extrapolation.
  The latter is tracked under [Fe–Ru](future-sources/Fe-Ru.md),
  [Fe–Os](future-sources/Fe-Os.md) and [Fe–Mn](future-sources/Fe-Mn.md).
  The ≤0.2 \(\mu_B\) detection limit in the Fe–Ru experiment does not
  establish a measured 0.1 \(\mu_B\) in pure HCP Fe.

The rendered Tables 1–3 and Figs. 1–4 were inspected. Computed curves
and secondary replots were not digitized. No new cross-system
observations are tabulated in this paper; unverified leads are linked
from the affected system checklists.

## Validation

The five records pass `check_dataset` and load only with disabled records
included. The seven signs and values, 1 bar conditions, citation,
and four source hashes were checked against the rendered tables and
the recovered files. `espei --check-datasets datasets` passed.
