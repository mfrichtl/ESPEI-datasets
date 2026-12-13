# Aluminum freezing point and atomic mass

- [BIPM, *Guide to the Realization of the ITS-90*, Introduction (updated
  1 January 2018)](https://www.bipm.org/documents/20126/41773843/Guide_ITS-90_1_Introduction_2018.pdf/1cbdf00e-441e-e154-536b-62e96ef7f4c7).
  Checked the Al `fp` row on rendered printed/PDF p. 11 (Table 1)
  and footnote 2 on rendered p. 12. The ITS-90 freezing-point assignment is
  933.473 K (660.323 °C), for pure solid–liquid equilibrium at 101325 Pa.
  The estimated difference between thermodynamic temperature and ITS-90
  in the table is retained as metadata; it is not applied as a correction.
  The realization uncertainties refer to practical realization of the
  scale, not calorimetry. This does not replace the reported Schmidt
  fusion temperature or supply a second independent Leitner melting point:
  Leitner used the fixed point to calibrate the pyrometer. See the
  [freezing-point record](../datasets/1-unary/Al/evaluated/AL-FREEZING_T-FCC_A1-LIQUID-BIPM-ITS90.json).
  This assessment uses only the Al entry; other entries are temperature-scale
  definitions outside its elemental scope.
- [CIAAW, *Aluminium*](https://ciaaw.org/aluminium.htm). The original
  isotope table gives `26.981 5384(3)` Da for neutral \(^{27}\mathrm{Al}\),
  amount fraction 1. The official standard atomic weight was revised in
  2017 and has the same numerical value for monoisotopic Al. Keep the mass
  in Da per atom in the [atomic-mass record](../datasets/1-unary/Al/evaluated/AL-ATOMIC_MASS-GAS-CIAAW-Al27.json);
  the gas model converts to kg per atom. This does not rescale archived
  calorimetry converted using the authors' molar masses.

Both records are disabled for stock ESPEI. They are inputs to explicit
reference calibration, with no new heat-capacity observations.
