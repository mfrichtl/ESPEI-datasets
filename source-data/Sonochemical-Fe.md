# Sonochemical iron: crystallization and magnetization

Primary scans, titles, author lists and pages checked against existing keys
and Crossref. [CSV](Sonochemical-Fe.csv) joins by basename and one-based
row to `datasets/1-unary/Fe/evaluated/`. The three records of provenance are:

|Key and page convention|PDF SHA-256|
|---|---|
|S [Suslick1991Fe](https://doi.org/10.1038/353414a0), Nature 353, PDF + 413|`412e627dd5d9f8ffdcd0704c90d6c3aab5b940d8c823299eee465b4f047ba65d`|
|G [Grinstaff1993Fe](https://doi.org/10.1103/PhysRevB.48.269), PRB 48, PDF + 268|`78d7584eead7605b0b4190aae61028fd561dc6d23b1983a7902312affa23f173`|
|[ChenSundman2001](ChenSundman2001-iron-continuation.md), PDF 5 p. 634, correction only|`b1e159b94f35b6d799c20007ec5050d34efe5615bf563e148e1bd0e89406940e`|

56 disabled files: S 195 entries (177 graphical), G 176 (140 graphical)
and one dependent Chen estimate. These are unsupported observables, kinetic
events, specimen information or dependent interpretations. No equilibrium
boundary, calibrated molar heat, or independent Curie measurement. Missing
temperature indexed at 0 K; unreported pressure indexed at 101325 Pa.
X_FE=1 is nominal only. `LIQUID` indexes the amorphous solid reference;
`SONICATED_POWDER` follows the sample, including possible changes during
heating, `BCC_A2` the α comparator. `POSSIBLE_OXIDE` is not a phase assignment.

## Material and crystallization

S pp. 414–416 (starts partway down right column), G pp. 269–270.
Related Illinois powders, no demonstrated batch identity. Both report
Fe(CO)₅ neat or 4 M in decane, 0 °C, 20 kHz for 3 h under Ar, dry pentane
wash under <1 ppm O₂. S gives 100 W/cm² and ~10 nm constituents,
G ~80 W/cm² and ≤30 nm. Both report >96 wt.% Fe, ~1 wt.% O and
S 3 vs G <3 wt.% C. No renormalization, surface subtraction or temperature
correction. Beam exposure itself crystallizes particles (both Fig. 1).
Hotspot temperatures and cooling rates are background estimates, not
thermometry of the Fe sample.

S Fig. 2, DuPont 1090, 10 °C/min: exotherm reported at **308 °C
(581.15 K)**. G reports ~585 K, citing S for the preparation. Do not pool
these as independent runs. Equally spaced major ticks read 100, 160, 240,
320, 440 °C. The central 240–320 interval alone places the sharp apex
near 304 °C; retain the printed 308 and the graphical x pixels separately.
Power in mW is not specific heat. To recover a molar release would require
confirmed time/temperature calibration, mass and Fe basis, heat calibration,
reaction completeness and a defensible baseline for this specimen:

$$
|Q_m|=\frac{1}{n_{\rm Fe}}\left|\int (P_{\rm sample}-P_{\rm base})\,dt\right|.
$$

Here P is calibrated power in W, time in seconds and n in mol. No sample
mass or matched blank is specified; the dashed crystalline powder is not
automatically a blank. No integration performed. The 15 kJ/mol estimate
at 580 K in [Bhadeshia](Bhadeshia2024-Fe.md) is from Chen's **2000 private
communication**, not this figure.

S Fig. 3: Rigaku D-max, before and after 350 °C for 6 h; nitrogen in
text. α lines, no carbide peaks reported, not proof of chemical purity.
Keep all four textual spacings; do not force four resolved peaks in the
displayed angular window. TEM indicates ~50 nm crystallites on heating.
BET area falls roughly 100-fold from 120 m²/g. S Fig. 4 combined catalytic
rates are per gram, not per surface area. At ~250 °C readback ~2.96 vs
0.12 μmol/(g s) gives ~25, sensitive to a few pixels near zero; retain
the textual >30 separately. Decline above 300 °C attributed to sintering
and crystallization. Selectivity range has no point temperatures.

## Magnetic reductions

G pp. 270–273. SQUID in gelatin capsules with quartz wool. Fig. 2 at
300 and **5 K**, not the 9 K reprint caption in Bhadeshia. The 190 Oe
coercivity is rate sensitive: ~2 min per datum, remanence down 93% after
5 min. Fig. 3 uses 20 kOe. Eq. 1 above 50 K:

$$
M_a(T)=M_a(0)(1-B_a T^{3/2}).
$$

The conclusion's 2/3 conflicts with Eq. 1 and the plot. M in emu/g,
T in K, B in K⁻³ᐟ². Amorphous intercept 156 and B=2.2×10⁻⁵; crystalline
217 and 3.5×10⁻⁶. Fig. 3 isolated squares peak near 70 K vs caption
“near 50 K”; the first cluster is unresolved. At ~300 K readback ~137.5
vs ~138.2 from printed coefficients. No thermal extrapolation through
crystallization. Eq. 2 at 5 K, reported range 3–50 kOe:

$$
M_a(H,T)=M_a(\infty,T)\left[1-\frac{1}{15}\sqrt{\frac{H_s}{H}}\right],
\qquad H_s=\frac{H_r^4}{H_e^3}.
$$

H in Oe, limiting M=173 emu/g and scale 34000 Oe; random anisotropy
and exchange fields in the same units. The ~1 and ~2 kOe points are
outside the stated range. The text refers to Eq. 3 here but Eq. 2 is
the field law. Fig. 5 transforms the field response, not another independent
loop. Using 55.845 g/mol and 5585.69 emu/mol per μB gives 1.56 and 1.73
μB/Fe from 156 and 173 respectively on the nominal Fe basis. These are
different extrapolations. No impurity adjustment. The ~30% exchange
stiffness inference is consistent in scale with the Bloch coefficient
ratio raised to 2/3. The random anisotropy estimate assumes equal mean
Fe spacing a; reported correlation length Rs≈46a. Resonance width at
9 GHz is not the full shape-field span.

G Eq. 3 with subscripts a (amorphous), c (crystalline), coordination
numbers z=12,8 and effective spins S=moment in μB divided by two:

$$
T_C^a=T_C^c\frac{z_a}{z_c}
\left(\frac{B_c S_c}{B_a S_a}\right)^{2/3}
\frac{S_a+1}{S_c+1}.
$$

With 1.7 and 2.2 μB the multiplier is 0.46074 (about 480 K using
1042 K from `FE-CURIE_TEMPERATURE-BCC_A2-Bhadeshia2024-alpha.json`).
Chen's additional factor (2/4)^(2/3) gives 302.38 K from 480 K; the
assumed conventional-cell counts are not a measured amorphous unit cell.
Neither estimate is the 200 K adopted by Chen. G p. 273 also gives
100–400 K alloy extrapolations, not pure-Fe observations.

Fig. 4: Perkin-Elmer TGA7 balance, aluminum capsule and small permanent
magnet. Signal is **relative weight change**, not absolute magnetization.
Only 100–800 °C is plotted (373.15–1073.15 K). The solid curve drops
near 583 K as crystallization intervenes. The ~848 K feature on both
curves is tentatively attributed to magnetite from oxidation. The authors'
580 K lower limit is an interpretation; this window cannot exclude a
lower transition. No direct determination of bulk ordering follows.

## Readback protocol

Use `pdftoppm -scale-to N -png`, crop after rendering. Top-left pixel
coordinates local to the listed crop (left, top); omitted crop means full
page. JSON `[x0,dx,a,y0,dy,b]` gives axis a+(x−x0)/dx and ordinate
b+(y0−y)/dy. Allow several pixels for width, scatter and skew. Preserve
repeated fields and marker positions; no sweep direction inferred.

|Source, PDF/figure|N; crop origin|Selection|
|---|---|---|
|S 2/2|3900; 1480,2600|Median dark pixels (<145) in separate solid/dashed bands divided at y=716−0.09(x−184). Solid every 12 px, denser at peak; spaced visible dashes. Raw x only.|
|S 3/3|1300|Selected noisy trace and visible peaks, counts/s.|
|S 3/4|3000; 1240,185|Squares and circles, °C + 273.15.|
|G 3/2|1150|Selected open squares, 300 and 5 K main panels.|
|G 3/2b inset|3450; 925,1610|Upper and lower detail, same loop; exclude obscured center.|
|G 3/3|3450; 354,2235|Resolved square centers; T = axis^(2/3).|
|G 4/4|3450; 270,335|Solid and dashed curve centers; °C + 273.15.|
|G 4/5|3450; 1470,330|Squares; H in Oe = axis^(−2).|

## References

See [Fe checklist](future-sources/Fe.md). G1–7 and S1–5 are glass
background and shared synthesis (G7=S; G4=G25). G8–14 and S6–22,25–27
are predominantly cavitation methods and reaction chemistry; treat
hotspot lifetimes separately from solidification. G14 and S22 overlap.
G15–18 are Bloch, blocking and random-anisotropy sources; G18 first
volume is 64 by DOI, not printed 10. G19–21 are analogies, including
nonclosing Mn48B56; verify compositions. G22 is Cowlam part I, not the
part II cited by Bellissent. G23–25 require checking the extrapolations,
especially G24 (Fe–Gd, not pure melt-spun Fe). S23–24 guide metalloid
comparisons. Metadata for G23 and S8,18,23–25,27 not independently
resolved. The unfinished atomic emission work in S is not a numeric source.
