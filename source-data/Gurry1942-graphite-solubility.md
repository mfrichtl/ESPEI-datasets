# Gurry (1942): carbon solubility in austenite

R. W. Gurry, [“The Solubility of Carbon as Graphite in Gamma Iron”](https://www.onemine.org/documents/the-solubility-of-carbon-as-graphite-in-gamma-iron),
*Transactions of the AIME* **150**, 147–156 (1942), including discussion
and author's reply. Presented at the February 1942 meeting and issued as
T.P. 1440 in *Metals Technology*, April 1942 (p. 147). The supplied
ten-page scan has SHA-256
`f5bbee57dca50a06afad00a45875b5cab91d8896e73a441ed47d9ee6e2fdf63a`.
The OneMine listing confirms the original article; the measurements in
the reply come from the supplied Transactions pages.

## Observations and eligibility

The [raw CSV](Gurry1942-carbon-solubility.csv) preserves the order,
specimen numbers, temperatures, times, methods where specified, and
printed carbon values. The experiments measured carbon in the austenite,
not in the graphite reservoir.

- **Enabled: three sealed-tube points from the reply (pp. 155–156,
  PDF 9–10).** Gurry used Acheson graphite powder No. 38, identified
  as graphitic in a communication from Chipman reporting Warren's
  findings. The first tube contained about 3 mg of Fe₂O₃ as an oxygen
  carrier; the later holds used the same graphite/oxide arrangement.
  Following the 1023 °C pretreatment, three remaining specimen halves
  shared a first 331 h hold at 1095 °C (1.81 wt% C
  measured on one). The two remaining halves shared an additional 172 h
  at 1106 °C (1.86 wt% C on one), then the last received another 192 h
  at 1112 °C (1.86 wt% C). The two latter specimens were quenched in
  iced brine and microscopy showed no graphite or carbide precipitates.
  These are the best supported graphite-buffered endpoints in the paper.
  Their shared preparation and successive exposures matter for weighting;
  the paper does not report numerical per-point uncertainty or stagewise
  compositions for the unanalysed halves.
- **Held: nine hydrogen–toluene specimens in Table I (p. 148, PDF 2)
  plus one group result in the reply (p. 155, PDF 9).** Within each
  temperature cluster, specimens reached similar carbon contents after
  different times. Carbon was analysed by combustion or corrected mass
  loss. The 1023 °C pretreatment used a 4 cm³/min flow and yielded one stated value,
  1.57 wt% C, for all three cylinders after 216–420 h. It is stored once,
  not expanded into three rows with invented IDs or durations.
  In the original runs, Gurry kept flow below 40 cm³/min after the
  initial uptake period; higher flow produced variable, greater uptake.
  That behavior and the unresolved identity of the toluene deposit make
  the graphite activity assignment uncertain. Wells and Mehl raised
  this objection (pp. 153–154, PDF 7–8). Smith (1946), Figs. 1 and 10,
  plots true graphite separately from carbon from toluene;
  Darken–Gurry (1951), Fig. 1, also distinguishes Gurry's turbostratic
  carbon. The disabled archive records measured carbon contents, not
  an equilibrium with an identified carbon phase.

For Table I, Gurry reports a 9 °C empty-furnace gradient over 4 cm and
local temperature stability of ±0.5 °C (p. 147). The paper already
accounts for the change in sample geometry in its temperature assignment
(a −3 °C estimate for long specimens; no correction for the microscopy
specimens). Do not reapply a temperature correction or treat ±0.5 °C as
the uncertainty of every observation. The supply pressure and the
operating pressure in the initially evacuated tubes are unreported.
Dataset pressure is nominal 101325 Pa for condensed-phase comparisons,
not a measured gas pressure; no pressure correction is applied.

## Records and comparisons

- [Enabled sealed-tube `ZPF`](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-Gurry1942-sealed-tube.json):
  at each temperature the graphite reservoir sets
  \(\mu_\mathrm{C}^\mathrm{FCC}=\mu_\mathrm{C}^{\mathrm{graphite}}\).
  Only the FCC endpoint is measured, so the `GRAPHITE` endpoint is `null`.
  The phase label follows the existing dataset convention; map it to
  `GRAPHITE_A9` explicitly for LC-steels. This constrains stable
  FCC–graphite saturation, not FCC–cementite equilibrium or a gas model.
- [Disabled `X_C_CARBURIZED` archive](../datasets/2-binary/C-Fe/equilibrium-thermochemical/FCC_A1/X_C_CARBURIZED/C-FE-X_C_CARBURIZED-FCC_A1-Gurry1942-toluene.json):
  Table I and the 1023 °C pretreatment. Its nominal iron-feed coordinate
  is only for the archival array shape, not an equilibrium state.

The records convert \(T_\mathrm{K}=T_{^\circ\mathrm{C}}+273.15\) and
\(x_\mathrm{C}=(w/12.011)/[(w/12.011)+(1-w)/55.845]\), where
\(w=(\mathrm{wt\%\,C})/100\) and the atomic molar masses are in g/mol.
This is atomic mole fraction, not interstitial-site occupancy. The
precision used to store the conversion does not add measurement precision.

The [legacy `gurry142` record](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-FCC_A1-GRAPHITE-gurry142.json)
has the same three-plus-six clusters as Table I but non-tabulated
coordinates (e.g., 956.535 °C after conversion back to °C). It is consistent
with digitization of the toluene observations, not a transcription of
the sealed-tube series. It remains enabled and byte-for-byte unchanged.
**Explicitly exclude it from a new audited graphite-equilibrium fit**;
filtering only by `bibtex` or by `disabled` is not sufficient.

The 957 °C/1.39 wt% and 1110 °C/1.89 wt% summaries reuse Table I.
The 1135 °C/1.98 wt% endpoint is Gurry's extrapolation to an adopted
eutectic temperature, not a measured liquid tie line or eutectic. The
1280 °C intersection is an extrapolation of selected solvi, not an
observation of cementite stability. Figs. 3–4 mix experiments, prior
publications, and selected curves; none were digitized. Both
[Smith (1946)](Smith1946-carbon-activities.md) and
[Darken–Gurry (1951)](DarkenGurry1951-cementite.md) reuse Gurry and Wells
to construct graphite curves or adopted solubilities. Do not use those
derived values as independent validation of these points.

## Citation audit

| Ref. | Source and relationship |
|---:|---|
| 1 | `Roberts1925`, furnace thermostat design; not Fe–C data. |
| 2 | `AndrewsJohnston1924`, diffusion solution borrowed from a rubber/water study; the calculated 99.9% saturation assumes the surface stays saturated. |
| 3 | `Soehnchen1931`, graphite symbols in Fig. 3. The similar legacy `Piwowarsky1929` record has a different citation; check the originals and possible overlap before reassigning the series. |
| 4 | [Wells (1938)](Wells1938-graphitization.md): the microscopy-based 738 °C estimate and diagram-inferred 0.69 wt% C share an invariant, but the latter was not measured. The 840 °C solvus is one author-reduced point; the 1125 °C stability test has no measured liquid endpoint. Do not ingest Gurry's replot or extrapolation as Wells observations. |
| 5 | `Epstein1936`, secondary diagram and high-temperature estimate; not new measurements. |
| 6 | `BramleyLord1932`, gas-equilibrium work. Gurry's inferred cementite curve uses Kelley's interpretation, not a direct reproduction of the authors' phase assignments. |
| 7 | `Mehl1937`, existing metastable cementite data and eutectoid estimates; keep separate from Wells's 1938 graphite study. |
| 8 | `Kelley1937`, Bureau of Mines Bulletin 407; a secondary reduction of Bramley–Lord here, distinct from Bulletin 476 (1949). |
| 9 | `BiscoeWarren1942`, X-ray context for distinguishing turbostratic carbon from graphite; the reagent identification cited by Gurry is a separate communication, not a measurement in that article. |
