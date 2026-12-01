# Ueda, Fujimura and Mori (1975): liquid Fe–C effusion and graphite saturation

Akira Ueda, Kimio Fujimura and Toshisada Mori, “Thermodynamics of Liquid
Iron-Carbon Solutions,” *Tetsu-to-Hagané* **61**(14), 2962–2971.
[DOI](https://doi.org/10.2355/tetsutohagane1955.61.14_2962) ·
[PDF](https://www.jstage.jst.go.jp/article/tetsutohagane1955/61/14/61_14_2962/_pdf/-char/en).
Supplied PDF SHA-256: `292bae4c39867e9a131385466f9a9ba1aab3fee10927911f4a6a2d8410cb3515`.
The first page also carries the internal issue page **42**, explaining
the citation in both editions of [Okamoto et al.](Okamoto1983-carbon-partition.md#comparisons-and-citation-audit).
It refers to this same paper.

## Fe activity from effusion

### Experimental and reference basis

The Fe activity is the ratio of equilibrium Fe vapor pressures above
the liquid alloy and pure liquid Fe at the same temperature. Eq. (15)
estimates that ratio from the respective Fe mass-loss rates per unit
orifice area and time. Eq. (12) gives the finite-aperture correction:
the authors assume its prefactor is unity within experimental error;
the condensation coefficients and effective evaporation areas were
not measured. The rate is the loss over the 65 min hold less a separate
5 min run for the same composition and orifice, leaving the net 60 min
loss [Eq. (16)]. They use the mean of the carbon assays after the two
holds, not the mother-alloy composition. Neither individual mass losses
nor per-run before/after carbon assays are tabulated.

Reported holds are 1550 and 1630 °C (1823.15 and 1903.15 K) within ±2 °C;
the Pt–Rh thermocouple was wire-calibrated at the Au and Pd melts. The
temperature scale is not specified. The external vacuum during the hold
was \(5\)–\(6\times10^{-5}\) Torr, encoded as its midpoint 0.0073327 Pa
for both alloy and reference. This is the chamber pressure, not the Fe
partial pressure in the cell. No datum is created for the normalized
pure-Fe activity of one.

Table 1 (p. 2963 / PDF p. 2), feed chemistry in mass percent: C 0.001,
Si 0.001–0.003, Mn <0.01, Cu <0.005, Ni <0.01, Cr <0.01, Al <0.003,
O <0.003, N 0.0010, Ti <0.005, V <0.001. Table 2 master-alloy assays
(heat ID : wt% C), in printed column order:

| Column 1 | Column 2 | Column 3 |
| --- | --- | --- |
| 153 : 5.29 | 148 : 3.13 | 138 : 1.03 |
| 143 : 5.25 | 139 : 2.99 | 157 : 0.76 |
| 150 : 4.99 | 147 : 2.15 | 159 : 0.64 |
| 140 : 4.74 | 135 : 2.03 | 145 : 0.51 |
| 156 : 4.56 | 162 : 1.71 | 155 : 0.45 |
| 136 : 4.33 | 141 : 1.58 | 158 : 0.28 |
| 146 : 4.00 | 152 : 1.47 | 161 : 0.20 |
| 144 : 3.62 | 151 : 1.12 | 160 : 0.090 |

### Observation selection and digitization

Fig. 5 (p. 2966, PDF p. 5) plots the measured \(a_{\rm Fe}\) against
atomic \(N_{\rm Fe}\). Fig. 6 (p. 2967, PDF p. 6) replots the same
observations as \(q=-\log_{10}(a_{\rm Fe}/N_{\rm Fe})\) against
\(u=(N_C/N_{\rm Fe})^2\); the ordinate is **negative** log despite
the caption omitting the minus sign. Invert the axes using
\(X_C=\sqrt{u}/(1+\sqrt{u})\), \(a_{\rm Fe}=(1-X_C)10^{-q}\).
Fig. 6 separates many markers while Fig. 5 spreads out the dilute
region. Fig. 6 identifies 1550 °C with hollow/bisected circles and
1630 °C with dark/half-filled circles; the 7 mm marks appear open
at both temperatures in Fig. 5, so those Fig. 5 marks were not assigned
by curve proximity. Table 2 was not used to fill in compositions.

The [digitization CSV](Ueda1975-iron-activity.csv) uses pixels from
the upper left. All coordinates refer to native embedded page
rasters extracted with `pdfimages -png`. For Fig. 5, crop
`760×720+210+1970` from the 2099×3000 raster, then `magick -scale 200%`.
Top left/right grid frame (228,130)/(1498,130), bottom
(230,1197)/(1500,1194). The full grid spans \(N_{\rm Fe}=1.00\) to
0.76 left to right, \(a_{\rm Fe}=1.00\) to 0.50 top to bottom.
For Fig. 6, crop `1250×1820+650+3540` (4200×6003 raster). Its frame
corners are (160,116)/(1129,111) at \(q=0.13\) and
(164,1701)/(1139,1701) at \(q=0\), with \(u=0\) on the left and
0.08 on the right. For each point, linearly interpolate the side
positions at its y (using the left-edge endpoints to define the
vertical fraction), use the resulting horizontal fraction to
interpolate the top and bottom row heights, then convert using the
axis ranges. Save \(X_C\) and activity to five decimals for
reproducibility, not as five-decimal experimental precision.

Retained 15 identifiable markers at
[1550 °C](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_FE-LIQUID-1823.15K-Ueda1975-effusion.json)
and six at
[1630 °C](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_FE-LIQUID-1903.15K-Ueda1975-effusion.json).
The four dilute Fig. 5 horizontal-bisected 1550 °C symbols lie below
the composition range selected from Fig. 6. Preserve distinct resolvable
marks near the same composition (e.g. the two near 1550 °C saturation).
Omit obscured or merged marks with uncertain centers or temperatures,
including the crowded Fig. 6 low-\(u\) cluster and parts of the two
saturation markings. Do not sample either fitted line, Raoult's-law
line or saturation hatching. The 1630 °C record is a resolvable subset,
with no dilute measurements recovered. The paper does not report
pointwise activity or carbon-assay uncertainties.

The [two resolved 1 mm symbols](../datasets/2-binary/C-Fe/activity/LIQUID/C-FE-ACR_FE-LIQUID-1823.15K-Ueda1975-small-orifice.json)
are disabled. The paper identifies excess apparent effusion at or
below ~1 mm, likely affected by CO. The legend does not identify
the measured diameter for either alloy point. No correction was
deduced from the excess mass loss.

### Method controls and other systems

In Fig. 3, p. 2965 (PDF p. 4), nine resolvable nominal pure-Fe
rate/area pairs are [archived disabled](../datasets/1-unary/Fe/evaluated/FE-FE_EFFUSION_RATE_G_PER_H-LIQUID-Ueda1975-fig-3.json).
They share the activity-reference experiments and are apparatus-dependent
rates, with no independent absolute Fe vapor pressure. Fig. 4 (p. 2966,
PDF p. 5) shows orifice controls at only group composition ranges
(2.09–2.16 and 1.74–1.77 wt% C); the paper gives no row-level map to
Fig. 5. Seven identifiable symbols are in the
[control CSV](Ueda1975-effusion-controls.csv); no exact per-point
composition or independent constraint was inferred.

Fig. 3 uses `1400×1750+2150+3645` from the native page-4 raster;
grid corners (374,183)/(1360,178) at 0.8 g/h and
(382,1503)/(1365,1499) at 0; the orifice area spans 0–0.48 cm².
Fig. 4 uses `740×420+230+1480` from the native page-5 raster scaled
to 160%; x = 149 to 1164 spans 0–0.48 cm², with \(a_{\rm Fe}=0.92\)
at y = 109 (+3 pixels across the grid) and 0.82 another 425 pixels below.

The post-run maximum Al assay (0.06 wt%) does not identify a
specimen, carbon assay or its hold conditions. The study observed
Al⁺/Fe⁺ intensity ratios around 10% in alloy vapor and 5% over Fe,
and detected CO⁺ in alloy runs. The ratios are not pressures or
composition assays: detector response was not calibrated. CO bubbling
and the alumina reaction are discussed in §5.1; no separate C–Fe–O
equilibrium or Al–C–Fe activity constraint follows. See the
[Al–C–Fe](future-sources/Al-C-Fe.md),
[C–Fe–O](future-sources/C-Fe-O.md) and [Fe](future-sources/Fe.md)
checklists. The alloy series remains an explicit nominal C–Fe encoding.

## Graphite saturation

At 1630 °C, two separate graphite-crucible runs starting with about
7 g of 4.99 wt% C master alloy and held 90 min in vacuum gave
**5.51 wt% C** each (Table 3 and §4.1, p. 2965, PDF p. 4).
Both raw replicates are preserved in the [Table 3 CSV](Ueda1975-saturation.csv);
the [enabled ZPF record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Ueda1975-table-3.json)
represents the one state at \(T=1903.15\) K and
\(X_C=(5.51/12.011)/[(5.51/12.011)+(94.49/55.845)]\). Graphite
is pure C. Numeric pressure is unreported for these separate vacuum
runs; 101325 Pa is nominal for this condensed equilibrium.

The four other Table 3 entries (5.48, 5.46, 5.49, 5.56 wt% C)
come from equations cited as refs. [16–19] and are
[disabled comparisons](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-Ueda1975-table-3-literature.json).
The authors adopted 5.31 wt% at 1550 °C from their laboratory's earlier
[Mori et al.](Mori1960-graphite-saturation.md#binary-reference-and-feed).
Mori et al. measured 5.28 wt% C and corrected it for the silicon in their
mother alloy. The Ueda CSV preserves the adopted value; only the Mori
record represents the 1550 °C saturation determination.

## Derived thermodynamics

Let \(x=N_C\), \(r=x/(1-x)\), \(T\) in K, and all printed `log`
expressions be base ten. Eqs. (17)–(19) give
\(\log_{10}\gamma_{\rm Fe}=\beta r^2\) with fitted slopes
\(\beta=-1.707,-1.646\) at 1550 and 1630 °C and the interpolation
\(\beta=-2645/T-0.256\); \(a_{\rm Fe}=(1-x)\gamma_{\rm Fe}\)
[Eq. (20)]. The Gibbs–Duhem integration initializes
\(\gamma_C(x_{\rm sat})=1/x_{\rm sat}\), with solid graphite as
the carbon reference. The two isothermal results are
\(\log_{10}\gamma_C=3.414/(1-x)-3.620\) at 1550 °C and
\(3.292/(1-x)-3.514\) at 1630 °C [Eqs. (26)–(27)].
Eq. (31) interpolates as
\(\log_{10}\gamma_C=(5300/T+0.507)r+694/T-0.587\);
\(a_C=x\gamma_C\). Published rounding puts the Eq. (31) activity
slightly below unity at the measured/adopted saturation points
(about 0.999 and 0.998); the equations and data are retained as
printed. Okamoto's Eq. (13) uses this relation below the experimental
temperature interval.

The [disabled Table 4 record](../datasets/2-binary/C-Fe/evaluated/C-FE-GAMMA_C_GRAPHITE_INFINITE_DILUTION-LIQUID-Ueda1975-table-4.json)
stores the authors' rounded \(x\to0\) limits 0.62 and 0.60, along
with the printed \(\log_{10}\) values −0.206 and −0.222.
Table 4's other coefficients/limits are literature comparisons:
Rist–Chipman 0.60/0.56 (1550/1630 °C); Shui et al. 0.62 (1550–1600 °C);
Ban-ya–Matoba 0.56/0.53 (1550/1630 °C); Turkdogan et al. 0.56
(1600 °C; formula restricted to \(x<0.045\)); Mori et al. 0.66
(1550 °C); Chipman 0.60/0.58 (1550/1630 °C); Yavoiskii et al.
0.19 (1635 °C). They do not supply independent discrete activities.

Fig. 7's partial Fe enthalpy is the derivative of Eq. (20),
\(\bar H_{\rm Fe}^{M}=4.575(-2645)r^2\) cal per mol Fe, relative
to liquid Fe; it is not calorimetry. Eqs. (37)–(39) use
\(\bar G_C=RT\ln a_C\) relative to graphite:
\(\bar H_C=3180+24200r\) cal per mol C and
\(\bar S_C=2.69-2.32r-4.575\log_{10}x\) cal per mol C per K.
The paper prints Eq. (35) twice: the separate \(3180-8.78T\)
cal/mol expression is for the hypothetical Henry 1 wt% standard,
not the finite-composition Eq. (37). Fig. 13's printed `kcal/mol`
label is dimensionally inconsistent with entropy and Eq. (39);
no numeric values were transcribed from that axis. These derived
functions and Figs. 7–13 reuse the Fe activity and saturation
evidence; they are not extra mixing, interaction or activity
measurements. No curves were sampled as observations.

## Citation audit

The [C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
tracks source leads; literature comparisons from these references
were not counted as Ueda et al. measurements.

| Ref. | Evidence and overlap |
| --- | --- |
| [1–3] | `RistChipman1956FrenchLiquidFeC`, `Richardson1953`, `MarshallChipman1942`: CO/CO₂ sources. The Rist reduction partly reuses Richardson–Dennis; Marshall–Chipman also has a distinct [C–Fe–O](future-sources/C-Fe-O.md) scope. |
| [4] | `BanyaMatoba1962LiquidFeCO` is the Japanese carbon/oxygen paper; verify overlap with its 1963 English edition and the 1961 chapter. Fig. 9 gives 1560 °C for the comparator. |
| [5] | `MoriFujimuraOkajimaYamauchi1968LiquidCarbon`: 1550 °C CO/CO₂ comparison from a separate gas method. The [source audit](Mori1968-liquid-carbon-activities.md) verifies the Kyoto citation (**30**(3), 327–344) and repeated binary heats, plus the [Cr](future-sources/C-Cr-Fe.md), [Cu](future-sources/C-Cu-Fe.md) and [Sn](future-sources/C-Fe-Sn.md) tables. The 1968 saturation row cites 1963; Ueda cites the separate 1960 determination. |
| [6–7] | `TurkdoganLeakeMasson1956LiquidFeC`, methane/hydrogen; the Fig. 9 curve was calculated from their H/S functions. Sanbongi–Ohtani (1953) is the earlier EMF lead; verify electrolyte and reference in the original. |
| [8–9] | Shui (Syu)–Polyakov–Samarin (1959), issue 11, p. 3, earlier Fe effusion; check original temperatures. Yavoiskii et al. (1971), *Izv. Akad. Nauk SSSR, Metally*, issue 3, p. 33, carrier gas. The reference list prints 8 twice; the text and figures distinguish them as 8 and 9. |
| [10–13] | `BeltonFruehan1967MassSpectrometry`, Belton–Fruehan (1969), Speiser–Johnston and Clausing support effusion methodology. The two identifiable alloy references cover [Co–Fe](future-sources/Co-Fe.md), [Fe–Ni](future-sources/Fe-Ni.md), [Al–Fe](future-sources/Al-Fe.md) and [Ag–Al](future-sources/Ag-Al.md); Ueda §2 also mentions Sn–Ag, whose attribution remains unverified. Check conditions, geometry and response before borrowing absolute pressures, especially outside the Knudsen regime. |
| [14] | `MoriAketaOnoSugita1960GraphiteSaturation`: adopted 1550 °C saturation. The paper covers [Mo](future-sources/C-Fe-Mo.md), [W](future-sources/C-Fe-W.md) and [Cu](future-sources/C-Cu-Fe.md) additions; these are source leads rather than Ueda runs. |
| [15] | `IchiseKitaoMori1974LiquidFeS`: instrument-method lead with separate sulfur activities in [Fe–S](future-sources/Fe-S.md); Ueda's qualitative ion readings are separate. |
| [16–19] | Chipman–Alfred–Gott et al., `KitchenerBockrisSpratt1952`, Neumann–Schenck–Patterson, and Turkdogan–Leake are the Table 3 equation sources. Distinguish original assays from interpolation and alloy-addition extrapolation. |
| [20–22] | `Chipman1970LiquidFeC`, `DarkenGurry1953` p. 409, and Matsushita et al., *Yakin butsuri kagaku* (Maruzen, 1970), p. 73: evaluated liquid activities, Fe enthalpy and interaction-coefficient conventions, respectively. |

## Validation

Verified source coordinates, temperature and mass conversions, record
shapes, unique BibTeX keys, and both ESPEI load modes. The full
`espei --check-datasets datasets` passed.
