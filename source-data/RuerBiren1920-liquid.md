# Ruer–Biren (1920): graphite saturation of liquid iron

Rudolf Ruer and Julius Biren, “Über die Löslichkeit des Graphits in
geschmolzenem Eisen,” *Zeitschrift für anorganische und allgemeine Chemie*
**113**(1), 98–112, [`RuerBiren1920`](https://doi.org/10.1002/zaac.19201130108).
The supplied 15-page journal scan (printed page 98 = PDF page 1) matches the
publisher's pagination. SHA-256:
`46b3cd49eb53200dfe88ec2ed25864b66818b7957c72b1cd593a831aafab4b18`.
Transcriptions are from the rendered pages. In particular, Table 3 reads
**1152 °C** in the first row and **6.00 wt% C** at 1800 °C.

## Measurements and eligibility

- **Table 1, p. 100 (PDF p. 3), and reverse approaches, p. 103 (PDF p. 6).**
  The [12 runs](RuerBiren1920-table-1.csv) were heated with excess graphite,
  kept at temperature for about 15 minutes with frequent stirring under
  nitrogen, and cast into a thin copper chill. The two
  [reverse-approach runs](RuerBiren1920-eutectic-and-reverse-approach.csv)
  cooled from about 1550 to 1270 °C before quenching. The enabled
  [ZPF record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-RuerBiren1920-table-1.json)
  uses **total** carbon measured after cooling. Bound carbon is total minus
  the measured graphitic carbon, for which the authors subtracted a
  0.03 wt% analytical blank (p. 99). Graphitic carbon rises sharply above
  about 1500 °C as graphite precipitates during cooling; using bound
  carbon would introduce a spurious downturn. The authors interpreted
  the total-C assay as the dissolved concentration before cooling.
  In their checks, changing chill thickness affected graphite
  precipitation, samples cooled under nitrogen retained the same total
  carbon as quenched samples, and the reverse approaches gave similar
  total carbon to the heating series.
- **Table 2, p. 107 (PDF p. 10).** The [transcription](RuerBiren1920-table-2.csv)
  preserves all **69 individual assays**, all **15 printed means**, and
  missing cells. The optical series used roughly 10 g in carbon tubes, without
  added graphite. Two thermocouple checks at 1312 and 1558 °C are described
  without assays; in carbon tubes, omitting the graphite addition did not
  affect uptake. The authors observed graphite on the tube wall above
  1800 °C. Two checks at 2000 °C reproduced the total carbon whether the
  melt was cast or cooled in its tube under nitrogen; no separate assay
  values are reported for those checks.
  The [enabled ZPF record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-RuerBiren1920-table-2.json)
  uses the ten published temperature-group means over **1465–2400 °C**
  (58 assays), giving one state per temperature group. The tables are
  distinct series even where their temperature ranges overlap. Do not
  count the individual Table 2 assays again alongside their means.
- **Table 2 high-temperature hold.** The [disabled comparison](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-RuerBiren1920-table-2-high-temperature.json)
  preserves the four measured-temperature means at **2500–2650 °C**.
  At 2500 °C the assays span **9.10–10.01 wt% C** (mean **9.52**), versus
  a maximum spread of 0.30 wt% C through 2400 °C. The authors attribute
  the marked increase in scatter at 2500 °C to smoke interfering with
  pyrometry and call the results above 2500 °C approximate. The last
  two assays, **12.35 and 12.17 wt% C** (mean **12.26**), have no measured
  temperature and are retained only in the CSV. Around 2700 °C is an
  apparatus capability mentioned in the text, not their measured temperature.

The thermocouple used Cu/Ni/Fe/Pt melting points of 1084/1451/1528/1764 °C
as historical calibration inputs (p. 101). The optical pyrometer was
calibrated on the stated December 1915 Reichsanstalt scale. Between
1200 and 1500 °C, the methods usually agreed within 10 °C for small charges;
with 20 g the optical reading was low relative to the thermocouple.
This is an inter-method comparison, not a per-row error bar. Table 2's
within-group spreads are descriptive; the paper provides no per-row
standard uncertainties or fit weights. `T = t + 273.15` converts printed
°C to K with no historical-scale correction. Pressure was not reported;
101325 Pa is nominal. For a printed wt% C value \(w\), the binary
projection uses \(X_C=(w/12.011)/[(w/12.011)+(100-w)/55.845]\).
Graphite is implicit in the experiment, so the dataset uses the
repository's null graphite endpoint convention.

## Table 3 and the two eutectics

[Table 3](RuerBiren1920-table-3.csv), p. 109 (PDF p. 12), tabulates **15
points** from the authors' drawn \(C′D′\) curve through the crosses (Table 1
total carbon) and circles (Table 2 means) in Fig. 5, p. 108 (PDF p. 11).
For example, **9.54 wt% C at 2500 °C** in Table 3 is the smoothed curve
value; **9.52 wt% C** is the assay mean in Table 2. The
[disabled Table 3 record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-LIQUID-GRAPHITE-RuerBiren1920-table-3.json)
preserves the historical curve without counting it as another series.

- **Graphite eutectic:** on p. 103 the authors state that **4.25 wt% C**
  comes from extrapolating graphite solubility to **1152 °C**, the
  crystallization temperature cited from Ruer–Goerens, *Ferrum* **14**,
  p. 170. This is the first row of Table 3. The FCC composition was not
  measured.
- **Cementite eutectic:** **4.30 wt% C** is inferred by adding **0.05
  wt% C** to the graphite eutectic, citing Ruer–Goerens p. 176 for the
  difference. The summary pairs it with **1145 °C**, the Ruer–Goerens
  temperature as also attributed in Ruer (1921). It is archived as a
  [disabled metastable comparison](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-CEMENTITE_D011-FCC_A1-LIQUID-RuerBiren1920-metastable-eutectic.json)
  with unknown FCC and cementite endpoints. The **1190 °C, 4.34 wt% C**
  run yielded a cementite-eutectic microstructure after quenching (Fig. 3).
  That microstructure is a consequence of cooling, not a direct
  measurement of the cementite eutectic.

## Citation audit, overlap, and system scope

| Locator | Source and role |
| --- | --- |
| p. 98 nn. 1–2, pp. 110–111 | Hanemann, *Stahl und Eisen* **31** (1911), 333–336, is the copper-chill precedent; `Hanemann1913Hypereutectic` is separately cited for high-carbon viscosity and phase interpretation. Check run overlap before using either as independent evidence. |
| p. 98 n. 1 | Ruff–Goecke, *Metallurgie* **8** (1911), 417–421; Ruff, ibid., 456 and 497 as printed; `Ruff1914Hypereutectic` and `RuffBormann1914FeC`. Trace the conflicting high-C melting curves to measured total/bound C, check phase assignments and overlap: Ruff's 1914 paper cites the 1911 analyses explicitly. `Wittorf1912FeC` is another primary lead; compare its phase identifications and related Russian publication before importing any points. |
| p. 101 nn. 1–4 and p. 104 n. 1 | Holborn–Day (*Ann. Phys.* IV **2**, 545, 1900, as cited), Ruer (*Z. Anorg. Chem.* **51**, 225, 1906, as cited), Ruer–Klesper (*Ferrum* **11**, 257, 1914), and the PTR notice (*Ann. Phys.* IV **48**, 1034, 1915) supply calibration references, not new measurements of pure elements in this article. Ruer–Klesper's iron reference is tracked in the [Fe checklist](future-sources/Fe.md). |
| p. 103 nn. 1–2 | [`RuerGoerens1917FeC`](RuerGoerens1917-iron-carbon.md#citation-and-overlap-audit): 1152 °C is the bracket midpoint; Darken–Gurry lists the upper heating value (1153 °C). The 0.05 wt% C offset is from 4.20 minus 4.15 wt% C in the original diagram. The 4.30/4.25 wt% values here are later estimates with shared inputs. |
| p. 106 n. 1 | `Ruff1918Carbides`, *Über Carbide*, supports the choice of argon against soot. Check the link to the earlier high-temperature work and distinguish apparatus observations from any separate Fe–C equilibrium data. |
| Later reuse | [Ruer (1921)](Ruer1921-iron-carbon.md#citation-and-overlap-audit) repeats \(C′D′\) in Fig. 1 and assigns the inherited 4.30 wt% C to a melted powder specimen based on its microstructure. The powder was not assayed at that composition. [Chipman (1972), §III and Table III](Chipman1972-liquid.md#citations-and-shared-evidence) includes this source in a multi-source evaluation. For example, at 2500 °C Chipman gives 9.28 ± 0.4 wt% C, versus Ruer–Biren's 9.54 wt% C curve and 9.52 wt% C assay mean. The series share evidence even where their values differ. |

The starting Swedish charcoal pig iron contained **3.8 wt% C, 0.06 Si,
0.02 S, 0.06 P and no reported Mn** (p. 98); the starting graphite left
0.18 wt% ignition residue. No final Si, S or P assays or corrections are
given. The same feed assay was [already archived from Ruer (1921)](future-sources/C-Fe-P-S-Si.md),
so do not duplicate it. A reported mean of **0.007 wt% N** in cooled samples
(p. 106) is a procedure check, with no per-run identities, carbon contents
or temperatures attached to the nitrogen assay. It supplies no independent
[C–Fe–N](future-sources/C-Fe-N.md) equilibrium. Hydrogen and CO are protective
gas variants without measured dissolved H/O or gas-equilibrium activities;
do not interpret the carbon results as separate multicomponent tie lines.
The viscosity and metallography in §III are qualitative.

## Validation

Checked the five new JSON records against the rendered tables, raw row
order, reported means and assay ranges, composition conversions, locators,
citation and phase endpoints. ESPEI loaded two records by default and all
five with disabled records included. `espei --check-datasets datasets`
passed. No existing dataset flags or assessment inputs were changed.
