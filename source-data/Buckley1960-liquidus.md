# Buckley–Hume-Rothery (1960): austenite liquidus correction

R. A. Buckley and W. Hume-Rothery, “Liquidus and solidus relations in
iron-rich iron-carbon alloys,” *Journal of the Iron and Steel Institute*
**196**(4), 403–406 (December 1960), `BuckleyHumeRothery1960`.
[Journal scan](https://archive.org/details/sim_iron-and-steel-institute-journal_1960-12_196_4/page/403/mode/1up).
Supplied four-page PDF SHA-256:
`df7156a457bc1bedb8ee0412f00e674420599461144494faa251f2ec246990d5`.

## Primary observations and legacy overlap

The [raw Table I subset](Buckley1960-table-I-liquidus-subset.csv) retains
the five primary cooling-curve liquidus arrests (type `L`, printed
p. 405 / PDF p. 3) needed to replace the duplicate legacy files
`C-FE-ZPF-LIQUID-GRAPHITE-Buckley163.json` and
`C-FE-ZPF-LIQUID-GRAPHITE-buckley1963.json`. Other Table I rows and the
anneal/quench brackets are outside this correction.

Both retired files had the same five points digitized from the downward
triangles on the upper curve of [Ban-ya et al. Fig. 4](Banya1970-austenite.md#table-iii-and-fig-4-evaluated-limits-not-new-tie-lines),
citing `Buckley1963`. The table below is in legacy order; the [enabled
replacement](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Buckley1960-table-I.json)
uses the order of primary Table I.

| Legacy \(T\) (°C) | Legacy stored \(X_C\) | Table I alloy | Primary \(T\) (°C) | Primary \(X_C\) |
| ---: | ---: | ---: | ---: | ---: |
| 1482.82 | 0.029965 | 21 | 1482.5 | 0.030 |
| 1481.89 | 0.033219 | 1 | 1483.4 | 0.0335 |
| 1464.21 | 0.040150 | 10 | 1465.6 | 0.0427 |
| 1432.20 | 0.062336 | 6 | 1433.4 | 0.063 |
| 1369.23 | 0.095043 | 29 (nominal 10.0 at.% C) | 1370.5 | 0.095 |

Ban-ya's horizontal axis is \(y_C=n_C/n_{Fe}\). On PDF p. 3 rendered
1950 pixels high, the 0 and 0.11 ticks are at about 865 and 1366 px.
The five triangle centers are near 1006, 1021, 1056, 1168 and 1344 px.
These positions give \(y_C\) within 0.001 of the stored fractions
converted back by \(y_C=X_C/(1-X_C)\). The legacy values appear already
converted to mole fractions; the primary values come from the printed
at.% column. The final primary point is the 10.0 nominal / 9.5 analyzed
at.% C row: Table I also prints alloy number 29 for a separate 0.25
nominal at.% C alloy.

## Encoding and measurement caveats

- Results and Figs. 1–2 (p. 404 / PDF p. 2) assign primary austenite
  for liquid compositions above the reported 2.47 at.% C peritectic
  liquid endpoint. The corresponding `FCC_A1` composition at each
  measured liquidus is unknown and is encoded as `null`.
- Use analyzed ingot C where given (means of up to six determinations
  per ingot); alloy 21 only has a nominal C value. Divide at.% by 100
  for the liquid mole fraction. The table's separate heating-curve
  solidus arrests are at other temperatures and do not supply the
  corresponding FCC endpoints.
- The authors calibrated Pt/Pt–13% Rh thermocouples against nickel
  freezing at 1453 °C, consistent with their discussion of the 1948
  scale (pp. 403–404). Add 273.15 to the reported °C values with no
  correction to a later scale. Their approximate liquidus temperature
  accuracy is ±1–2 °C, and they report less than 1 °C supercooling.
  No numerical composition uncertainty is assigned to these rows.
- Ingots were melted in vacuum, reported as `<10^-4 cm` (p. 403);
  the arrest rows do not give a per-run pressure. Use the repository's
  nominal 101325 Pa with no pressure correction.
- The distinct 1152.0 °C graphite eutectic heating arrest is for an
  alloy nominally at 17.1 at.% C. The authors did not measure the
  exact eutectic liquid composition; their 17.3 at.% estimate was
  extrapolated. Hypereutectic alloys were not studied. None of these
  five rows measures graphite saturation.

## Citations and follow-up

| Source | Role |
| --- | --- |
| [1–4] `Hansen1958`, `Adcock1937`, `RuerGoerens1917FeC`, `DarkenGurry1953` | Hansen and Darken–Gurry are evaluations; Adcock's dilute thermal-analysis points and Ruer–Goerens's higher-carbon series are primary leads. The introduction's diagram values are inherited from these sources, not additional Buckley measurements. Buckley cites the Ruer–Goerens volume as 1916; the existing bibliography records 1917. |
| [5–8,10] Harris–Hume-Rothery, Hellawell–Hume-Rothery, Gibson–Hume-Rothery, Boulanger, and Lee | Method, temperature-reference and comparison citations, not data reused in these five rows. Hellawell–Hume-Rothery [6], *Phil. Trans.* **249**, 417–459, describes the thermal-analysis apparatus. Boulanger [8], *Compt. Rend.* **241**, 1133–1135, is an independent pure-Fe fixed-point lead. |
| [9,11–12] Honda–Endo, `Umino1935`, Turkdogan–Leake | Historical primary sources for solidus, liquidus and hypereutectic comparisons, respectively. The authors questioned the earlier solidus and liquidus results and cite Turkdogan–Leake, *JISI* **179**, 39–43, for the higher-carbon region they did not measure. |
| [Buckley–Hume-Rothery (1962)](https://archive.org/details/sim_iron-and-steel-institute-journal_1962-02_200_2/page/142/mode/1up), [Chipman (1972)](https://doi.org/10.1007/BF02680585) | Chipman's evaluated peritectic depends on the 1962 discussion and uses IPTS-68. The 1962 issue scan is access-restricted; verify the discussion before encoding a separate invariant. |
| [Buckley–Hume-Rothery (1963)](https://archive.org/details/sim_iron-and-steel-institute-journal_1963-03_201_3/page/227/mode/1up), [Ban-ya et al. (1970)](https://doi.org/10.1007/BF02900248) | Ban-ya credits the 1963 paper for the replot. That scan remains access-restricted, so any intervening changes to the plotted values are unverified. The observed points are sourced directly to Table I of the 1960 paper. |

No separate multicomponent measurement series is reported. The [Al
contamination control](future-sources/Al-C-Fe.md#open) lacks paired
specimen assays, and the [oxygen discussion](future-sources/C-Fe-O.md#reviewed-scoped)
is a hypothesis. See the [C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
for the remaining boundaries and source leads.

## Validation

ESPEI's `check_dataset` and `espei --check-datasets datasets` passed.
The composition and temperature conversions, array order, unknown FCC
endpoints, scan hash, and unique BibTeX key were checked against the raw
transcription and source. The replacement loads in both ESPEI modes;
the binary liquid inventory now loads 8 records by default and 36
including disabled records. No assessment selection, fit, or database
was updated.
