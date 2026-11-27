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
The files are under `datasets/<system size>/<element system>/non-equilibrium-thermochemical/Wagman1968/`.
They use a source-specific phase per row and a single unit site occupied by
the whole formula as a pseudo-component. No matching configuration from
existing datasets was identified for these newly imported rows. The site and
phase identifiers are placeholders, not assessed CALPHAD models. Polymorphs,
isotopes, ions, and different solvents and concentrations remain distinct.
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
