# Saito et al. (1986) — Fe-rich amorphous Fe–Zr

[J. Phys. F 16, 911–919](https://doi.org/10.1088/0305-4608/16/7/018),
`Saito1986FeZr`. IOP cover plus nine pages (print = PDF + 909).
Title, authors and pagination checked against Crossref. PDF SHA-256
`5c2e0da95b3e8b4b1f5df28bbdc44621e79a75d45b47a552c38c3fc098821727`.
[CSV](Saito1986-Fe-Zr.csv) joins by filename and one-based row to
`datasets/2-binary/Fe-Zr/evaluated/*-Saito1986-*`. All 36 records
disabled: protocol-dependent magnetic observables without a supported
objective, related reductions, model assumptions and specimen metadata.
No thermodynamic optimization. `LIQUID` denotes amorphous ribbons, not
molten alloys. Pressure unknown. Temperature is an output for landmarks.

## What was measured

P. 912: argon melt spinning, nominal 7, 8, 9, 10 at.% Zr; use chemical
analyses below as bulk X_ZR divided by 100. Ribbons about 30 × 2 mm,
20 μm thick. Mutual inductance, parallel AC and DC fields along length,
residual field <0.05 Oe, AC 1 Oe at 85 Hz unless specified. Relative
susceptibility is consistent within each specimen, not absolute or
necessarily comparable across specimens. Separate VSM measurements.

Fig. 7 approximate temperatures in K, rounded from markers:

|Analyzed Zr at.%|Curie assignment Tc|Bifurcation Tf|Cluster freezing Tsf|
|---:|---:|---:|---:|
|7.6|114|~109|105|
|8.6|178|98|64|
|9.6|206|69|28|
|10.5|226|49|12|

The 7.6% open circle is partly obscured; the small separations are not
evidence of three resolved transitions. The authors propose near-coincidence,
not exact equality. The abstract says “more than 8.6”; Figs. 1–3 and
the conclusion explicitly include 8.6. Pp. 916–918 distinguish:

- Tc: proposed paramagnet–ferromagnet boundary. At 7.6% the upper
  feature is broad and finite; the zero-bias estimate uses critical
  scaling. The paper does not give enough fit details for exact replay.
- Tf: heating/cooling magnetization bifurcation, defining entry into
  the mixed ferromagnetic and frustrated-cluster region M1. It is not
  the low-temperature AC peak.
- Tsf: AC cluster-freezing line separating M1 and M2. P. 913 describes
  linearizing DC field raised to power c against Tsf, with c=0.5±0.1.
  At 8.6% the 5 Oe peak around 55 K differs from the reduced ~64 K.
  P. 918 reports shifts to higher temperature with decreasing AC amplitude
  or increasing frequency (0.01–5 Oe, 35–5085 Hz); no quantitative sweep.

At 8.6%, zero-field cooling to 4.2 K then heating gives a zero-bias
Hopkinson maximum at 100 K (140 K for 0.1 Oe drive). Domain-wall motion
masks the two peaks. The text's factor 1/10 is not a universal scaling:
the broad maxima read roughly 22 and 0.96 in Figs. 1–2. At 5 Oe bias
cooling in +10 Oe suppresses the low peak, −10 Oe sharpens it. At 7.6%
the authors report no AC cooling-field effect, yet Fig. 6 shows distinct
heating and cooling magnetization and a downturn on cooling. These are
different protocols. No absolute zero-field magnetization is inferred.

## Extrapolation limit

The broken P–SG line below 7.6% is an analogy to Eu–Sr sulfide, not
measurements. It stops short of zero Zr. The tentative 6–9% percolation
range comes from an FCC proxy assuming at least one Zr neighbor makes
an Fe site ferromagnetic and Fe-only neighborhoods antiferromagnetic.
Neither the neighbor rule nor the assumption about pure Fe on p. 911
was tested in unary material. The proposed limit is **7.6 at.% Zr**,
not the printed >7.5 at.% Fe in [Lorenz & Hafner](Lorenz1995-Fe-Zr.md).
This source does not independently establish [Kakehashi's](Kakehashi1990-Fe.md)
unary freezing scale or a continuation of Tc to pure Fe. Check overlap
with the later Fukamichi compilation before using either diagram.

P. 918 reports a competing interpretation even at 9% Zr: Rhyne & Fish
found no divergent spin correlation length and argued for direct glass
ordering. Saito invokes magnetic inhomogeneity. The Invar, spontaneous
volume magnetostriction and Young's modulus discussion supplies no
numerical volume or elastic data. Follow the primary sources below.

## Extraction

14 text entries and 373 graphical samples: 293 AC, 60 VSM, 12 diagram
markers and 8 points on the explicitly hypothetical line. Render pages
3–8 via `pdftoppm -scale-to-x 1021 -scale-to-y 1544 -png`. Crop boxes
in left, top, right, bottom order (exclusive right/bottom), then enlarge
Fig. 7 only by 2 in both directions. Coordinates relative to crop top left.

|Figure|PDF|Crop|
|---|---:|---|
|1|3|245,905,857,1310|
|2|4|250,940,866,1350|
|3|5|285,785,620,1325|
|4a,b|6|275,720,720,1310|
|5|7|270,130,745,520|
|6|8|260,130,770,620|
|7|8|270,920,620,1320|

JSON calibration `[x0,dx,y0,dy]`: axis `(pixel_x−x0)/dx`, value
`(y0−pixel_y)/dy`. Axis is K except Fig. 7 (graphical Zr at.%).
Use the printed chemical analyses for markers, not their graphical x.
Selected trace centers including extrema, not raw point counts. Allow
several pixels for skew, thickness and unresolved branches. Fig. 1
5 Oe repeated in Fig. 2, so use the enlarged version. Fig. 3 zero-cooled
trace is a linked detail, not another run. Figs. 4–5 omit merged segments
where field assignment is unclear. Fig. 6 arrows identify the branches;
retain the common-looking high-temperature trace once per field with
direction unresolved. Fig. 7 circles and stars summarize related evidence;
no fitted guides counted as additional measurements.

## Reference audit

All 30 entries tracked by order on p. 919 in [Fe–Zr](future-sources/Fe-Zr.md)
or the relevant comparison systems: [Au–Fe](future-sources/Au-Fe.md),
[Al–B–Fe–Ni–P](future-sources/Al-B-Fe-Ni-P.md), [Eu–S–Sr](future-sources/Eu-S-Sr.md),
[Co–O](future-sources/Co-O.md) and [Fe–Mn–Pd](future-sources/Fe-Mn-Pd.md).
See also [Fe](future-sources/Fe.md). Crossref metadata supplemented with
OpenAlex for 2, 6, 10 and 14. Formulas in indexed titles 7, 14 and 16
are incomplete or malformed; check originals. Entry 15 indexed Meiklejohn,
not Meikelejohn. Entries 3, 11, 12 and 18–20 remain print leads. Check
Hiroyoshi's 1982 pair separately and resolve shared data with the 1986
RITU report. No secondary comparison supplies a new measured series here.
