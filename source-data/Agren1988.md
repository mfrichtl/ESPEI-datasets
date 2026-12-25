# Ågren (1988) — equilibrium liquid versus frozen structure

[Physics and Chemistry of Liquids 18(2), 123–139](https://doi.org/10.1080/00319108808078586),
`Agren1988Glass`. Publisher cover, print and Crossref checked. Online
date 2006 is not the issue year. PDF page + 120 = print for PDF 3–19.
SHA-256 `e9c999c4a93beb6075ed42c58a5506a06be4bdcdfdabd5645ad1f266f571ff0a`.
[CSV](Agren1988.csv) joins by basename and one-based row to the 20
`*-Agren1988-*.json` records under Sn, O-Si and C-H-O `evaluated/`.
15 printed entries and 136 graphical samples, all disabled: model
coefficients, unsupported relative axes, secondary data and comparisons.
No Fe observations, Fe glass point, fitted relaxation law or new optimization.

## What the equilibrium formula omits

Fig. 1 is schematic. The continuous curve is internally equilibrated
subject to suppression of crystallization. The dashed glass carries an
arrested configuration; annealing can return it towards the curve.
The equilibrium entropy must level off to avoid the unphysical low-T
extrapolation discussed on pp. 124–125. That argument does not prescribe
the residual entropy of a prepared glass. The equilibrium fall in heat
capacity discussed on p. 125 and the rate-dependent arrest on pp. 124–127
are distinct. Eqs. 1–7 separate intrinsic and structural responses.

At low pressure, let x be the fraction of atoms assigned a defect,
G° the hypothetical zero-defect amorphous reference, g the molar defect
Gibbs energy, R the gas constant, and T in K. Eqs. 15, 20 and 27
assume random occupation. G and g are in J/mol on the corresponding
atom and defect bases. Take the continuous limits at x = 0, 1.

$$
G(T,x)=G^\circ(T)+xg(T)+RT[x\ln x+(1-x)\ln(1-x)].
$$

$$
x_{\rm eq}=\frac{1}{1+\exp(g/RT)},\qquad
G_{\rm eq}=G^\circ-RT\ln[1+\exp(-g/RT)].
$$

The latter is the minimized form used in [Chen & Sundman](ChenSundman2001-iron-continuation.md),
Eq. 7. It does not retain the history variable. An idealized glass
instead holds x at the value reached at arrest:

$$
x_f=x_{\rm eq}(T_f),\qquad G_{\rm glass}(T;T_f)=G(T,x_f).
$$

Here T_f labels a hypothetical equilibrium configuration frozen at
constant pressure, not a kinetic equation supplied by Ågren. Stationarity
at the join gives matching G, S, H and (with consistent pressure derivatives)
V. Let primes denote fixed-pressure T derivatives. From Eq. 7 applied
to H, with h in J/mol defects and heat capacities in J/(mol K):

$$
h=g-Tg',\quad c=-Tg'',\qquad
C_{P,x}=C_P^\circ+xc,\qquad
C_{P,\rm eq}=C_P^\circ+x_{\rm eq}c+
\frac{x_{\rm eq}(1-x_{\rm eq})h^2}{RT^2}.
$$

Only the last term necessarily disappears on arrest. Eq. 18 prints a
positive derivative of G for entropy; its right side requires the usual
negative derivative. For the constant enthalpy models of Figs. 2–3:

$$
g=\Delta H_d-qRT,\quad q=0\ \text{or}\ 1,\quad
\frac{S-S^\circ}{R}=qx-x\ln x-(1-x)\ln(1-x).
$$

Thus c vanishes but frozen entropy need not. Figs. 2–3 are generic
analytical illustrations of Eqs. 17–23, not material records. For q=1,
the illustrative x=0.15 gives RT/ΔH_d ≈ 0.366. At RT/ΔH_d=1,
x=0.5, ΔS/R≈1.193 and ΔG/ΔH_d≈−0.693, reproducing p. 131.
Neither 15% nor the heuristic T_g≈T_m/3 is a Fe constraint.
The extra R is tentative (pp. 130–133); localization in atomic cages
is an interpretation, not a count of lattice vacancies or phase fractions.
The single-variable pressure limitation on p. 128 is motivated by
nonmetallic glasses. No Fe-specific volume or pressure test is given.

## Consequence for Fe

For the [Chen–Sundman coefficients](../datasets/1-unary/Fe/evaluated/FE-ASSESSED_MODEL_COEFFICIENTS-ChenSundman2001.json)
with A in J/mol and B,C in J/(mol K):

$$
g=A+BT+CT\ln(T/1\,{\rm K}),\quad h=A-CT,\quad c=-C.
$$

A nonzero fixed x gives a constant heat-capacity increment and a
logarithmically divergent entropy contribution if extended to zero with
nonzero C. This is **not** a failure of the equilibrated positive-gap
limit where x vanishes. A frozen branch needs a valid low-temperature
gap or a stated range. An affine offset added to G° alone is equivalent
to freezing x only for an affine gap (or zero x). Do not add a frozen
gap to the already minimized two-state term.

## Material evidence and checks

Use T in K and natural logs of numerical T in K. Appendix p. 139:
for Sn in J/mol atoms, β = BCT_A5:

$$
G^\beta-H^\beta_{298}=-7241.9+98.808T-21.592T\ln T-0.0090471T^2,
\qquad G^\circ=G^\beta+4225.
$$

$$
g=5162-RT-1.4548T\ln T+0.0043434T^2+1.463097\,10^{-6}T^3.
$$

This is an empirical extension, not constant communal entropy alone.
Using R=8.31446 and the derivative above gives liquid Cp ≈39.14
and 29.63 J/(mol K) at 200 and 500 K, respectively. Fig. 6 has the
same broad maximum and decline. The polynomial is not a zero-K law.
The zero-K interpretation of the constant in Eq. 29 concerns a
difference. [13,21] are inputs; the Jönsson–Ågren comparison [23]
merges with the new model. Appendix credits β to [22], the optimization
thesis, not explicitly to [23]. Check both before attribution.

Glycerol in J/mol molecules uses Eq. 30 with two independently
minimized coordinates x and y. Writing the mixing function as m:

$$
m(z)=z\ln z+(1-z)\ln(1-z),
$$

$$
G-G^\circ=x(5025-RT)+RTm(x)
+3y(3179+57.57T-\tfrac32 RT\ln T)+3RTm(y).
$$

The scan reads **57.57**, not OCR 51.51. Units follow Eq. 30 despite
the generic Appendix heading. P. 133 describes rotating molecules;
p. 137 says atoms for y. Retain the equation's molecular basis and
factor three, not an atomic conversion. The identity of the solid
comparison and absolute melting scale need [4,24]. No molecular model
is implemented by the C:H:O = 3:8:3 archive.

Fig. 5 uses vitreous/liquid SiO₂ minus cristobalite per formula, O:Si
= 2:1. The 1190 °C (1463.15 K) point is a viscosity convention, not
a unique equilibrium transition. The high-temperature maximum is conjecture.
No experimental Cp was inferred from reduced temperatures, differences
without verified reference curves or replotted tin points.

## Digitization

Render with `pdftoppm -scale-to-x 960 -scale-to-y 1439 -png`. For
PDF pages 14, 15 and 17 use respective crop origins and sizes in pixels
(x,y,width,height): (268,166,482,435), (306,159,413,442),
(270,160,410,300). Coordinates from crop top left. JSON calibration
`[x0,dx,y0,dy]` gives `(x−x0)/dx` and `(y0−y)/dy`. For horizontal
annotations `x_calibration` contains only x0,dx. Trace centers and
marker centers selected manually. Allow several pixels near crossings;
decimals reflect conversion only.

- Fig. 4: separate solid model and dashed glass/liquid replot [4];
  omit vertical connector. Fig. 5: [19] trace; horizontal span and
  [20] arrow are guides, not error bars. Both axes T/Tm and ΔCp/R.
- Fig. 6: K; entropy left, heat capacity right. Include the broken
  low-T entropy extension as graphical model evidence only. Preserve
  apparent plus near the first circle as uncertain. Do not pool [13]
  squares/circles/dashes, [21] pluses and assessed curves.

## Reference audit and next checks

Printed numbers govern: Crossref omits the repeated [9]=[4] locator.
Checked [1–3,5–6,14–15] against Crossref and [7,12,23] via OpenAlex;
reuse `Hultgren1973`, `pankratz1982thermodynamic` and `PerepezkoPaik1984`.
Reject the metadata match to a relativity book chapter for [18].
The remaining print leads, including [24] without year, need original
edition or chapter verification. See [Fe](future-sources/Fe.md) for
theory and polymer analogies, [Sn](future-sources/Sn.md) and
[Mg–Sn](future-sources/Mg-Sn.md) for Fig. 6, [C–H–O](future-sources/C-H-O.md)
for [4,9,18,24], [B–O](future-sources/B-O.md) for [11] and
[O–Si](future-sources/O-Si.md) for [12,19,20].

## How to improve the fit

1. First test the same Fe gap with and without redistribution at
   matched arrest temperatures. Check continuity, low-T entropy and
   sensitivity of crystallization H to preparation; a DSC exotherm
   alone cannot identify the frozen fraction.
2. Compare against an independent glass Cp description only with
   history-resolved calorimetry or spectroscopy. Retain liquid drop
   and pulse holdouts. Do not infer an Fe threshold from the Sn fit
   or use a caloric variable alone to explain pressure densification.
