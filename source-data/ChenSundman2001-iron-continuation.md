# Chen–Sundman (2001): continuation of solid iron above melting

Q. Chen and B. Sundman, [*Journal of Phase Equilibria* **22**, 631–644](https://doi.org/10.1007/s11669-001-0027-9),
`ChenSundman2001`. Inspected scan SHA-256:
`b1e159b94f35b6d799c20007ec5050d34efe5615bf563e148e1bd0e89406940e`.
The scope is Eqs. (1) and (4)–(6), printed pp. 632–633 (PDF pp. 3–4),
and the continuation setup and Table 1, pp. 635–636 (PDF pp. 6–7).
This is a model-method audit; no measured points or assessed parameter
records were ingested in the original continuation audit.

## Fixed liquid and BCC comparator

See [Ågren (1988)](Agren1988.md) for the internal variable minimized
in Eq. 7 and the distinction between this equilibrium expression and a
glass with frozen structure. Freezing the population in Eq. 8 does not
remove the intrinsic heat capacity of the nonlinear gap.

The subsequent [coefficient inventory](../datasets/1-unary/Fe/evaluated/FE-ASSESSED_MODEL_COEFFICIENTS-ChenSundman2001.json)
transcribes Table 1 (p. 636) and Appendix A9–A12 (p. 641). Use the
[magnetic series and Einstein definition](He2022-third-generation-iron.md#table-3-reference-equation-and-supplement-cross-check)
with the A9 disorder term below, for both BCC and liquid-amorphous:

$$
M=R\ln(1+\beta)[0.38438376T_C/(pD)-T].
$$

Add the signed polynomials and, for liquid only, the equal-degeneracy
two-state term with gap coefficients in constant, T, T ln(T/K) order.
Use Table 1's BCC lower branch through the melting join (limiting value).
The [He comparison](He2022-third-generation-iron.md#tables-12-adopted-evidence-and-calculated-outputs)
reports 47.13 J/(mol K) at 1811 K for this model. Chen–Sundman Table 3
gives 13807 J/mol for fusion. Retain these as model checks only.
Chen discusses Wei's undercooling result and Desai's evaluation, and
cites Barth, Schaefers, Morris, Ferrier, Pattison, Braun, Vollmer and
Hultgren. Do not assume independent validation on those series. This
scoped extraction does not establish per-row fitting membership.

## Branches and constraints

Below the join temperature \(T_m\), the BCC model adds \(aT+bT^4\)
to the Einstein and magnetic heat capacities. The authors associate
the linear term with electronic and low-order anharmonic effects
and the quartic term with higher-order anharmonicity. Above \(T_m\),
Eq. (4) replaces that polynomial by

$$
q(T)=a'+b'T^{-6}+c'T^{-12}.
$$

The Einstein and magnetic terms remain on both sides of the join; the
FCC continuation also retains its two-magnetic-state term (p. 633,
Eq. (6)). The total solid \(C_p\) and its first temperature derivative
match at \(T_m\). The third constraint is the liquid reference \(C_p\)
at a selected finite \(T_h>T_m\); pp. 635–636 use 1811 K for the join
and 4000 K for the high-temperature constraint on the Fe solids.
The high-temperature reference is the assessed constant liquid
value from [1985Gui], separate from the paper's own two-state liquid
curve. These constraints describe continuation of the *same solid
phase* above \(T_m\), with no sub-melting blend or constraint that the
solid and liquid have the same \(C_p\) at the physical melting point.

The associated terms in Eq. (5) are

$$
G_q(T)=H'-S'T+a'T[1-\ln(T/1\,\mathrm K)]
        -\frac{b'}{30}T^{-5}-\frac{c'}{132}T^{-11}.
$$

Here \(T\) is in K, \(a'\), \(b'\), and \(c'\) have units
J/(mol·K), J·K⁵/mol, and J·K¹¹/mol, respectively. The affine constants
\(H'\) and \(S'\) match the extrapolated solid to its own \(H\) and \(S\)
at the join. Table 1 expresses the assessed Gibbs functions at 101325 Pa
relative to the enthalpy of BCC Fe at 298.15 K. The solid high branches
are tabulated only to 6000 K. Figure 4 shows calculated curves; Figs. 5–6
replot other calorimetry and supply no new primary observations here.

## Continuation sources

- **[2000Che]** Chen–Sundman, KTH, unpublished work (2000): cited for the
  detailed algebra of the continuation. Eqs. (4)–(5) and the three
  stated constraints suffice to reconstruct the coefficient solve.
- **[1985Gui]** Fernández Guillermet–Gustafson (1985), *High Temperature–High
  Pressure* **16**, 591–610: source of the assessed liquid \(C_p\) anchor.
  Recover its convention and primary lineage before using it as a target.
- **[1987And]** [Andersson et al. (1987)](https://doi.org/10.1016/0364-5916%2887%2990022-8):
  previous lattice-stability continuation method discussed on p. 632.
- **[1994Ace]** [Acet et al. (1994)](https://doi.org/10.1103/PhysRevB.49.6012):
  source for the adopted FCC magnetic-state degeneracy ratio, distinct
  from the liquid/amorphous state model and from calorimetry.
