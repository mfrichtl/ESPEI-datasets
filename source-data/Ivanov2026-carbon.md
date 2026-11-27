# Ivanov, Kondratyev and Rakhel (2026) — graphite and liquid carbon

[Physical Review B **113**, 014117](https://doi.org/10.1103/d8sv-tnt5).
Source PDF SHA-256: `87b352589af8a541dd6d284028948c781b2a6687c22d1cbcbcde5e29838612cf`.
The experiments used highly oriented pyrolytic graphite. All molar quantities
refer to one mole of C (12.011 g). Pressure increased during melting.

- **Coexistence:** Sec. IV, after Eq. (6), reports a measured starting point
  of approximately 0.2 GPa, 6.0 kK. This is the single unary ZPF record.
  The reported melting-temperature uncertainty is ±0.3 kK. The rise to
  about 6.2 kK at 2.5 GPa is obtained by integrating the Clapeyron relation
  using fits to the volume and enthalpy data. The maximum near 4–5 GPa is
  extrapolated. Neither is an independent coexistence observation.
- **Heat capacities:** Sec. VI, pp. 9–10, gives graphite heat capacity
  2.3 ± 0.2 J/(g K) over 4000–6000 K; it does not specify the derivative
  and estimates `Cp/Cv − 1 ≤ 0.02`. `CM` is a local comparison label, not
  `CPM`. For liquid the authors explicitly give **Cv**, 2.9 ± 0.3 J/(g K)
  near the melting curve. Neither result has a point pressure. The JSON
  uses the midpoint of the study's melting-pressure range for indexing
  only; this range is not a measured pressure interval for the graphite
  heating path. Temperatures of 5000 K and 6100 K are likewise representative.
- **Volumes and heat contents:** the [digitization CSV](Ivanov2026-markers.csv)
  lists resolvable centers of the authors' filled markers in Figs. 6–7.
  Coordinates are pixels from the top left of the embedded figure images
  extracted with `pdfimages` (925 × 762 and 925 × 768). In Fig. 6, x = 123,
  892 at 0, 5 GPa and y = 393, 15 at V/V0 = 1, 2. In Fig. 7, x = 108, 916
  at 0, 4 GPa and y = 572, 15 at 10, 40 kJ/g. Approximate pressures are
  rounded to 0.01 GPa, volume ratios to 0.01 and heat contents to 0.1 kJ/g.
  Partial glyphs in overlapping clusters have larger reading uncertainty;
  completely hidden repeats cannot be recovered. No points were reconstructed
  from fits or paired by their proximity in different panels.
  Convert V/V0 to m³/mol with the authors' V0 = 0.4425 cm³/g; multiply kJ/g
  by 12011 for J/mol. Both heat contents are referenced to **starting graphite
  at normal conditions** (Sec. IV); no exact temperature is given. They are
  neither formation enthalpies nor a pair of same-pressure fusion endpoints.
  Each marker has its own plotted pressure but no individual temperature;
  6100 K indexes the reported melting band, not a measured isotherm.
  Sec. V estimates errors better than 5% in enthalpy, no worse than 6% in
  pressure, at most 4% in relative volume and 5–7% in temperature. These
  estimates are distinct from digitization error.

Records with representative conditions are disabled by default. Original
run data are available from the authors on request (p. 12). Heating traces
without matched pressure coordinates, literature comparisons, resistivity,
directional sound speeds and simulated phases are not additional equilibrium
thermochemical targets. Neither diamond nor gas was measured.
