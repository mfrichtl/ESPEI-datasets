# Wagman et al. (1968): reviewed thermochemical table transcription

Source: [NBS Technical Note 270-3](https://doi.org/10.6028/nbs.tn.270-3),
[NIST PDF](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf).
PDF SHA-256: `2aac3298814cb8c904bd3c3fc6ee007898b07f5ae256d6bb83ee7a89177cbce8`.

## Coverage

`Wagman1968-tables-reviewed.csv` covers printed pp. 11–23, 42, 56–60,
106 (rows 4–19), 171, 207, 233, 248, and Appendix Table B (p. 263).
The first three rows of p. 106 were imported separately in
`Wagman1968-carbon-table-23-1.csv` and are not duplicated here. **This is
not a full-volume transcription.** Pages outside this list have not been
imported. Table A is a unit conversion table, not substance data.

Row numbers count the printed data rows on each page, not heading or
description continuation lines. Formula notation is flattened (`^` indicates
charge; e.g. `O2^+`; brackets indicate an isotope; e.g. `[2H]`). Continuation
rows repeat the substance formula but do not fill in an unprinted state or
formula weight. No later-edition values are substituted. Obvious-looking
source anomalies are preserved with notes, not corrected by inference.

## ESPEI files

Run `python source-data/generate_wagman1968.py .` from the repository root to
create or verify the files, or add `--check` to verify without writing.
The placeholder files are under
`datasets/<system size>/<element system>/non-equilibrium-thermochemical/Wagman1968/`.
They use a source-specific phase per row and a single unit site occupied by
the whole formula as a pseudo-component. Polymorphs, isotopes, ions, and
different solvents and concentrations remain distinct.
The system directory reflects the formula, not any separately listed solvent.

All files in this import are disabled. The existing Wagman diamond formation
enthalpy at 298.15 K retains its separate active status. The new files use
101325 Pa as a nominal dataset condition; that is not a pressure dependence
or an explicit model of a gas, solvent, or solution.

The basis is per mole of the tabulated formula, not per mole of atoms. The
conversion is 4184 J/kcal or 4.184 J/cal. `HM_FORM` and `GM_FORM` use the
source’s formation references; `DH` is the reported 298.15 K minus 0 K
thermal increment. Blank cells yield no records. The symbolic liquid-HF
entropy on p. 22 is retained in the CSV but not exported as a number.

## Crystalline aluminum

Table 29(1), printed p. 207 (PDF p. 213), row 1 identifies elemental
`Al` in state `c`. This is stable FCC Al at ambient pressure over the
tabulated 0–298.15 K interval; see the solid-Al phase discussion in
[Bigdeli et al. (2019)](https://doi.org/10.1016/j.calphad.2019.02.008).
The five records map to `FCC_A1`, `AL:VA` on 1:1 sites, with one
mole of Al atoms per mole of the tabulated formula. They are filed by
property (`CPM`, `DH`, `GM_FORM`, `HM_FORM`, `SM`) under
[Al's `FCC_A1` directory](../datasets/1-unary/Al/non-equilibrium-thermochemical/FCC_A1/).
The printed `c` is retained in the source metadata and does not establish
a single-crystal specimen. Gas and aqueous rows retain their own identifiers.

All five remain disabled. The 298.15 K \(C_p\) and entropy are evaluated
comparisons. The `DH` value is \(H^\circ(298.15\,\mathrm K)-H^\circ(0\,\mathrm K)\),
with an explicit 0 K FCC reference; the formation zeros express the
elemental reference convention.

The [Giauque–Meads crosswalk](GiauqueMeads1941-low-temperature-calorimetry.md#citation-and-overlap-audit)
confirms that NBS Report 6484 used the 1941 single-crystal measurements
and Kok–Keesom in its Al evaluation. Neither the 1941 table on its
298.1 K scale nor the 1959 evaluation reproduces all three Wagman
room-temperature values. The exact reduction for row 1 remains unresolved.

## Neutral monatomic aluminum

Table 29(1), row 2 (`Al`, `g`), is neutral monatomic gas, separate from
the immediately following Al ion rows and row 15 Al₂. The five disabled
[`P207R02` records](../datasets/1-unary/Al/non-equilibrium-thermochemical/Wagman1968/)
remain on `WAGMAN_GAS_P207R02`; one mole of formula is one mole of Al
atoms. `DH` references the same gas at 0 K, while `HM_FORM` and
`GM_FORM` reference crystalline Al at the tabulated temperature.
Wagman's ideal gas at unit fugacity and the nominal 101325 Pa indexing
condition should be kept explicit when comparing against 1-bar values.
See the [neutral gas source audit](Al-gas-spectroscopy-and-thermochemistry.md)
for the separate CODATA, JANAF, and spectroscopic records.
