# Materials Project assessment intake

Check every assessed system, its lower-order edges and elemental references.
Use the [API](https://api.materialsproject.org/docs) and review the [terms](https://next-gen.materialsproject.org/about/terms)
and [access restrictions](https://docs.materialsproject.org/materials-project-data-lakehouse/access-controlled-data)
before archiving. Credit [Materials Project, Jain et al.](https://doi.org/10.1063/1.4812323);
these are selected fields reorganized as disabled JSON with added phase labels,
reference links and hashes. Retain source attribution and license metadata.
See also [mixing](https://doi.org/10.1038/s41524-022-00881-w),
[elasticity](https://doi.org/10.1038/sdata.2015.9) and
[DFPT phonons](https://doi.org/10.1038/sdata.2018.65).

## Repeatable workflow

From the repository root with Python 3.10+, requests, and PyArrow with S3
support for spectra, use fresh destinations outside the loader tree:

```sh
python source-data/materials_project.py --key-file .mp_api_key \
  --systems Al C Fe Al-Fe --output "$TMPDIR/mp-discovery.json"
python source-data/materials_project.py --key-file .mp_api_key \
  --plan source-data/MaterialsProject-2026.09.28-plan.json --output "$TMPDIR/mp-review"
```

1. Search exact, alphabetically ordered systems (including unaries). Reuse
   existing records. Document absent phases and inaccessible properties.
   The importer stops on large responses (1,000 rows), unknown licenses,
   missing references or incomplete links; resolve those before proceeding.
2. Copy the [plan](MaterialsProject-2026.09.28-plan.json) for a new scope.
   Pin the heartbeat release and public `materialsproject-parsed` Delta
   checkpoints (`_delta_log/_last_checkpoint` under `core/electronic-structure/total-dos`
   and `phonon/electronic-structure/dos`). Review changes since each checkpoint.
   Map API IDs to `[formula_pretty, space group number, summary site count,
   phase]` after checking cell, occupied sites, order and composition. Include
   the actual scheme-specific elemental zeros. `MP_<number>` is a source-only
   label, never a new CEF phase. [Numeric aliases](https://docs.materialsproject.org/data-production/identifiers)
   are used in filenames. Do not infer a CEF configuration from the formula.
3. Review staged records and warnings before copying new files. Compare the
   manifest's `files` hashes against exact bytes. Plan, snapshot and DOS row
   hashes use SHA-256 on UTF-8 Python `json.dumps(sort_keys=True,
   ensure_ascii=False, allow_nan=False)` with default separators. API data
   can change; keep earlier snapshots. Give separate inventories distinct
   names if adding another scope in the same release. Check the bibliography,
   load with and without disabled records and run `espei --check-datasets datasets`.
4. Cite exact JSON paths, hashes, task IDs and chosen schemes in reviews.
   Check [MPContribs](https://contribs.materialsproject.org/) separately;
   resolve compilations to primary sources and audit reused data.

## Release 2026.09.28

[Inventory and checksums](MaterialsProject-2026.09.28-inventory.json):
14/14 binary materials and 11 selected unary materials from 10 Al, 64 C
and 10 Fe candidates. Selection covers solid endmembers, competing close-packed
structures, actual energy zeros and the carbon EOS example. No liquid or gas
mapping. The 25 records hold 65 scheme entries from **40 energy tasks**,
62 linked tasks overall, 18 electronic DOS, six phonon DOS, 16 elasticity
documents and three EOS series. Source `snapshot` includes database references
and task provenance; cited precursor structures are not independent measurements.

`MP_FORMATION_ENERGY_DFT` values index `scheme_order` at repeated bulk
fractions. T=0 denotes static electronic energy, P=-1 is an unreported-pressure
placeholder. No experimental uncertainty, ZPE or thermal correction is implied.
For each entry the importer checks the task cell energy against `entries.energy`,
then divides by the entry atom count before and after adding `correction`.
Subtracting the atomic-fraction-weighted corrected unary energies reproduces
the reported formation energy (absolute tolerance 1e-7 eV/atom). Use each
scheme's own `reference_ids`. Mixed GGA(+U)/r²SCAN rows reuse tasks; hulls
depend on available structures and corrections. Do not fit these as H, G,
phase boundaries or independent replicates. A future static comparison needs
matched magnetic states, reference phases, configuration, energy conventions
and per-atom basis. No ESPEI likelihood is assigned.

### Al–Fe

Summary symmetry checked with spglib (0.1 Å, 5°). ε mp-1193259
(`CU5ZN8_D82`) has Al on the conventional 24g orbit, consistent with one
ordered realization only. MP cites Vogel and Stein; it cannot independently
confirm their occupancies. θ mp-1202900 (`AL13FE4_MC102`) has 51 sites
in its primitive cell. GGA and r²SCAN total moments differ (0.004732 and
3.2949892 μB/cell); the summary FiM tag is not a phase-wide assignment.
Neither calculation establishes a defect energy. Cross-check against
[Mihalkovič–Widom](MihalkovicWidom2012-Al-Fe.md) and Fang by configuration.

Al₁₂Fe₇ mp-1214901 cites Chumak and matches the FF composition, not proof
of site identity. No exact ζ-Al₂Fe, η-Al₅Fe₂ or binary phonons. AlFe₂ is
Fe-rich. B2 mp-2658 and D0₃ mp-2018 have the expected ordered orbits;
other AlFe and AlFe₃ entries are separate competitors. Al₆Fe mp-570001
is Cmcm; resolve the Cmc2₁ discrepancy before mapping. Al₉Fe₂ and cubic
AlFe₂ use existing archival labels. Seven elasticity documents include
failed mp-31184 (18 of 24 strain–stress states), explaining six summary flags.
No θ electronic DOS. The [AlFe-cryst compilation](https://contribs.materialsproject.org/contributions/63f9608dfcf0858e45e15e08)
points to Rzyman; verify molar basis and ordering there. No additional
measurement counted. No matching binary entry in contributed `phonondb`.

### Unary checks

| Element | Selected materials (numeric MP IDs) | Interpretation |
|---|---|---|
| Fe | BCC 13, FCC 150, HCP 136 | BCC FM zero; one GGA atom vs two r²SCAN atoms. FCC elasticity failed. HCP has phonons; check unusually large 0.098 vs 0.660 eV/atom GGA/r²SCAN separation from BCC before use. |
| Al | FCC 134, BCC 998860, HCP 2647008 | FCC zero. FCC and BCC elastic fits failed. HCP has phonons but no standalone r²SCAN entry. |
| C | graphite 48, diamond 66, 2516584, 3347313, 568286 | GGA zero 2516584; r²SCAN and mixed zero 3347313. Graphite lies 8.368 and 3.122 meV/atom above the respective zeros. Subtract graphite within each method for graphite-relative comparisons. 568286 is an EOS case, not graphite. |

Use OUTCAR site moments with the matching task structure: the BCC Fe and
568286 summary magnetism arrays are shorter than their cells. `Unknown`
is not proof of nonmagnetism. Graphite and diamond elasticity carry warnings
(small shear and large Young's modulus respectively). Retain failed tensors
for diagnosis only. EOS for 13, 134 and 568286 has 21 points each; the
legacy `B0` scale resembles eV/Å³ despite the current schema's GPa label.
Verify normalization (especially 16-site carbon) and refit E(V) independently
before using moduli. No thermal expansion follows directly from static volumes.

Keep DOS cell sizes and spin channels as supplied. Phonons cover HCP Al,
HCP Fe, graphite, 2516584 and diamond (DFPT and pheasy). Retain signed
frequency grids; a negative grid edge alone does not establish instability.
Graphite's integral is about 12.46 rather than 12 modes per four-site cell.
Check dispersion, broadening and normalization before deriving thermal
properties. These are not measured Cp or Einstein temperatures.
