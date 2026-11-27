# Korobenko et al. (1999): graphite and liquid carbon

[Graphite Melting and Properties of Liquid Carbon](https://doi.org/10.1023/A:1022679509593),
*International Journal of Thermophysics* **20**, 1247–1256. The supplied
10-page PDF starts at printed p. 1247 (SHA-256:
`a601585dd09da3ab3bc7d86f066040513fa3da97cadea4fdd686a65a9f6e5777`).

## Imported results

The [six ESPEI files](../datasets/1-unary/C/non-equilibrium-thermochemical/)
preserve results from the authors' own experiments. The unary phase
configurations are `GRAPHITE_A9` and `LIQUID`, both with one carbon site of
ratio 1. Mass-specific quantities were converted using 12.011 g/mol C;
enthalpies were also multiplied by 1000 J/kJ. Decimal places in the stored
conversions do not indicate additional precision.

| Experiment and source | Quantity | Reported temperature or interval (K) | Original value | Stored molar value |
| --- | --- | ---: | ---: | ---: |
| Confined graphite strip, p. 1249, Fig. 1 | Graphite \(C_p\) | 4200–5200 | 3.2 J/(g K) | 38.4352 J/(mol C K) |
| Confined strip, p. 1249, Fig. 1 | Liquid \(C_p\) | 7000–8500 | 4 J/(g K) | 48.044 J/(mol C K) |
| Two strip runs, pp. 1251–1253, 1255, Fig. 4 | Liquid \(C_p\) | 8500–11000 | 3.7 J/(g K), see below | 44.4407 J/(mol C K) |
| Six-strip summary, p. 1249 | Solid heat content from room-temperature graphite | 5500 (representative) | 12 ± 1 kJ/g | 144132 ± 12011 J/mol C |
| Six-strip summary, p. 1249 | Liquid heat content from room-temperature graphite | 5500 (representative) | 23 ± 1 kJ/g | 276253 ± 12011 J/mol C |
| Six-strip summary, p. 1249 | Graphite → liquid heat of melting | 5500 (representative) | 11 ± 1 kJ/g | 132121 ± 12011 J/mol C |
| Cylindrical specimen in a sapphire tube, pp. 1253–1254, Fig. 5 | Graphite → liquid heat of melting | 5000 (onset) | 11 kJ/g | 132121 J/mol C |

The 8500–11000 K paragraph on p. 1252 prints **3.7 kJ/(g K)**. The
conclusion on p. 1255 gives **3.7 to 4 J/(g K)**, and Fig. 4 shows an energy
increase of order 10 kJ/g across that 2500 K interval, not thousands of
kJ/g. The import uses 3.7 **J**/(g K) and retains the printed discrepancy
here. The authors estimate about 10% temperature measurement error for
the Fig. 4 experiment; this is not a stated \(C_p\) uncertainty.

Each \(C_p\) interval is stored once with its true bounds in
`temperature_intervals_K`. The ESPEI `T` is the interval midpoint for
indexing, not a reported point. For model comparison, average the model
\(C_p\) over those bounds rather than treating the midpoint as an
independent measurement.

The heat contents are interpreted as energy imparted from the starting
graphite at room temperature, following the experimental discussion on
p. 1249. The exact starting temperature is not stated. The graphite and
liquid heat contents use `DH-GRAPHITE_A9_ROOM-GRAPHITE_A9` and
`DH-GRAPHITE_A9_ROOM-LIQUID`, respectively, so they are not interpreted as
generic `DH` with an assigned reference temperature or as absolute `HM`.
The 5500 K value is the representative
melting temperature from Fig. 1; the authors do not give a six-strip mean
temperature or separate solid/liquid endpoint temperatures. The strip heat
of melting is not independent of the two heat contents. The capillary
result is kept separately and its 5000 K denotes onset, not an isothermal
melting plateau. Neither temperature constrains ambient-pressure coexistence.

All six files are **enabled** at an assumed `P = 101325` Pa. The authors
do not specify a sample pressure for these imported results, and the
confinement means ambient pressure cannot be established. The “several
kilobars” statement applies to the separate liquid \(C_v\) estimate after
melting, not to the reported capillary melting onset. No pressure correction
was applied. The `DH-*` outputs are comparison labels, not automatic ESPEI
fit targets. The earlier JANAF graphite proxy is unchanged.

## Related evidence retained here only

- Fig. 1's representative strip has an oblique plateau at 12.5–23.5 kJ/g
  (p. 1249); these are not additional independent observations of the
  six-strip means. The 9.14 kJ/g at 4500 K is a pyrometer calibration from
  ref. 9, not an independent experiment. The conclusion also summarizes
  the solid heat content as 11–12 kJ/g.
- Fig. 4 describes about 10,000 K at 40 kJ/g for the two strips, with an
  inter-run temperature difference of about 3% there. This is part of the
  same evidence as the high-temperature liquid \(C_p\).
- The capillary experiment reports onset at 10.5–11 kJ/g and completion at
  21.5–22 kJ/g (p. 1253); there is no numerical completion temperature
  stated in the text. The same setup gives preliminary liquid
  \(C_v = 3\) J/(g K) (36.033 J/(mol C K)) at “several kilobars” up to
  approximately 8000 K (pp. 1253–1254). No exact pressure or point
  temperature is given. It is not \(C_p\) and is not imported as `CPM`.
- The curves were not digitized into extra target rows: Fig. 3 includes
  fitted traces and a literature curve, and Fig. 6 is uncalibrated
  radiance rather than temperature. The literature comparison values and
  resistivity measurements are not part of this thermochemical import.
