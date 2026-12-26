# Hallstedt et al. (2007) — Ringberg crystalline models

[Calphad 31, 28–37](https://doi.org/10.1016/j.calphad.2006.02.008),
`Hallstedt2007Ringberg`. Crossref and print agree; online March 2006.
PDF page + 27 = print. Inspected SHA-256
`8535093c5f71cdbcd7f8094d8e8966c81acf32a7d48ced7cecc27b0ff06e24f7`.
This is a later workshop report. Its [2] is [Ringberg Group 2](Ringberg1995.md);
the Einstein/Debye recommendation on p. 29 cites **[1]** ([Group 1](Chase1995.md)),
not [2]. Reference [3] is [Group 4, λ-transitions](deFontaine1995.md).
No pure Fe glass density, excitation volume, structural arrest or kinetics.

[CSV](Hallstedt2007.csv) joins by filename and one-based row to 53
`evaluated/*-Hallstedt2007-*.json` records (406 entries, 364 graphical).
All disabled: secondary markers, calculations, model inputs and unresolved
quotations. No optimization. No independent weight for repeated sources.
Use source axes, not indexing placeholders. P is unspecified unless given;
0.1 MPa in Fig. 5 is 100000 Pa. Molar basis is per element for unary
properties. For the modeling procedure see the
[database guide](https://github.com/mfrichtl/librecalphad-databases/blob/HEAD/docs/molar-volume.md).

## What was extracted

- [Al](future-sources/Al.md), Fig. 1: melting circles [14], diamonds [15]
  and constant Clapeyron line separately. No corrections for differential
  expansion or compression. Its graphical slope (~55 K/GPa) times
  11.4744 J/mol/K implies about 0.63 cm³/mol fusion expansion; the
  +5.8% assumption alone needs a reference volume. The line is already
  hundreds of kelvin too high near 35 GPa. Resolve the alternate [15]
  identifier in the Al checklist before combining records.
- Figs. 2 and 6 via [17]: **linear** Al expansivity in micro/K and
  **isothermal** modulus in GPa. Fig. 3 [Ni](future-sources/Ni.md)
  via [21]: linear expansivity including magnetic anomaly. Selected
  distinguishable markers only. Check legend attributions and reductions
  at source; in particular do not use the Kroeger replot instead of
  [primary expansion](KroegerSwenson1977-expansion.md), or infer that
  each modulus was independently measured. Check [Lu](Lu2005-volume.md)
  overlap. Dense low-T groups, Ni peak and unresolved symbols (including
  Honda, Clark, White) need originals; absent points are not zeros.
- [Al–Mg](future-sources/Al-Mg.md), Figs. 4–5: Pelzel [22] circles
  973 K and diamonds 1073 K, omit merged outer pairs. Preserve reported
  excess percent; verify denominator and pure-liquid references before
  conversion. Regular solution curve separate. Selected liquidus traces
  at ambient and 1 GPa with ideal vs nonideal liquid volumes, ideal solid
  volumes and **no expansion**. Near central γ the high-pressure peaks
  differ by about 40 K. Not measured boundaries or a transferable interaction.
  The [Fe–Si](future-sources/Fe-Si.md) 27% contraction [20] is quoted
  without conditions; hold even for quantitative benchmarking.
- [Al–Cr](future-sources/Al-Cr.md), Figs. 7–8: calculated COST 507
  curves only; edition unspecified. Keep printed Gibbs ordinate kJ/(mol K)
  despite dimensional conflict. Use caption order near 500 K, stop
  aluminide traces before merging. Source formula tags only. Compound
  humps inherited from unary extrapolation by Neumann–Kopp are not
  transformations. Check integrated energies and stable-range Cp separately.
- [Co–Cr–Re](future-sources/Co-Cr-Re.md), Tables 1–3: constant and
  linear terms in print order. Table 1 uses mole atoms with disordered
  hypothetical σ references and explicit configuration offsets. Weight
  each site's entropy **inside** the site sum in Eq. 16 (printed index
  outside). Tables 2–3 have 30-site formula sums: first-site FCC, middle
  BCC Cr, final BCC, multiplied by respective counts. Preserve both
  subtractions in Table 2 row 1 and no added term in either last row.
  Units inferred from expressions; verify against [27–29,33] before use.
  Do not compare coefficients directly across bases. Figs. 9–11 select
  upper/lower σ edges at 1273 K, not tie-line endpoints. Omit two edge
  samples that round outside the triangle rather than clipping them. Fig. 12
  [Co–Cr](future-sources/Co-Cr.md) selected σ edges by line style;
  merged lines and three-phase intersections uncertain. The 1573 K
  statement [32] is disputed. No complete database reconstruction.
- [Ag–Al](future-sources/Ag-Al.md) §4.2: only the cited interval of
  metastable HCP disagreement. Figs. 13–14 are structural diagrams;
  §§5–7 give symmetry constraints and qualitative examples, no numerical
  bond energies, carbon ordering measurements or magnetic fits.

## Digitization

Manual marker/line centers on supplied 1202 × 1600 page previews, origin
top left. **Not** raw PDF media-box pixels. To check against `pdftoppm
-scale-to-x 1202 -scale-to-y 1600`, approximate pixel transform on this
snapshot: horizontal 0.885u + 64 (even PDF pages) or +45 (odd), vertical
0.909v + 74. Use CSV preview coordinates with JSON calibration
`[left,right,span,bottom,top,Ybottom,Ytop]`; horizontal offset 500 K
only in Figs. 7–8, zero elsewhere. Allow several pixels; decimals only
encode conversion. Do not interpolate across missing or changing fields.

$$
X=X_0+(u-left)\,span/(right-left),\quad
Y=Y_{bottom}+(v-bottom)(Y_{top}-Y_{bottom})/(top-bottom).
$$

For ternaries `triangle=[apexX,apexY,left,base,right]`:

$$
x_{Cr}=(base-v)/(base-apexY),\quad
x_{Re}=[u-left-x_{Cr}(apexX-left)]/(right-left),\quad
x_{Co}=1-x_{Cr}-x_{Re}.
$$

## Citation audit

Verified DOI entries use key `Hallstedt2007RingbergRef` plus printed
number for [1,3,4,6,9,10,12–15,17,21,24,26–28,31–33,37,38,40].
Crossref metadata supplemented by OpenAlex [4,6,33,37] and printed
workshop author lists. Crossref links for [6,10] point at other pages;
use the checked 171–218 and 247–263 records instead. Reuse
`Ringberg1995Group2`, `LuSellebySundman2005Theory` [19],
`LuSellebySundman2005Pressure` [23] (then in press, match Eqs. 7–13),
and `LimRossiterTibballs1995AgAl` [39]. Do not confuse [16]'s
pagination with the Lu pressure paper. [21] Crossref includes Longqing
Chen, omitted in the printed reference; verify author order at source.

Further source guides: [Al–Fe](future-sources/Al-Fe.md) [4–6,9,16,40,41],
[C–Fe](future-sources/C-Fe.md) [7,8], [Fe](future-sources/Fe.md)
[1,3,13,18,24–26], and [Cu–Zn](future-sources/Cu-Zn.md) [34–37].
[10–12] are historical ionic/semiconductor context, no specific property
used. See system lists above for [17,20–22,27–33,38–39]. [30,31] coverage
needs confirmation in [Cr–Ni–Re](future-sources/Cr-Ni-Re.md) and
[Mo–Ni–Re](future-sources/Mo-Ni-Re.md). [29,42] are private, [41] a
conference presentation. The [Cr–Fe](future-sources/Cr-Fe.md) magnetic
discussion provides no numerical moment series. No confirmation of
primary measurements by DOI lookup.

## How to improve the fit

1. Recover the Al melting and compression originals and match absolute
   volumes, entropy and melting slope before extrapolating pressure.
   Check modulus against independent isothermal data.
2. Verify the Al–Mg denominator and pure endpoints before testing excess
   volume across temperatures. Reserve independent pressure equilibria;
   Fig. 5 is a sensitivity calculation.
3. Resolve [32] and compare σ alternatives against held binary limits
   and ternary sections; a smooth calculated field alone cannot select
   a site model.
