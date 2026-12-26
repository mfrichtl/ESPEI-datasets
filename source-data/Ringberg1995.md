# Ringberg 1995, Group 2 — liquid extrapolation and internal equilibrium

See [Group 1](Chase1995.md) for the crystalline entropy constraint
and the related Sn extrapolation. Do not count the liquid comparison twice.

[Ågren et al., Calphad 19(4), 449–480](https://doi.org/10.1016/0364-5916(96)00003-X)
(`Ringberg1995Group2`). Crossref indexes the workshop title; group title
and seven members from p. 449. Print = PDF + 448. SHA-256
`8a15dc8f5e38763ed9e03795f5ffdca04ac62f45f55df542b3840f5ebfed61b2`.
[Transcription](Ringberg1995.csv): join dataset basename and one-based
row to `evaluated/*-Ringberg1995-*.json` under Al, Cu, Sn and Cu-Sn.
All disabled: evaluated parameters, dependent curves and reused targets.
No new experiments, Fe parameters, kinetic data, pressure law or optimization.

## What is minimized

Section 3 discusses actual vitrification separately from extrapolation.
Section 4's proposed matching of entropies and discontinuous switch of
heat capacities at isentropic crossings is a different construction from
§5. Neither the approximate 0.3 and 3 melting-temperature ratios (§6)
nor SGTE's approximate 0.5 and 1.5 matching scales (§3.4) are arrest laws.

In Eqs. 5.1–6, ξ is the liquid-like fraction **within** one disordered
phase. At fixed pressure, with T in K, R in J/(mol K), G in J/mol atoms,
solid-like reference G₀ and gap g between the two pure structural limits:

$$
G(T,\xi)=G_0+\xi g+RT[\xi\ln\xi+(1-\xi)\ln(1-\xi)].
$$

$$
\xi_*=(1+e^{g/RT})^{-1},\qquad G_* = G_0+f(g),\quad
f(g)=-RT\ln(1+e^{-g/RT}).
$$

This is the internal equilibrium of [Ågren 1988](Agren1988.md) and
[Chen–Sundman Eq. 7](ChenSundman2001-iron-continuation.md). The report
does not prescribe whether to freeze ξ or evolve it during preparation.
The gap is an effective free energy; the communal entropy argument
motivates a scale, not a measured degeneracy. In Eqs. 5.7–9:

$$
G_0\simeq G_{\rm crystal}+A+BT,\qquad
g=a+bT+cT\ln(T/1\,{\rm K})+dT^2+\cdots .
$$

Setting B to zero assumes equal zero-temperature entropies of the ideal
reference and crystal. It does not constrain **b** or the entropy of a
frozen mixture. P. 454 says b close to R, but positive formation entropy
requires negative b here. Fig. 9 labels positive magnitudes while the
text describes negative b and d. Generic sensitivity, not metal parameters.

For bulk mole fractions x and 1−x, Eqs. 6.1–2 propose a shared ξ:

$$
G_0=xG_{0,A}+(1-x)G_{0,B}+x(1-x)L^{\rm sol}_{AB},
\qquad g=xg_A+(1-x)g_B+x(1-x)g_{AB}.
$$

The printed baseline has no explicit chemical ideal mixing term.
Distinguish chemical mixing from structural mixing when comparing to a
solution model. Even with zero gap interaction as in Fig. 21, relative
to mixing separately minimized unary terms, the structural difference is

$$
f(xg_A+(1-x)g_B)-xf(g_A)-(1-x)f(g_B)\ge0,
\qquad f''(g)=-\xi_*(1-\xi_*)/(RT).
$$

Thus a shared population changes the alloy reference even before fitting
interactions. Do not add it to already minimized unary contributions.
No independent Cu–Sn validation or Al–Fe transfer follows from Fig. 21.

## Numerical checks and limits

Table 1 and Eqs. 4.1–3 (T and θ in K, Cp in J/mol/K):

$$
D=3R[1-(\theta/T)^2/20+(\theta/T)^4/560],\quad
C_s=D+a_sT+b_sT^3,\quad C_L=D+a_LT+b_LT^{-2}.
$$

Keep printed scales. The b heading fits the solid, not the liquid:
the latter requires J K/mol. No Cu liquid row; p. 452 gives 31.38.
No silent exponent correction. The table comes from private communication.

Sn (§5.3, Eqs. 5.12–13), T numerical in K, SER enthalpy at 298.15 K:

$$
G_0-H^{SER}=-2864.6+112.537T-3RT\ln T+3R(155)^2/(24T),
\qquad g=5662.3-11.3298T-0.0014328T^2 .
$$

The truncated Einstein expansion is invalid near zero. The authors
reject a constant shift of white Sn because its continued Cp turns
down (Fig. 10). With R=8.3145, ξ at 505.1 K is 0.5253; equilibrium Cp
at 305 and 1000 K is 33.90 and 28.17 J/mol/K, consistent with Fig. 11.
For both metals the derivative check uses primes at fixed pressure:

$$
C_{P,*}=-TG_0''-\xi_*Tg''+
\xi_*(1-\xi_*) (g-Tg')^2/(RT^2).
$$

Cu (§5.4, Eqs. 5.14–16), interpreting A as an offset on the same
enthalpy zero as FCC (first A prints an extra SER term):

$$
G_0-G_{\rm FCC}=A+dT^2,\qquad g=a-RT.
$$

$$
G_*-G_{\rm FCC}=A+dT^2+f(g),\qquad
H_*-H_{\rm FCC}=A-dT^2+\xi_* a .
$$

At 1358 K the printed (A,a,d) triples (6681.5,13263,0.0001095)
and (7985,10609.7,0.00010135), in J/mol except d in J/mol/K²,
give ΔG +0.01 and −0.32 J/mol but ΔH **12533.46** and **13262.96**
J/mol versus 13263. The first misses by 730 J/mol despite p. 456's
near-agreement claim. Cp increments over FCC are 2.55 and 1.56 J/mol/K;
the difference explains the reported 32.4 versus 31.4. The second
case uses three targets for three parameters, not predictive evidence.
No source weights reported here for a repeat fit.

## Graph archive

Render PDF pages 13–32 using `pdftoppm -scale-to-x 1120 -scale-to-y
1600 -png`. Except p. 477, convert to grayscale, crop top-left (0,150),
size 1120×1150, halve each dimension. CSV pixels from top left include
tile offsets: for figure n, add 600 horizontally for odd n and 640
vertically when (n−2) modulo 4 is 2 or 3. For Fig. 18 use the upright
`pdftoppm -scale-to 850` page directly, no crop/offset. Calibration
`[left,right,Tmax,bottom,top,span,base]`, base defaults to zero:

$$
T=T_{\max}(u-left)/(right-left),\qquad
Y=base+span(bottom-v)/(bottom-top).
$$

Manual sparse centerline samples, several pixels possible error; decimals
are conversion precision. Omit connectors, ambiguous merged sections and
repeated tails. Fig. 1 schematic; Fig. 2 Al entropy from 88Fec (crossings
are not measured Tg); Figs. 3–4 Cu SGTE (E4 Gibbs multiplier); Figs. 5–8
Table 1/isentropic examples. Figs. 10–14 Sn: six 84Per circles separate
from the fit; repeated low-T Fig. 13 part omitted. Figs. 15–16 Cu:
symbol from the printed target. Fig. 17 split at jumps; §6 says solid,
caption liquid, `UNRESOLVED` is a holding label only. Figs. 18–20 SGTE
FCC references including hypothetical FCC Sn. Fig. 21 retain equimolar
model only; unary lines reuse the same descriptions, Cu variant not
explicitly keyed. No mechanical property series supplied.

## Reference audit

Crossref DOI links checked against article metadata (OpenAlex for
76Hoc and 88Fec). 48Kau `Kauzmann1948Agren1`, 54Hir p. 274 and
88Agr `Agren1988Glass` overlap the [1988 audit](Agren1988.md).
[Fe](future-sources/Fe.md): 76Bar edition unresolved, 85Cha
`ChaseEtAl1985JANAF`. [Cu](future-sources/Cu.md), [Sn](future-sources/Sn.md),
[Cu–Sn](future-sources/Cu-Sn.md): 69Hoc, 76Hoc `HochVernardakis1976`,
91Din `Dinsdale1991`, 92Hoc and inaccessible 95Som. 84Per
`PerepezkoPaik1984` also covers [In](future-sources/In.md) and
[Bi](future-sources/Bi.md); do not count replots again.
[Al](future-sources/Al.md) 88Fec `FechtJohnson1988Entropy` is not the
1991 article. [Se](future-sources/Se.md) 78Ste `Stephens1978Se` concerns
relaxation; check Cp attribution. [Te](future-sources/Te.md) 84Tsu
year/journal inconsistent. [Silica](future-sources/O-Si.md) 76Ang
`AngellSichina1976`, 93Sax also [corundum](future-sources/Al-O.md).
No numerical W example beyond qualitative stability warning.

## How to improve the fit

1. Resolve the first Cu fusion mismatch and Sn b units against original
   sources before reproducing the curves. Check held undercooled drops,
   not the same melting targets or 84Per markers.
2. For Fe compare fixed and relaxed heat capacities with the same gap;
   require independent preparation histories to identify arrest. For
   alloys compare shared versus separate populations against held
   activities and mixing enthalpies before releasing gap interactions.
