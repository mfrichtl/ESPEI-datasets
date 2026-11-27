# Dresselhaus and Steinbeck (1988) — liquid carbon

[Liquid Carbon](https://doi.org/10.7209/tanso.1988.44), *TANSO* **1988** (132),
44–56. Source PDF SHA-256:
`7307301191fcfa6cff9c8a4f5281ac7ddd40c4f1e0b04a9204f0a1a2d803abe9`.

## Disabled model comparisons

| Phase and quantity | Published value | Stored value |
| --- | ---: | ---: |
| Liquid `CPM`, Table 1 (p. 50) and Eq. (2) (p. 53) | 26 J/(mol K) | 26 J/(mol C K) |
| Graphite `VM`, density on p. 53 | 1.97 g/cm³ | 6.097 × 10⁻⁶ m³/mol C |
| Liquid `VM`, density on p. 53 | 1.54 g/cm³ | 7.799 × 10⁻⁶ m³/mol C |

All three entries are evaluated at the paper's modeled melting temperature,
4450 K. No numerical pressure is assigned to these results in the paper.
Page 52 suggests pressures comparable to the carbon triple-point pressure
in the transient laser runs. The JSON field `P = 101325` Pa is a nominal
storage condition only, not an inferred sample pressure or a pressure
correction. The results are not measured atmospheric-pressure properties.

The authors label the free-electron model estimate **Cp**, not Cv. The
model adds a small electronic contribution to `3R`. Only the published
value is imported, not a synthetic temperature series. The 28 J/(mol K)
value mentioned on p. 53 is a literature comparison for hot graphite,
not a new observation. The liquid Cp estimate is distinct from both the
JANAF graphite proxy and Korobenko's confined-run liquid Cp estimates.

The published densities, attributed to [Steinbeck's 1987 thesis][thesis],
were converted by dividing 12.011 g/mol C by each density and converting
cm³ to m³. Table 1 separately lists 1.6 g/cm³ for the liquid; it is not
counted as another observation. The body-text density pair gives a volume
change of about 0.14 cm³/g, consistent with the quoted Clapeyron estimate.
The volume change is not imported as independent evidence.

## Not imported

- The 4450 K melting and 4700 K vaporization estimates come from the
  transient laser-heating analysis, not measured equilibrium points. No ZPF
  records were created.
- The 105 kJ/mol fusion enthalpy is cited from [Bundy (1963)][bundy]. The
  printed fusion entropy, 2.63 J/(mol K), is not consistent with 105 kJ/mol
  at 4450 K (23.6 J/(mol K) if evaluated at the same equilibrium transition).
  Neither value was imported or silently corrected. The 106 kJ/mol on p. 45
  estimates sensible heating of graphite from room temperature, not a liquid
  heat content or heat of formation.
- The modeled liquid compressibility in Table 1, 6.4 × 10⁻¹² Pa⁻¹, is
  retained here without assigning a state point. Transport and optical
  properties are outside this thermochemical import.

[thesis]: https://hdl.handle.net/1721.1/14646
[bundy]: https://doi.org/10.1063/1.1733715
