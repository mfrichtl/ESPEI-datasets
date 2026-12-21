# Hill et al. — Fe and Fe–Ga Debye estimates

`HillEtAl2008FeGa`, [PRB 77, 014430](https://doi.org/10.1103/PhysRevB.77.014430).
Numbers from the [author manuscript](https://arxiv.org/pdf/0708.1432v1),
SHA-256 `082f103e0aba84f8e5b532a76fcb4f41175bb009701c87e4334b645b49aea38c`.
PDF and printed page numbers agree. Checked rendered pp.4, 9–11; no
assumption of identical journal pagination. Table I transcription:

| at.% Ga | γ (mJ/mol K²) | β (mJ/mol K⁴) | Θ (K) |
|---:|---:|---:|---:|
|0.0|4.89(1)|0.0187(1)|470.2(8)|
|9.0|5.03(1)|0.0276(2)|413(3)|
|15.4|4.46(1)|0.0332(1)|388(3)|
|17.5|4.69(1)|0.0582(3)|322|
|19.4|5.21(1)|0.0521(2)|334(4)|

Slow-cooled single crystals, PPMS with addenda removed; Eq.2 linear
Cp/T fit against T². Do not combine with raw data as independent targets.
Preserve parenthetic digits without assigning a confidence level. Θ derives
from β by Eq.6. The five slopes reproduce the reported temperatures to
the displayed precision. Figs.1–3 reuse the
series. The separate quenched alloy on p.11 gives 386/396 K with the same
elastic input. No inference of ordered phase or sublattice occupations.

For α-Fe, Fig.6 and p.10 use [21] room-temperature neutron dispersions:
calculated Cv through 10 K gives 464 K, low-energy DOS gives 463 K.
The held `datasets/1-unary/Fe/evaluated/FE-PHONON_DOS-BCC_A2-Hill2008.json`
contains the **calculated** spectrum, not neutron counts or a second
experiment. From the same PDF p.9, PyMuPDF get_drawings paths 251 and
252, first point and successive line ends (200 each), top-left PDF points.
Use the shared 0–50 meV frame (10 meV major ticks), linear ordinate
0–0.12 per meV in (a) and 0–15 times 10⁻⁵ per meV³ in (b).
`frame_pt` stores left, right, top, shared boundary and bottom. No
renormalization: trapezoidal area 0.999999 vs 1.00333 reconstructed
from (b) times energy squared. The two paths have different plotting
precision near zero. Panel (c) mixes overlapping predictions and points;
keep its printed slope only. [21] is [Minkiewicz et al. (1967)](https://doi.org/10.1103/PhysRev.162.528);
see the subsequent [primary table audit](Minkiewicz1967-Fe.md).
The printed constants do not establish Hill's precise interpolation.
The p.11 estimates 478/477 K share extrapolated [11] stiffnesses.
All are held custom outputs; they do not define a constant spectrum
at every temperature. See [Fe](future-sources/Fe.md) for [10–18,21],
[Fe–Ga](future-sources/Fe-Ga.md) for [1–8] and graphical gaps and
[Fe–Ni](future-sources/Fe-Ni.md) for [9]. [19–20] are FLAPW/GGA methods;
[22–24] de Launay are elastic averaging methods rather than new observations.
The MP 2026.09.28 mp-13 calculation is separate. No Fe–Ga chapter in
the COST 507 index or Fe–Ga binary in the local MP snapshot.
