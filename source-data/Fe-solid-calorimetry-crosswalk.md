# Solid Fe calorimetry crosswalk

## Cezairliyan and McClure (1974)

[NIST facsimile](https://nvlpubs.nist.gov/nistpubs/jres/78A/jresv78An1p1_A1b.pdf),
DOI `10.6028/jres.078A.001`, SHA-256
`a4faf7308dd883f429d377dce3943483248a665a31f3fd31082e4d12f6a25d44`.
Table A-1 (printed/PDF p. 4) identifies two NBS SRM 734-5 specimens
(99.9% electrolytic Fe). Four subsecond resistance-heating experiments
cover γ (1500–1660 K, nine entries per specimen) and δ (1700–1800 K,
six entries per specimen) on IPTS-68. The reported subset is tabulated
at 20 K intervals; the time-series observations are not published.
Match the **first and third** property columns to the existing two
FCC records and the specimen-1-then-specimen-2 BCC record. Keep
the specimen groups distinct in plots, together for source validation.
Cp is already in J/(mol Fe K) using the paper's 55.85 g/mol; no
further conversion. The evacuated apparatus (~10⁻⁵ torr) is distinct
from the legacy JSON's nominal pressure. At 1 bar this trial makes
no pressure correction. The reported 3% Cp inaccuracy includes
systematic error; the scatter about the pooled fit is 0.4%.

Table 1 and Eqs. 1–2 are the authors' regression of the same acquisition,
not additional Cp observations. The radiative-loss correction uses
one measured total emittance and the slope from Touloukian–DeWitt
[4]. There is no measured enthalpy curve or measured γ→δ latent heat
in this paper. Figure 3's comparisons repeat Pallister, Olette–Ferrier,
Dench–Kubaschewski and Kollie sources. The resistivity columns and
emittance are electrical/radiometric readouts, not thermochemical
points. The two melt arrests are a separate observable and share the
acquisition with the reported 1808 K reduction (§3, pp. 2–3).

The [1973 pulse-transformation chapter](CezairliyanMcClure1973-iron-pulse-transformation.md#figures-and-1974-overlap)
labels its T-5 (high) melt plateau 1808.6 K, matching specimen 2 here.
Treat the plateau as shared: it is already in the 1974 melt record.
The chapter also borrows the rounded 1808 K for its emittance calculation.
The other run-to-specimen links to Table A-1 remain unresolved.

### Pulse radiation and transport

The six additional `evaluated/FE-*Cezairliyan1974*.json` records are
disabled apparatus or transport evidence. §2 gives strict upper limits
on radiation / electrical input at 1500 and 1800 K, not a measured
loss curve. §3 gives one initial-cooling hemispherical total emittance
of 0.33 at 1720 K (3% estimated inaccuracy). Use the printed temperature
for phase assignment despite “low temperature range”. The heating
correction shares that anchor and uses an unprinted slope from [4];
neither the run nor a spectral pyrometer emissivity follows from it.

Table A-1 resistivities preserve both specimen blocks (18 γ and 12 δ
rows) in printed units with 298 K geometry. The 293 K Kelvin bridge
reading is separate. Table 1 and Eqs. 1–4 reduce the same pulses;
do not add them as independent evidence. No raw heating traces.

## Rogez and Le Coze (1980)

[HAL facsimile](https://hal.science/jpa-00244734/document), DOI
`10.1051/rphysap:01980001502034100`, SHA-256
`826d09ace3601acd24250d7422d72c016edad86104dffb09c6166404c02a9d21`.
In Table I and Fig. 9 (p. 349/PDF p. 10) the specimen contribution
is \(C_E=C/M-C^*/M\), with \(C^*\) the apparatus addendum.
The two disabled legacy Fe Cp files reproduce the **first**, gross
column after conversion. They are unchanged. The new records use the
**last**, corrected SI column, preserving the paper's rounding and
phase assignments. The λ row is 1041 K; the paper gives ±1 K for
the measured Curie point, while the α→γ reference at 1184 K is a
thermocouple calibration point (§6.2). There is no δ calorimetry in
Table I or Fig. 9. Desai's attributed γ→δ heat (850 J/mol) cannot be
located in this paper and is not attributed to these records. The
three α→γ latent determinations in §6.2 are measured; Hultgren's
215 ± 10 cal/g-atom in the adjacent text is an external selection.
Fig. 9 overlaps Table I and is not added as a second series.
Reported global error is ~3%; quoted dispersion varies from ~2%
at 800 K to ~2.5% at 1500 K.

| T (K) | Gross C/M (cal/g K) | Specimen C_E (cal/g K) | Specimen C_E (J/g K) |
|---:|---:|---:|---:|
|800|0.184|0.158|0.661|
|850|0.194|0.167|0.699|
|900|0.209|0.182|0.761|
|950|0.231|0.204|0.854|
|980|0.247|0.220|0.920|
|1000|0.264|0.236|0.987|
|1020|0.285|0.258|1.079|
|1041 (λ)|0.366|0.338|1.414|
|1060|0.252|0.224|0.937|
|1070|0.242|0.214|0.895|
|1080|0.236|0.208|0.870|
|1090|0.232|0.204|0.854|
|1100|0.228|0.200|0.837|
|1120|0.221|0.193|0.808|
|1140|0.215|0.187|0.782|
|1160|0.210|0.182|0.761|
|1180 (α)|0.204|0.176|0.736|
|1200 (γ)|0.169|0.140|0.586|
|1300|0.173|0.144|0.602|
|1400|0.179|0.149|0.623|
|1500|0.184|0.154|0.644|
|1600|0.190|0.159|0.665|

The separate pure Ag runs in §6.1 (800–1100 K) determine an apparatus
addendum using literature Cp; there are no published Ag specimen
points to transcribe. Castanet–Ferrier [4] concerns Fe–Co rather than
the pure Fe specimen. See the [Ag](future-sources/Ag.md),
[Co–Fe](future-sources/Co-Fe.md), and [Fe](future-sources/Fe.md) leads.

## Braun, Anderson, and evaluated references

- [Braun–Kohlhaas (1965), primary-page audit](BraunKohlhaas1965-calorimetry.md#fe-heat-capacity-and-transformations):
  the supplied paper confirms its own Fe Cp curves and gives
  910 ± 20 J/mol at 1184 K for α→γ and 850 ± 30 J/mol at 1664 K for
  γ→δ; the preliminary heat of fusion is 14400 ± 300 J/mol at 1808 K.
  The separately recovered 1966 Table 2 gives numerical means for
  the solid work, including γ and δ Cp on either side of 1664 K.
  Legacy Fe JSON assigns 32 α points (799–1165 K), four δ points
  (1703–1805 K) and seven γ points (1183–1665 K), with no source-pixel
  map. The historical run still uses those qualified digitizations.
  The new primary-temperature heats and solid Cp tabulations are
  held to avoid overlapping evidence. Desai §2.3 cites the 1964
  thesis [39] for the δ comparison and the 1965 excerpt [38] for
  both solid transition heats.
- Anderson–Hultgren (1962), *Trans. AIME* **224**, 842–845, combines
  measured drop enthalpies (up to ~1433 K) with selected higher-T
  functions. The AIME [index](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol224.html)
  links `224-157.pdf` but the PDF redirects to the general archive.
  The legacy FCC HM record puts eight individual-temperature values
  first and seven round-temperature reductions last. Above the reported
  measurement window the record must not be treated as independent
  drop data. Use a common \(H_{\alpha}(298.15\,\mathrm K)\) reference
  for these increments, never a phase-specific \(H_{\gamma}(298.15)\).
- [Desai (1986)](https://srd.nist.gov/jpcrdreprint/1.555761.pdf), SHA-256
  `5ecbe5ac01bf0b3e10cb10aff22c92066274e300451de178185b3f591b4977e9`,
  §2.1 and §2.3–2.4 / Table 2, gives a continuous *stable-allotrope*
  tabulation on IPTS-68 with both sides of each first-order transition.
  \(H(T)-H_\alpha(298.15)\) is integrated from recommended Cp and
  latent heats. Its δ Cp is explicitly based on Cezairliyan–McClure
  [4]; it is neither independent δ Cp nor independent δ enthalpy.
  A rendered §2.3 checks the Braun transition attributions. The
  independent enthalpy sources include Anderson–Hultgren [51], Olette–Ferrier
  [52–53] and Morris et al. [54]. The Si evaluation is a separate
  open scope; no Desai tabulation is newly selected as a fit input here.
- [Chen–Sundman (2001)](https://doi.org/10.1007/s11669-001-0027-9)
  is a model assessment, not a new calorimetry source. Publisher
  metadata and bibliography identify Anderson–Hultgren [21],
  Braun–Kohlhaas and related precursors [27,29,31], Orr–Chipman [37],
  Cezairliyan–McClure [48,51], and Desai [87]. The abstract describes
  the FCC magnetic excitation model and modified BCC magnetism.
  Numerical fits and branch weights are unresolved because the full
  paper is access restricted; no values are read from its curves.
- [Morris et al. (1966) primary audit](Morris1966-iron-drop-enthalpy.md):
  five δ and fourteen liquid drop enthalpies on a common printed 298 K
  α-Fe reference are available as measured rows. The three partly melted
  drops and the branch-derived heat of fusion are held; the 1808 K melt
  temperature was an adopted fixed point. Preserve the two branches
  together when holding out the source.
- [Ferrier–Olette (1962) primary audit](FerrierOlette1962-iron-drop-enthalpy.md):
  A/B series, branch regressions, derived heats and the excluded 1937 °C
  point are preserved. The two digitized δ and liquid datasets share
  an α(298.15 K) zero. The 1959 γ/δ paper is now located in a
  search-only scan; how the solid observations overlap is unverified.
- [Orr–Chipman, 1966 preprint](https://escholarship.org/uc/item/54h8q7r6)
  and 1967 publication integrate their selected Cp with transition
  heats and Gibbs equality conditions. The BCC table includes
  metastable BCC through the γ window; the FCC and BCC enthalpies
  use a common α(298 K) zero. Their δ range draws on Braun,
  Dench–Kubaschewski and Olette–Ferrier, not Cezairliyan (1974).
  Treat as related reconstruction, not independent measurements.

Priority remaining: recover Olette–Ferrier (1959) for the solid drop crosswalk,
and separate Sale–Normanton and the 1975 Cezairliyan–McClure transition runs
from the existing temperature calibrations and Cp series. Braun's thesis is
optional for the original traces and replicate map.

## Desai's evaluated gamma-to-delta transition

Verified in the [NIST facsimile](https://srd.nist.gov/jpcrdreprint/1.555761.pdf)
of Desai (1986) cited above. Printed p. 968 (PDF p. 3), §2.1, attributes
the allotropic temperatures to Sale–Normanton [2]; p. 970 (PDF p. 5),
§2.3, distinguishes the quoted heat from Desai's recommendation.
The archive contains three disabled comparison records:

| Quantity | As printed | Provenance |
| --- | --- | --- |
| γ→δ temperature | 1667 K (IPTS-68) | Desai's adopted value based on Sale–Normanton; no temperature uncertainty given |
| γ→δ heat | 765 ± 22 J/mol Fe | Sale–Normanton as quoted in §2.3; primary reduction and uncertainty definition unverified |
| γ→δ heat | 850 ± 80 J/mol Fe | Desai's evaluation (§2.3 and Table 2 footer), which includes both Sale–Normanton and Braun–Kohlhaas |

Positive heat denotes \(H_{\delta}-H_{\gamma}\) on heating from FCC_A1
to BCC_A2. The pressure of 101325 Pa is nominal. The Sale–Normanton
heat record uses 1667 K as Desai's comparison temperature, not as
verified calorimeter metadata. Both ± values are kept as printed;
neither is assigned a confidence level or used as a fit weight.

Table 2 (printed p. 973/PDF p. 8) uses the recommended heat once:
the condensed enthalpy jumps from 51,832 to 52,682 J/mol Fe at 1667 K,
both relative to α-Fe at 298.15 K. The 850 J/mol difference is the
same evaluated heat; the tabulated 0.510 ± 0.048 J/(mol K) entropy
change is its quotient by 1667 K. Neither is additional evidence.
Use 850 J/mol as an evaluated comparison, or 765 J/mol as a
separately labeled sensitivity case. The evaluated value is not
independent of Braun and should not be scored as a separate holdout
against a fit that uses Braun.

Desai's reference [2] (printed p. 975/PDF p. 10) is F. R. Sale and
A. S. Normanton, “A Spherical Adiabatic Calorimeter,”
[*Metallurgical Chemistry* (HMSO, 1972)](https://www.osti.gov/biblio/4588760),
pp. 19–28 (`SaleNormanton1972`). The proceedings chapter is not
available for verification here. [Dench–Kubaschewski and Pattison–Willows](future-sources/Fe.md#thermal-vacancies)
remain primary Fe calorimetry leads. Desai also cites the later
[Normanton et al. (1975) Fe–Co calorimetry](future-sources/Co-Fe.md)
[34] in the Cp discussion; check its pure-Fe reference for reuse
of the 1972 acquisition. This archive is scoped to the Fe γ→δ
fallback; the rest of the Fe tabulation and the separate
[Si evaluation](future-sources/Si.md) remain open.
