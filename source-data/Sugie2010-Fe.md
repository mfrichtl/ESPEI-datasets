# Sugie et al. (2010) — modulated laser calorimetry of liquid iron

[Tetsu-to-Hagané 96(12), 673–682](https://doi.org/10.2355/tetsutohagane.96.673),
`Sugie2010Fe`. Supplied ten-page Japanese PDF, SHA-256
`293862af3a0b979a54889c9a611361a59755703ed862cdca44dbc4563ff52e16`.
Crossref confirms title, authors and pages. This is the 99.5% study, not
the [2011 high-purity paper](https://doi.org/10.1143/JJAP.50.11RD04).

## What can be used

Only [the ten Fig. 9 circles](../datasets/1-unary/Fe/non-equilibrium-thermochemical/LIQUID/CPM/FE-CPM-LIQUID-Sugie2010-fig9.json)
are enabled as experimental CPM, per mole Fe, nominal unary LIQUID, one
occupied site. All ten graphical pairs survive direct Cp preparation.
Treat as one source for sensitivity or holdout pending the calibration
check below. No objective weights assigned. The authors require **f > 0.9**,
not a field cutoff: the synopsis emphasizes 3–4 T; Figs. 7 and 9 support
3–5 T. Triangles, field views, examples, tables, averages, transport and
literature values are disabled. For missing T, 298.15 K is a storage index
only. The evacuation to 0.01 Pa precedes Ar–5% H₂/He operation; measurement
pressure unspecified. Nominal 101325 Pa is not a measured condition.

Approximately 1.30 g, initially 6 mm diameter × 6 mm; electromagnetic
levitation (450 A, 280 kHz), 2–10 T static field, 807 nm modulation
(13.8 W amplitude, 40–400 mHz). Unlike the [Lee](Lee2013-Fe.md) and
[Jeon](Jeon2016.md) reductions, no fusion heat or extrapolated arrest
enters Cp. Kirchhoff absorption uses prior **normal spectral** emissivity
0.394 ± 0.006 at 807 nm (printed 1499–1677 K, outside this Cp interval).
It cannot replace total hemispherical emissivity in a cooling balance;
gas cooling precludes that inference here.

Fig. 9 gives 45.52 J/(mol K) on average, vs 45.51 for Table 2; sorted
ordinates agree within 0.15 J/(mol K). Table 2 has no temperatures and
close ordinates are not unique sample keys. Keep its sample IDs, f, input
and uncertainty arrays together; do not transfer errors by rank. Twice
the sample SD is 4.099, reproducing **45.5 ± 4.1 over 1816–1992 K**.
This is scatter, not a standard error or a measured constant slope.
Lee Fig. 5 inset's eight 99.5% pluses match the first eight circles when
ordered by T (within 2 K and 0.5 J/(mol K), including the low point near
1888 K). Strong evidence of reuse, not an independent replication. The
two hotter circles lie beyond those pluses. Verify run identifiers in
2011 before pooling; keep the 99.9972% series separate.

## Reduction checks

With angular frequency ω in rad/s, internal and external relaxation times
τc and τr in seconds, the Eq. 7 factor is

$$
f=[1+(\omega\tau_r)^{-2}+(\omega\tau_c)^2]^{-1/2}.
$$

At the optimum this gives 0.947 (4 T, 7.8/0.45 s) and 0.820
(10 T, 5.0/1.22 s); the latter fit misses the full sweep. Use Eq. 7
directly; check the dimensions of printed Eq. 6 against Eq. 4 before reuse.
Eq. 15 with molar mass M = 55.845 g/mol, mass m in g, power P in W,
temperature amplitude in K and spectral absorptivity εs gives

$$
C_p=\frac{\epsilon_s P f M}{\omega\,\Delta T_{\rm ac}\,m}.
$$

Using Table 2 as printed gives **53.22, 50.58, 53.35, 69.13, 54.41,
42.03, 53.00, 52.00, 53.40, 55.53** J/(mol K) in source order instead
of 41.84–48.62. The shifts differ even in sign. Check actual per-run
power, amplitude, mass and frequency logs; no common correction applied.
The prose gives both 0.503 and 0.53 rad/s; tables give 0.503.

For 091204b1 at 4 T the Table 1 contributions combine in quadrature
to 1.233 (twice 2.47), consistent with 1.2 and 2.5; Table 2 gives 1.3
and 2.5, power uncertainty 0.28 vs 0.273 W. The text claims 96% coverage.
At fixed f, differentiating with the reported 48.62 as scale gives
−96.66, −6.34 and −35.38 per unit ω, amplitude and mass, vs printed
−192, −0.826 and +35.4. Independent relative errors with fixed f would
give 1.55, not a replacement uncertainty. Table 2's final κ label
conflicts with its Cp units.

## Transport

Low fields favor internal mixing for Cp but raise apparent conductivity
to nearly 200 W/(m K). Fig. 10 is a field summary at 1808 K. Only
9–10 T underpin the reported **38.7 ± 2.5 W/(m K), 1794–2050 K**;
the coldest point is undercooled. Table 4's 13 rounded values give
38.723 and twice sample SD 2.421. Retain the published scatter. No
sample-to-T key. Table 3's 091215-1 contributions give 2.192 in
quadrature (twice 4.38 vs printed 4.3). Density from [19], Cp
45.5 ± 2.1 and phase lag uncertainty 1° enter this reduction. The
recovered aspect ratio ~0.95 suggests ~6% shape sensitivity. Neither
conductivity nor its uncertainty independently validates Cp.

## Figure transcription

[CSV](Sugie2010-figures.csv): 229 manual samples from embedded grayscale
images, origin upper left, linear interpolation between the following
pixel anchors (y bottom to top). Values rounded for storage; allow a few
pixels for centers, more at overlaps. Fig. 9 one pixel ≈0.35 K and
0.12 J/(mol K). Cap coordinates are approximate; null means obscured.
Figs. 7–9 have 36, 37 and 35 readable symbols respectively; no missing
symbol manufactured or field assignments transferred. Fig. 4 is a trace
and enlarged detail, not independent equilibria. Figs. 5–6 use separate
ordinate scales; overlapped symbols are approximate.

|Fig.|x pixels → range|y pixels → range|
|---|---|---|
|4a|114–893 → 200–450 s|528–14 → 1760–1940 K|
|4b/p|107–915 → 350–370 s|1044–685 → 1880–1940 K / 0–30 W|
|5/p|153–906 → 0–2 rad/s|417–13 → 3.9–4.4 K rad/s / 0–140°|
|6/p|151–891 → 0–2 rad/s|415–14 → 2.5–4 K rad/s / 0–180°|
|7|137–990 → 1750–2100 K|504–13 → 10–70 J/(mol K)|
|8|139–1000 → 1750–2100 K|835–13 → 20–200 W/(m K)|
|9|148–1141 → 1750–2100 K|603.5–13 → 0–70 J/(mol K)|
|10|181–902 → 3–10 T|472–16 → 20–200 W/(m K)|
|11|130–975 → 1750–2100 K|501–13 → 0–60 W/(m K)|

## Citation audit

Crossref metadata only for [1–5,7–9,17], keys ending `SugieRefN`:
Yasuda levitation, Fukuyama Pt standard, three Kobatake Si papers,
Fukuyama stainless steel, two Tsukada transport models and Mills review.
[6] Smithells 8th ed. p. 14-12 is a design reference; verify Fe/Si
inputs separately. [10] JANAF 4th ed. II p. 1224 and [11] Hultgren
1973 p. 180 share the 46.024 comparison; see [prior audit](Savvatimskiy2018-Fe.md).
[12] Touloukian vol. 1 p. 169 and [16] Zinovyev supply conductivity
comparisons. [13] Takahashi thesis is dated 2008 in bibliography vs
2007 in Fig. 9. [14] “Trenverton” resolves to `Treverton1971JeonRef38`;
[15] Kubaschewski–Evans p. 288 is secondary. Verify [18] journal and
author spellings and [19] conference density source before use. See
[Fe](future-sources/Fe.md), [Si](future-sources/Si.md), [Pt](future-sources/Pt.md)
and [Cr–Fe–Ni](future-sources/Cr-Fe-Ni.md) for open checks.
