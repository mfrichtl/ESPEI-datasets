# Meschel and Kleppa (1997): formation enthalpies of transition-metal carbides

[The original paper](https://doi.org/10.1016/S0925-8388(97)00023-6),
Table 2 (printed p. 230, PDF page 4), reports nine new carbide formation
enthalpies. The `Meschel1997` JSON records preserve the reaction means,
standard deviations, and replicate counts as source metadata. They store
one `HM_FORM` value per phase, not one value per replicate.

| Compound | Table 2 ΔfH° ± reported SD (kJ/mol atoms) | Record configuration |
| --- | ---: | --- |
| TiC | −92.9 ± 8.9 | `MESCHEL1997_TIC` |
| V₄C₃ | −40.3 ± 1.2 | `MESCHEL1997_V4C3` |
| Cr₇C₃ | −14.1 ± 0.8 | `MESCHEL1997_CR7C3` |
| Mn₅C₂ | −8.9 ± 1.5 | `MESCHEL1997_MN5C2` |
| Mn₇C₃ | −9.1 ± 1.3 | `MESCHEL1997_MN7C3` |
| Fe₃C | +4.7 ± 1.1 | `CEMENTITE_D011`, `FE:C` (3:1) |
| Co₂C | +2.8 ± 1.3 (indicative) | `MESCHEL1997_CO2C` |
| Co₃C | +2.4 ± 1.1 (indicative) | `MESCHEL1997_CO3C` |
| Ni₃C | +1.2 ± 1.3 | `MESCHEL1997_NI3C` |

## Reference states and units

The formation reaction uses the solid metal, crystalline graphite, and
the carbide at **298 K**, as written in Eqs. 1–7. The calorimeter was at
1473 ± 2 K in protective argon. The paper does not specify the pressure;
the records use nominal 101325 Pa with no pressure correction.

For the eight direct-synthesis results, \(\Delta_\mathrm f H^\circ =
\Delta H_{(1)}-\Delta H_{(2)}\): subtract the heat content of the
carbide pellet from the heat effect of reaching the same hot state
starting from the elements. TiC uses solute–solvent drop calorimetry:
\(\Delta_\mathrm f H^\circ=\Delta H_{(5)}-\Delta H_{(4)}\), with the
same dissolved final state for the elements and carbide. Table 2 and
the abstract explicitly give **kJ/mol atoms**, including TiC; although
the text after Eq. 7 refers to a mole of TiC in describing the reaction,
the Table 2 numbers are not divided by two. The only conversion of the
tabulated values is \(1\ \mathrm{kJ}=1000\ \mathrm{J}\). The published
formation standard deviations include small calibration contributions;
they are not complete sample-bias bounds or ESPEI weights.

## Use and limitations

- Only Fe₃C matches an existing dataset configuration. The other eight
  records were **extracted prior to phase implementation**: each stores
  one formula species on a single sublattice with site ratio one.
  The formula-species name in `components` is a placeholder, not an
  elemental component list or a multicomponent CALPHAD model. Use the
  elemental stoichiometry and the declared per-atom basis when mapping
  to an implemented phase. No crystal structure is inferred by the
  placeholder.
- Fe₃C and Ni₃C showed about 5% free carbon in XRD; the authors regard
  their formation enthalpies as probably low. Fe₃C matched a
  high-temperature disordered reference pattern. Its conventional
  `CEMENTITE_D011` mapping does not remove those caveats or correct the
  sample composition.
- Co₂C and Co₃C are **indicative only**; the cobalt carbide specimens
  showed 10–15% free carbon, suggesting partial decomposition on
  cooling. Co₃C uses the ±1.1 printed in Tables 2 and 3, not the ±1.4
  in the abstract; both are documented without inferring a correction.
- Cr₇C₃ and V₄C₃ table values already incorporate the silver binder
  heat-content correction. The manganese records retain the reported
  sample impurities. No additional composition correction was made.
- All records are excluded from default fitting. The eight placeholder
  records need phase mapping; the Fe₃C record can be selected explicitly
  for enthalpy calibration review, with its bias caveat. It provides no
  entropy or Gibbs-energy anchor.
- Table 3 repeats the authors' results and compares them with earlier
  literature and semi-empirical predictions. Those columns, the plotted
  comparisons, and the earlier Sc₂C result cited in Fig. 1 were not
  imported as new measurements from this paper.
