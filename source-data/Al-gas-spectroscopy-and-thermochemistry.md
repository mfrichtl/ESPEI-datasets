# Neutral atomic Al: spectroscopy and evaluated gas thermochemistry

These records describe neutral monatomic `Al(g)` (`GAS`, `AL` on one unit
site), with an explicit `FCC_A1` (`AL:VA`, 1:1 sites) reference where
applicable. There is one mole of Al atoms per mole of gas formula. The
source scope is elemental Al; molecules, ions, and aqueous species do
not supply the neutral-atom endmember.

## Spectroscopic inputs

- The [NIST Handbook Al I table](https://physics.nist.gov/PhysRefData/Handbook/Tables/aluminumtable5.htm)
  prints 27 neutral energy rows plus a separate first ionization limit.
  One row combines the \(J=7/2\) and \(9/2\) components of `5g` at
  43875.749 cm⁻¹. The [transcription](AlI-NIST-Handbook.csv) preserves
  that shared printed row as two levels, giving **28** levels. Each
  matches the NIST ASD by wavenumber and \(J\). The Handbook gives no
  level-specific uncertainties.
- [NIST ASD v5.12](https://doi.org/10.18434/T4W30F) returned **192 rows**
  for Al I on 2026-12-12. The [transcription](AlI-NIST-ASD-v5.12.csv)
  preserves the export order, labels, \(J\), bracket markers, and reported
  uncertainties and references. The numerical fields, including the
  reference codes and printed precision, were cross-checked against
  the rendered results. The fixed-input JSON includes **114 bound
  levels** from 0 to 48182 cm⁻¹, with 11 bracketed estimates flagged
  in source order. The other 78 rows consist of five limits
  and 73 assignments above the first threshold of 48278.480(25) cm⁻¹;
  they remain in the source transcription only.
- Wavenumbers are per atom, measured from the ground \(J=1/2\) level.
  A partition sum uses \(2J+1\) for each level; coincident energies may
  be combined by adding weights, without deleting source rows. The
  two NIST lists are alternate scopes of the same evidence. Neither
  ASD's finite listing nor its bracketed levels establish completeness
  of the partition sum at arbitrary temperatures.
- The [Handbook reference notes](https://physics.nist.gov/PhysRefData/Handbook/Tables/aluminumtable7.htm)
  and ASD `L4714` trace the levels to
  [Martin–Zalubas (1979)](https://doi.org/10.1063/1.555608), Al I on
  printed pp. 820–824, as revised in the Handbook by
  [Kaufman–Martin (1991)](https://doi.org/10.1063/1.555895).
  The original compilation discusses the series-formula estimates
  and cites Eriksson–Isberg (1963) for much of the underlying spectroscopy.
  Its printed values are a separate edition: for example, its
  `3d` levels begin at 32435.435 cm⁻¹ instead of 32435.453 cm⁻¹.
  Neither compilation includes the more precise fine-structure
  value as its adopted second ground-term level.
- [Brown–Evenson (1999)](https://doi.org/10.1103/PhysRevA.60.956),
  abstract on rendered printed p. 956 (PDF p. 1), gives \(112.06495(6)\)
  cm⁻¹ for the \(^{27}\mathrm{Al}\) ground-term \(J=3/2\leftarrow1/2\)
  interval by far-infrared laser magnetic resonance. The reported
  frequency is 3359.6228(17) GHz. The custom JSON retains the measured
  wavenumber and its reported ±0.00006 cm⁻¹; it is a replacement
  option for ASD row 2 (112.061 cm⁻¹), not an additional level.
  The isotope identifies the measurement; hyperfine components are
  not separate electronic levels in this record.

None of these level inputs has a common thermodynamic temperature or
pressure. Their numerical \(T=0\) and \(P=101325\) Pa entries are loader
indices only. The files stay disabled because the stock ESPEI fit does
not use excitation wavenumbers.

## Evaluated 1-bar references

The [CODATA table](https://codata.info/resources/databases/key1.html)
attributes its values to Cox, Wagman and Medvedev (1989) and explicitly
uses 100000 Pa. The [two elemental rows](CODATA-Al.tsv) preserve the
printed `g` and `cr` entries. At 298.15 K the gas gives
\(\Delta_\mathrm fH^\circ=330.0\pm4.0\) kJ/mol relative to crystalline
Al at the same temperature, \(S^\circ=164.554\pm0.004\) J/(mol·K),
and \(H^\circ(298.15)-H^\circ(0)=6.919\pm0.001\) kJ/mol with a
same-gas zero. The crystalline row gives \(S^\circ=28.30\pm0.10\)
J/(mol·K) and \(H^\circ(298.15)-H^\circ(0)=4.540\pm0.020\) kJ/mol
with a same-FCC zero. Its formation zero is a convention kept in
the transcription only. The [NIST WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7429905&Mask=1)
repeats the CODATA gas enthalpy and entropy with the same uncertainties
(metadata there read 1984). These are duplicated values, not extra
records. No coverage factor is assigned to the published CODATA limits.

[JANAF Al-005](https://janaf.nist.gov/tables/Al-005.html) is the June
1983 evaluation at 1 bar, included in the fourth edition. All **66**
source rows from 0 to 6000 K were matched between the HTML and text
tables. The [transcription](JANAF-Al-005-gas.tsv) retains the original
units, 0 K entries, infinity markers, boiling annotation, and the
formation columns. The disabled JSON records separate the following:

| Quantity | Numerical rows | Reference or treatment |
|---|---:|---|
| \(C_p^\circ\), \(S^\circ\), and \(H^\circ(T)-H^\circ(298.15)\) | 66 each | Same gas; finite 0 K entries are archival only. |
| \(-[G^\circ(T)-H^\circ(298.15)]/T\) | 65 | Same gas; the divergent 0 K entry remains in the transcription. |
| \(\Delta_\mathrm f H^\circ\), \(\Delta_\mathrm f G^\circ\) | 32 each | Stable elemental reference at row temperature: FCC below 933.450 K, liquid above melting to the last formation row at 2700 K. |

At 298.15 K Al-005 gives \(329.699\) kJ/mol formation enthalpy and
\(164.553\) J/(mol·K) entropy. The WebBook gives 329.70 kJ/mol and
164.57 J/(mol·K) for Chase; the entropy does not round to the WebBook
value from the archived table. Use the identified direct table edition
for the JANAF series; do not add its WebBook summaries or Shomate
representation as separate evidence. Likewise, CODATA and JANAF are
alternative evaluations; independence of their underlying inputs is
unestablished. No uncertainties are given per JANAF row.

The [two JANAF Al-001 rows](JANAF-Al-001-boiling.tsv) at 2790.812 K
use a common `Al1(ref)` enthalpy zero at 298.15 K.
[Al-001](https://janaf.nist.gov/tables/Al-001.html) states liquid–gas
coexistence at fugacity 1 bar, so \(G^\circ_\mathrm{gas}-
G^\circ_\mathrm{liq}=0\), and gives
\(\Delta_\mathrm{vap}H^\circ=381.667-87.665=294.002\) kJ/mol.
The Al-005 gas enthalpy instead uses the 298.15 K gas as zero:
its 51.968 kJ/mol relative to gas plus 329.699 kJ/mol of atomization
equals the Al-001 gas value. The Al-005 formation cells at boiling
are an annotation, and the formation zeros above boiling are
self-reference conventions, not fit points. The custom coexistence
records are one evaluated comparison, not a measured transition or
two independent observations.

Thermochemical JSON uses SI: multiply kJ/mol by 1000; the entropy and
heat-capacity columns already use J/(mol·K). No pressure conversion
was applied. The five existing [Wagman row-2 records](Wagman1968.md#neutral-monatomic-aluminum)
remain historical comparisons on their own nominal pressure convention.
No existing record or fit selection was changed.

## Source snapshots and replay

| Inspected snapshot | SHA-256 |
|---|---|
| [NIST Handbook Al I rendered table](https://physics.nist.gov/PhysRefData/Handbook/Tables/aluminumtable5.htm) | `67a6ea371cd0f43bdc6a9bddab799fc2a9d21b30c4d04b080409609a0ac163fe` |
| [NIST ASD Al I CSV query](https://physics.nist.gov/cgi-bin/ASD/energy1.pl?spectrum=Al+I&units=0&format=2&output=0&page_size=15&multiplet_ordered=0&conf_out=on&term_out=on&level_out=on&j_out=on&unc_out=1&biblio=on) | `9d876cfd8457e29b57849a808a61eb83f92e0c65711bcc8da02120b563b0f980` |
| [NIST ASD Al I rendered query](https://physics.nist.gov/cgi-bin/ASD/energy1.pl?spectrum=Al+I&units=0&format=0&output=0&page_size=300&multiplet_ordered=0&conf_out=on&term_out=on&level_out=on&j_out=on&unc_out=1&biblio=on) | `77ac684cc66f7c398862bdaa4bde2d588ec8989fb0bd24d17ee0b1b9fd9d8971` |
| [Martin–Zalubas PDF](https://srd.nist.gov/jpcrdreprint/1.555608.pdf) | `e8e1fc8ba6f49e9ed69474b486e31e03f72e89db1d80009eb9cc0d78bc73ee7e` |
| [Brown–Evenson PDF](https://tf.nist.gov/general/pdf/1352.pdf) | `69c347817d308a2ba0b2bbc48c2cb7863269a09c343d0a5486d4ea4969ae3074` |
| [CODATA rendered table](https://codata.info/resources/databases/key1.html) | `88049de2c7700bf44d233dacee019ac70c9b46ad280596270ebb3d5d0235d460` |
| [WebBook rendered summary](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7429905&Mask=1) | `dac5d1897891051aae1c4e498ac9f6c0f04e2a25f279bf8f93cfcf88949e518d` |
| [JANAF Al-005 rendered table](https://janaf.nist.gov/tables/Al-005.html) | `03f10ef6d3c065033aafc4e1f62f9d440e786bcbb67108c66a6e4db66bd3c754` |
| [JANAF Al-005 text table](https://janaf.nist.gov/tables/Al-005.txt) | `666ec06681fe525b68eab0c2f297bd1be28144bd3bb7ab27cc48fc67dc76e5e7` |
| [JANAF Al-001 rendered table](https://janaf.nist.gov/tables/Al-001.html) | `b363e922cad190fe9293a602e0dcb698b3859cf57a66f9c44cf6f8c3d5a57ce6` |
| [JANAF Al-001 text table](https://janaf.nist.gov/tables/Al-001.txt) | `ce4bb740c061a75998b3b4262bbdabf76c010360a7eeb73188476005878a1e58` |

From the `ESPEI-datasets` root, run
`python source-data/generate_al_gas_sources.py --check datasets`.
All **16** new records are disabled: the three spectral records
are fixed-input alternatives, the evaluated thermochemistry is for
explicit comparison or reference anchoring, and the two custom
coexistence outputs are outside stock ESPEI fitting. See the
[Al source checklist](future-sources/Al.md#neutral-atomic-gas-and-vapor)
for remaining primary and evaluated sources.
