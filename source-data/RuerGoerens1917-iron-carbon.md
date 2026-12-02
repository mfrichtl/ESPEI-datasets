# Ruer–Goerens (1917): Fe–C solidification and pearlite

Rudolf Ruer and Franz Goerens, “Über die Schmelz- und
Kristallisationsvorgänge bei den Eisen-Kohlenstofflegierungen,” *Ferrum*
**14**(11/12), August–September 1917, pp. 161–177 and plate,
[`RuerGoerens1917FeC`](https://books.google.com/books?id=jnATAQAAMAAJ&pg=PA161).
The issue cover dates the article to 1917; the running header identifies
the volume as 1916/17. [Raw transcription](RuerGoerens1917-transcription.md):
Tables 1–10, bracket temperatures, diagram landmarks, and specimen assays.

The primary snapshot is the Google Books viewer's original page images:
SHA-256 `db9fcfcd7f7387af7114dabf8117f26da44e9b7474fe9752464e4011a5faef03`
of the UTF-8 manifest `page_id sha256\n` (lowercase hex), ordered
`PA161` through `PA177`, then `PA176-IA1` (the separate plate). The rendered
source includes the full article; its conclusion ends above the new
heading on p. 177. The page IDs correspond to printed pages, with no PDF
pagination.

## Methods and conventions

The p. 164 feed is Langbein-Pfanhauser electrolytic iron carburized with
a roughly 5 wt% C master alloy made from electrolytic iron and sugar
charcoal. Total C was measured by combustion; graphite C was assayed after
dissolving the iron and burning the residue. Combined C was the
difference, reported per mass of the **whole sample**. Most melts were
20–25 g, in porcelain tubes under purified flowing nitrogen. The
quartz-protected Pt/Pt–Rh thermocouple used Sb **630.6 °C**, Cu
**1084 °C**, and Ni **1451 °C** as fixed points. These are adopted
calibrations, and no calibration readings or correction to a modern scale
are supplied. The p. 163 footnote compares older and Washington
Geophysical Laboratory calibration values and shows how adopting a
different Cu point changes Ruff–Bormann's result; it does not revise this
paper's scale. The historical table quotes 1084.1 °C for the 1907 Cu
reference; the experiment description uses 1084 °C, retained here.

Encode \(T/\mathrm K=t/^\circ\mathrm C + 273.15\) on that historical
scale. For nominal binary data, use \(x_C=(w_C/12.011)/
[(w_C/12.011)+(100-w_C)/55.845]\) for \(w_C\) in wt% C, molar masses in
g/mol, and mole fractions on an atom basis. Nominal \(P=101325\) Pa indexes
the thermal runs; neither gas pressure nor a pressure correction is
reported. Where an archival condition only indexes observations, the JSON
identifies it as such. The paper does not give rowwise uncertainty for
its primary liquidus, arrest temperatures, or assays. Printed digits
do not establish measurement accuracy.

## Primary liquidus

[Table 3, p. 172](https://books.google.com/books?id=jnATAQAAMAAJ&pg=PA172)
tabulates the onset of solidification, plotted by small circles on
Fig. 192 (p. 162). The authors explicitly take rows **1–15**, 0–0.51
wt% C, from Ruer–Klesper. These stay in the raw transcription for
crosswalking, together with inherited Table 7. The later paper also
says curve ABC does not independently establish the peritectic kink B.

**Rows 16–29 are enabled** in the
[FCC–liquid record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-LIQUID-RuerGoerens1917-table-3-liquidus.json).
The carbon assay at incipient primary FCC crystallization represents the
liquid endpoint; FCC C is unmeasured and remains `null`. The 14 states
cover **0.68–3.88 wt% C** and **1478–1174 °C**. The historical temperature
scale, possible cooling undercooling, and unreported final impurity assays
matter in assessment weighting and source-level comparisons. Row 30,
**4.20 wt% C at 1145 °C**, matches the authors' diagram point C and
metallographic cementite eutectic composition. It is counted once with
the eutectic comparisons below, since the paper gives no evidence for a
separate two-phase observation at that endpoint.

## Eutectic arrests

- [Table 1](../datasets/2-binary/C-Fe/evaluated/C-FE-COOLING_ARREST_T_K-RuerGoerens1917-table-1-eutectic.json)
  preserves five onset/maximum pairs from selected cooling runs
  (white, mottled and gray structures). These illustrate undercooling
  and recalescence. The authors explicitly caution that final structure
  alone does not identify the hotter equilibrium arrest.
- [Table 2](../datasets/2-binary/C-Fe/evaluated/C-FE-COOLING_ARREST_T_K-RuerGoerens1917-table-2-graphite.json)
  preserves seven maxima at first crystallization and ten after one or
  more reheating/cooling cycles on approximate bulk alloys. Blanks in
  rows 1–3 remain absent. These are highest observed graphite-branch
  cooling arrests at each reported composition and history; the authors
  attribute some variation to undercooling and retained graphite nuclei.
- The [two Fig. 194 curve 1a heating arrests](../datasets/2-binary/C-Fe/evaluated/C-FE-HEATING_ARREST_T_K-RuerGoerens1917-fig-194-eutectics.json)
  are **1146 °C** (cementite) and **1153 °C** (graphite). Figs. 193–195
  show how the lower arrest weakens and the higher one grows over
  repeated heating/cooling; Fig. 195 also illustrates suppression of
  the upper arrest after initially rapid solidification. The text
  assigns the phases using interrupted heating/quench observations and
  the white and gray microstructures shown in plate Figs. 197–201.
  Time–temperature traces and repeated statements of the same two
  temperatures are not separate isothermal observations.

On pp. 169–170 the authors use those heating arrests as upper bounds.
They select the highest white-iron cooling maximum **1144 °C** (Table 1
row 1) and highest gray-iron cooling maximum **1151 °C** (Table 2 row 10
after reheating) as lower bounds. The midpoint estimates are therefore
**1145 °C (1418.15 K), cementite**, and **1152 °C (1425.15 K), graphite**.
The bounds are operational brackets, not statistical error bars. All
arrest records are disabled: the observations have bulk rather than phase
compositions, and stock ESPEI has no arrest-temperature likelihood.

## Pearlite and quench records

[Tables 4–5](../datasets/2-binary/C-Fe/evaluated/C-FE-PEARLITE_COOLING_ARREST_T_K-RuerGoerens1917-tables-4-5.json)
give 11 pairs for approximately pearlitic specimens as prior heating and
cooling rates vary. Fig. 196 contrasts a recalescence trace with a
non-split arrest. [Table 6](../datasets/2-binary/C-Fe/evaluated/C-FE-PEARLITE_BRACKET_T_K-RuerGoerens1917-table-6.json)
gives five half-hour heat/cool brackets, check maxima and midpoints on
approximate bulk alloys. The printed hysteresis is the difference between
the two limits; the authors report a common **721 °C** estimate with about
**±3 °C** error. The observations and derived midpoints are archived
disabled; they are not phase assays and are not independent of the
pearlite eutectoid estimate.

The two ~4 wt% C runs on p. 171 crystallized near a 1150 °C maximum in
about seven minutes, then were water quenched at **1141** and **1120 °C**.
Their [graphite C](../datasets/2-binary/C-Fe/evaluated/C-FE-QUENCH_GRAPHITE_C_WT_PCT-RuerGoerens1917-p171.json)
was **2.30/2.53 wt%** and [combined C](../datasets/2-binary/C-Fe/evaluated/C-FE-QUENCH_COMBINED_C_WT_PCT-RuerGoerens1917-p171.json)
**1.57/1.32 wt%**, all per mass of the cooled bulk. The first had
ledeburite inclusions from remaining liquid at quench according to the
authors; the second still contained traces. The 1.32 wt% value was
compared with the inherited 1.25 wt% combined C after a 12 h 1120 °C
hold (Ruer–Iljin). Neither bulk assay directly measures the local FCC
endpoint; no renormalization to an assumed graphite-free single phase
has been made. The two assay records are disabled.

## Diagram comparisons

Fig. 192 distinguishes dashed graphite branches from the solid
cementite branches. The [disabled eutectics](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-CEMENTITE_D011-FCC_A1-GRAPHITE-LIQUID-RuerGoerens1917-eutectics.json)
pair the midpoint temperatures with the authors' nominal diagram values:

| Branch | Temperature (K) | Liquid (wt% C) | FCC (wt% C) |
| --- | ---: | ---: | ---: |
| Graphite-suppressed cementite | 1418.15 | 4.20 (structure) | 1.7 (cites Gutowsky) |
| Stable graphite | 1425.15 | 4.15 (intersection with BC) | 1.3 (combines bulk quench interpretation with Ruer–Iljin) |

The solid reference compositions are `null` because the paper has no
composition assays for those endpoints. The
[disabled eutectoids](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-CEMENTITE_D011-FCC_A1-GRAPHITE-RuerGoerens1917-eutectoids.json)
store the 721 °C/0.9 wt% C metastable pearlite point and the approximate
740 °C/0.7 wt% C graphite eutectoid extrapolation. The latter is
inherited-curve evidence; BCC carbon was not assayed. The diagram's
virtually zero ferrite C is a metallographic inference, and the
peritectic and pure-Fe landmarks are historical or inherited. No
off-eutectic liquid–cementite or liquid–graphite saturation series was
measured: p. 164 explicitly excludes curves CD and C′D′ from the work.

## Citation and overlap audit

| Locator | Source and disposition |
| --- | --- |
| pp. 161 and 176, Tables 8–10 | N. J. Wark, *Metallurgie* **8**, p. 704, supplies the FCC–cementite solvus. `RuerIljin1911` supplies the FCC–graphite solvus and the earlier 1120 °C quench reference. `Gutowsky1909` supplies the solidus and helps locate the cementite eutectic/solid endpoint. The paper cites Gutowsky p. 731, whereas the repository and other sources cite p. 737; verify the original journal before using the reprinted results as primary data. |
| pp. 161–164 | `Charpy1905FeC`; Wüst, *Metallurgie* **3**, 1 (1906), **6**, 512 (1909), and *Z. Elektrochem.* **15**, 965 (1909); P. Goerens, *Metallurgie* **3**, 175 (1906), and **4**, 137, 173 (1907). Sources for competing interpretations of direct crystallization versus solid-state graphitization; recover their own thermal/structural observations before assigning phases or counting repetitions. P. Goerens is kept as cited in this earlier-work footnote. |
| pp. 163–164 nn. and p. 172 n. 1 | `Hanemann1913Hypereutectic`, `Ruff1914Hypereutectic`, `RuffBormann1914FeC`, and `Wittorf1912FeC`, with Hanemann (1911) and Ruff–Goecke (1911), are the existing high-C leads. Ruff and Ruff–Bormann also appear at *Ferrum* **12**, pp. 121 and 124 (1915); check these publications for overlap and the original fixed points before combining. The Tammann reference (*Z. anorg. Chem.* **47**, p. 231, 1905) concerns thermocouple readings near end of solidification, not a new Fe–C boundary here. |
| p. 163 n. 1 | `HeynBauer1907Roheisen`: the cited alloy was 3.12 wt% C and 4.16 wt% Si (solidified from 1143 to 1133 °C). This is a separate ternary primary lead, not an observation from Ruer–Goerens. |
| p. 172 n. 3, p. 175 nn. 1–2, and p. 174 n. 2 | `RuerKlesper1914` supplies the dilute liquidus and γ/δ observations; the cited preceding Ruer–Goerens papers are *Ferrum* **13**, p. 1 (unary Fe), and [**14**, p. 49](https://books.google.com/books?id=jnATAQAAMAAJ&pg=PA49) (Fe–Cu). The γ/δ study also covers Si, Co and Cu alloy additions according to its title. No separate unary or Cu alloy results were measured for this article. |
| p. 173 nn. 2–5 and p. 174 n. 1 | Osmond, *Transformations du fer et du carbone dans les fers, les aciers et les fontes blanches* (Paris, 1888), and Driesen, *Ferrum* **11**, p. 129 (1914), are earlier pearlite hysteresis studies. `Bardenheuer1916FeC` supplies the reported 18-steel series and the 769 °C line endpoint cited on p. 177. Tammann, *Lehrbuch der Metallographie* (1914), p. 259, is a secondary guide to the non-split cooling arrest. |
| pp. 163–164, calibration | Holborn–Day, *Ann. Phys.* IV **2**, p. 545 (1900), and Ruer, *Z. anorg. Chem.* **51**, p. 225 (1906), underlie adopted Sb/Cu and Ni points, respectively. Washington comparisons cite Day–Sosman, *Am. J. Sci.* **29**, p. 93 (1910), **33**, p. 517 (1912), and Adams–Johnston, **33**, p. 534 (1912). Preserve the alternative fixed points and author scale in any re-reduction; no new unary observations are claimed. |
| Later reuse | [Ruer–Biren (1920)](RuerBiren1920-liquid.md#table-3-and-the-two-eutectics) inherits 1152 °C and the **0.05 wt% C** branch difference, and combines that difference with its own 4.25 wt% C graphite-branch extrapolation to infer 4.30 wt% C (rather than the 1917 values 4.15 and 4.20). [Ruer (1921)](Ruer1921-iron-carbon.md#citation-and-overlap-audit) repeats the eutectic temperatures and 721 °C pearlite point; its later 733 °C estimate reuses the 721 °C base. [Darken–Gurry Table II](DarkenGurry1951-cementite.md#tables-iiiii-and-fig-5-formation-from-α-fe-and-graphite) lists 1146/1153 °C, identical to the primary upper heating arrests. There is no evidence here for a 1 °C scale conversion or a second independent pair. |

The [*Handbuch der Eisen- und Stahlgießerei*, vol. 1](http://delibra.bg.polsl.pl/Content/27290/bd1.pdf)
helps crosswalk the Ruer–Klesper title and the two same-titled *Ferrum*
Fe–Cu papers (Ruer–Fick and Ruer–Goerens). Its diagrams are secondary
evidence and the original runs remain to be checked.

## Cross-system scope

- [C–Fe–Si](future-sources/C-Fe-Si.md): the two gray specimens with paired
  bulk C/Si values (C **2.43/3.28 wt%**, Si **0.02/0.01 wt%**) are in a
  [disabled composition archive](../datasets/3-ternary/C-Fe-Si/assays/C-FE-SI-BULK_C_ASSAY_WT_PCT-RuerGoerens1917-plate.json),
  with graphite/combined C and microstructure provenance. Neither
  has an isolated Si effect or hot phase assay. Heyn–Bauer is a separate
  [open lead](future-sources/C-Fe-Si.md).
- [C–Fe–P](future-sources/C-Fe-P.md): the electrolytic feed description
  and C/P values match the [existing Ruer (1921) stock archive](../datasets/3-ternary/C-Fe-P/assays/C-FE-P-BULK_C_ASSAY_WT_PCT-Ruer1921FeC-electrolytic-feed.json).
  The two papers cannot establish distinct feed assays by batch; no
  duplicate record or assignment of feed P to the final alloy.
- [C–Fe–N](future-sources/C-Fe-N.md): nitrogen is a cover gas and
  no alloy N assay is reported. The nitrogen check in Ruer–Biren (1920)
  is from different experiments and cannot be carried over.
- The [unary Fe](future-sources/Fe.md), [Sb](future-sources/Sb.md),
  [Cu](future-sources/Cu.md), and [Ni](future-sources/Ni.md) checklists
  track inherited transitions and primary calibration leads.
  [Cu–Fe](future-sources/Cu-Fe.md), [Co–Fe](future-sources/Co-Fe.md), and
  [Fe–Si](future-sources/Fe-Si.md) track sources for independent alloy
  observations. Rudolf Vogel's Ti paper starts on p. 177 below the
  conclusion and is tracked separately under [C–Fe–Ti](future-sources/C-Fe-Ti.md).

## Validation

Checked the printed table rows and prose against the rendered scan,
verified the snapshot digest, conversions, ordering, membership and
overlap of the new JSON records, and resolved their bibliography keys
and local links. ESPEI 0.9.1 loaded one enabled record and all eleven
records with disabled records included. The full
`uv run --no-project --python 3.12 --with espei espei --check-datasets datasets`
check passed. No existing flags or assessment selections were changed.
The [C–Fe checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks)
tracks Ruth–Turpin's unresolved primary eutectic assays and the remaining
Buckley–Hume-Rothery and Adcock δ-region measurements.
