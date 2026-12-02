# Chicco–Thorpe (1982, 1983): Fe–C melting boundaries and eutectics

| Source and verified citation | Supplied PDF SHA-256 |
| --- | --- |
| B. Chicco and W. R. Thorpe, [“Experimental Determination of the Austenite + Liquid Phase Boundaries of the Fe-C System”](https://doi.org/10.1007/BF02645513), *Metallurgical Transactions A* **13A**(7), 1293–1297 (1982), `ChiccoThorpe1982` | `c0c225681180a39892664ce96d77b8fa2f5756e7b9fdb6494b587b7b58961295` |
| B. Chicco and W. R. Thorpe, [“A Further Determination of the Austenite Solidus of the Fe-C System”](https://doi.org/10.1007/BF02651629), *Metallurgical Transactions A* **14A**, 312–314 (February 1983), `ChiccoThorpe1983` | `273f99f09eb7490864b8b97fc137f19c17cfb082c748134a0ffae5fa65dc2b4a` |

The transcriptions were checked against the rendered tables, captions and
footnotes. Row numbers in the CSVs are one-based table positions. `—` is a
printed blank dash; `n.d.` means “not detected,” not zero. The 1983 paper
starts on p. 312 after a different article and ends on p. 314 before a
separate Incoloy 800 fatigue study. Neither neighboring study is part of
this source.

## Primary boundaries

| Source and raw transcription | Enabled records | Endpoint interpretation |
| --- | --- | --- |
| [1982 Table I](Chicco1982-table-I.csv), p. 1295 / PDF p. 3 | [13 liquidus arrests](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Chicco1982-table-I-liquidus.json): 1.47–4.30 wt% C and 1166–1433 °C | The authors used the heating peak apex D with a separate calibration to estimate completion of melting. The measured bulk composition at this boundary represents the liquid; the FCC composition is unknown. |
| Same table, rows 1–3 | [3 solidus arrests](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Chicco1982-table-I-solidus.json): 1.47, 1.78 and 1.97 wt% C at 1268, 1208 and 1167.5 °C | Heating onset C after one hour of homogenization just below the solidus represents incipient liquid from FCC. The bulk assay represents the FCC endpoint; liquid composition is unknown. These share the respective liquidus specimens/assays but are distinct transitions at different temperatures. |
| [1983 Table I](Chicco1983-table-I.csv), p. 313 / PDF p. 2 | [7 new solidus arrests](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-Chicco1983-table-I-solidus.json): 0.47–2.03 wt% C and 1154–1445.5 °C | Use the observed column. Rows 6, 8 and 9, footnote (a), repeat the 1982 observations exactly. Fig. 3 distinguishes those diamonds from the seven new squares. The reported range in the introduction starts at 0.44 wt% C, but the first tabulated observation is 0.47; no additional 0.44 row is inferred. |

The 1982 authors assayed both ends of pin samples by combustion and used the
central portions for differential thermal analysis (DTA). They estimated
the carbon assay error as ±0.02 wt% C. The samples were about 200 mg;
heating curves at nominal 1.25, 2.5 and 5 °C/min (occasionally 0.625) were
extrapolated to zero rate and corrected using thermocouple calibration
against Ni (1455 °C) and Au (1064.4 °C). Cooling curves helped identify
arrests, but did not supply the Table I temperatures. Figs. 1–5 document
the method, including a repeated 3.48 wt% C hold test; the plots are not
extra equilibrium rows. Figs. 6–8 replot the table and add drawn and
historical curves. The 1983 paper uses the same protocol for onset
measurements; Figs. 1–2 are examples for the 2.03 wt% C specimen.

The estimated temperature error is ±2 °C; the authors report an apparent
error with composition included of ±4 °C for the solidus and ±3 °C for the
liquidus. These are reported estimates, not prescribed objective weights.
Near-atmospheric argon is represented by nominal 101325 Pa (1983 refers to
the 1982 procedure). Convert printed °C to K by adding 273.15; no further
temperature-scale correction is applied. The explicit IPTS-68 (1975
amendment) correction footnote in 1982 applies to historical **Table II**.
Convert numerical wt% C \(w\) by
\(X_C=(w/12.011)/[(w/12.011)+(100-w)/55.845]\), with masses in g/mol.
Report the nominal binary projection on a mole-of-atoms basis; `VA` is
only a phase-model component. The matching phase composition is placed
at the corresponding boundary temperature only. An unmeasured conjugate
endpoint is `null`; these are not two-endpoint tie-line measurements.

## Eutectic arrests

Table I lists the heating onsets A (graphite) and A′ (cementite) after the
zero-rate reduction. Table I compositions are **bulk alloys**, not
eutectic liquid or austenite assays. Both arrests occur in the eight
alloys from 2.65 to 4.30 wt% C; at 2.29 and 2.35 wt% C graphite was not
detected. The paper reports branch-wise statistics in Sec. III.B,
p. 1296 / PDF p. 4:

| Reaction on cooling, corresponding to the measured heating onset | Arrests | Reported mean | Inferred FCC / liquid (wt% C, 1982) |
| --- | ---: | ---: | ---: |
| [Liquid → FCC + graphite](../datasets/2-binary/C-Fe/evaluated/C-FE-HEATING_ARREST_T_K-Chicco1982-table-I-graphite-eutectic.json) | 8 | 1150.5 ± 1 °C (1423.65 ± 1 K) | 2.04 / 4.39 |
| [Liquid → FCC + cementite](../datasets/2-binary/C-Fe/evaluated/C-FE-HEATING_ARREST_T_K-Chicco1982-table-I-cementite-eutectic.json), graphite suppressed | 10 | 1147 ± 1 °C (1420.15 ± 1 K) | 2.06 / 4.42 |

The ±1 K is the authors' statistical error on each reported mean; it is
distinct from the estimated ±2 K measurement accuracy and any shared
calibration. The JSON keeps the individual temperatures and bulk carbon
assays aligned; `conditions.T` indexes the series by its declared mean.
These primary temperature observations are disabled because stock ESPEI
does not score thermal arrests or direct invariant-temperature errors.
A phase-restricted invariant-temperature comparison can use the
reported means; the means and individual arrests are alternative uses
of the same observations. The extrapolated endpoints (reported ±0.02
wt% C) come from the drawn solidus and liquidus; neither paper measures
liquid–cementite solubility away from the eutectic.

## Evaluations and replots

- [1982 Table II](Chicco1982-table-II.csv), p. 1296 / PDF p. 4, gives
  footnote (a) Buckley–Hume-Rothery and (b) Benz–Elliott on the corrected
  historical scale. Preserve both 1.42 wt% rows and the 3.73/3.81 wt%
  temperatures in printed order. The corrected 1153.6 °C graphite
  arrest is attributed to Buckley–Hume-Rothery, distinct from the new
  1150.5 °C estimate. The individual corrections and the mapping from
  remaining historical rows to primary specimens are not fully specified;
  use the existing [Buckley](Buckley1960-liquidus.md) and
  [Benz](Benz1961-austenite-solidus.md) source records and the raw
  crosswalk rather than loading additional constraints from this reprint.
  The [full Buckley audit](Buckley1960-liquidus.md#later-reprints)
  matches Table II's temperature lineage and notes where the reported
  carbon compositions still differ.
- [1982 Table III](Chicco1982-table-III.csv), p. 1297 / PDF p. 5, and
  Fig. 8 give an evaluated diagram. The eight populated *Present Work*
  rows are in a [disabled record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-CEMENTITE_D011-FCC_A1-GRAPHITE-LIQUID-Chicco1982-table-III-evaluated.json).
  The Chipman columns compare his 1973 handbook diagram, and are not
  added as measurements. The 2.10 wt% C value cited for his graphite
  branch in Sec. III.C is evaluated at 1150.5 °C, whereas Table III's
  2.08 is at 1154 °C.
- The 1983 least-squares equation [1] is
  \(\widehat{T}/^\circ\mathrm{C}=1527-168.9w-3.54w^3\), with \(w\) the
  numerical wt% C. The intercept is fixed to Orr–Chipman's evaluated
  metastable FCC Fe melting temperature; the authors omit a quadratic
  term and report 1.7 °C residual standard deviation. The predictions
  and residuals remain in the raw Table I; the equation fits seven new
  and three repeated observations. It is not a second dataset.
- [1983 Table II](Chicco1983-table-II.csv), p. 313 / PDF p. 2, gives
  the [disabled evaluated solidus](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-CEMENTITE_D011-FCC_A1-GRAPHITE-LIQUID-Chicco1983-table-II-evaluated.json).
  The stable/metastable FCC limits are 2.05/2.07 (±0.02) wt% C from
  the revised curve; the 1150.5/1147 °C temperatures carry over from
  1982, as Fig. 3 explicitly states. No liquid compositions are newly
  given. The printed Table II peritectic is **1494 °C, 0.18 wt% C**;
  the p. 313 text associates 0.18 wt% C with Buckley–Hume-Rothery's
  **1496 °C** on IPTS-68 (Eq. [1] gives 1496.58 °C at exactly 0.18 wt%).
  Chipman's separate comparison at 1495 °C has 0.17 wt% C. The
  discrepancy is retained in raw form; the 1494 °C pair is not encoded
  as an invariant or silently corrected. The 1527 °C pure-Fe value
  duplicates the [existing unary comparison](../datasets/1-unary/Fe/zpf/FE-ZPF-BCC_A2-FCC_A1-LIQUID-GAS-Chipman1972-fixed-points.json).
- [Naraghi et al. (2014)](Naraghi2014-Fe-C.md#what-was-ingested)
  cite the 1982 eutectic to constrain their cementite model, describing
  a value of 1421 K. The primary reported mean is 1420.15 K. Keep the
  primary arrest series and the assessed result distinct, with shared
  evidence acknowledged. [Ohtani et al. (1984)](Ohtani1984-C-Fe-Co-Ni.md)
  also compare the Fe–C publications in their derived phase diagram.

## Citations and other systems

| References in print | Disposition |
| --- | --- |
| 1982 [1–9]: `Hansen1958`, `HondaEndo1927MagneticSolidus`, `Umino1935`, `Adcock1937`, `BuckleyHumeRothery1960` and its 1962 discussion, `Benz1961`, `Banya1970`, `Chipman1972`, `RuerGoerens1917FeC` | Historical primary liquidus/solidus and eutectic sources plus secondary diagrams. Checked table and figure overlap above. The separate 1962 discussion remains open; the [original Ruer–Goerens arrests](RuerGoerens1917-iron-carbon.md#eutectic-arrests) are now archived and distinct from Chicco–Thorpe's experiments. |
| 1982 [10], Ruth–Turpin, *Comptes Rendus* **265**, 786–788 (1967) | Independent Fe–C zone-refining lead. The paper quotes 4.28 wt% C at the graphite eutectic and 4.32 ± 0.03 wt% at the cementite eutectic (the introduction groups the uncertainty; Sec. III.B says no graphite confidence interval). Verify original assays, the reported 60 mm/h cementite run and kinetic bias. Treat these quotes as secondary attributions pending the original. |
| 1982 [11,13,14]: `HumeRotheryChristianPearson1952`, p. 133; `PerrottRead1973DTA`; `Mackenzie1970DTA`, p. 7 | Method leads for thermal arrests, modified DTA instrumentation and choice of onset versus apex. No additional sample measurements are attributed to them. |
| 1982 [12]: Jackson (1970), *JISI* **208**, 163–167 | C–Cr–Fe austenite liquidus/primary carbide lead. The papers supplied here use Fe–C as the baseline and have no Cr-addition series. The later [Thorpe–Chicco (1985) ternary DTA paper](https://doi.org/10.1007/BF02663011) is tracked separately. |
| 1982 [15–16]: Ruth–Turpin, *Comptes Rendus* **264**, 928–929 (1967), and Turkdogan–Hancock–Herlitz, *JISI* **182**, 274–277 (1956) | The C–Ni and C–Co discussion quotes only differences (Ruth–Turpin lower by 0.06 and 0.15 wt% C, respectively); it supplies no absolute cross-system states. Seek the primary measurements and impurity analyses in the [C–Ni](future-sources/C-Ni.md) and [C–Co](future-sources/C-Co.md) checklists. The two Ruth–Turpin papers are distinct. |
| 1982 [17] / 1983 [2]: `Chipman1973MetalsHandbook` | Secondary diagram comparator, separate edition from `Chipman1972`. Locate p. 277 to establish revisions and reuse of primary sources. |
| 1983 [1,3–6,8–10]: `ChiccoThorpe1982`, `Benz1961`, `ElliottBenz1961Discussion`, Buckley 1960/1962, `Banya1970`, `Orr_1967_thermody_functio_iron`, `Smith1959`, `ScheilSchmidtWuenning1961`, `Gurry1942` | The printed Fig. 3 symbols distinguish the earlier primary solidus/solvus observations; their plotting supplies no new δ, graphite or cementite data. The Orr–Chipman intercept is an evaluated pure-Fe input; its derivation is tracked in the [Fe checklist](future-sources/Fe.md). |
| 1983 [7]: `DraperSmith1966`, pp. 142–216 | General statistical method for the fitted polynomial, not source evidence for a chemical system. |

For citation matching, the 1982 paper abbreviates Adcock's pages as
281–287 (the existing entry gives 281–292), and its initials for Benz,
Elliott and Herlitz differ from some other citations. The publications
are matched by journal, volume and starting page; those variants do not
establish separate papers. The original Ruth–Turpin articles have not
been verified and remain identified by their distinct journal locators.

Feed purity (>99.99 wt% Fe) and specimen checks (<0.01 wt% each Al and Si;
Al observed at 0.004–0.007 wt%) support a nominal Fe–C projection.
The papers report no specimen-paired Al/Si assays or controlled additions.
The range is an [Al–C–Fe](future-sources/Al-C-Fe.md) contamination check,
not a ternary phase boundary. Ni and Au melting values are calibration
inputs, not independent unary measurements. No other chemical system
has a new numerically usable equilibrium observation in these PDFs.

## Validation

Seven new JSON records were checked against the printed rows and raw
transcriptions: 23 enabled boundary states in three records, 18 primary
arrests in two disabled records, and 16 curve-derived comparison states
in two disabled records. ESPEI loaded three records by default and all
seven with disabled records included. Both `check_dataset` and the full
`espei --check-datasets datasets` passed. The data inventory changed;
existing record flags, fit selections and database files did not.
