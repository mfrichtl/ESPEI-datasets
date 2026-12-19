# Paper-to-dataset workflow

Use this checklist when reviewing a supplied paper or verifying an existing
record. New, eligible records are enabled by default. Source ingestion is
not authorization to fit, recalibrate, export, install, change the flags of
existing records, or revise an approved assessment's input selection.

## Verify the source

- While ingesting a source, look for usable data in other chemical systems
  it covers. Extract and validate those datasets under their own systems in
  the same ingestion workflow; do not stop at listing leads just because
  the data are outside the current assessment. Apply the same provenance,
  overlap, and eligibility checks to each system. Track evidence that cannot
  yet be verified or extracted in the affected system's checklist, with the
  specific blocker.
- Inventory all reported material properties during ingestion, including
  elastic tensors and moduli, volume, thermal expansion, and other measured
  or calculated properties that future models may use. Archive verifiable
  numerical evidence as validated datasets even when the current assessment
  cannot use it. Keep measured, calculated, and derived results distinct;
  archive unsupported or comparison-only records with `disabled: true`.
  Prefer tables or supplementary numbers and use reproducible digitization
  for distinct plotted evidence. Link replots and dependent reductions
  without counting them as independent observations. If you are unsure what
  a new property represents, whether to include it, or how to record its
  units, basis, or state, ask the user for input. Continue ingesting the
  properties you can verify.
- Confirm the edition and citation against the paper and publisher metadata.
  Inspect the rendered pages, captions, axes, legends, table headings, and
  footnotes; OCR is a locator, not evidence. Prefer primary tables to plots
  of the same data. If the source is inaccessible or ambiguous, leave the
  assignment unresolved and request the relevant pages if needed.
- Search existing JSON and `references.bib` before adding records. Reuse exact
  matches; check duplicates, inconsistent labels, wrong columns, and prior
  unit conversions against the primary source before changing legacy values.
- Record DOI or stable URL, printed and PDF page numbers, table/figure/row
  locator, and SHA-256 of the inspected snapshot where available. Put raw
  transcriptions and source notes in `source-data/`, not the data loader
  folder. Do not commit supplied PDFs, private paths, or temporary renders.
- Audit the cited bibliography when processing a paper. Reuse existing keys,
  add verified missing entries, and map reference numbers to keys in the
  notes when helpful. Identify unresolved, malformed, and likely duplicate
  citations without inventing metadata or treating citation lookup as data
  verification. Every explicit JSON `bibtex` key must resolve uniquely.

## Track follow-up sources by system

- For **every future assessment**, including unary systems, check [Materials Project](source-data/MaterialsProject.md) at intake and handoff for the system, lower-order edges and unary references. Reuse verified release snapshots; use the discovery and reviewed plan workflow for gaps. Record missing phases, failed properties, task IDs, corrections and reference choices. Verify structural mappings and magnetic states; keep mixed-scheme duplicates and unsupported properties out of objectives. Read the ignored key locally; never log or stage it.

- At system intake and handoff, check the [COST 507 Volume 2 index](source-data/COST507-1998.md)
  for the system, its lower-order edges and unary references. Follow the
  printed locator and system checklist. Keep printed assessments and the
  distinct frozen 1999 electronic release separate from observations.

- During every ingestion or audit, scan the introduction, discussion,
  table and figure citations, and bibliography for useful primary **and
  secondary** leads. Capture reviews, handbooks, compilations, assessments,
  and reanalyses that can locate primary evidence, clarify units or reference
  conventions, identify reused data, or provide a model comparison. Note
  useful leads in the source audit even when the current source yields no
  dataset. If there are no useful new leads, say so in the audit.
- In the same change, file each useful lead in the [checklist for the system
  it informs](source-data/future-sources/README.md), including systems
  outside the active assessment. A mention in a source note or BibTeX entry
  alone is not enough. Keep one Markdown checklist per system, named with
  the same alphabetically ordered elements as `datasets/`; create and index
  it if missing. For a source that informs several systems, cross-link
  their checklists and describe the relevant scope in each.
- Add or update one checklist item per paper/edition (or independently
  auditable part). Include a DOI, stable link, or identifying citation; the
  source that led to it and its reference number or locator when known;
  what to check; and any known evidence overlap or access blocker. Mark
  whether it is a potential primary observation, a source guide, or an
  evaluated/model comparison. File useful secondary leads even if their
  full text has not been recovered; leave them unchecked. Do not count
  secondary summaries, replots, or reanalyses as new primary observations.
- Keep leads unchecked until the relevant primary paper or secondary
  assessment itself has been inspected and the scoped outcome documented
  and validated. On completion, check it off in the same change and link
  the audit or records, stating whether it supplied observations, disabled
  comparisons, or no usable new data. Checking a box does not enable a
  record or authorize fitting. A metadata lookup, legacy JSON, or partial
  result alone is not completion; keep the unresolved scope visible.
- At the end of each ingestion batch and at assessment handoffs or when
  resuming a system, give a short "still to ingest" reminder: link the
  system checklist, name the next two or three open sources, and call out
  important blockers. Use the current checklist rather than an old summary.

## Preserve what was observed

- Keep printed order, repeated temperatures, specimen IDs, flags, exclusions,
  uncertainties, and distinct branches. Do not silently average, smooth,
  fill gaps, or correct apparent typos; explain any independently verified
  reconstruction. Preserve raw values and units beside the conversion.
- When digitizing, identify each curve or symbol and record the figure,
  axis scale/units, calibration points, sampling method, and enough raw
  coordinates to reproduce the extraction. Skip obscured, intersecting,
  or unassignable regions rather than guessing. Respect breaks and endpoints.
  Distinguish sampled curves from individual observations; sample density
  and digitizer precision do not imply measurement precision or fit weight.
- Record the actual state, method, and basis: nominal vs measured
  composition, temperature, pressure, reaction, phases, and enthalpy,
  entropy, or activity reference conventions. Distinguish preparation,
  operating, and measurement conditions. Preserve the source pressure (e.g.
  1 bar); if an assessment encodes unreported pressure as nominal 101325 Pa,
  label it and do not infer pressure dependence or apply a correction.
- Encode unary drop enthalpy increments as `DH` with explicit
  `source.reference_phase` and `source.reference_temperature_K`. Record the
  source's actual reference, commonly the stable solid at 298.15 K, even
  if the observed phase is different. Keep `DH-INITIAL-FINAL` for
  same-temperature interphase differences. Loading preserves the metadata;
  comparison or fitting consumers must apply the stated reference.
- State and check conversions explicitly, especially mass fraction vs mole
  fraction vs sublattice occupancy, cal vs J, and moles of formula units vs
  moles of atoms. For Fe₃C use `FE:C` (3:1) and one division by four for
  formula-unit thermochemistry; unary values in these assessments are per
  mole of element. Preserve actual \(T=0\) targets; do not shift them to
  satisfy a fitter. When the source has no single temperature, keep that
  fact explicit; any numeric indexing placeholder belongs only in a
  disabled record and is never an evaluation condition.
- For reaction properties, record the balanced reaction and all reference
  phases at the reported \(T,P\). Distinguish the measured heat or equilibrium
  from a derived formation property, and distinguish \(U\), \(H\), \(G\),
  and \(F\). For a bomb-derived \(\Delta_\mathrm f U\), document each reference
  leg, product and sample corrections, and any unresolved reduction to
  common reference states. The \(H=U+PV\) correction applies to like states;
  do not apply a combustion gas correction to the final all-solid formation
  reaction. Never substitute formation energy or enthalpy for formation
  Gibbs energy or use an enthalpy point to set an entropy offset.
- For `ZPF`, use only the reported phase compositions and leave unknown
  endpoints `null`. Distinguish bulk from local phase composition and
  separate interfaces from actual multiphase equilibria. Do not encode
  kinetic arrests, phase identification after processing, or extrapolated
  curves as independent equilibrium measurements. For interval-average Cp
  keep both endpoints and compare with
  \([H(T_\mathrm{hi})-H(T_\mathrm{lo})]/(T_\mathrm{hi}-T_\mathrm{lo})\),
  not the point Cp at an assumed midpoint.

## Decide eligibility and validate

- Validate ingestion within `ESPEI-datasets` using the checks below. This
  repository is independent of the LibreCalphad repositories; do not run
  their test suites for dataset-only changes.
- When verified source values can be reduced to a quantity ESPEI fits
  directly, create a record for the supported observable as part of
  ingestion. Preserve the raw data and record the conversion equation,
  units, assumptions, reference state, uncertainty or its absence, and
  shared evidence. Validate that the intended ESPEI likelihood actually
  evaluates the converted records with the intended system, phases and
  reference. A successful JSON load alone is not enough. Keep alternate
  reductions of the same measurement from contributing twice.
- Experimental `CPM` for LC-steels is fitted directly with libreCalphad. For
  these records, validate the source, JSON, and direct-fit inputs. Do not
  check ESPEI parameter generation or likelihood selection for Cp coverage:
  its thermochemical temperature filter excludes rows below 298.15 K. Keep
  eligible low-temperature observations at their reported temperatures;
  do not disable, shift, or relabel them to satisfy ESPEI.
- When conversion is blocked or deferred, identify the affected systems,
  required model coverage or source inputs, and the conversion to use
  once they are available. Preserve unresolved assays and reference
  conventions; do not fill missing composition values to make a fit work.
  See the [Suzuki liquid-alloy handoff](source-data/Suzuki1970-liquid-carbon-oxygen.md#conversion-after-liquid-model-coverage)
  for a measured-liquid reference that cancels the gas standard.
- Enable new, source-verified data by default when the observation has a
  defensible reference, state and phase assignment, and a supported
  fitting workflow can use it. Disagreement with a model or with other
  evidence, imperfect but interpretable measurements, and use as a
  holdout in one study are not by themselves reasons to disable data.
  Record caveats and shared provenance; choose fit weights and validation
  holdouts in the assessment, not by silently filtering disagreements at
  ingestion.
- Use `disabled: true` only for a documented reason, such as unresolved
  source or specimen problems, incompatible or unsupported observables,
  or comparison records that would double-count other evidence. When
  eligibility differs by row and loading is file-wide, preserve all raw
  rows but separate eligible and held subsets without overlapping enabled
  records.
- Distinguish measurements, derived estimates, evaluated values, computed
  predictions, and DFT. DFT can be a fitting target with its actual method,
  corrections, and references recorded. Do not double-count replots,
  common calibrations, integrated functions from the same Cp, literature
  evaluations, or values derived from already-selected equilibria.
- For theoretical curves or tabulated formation calculations, record the
  method, inputs taken from experiments, reference phases, temperature and
  pressure, zero-point and other corrections, and any curve alignment.
  Record calculated alternatives as related, not independent. Do not treat
  an aligned curve as an absolute anchor or a sampled Cp curve as measurements
  filling a data gap. Archive conflicting as-printed values and exclude
  them from quantitative use until reconciled.
- Before fitting, calibrating, or checking an assessment, require validated
  JSON even for evaluation-only comparisons and fixed spectroscopic inputs.
  Use `disabled: true` for held, comparison-only, or unsupported properties
  and configurations. Give custom outputs clear semantics; never disguise
  them as supported outputs or mark an unimplemented configuration as a native
  endmember. For Meschel–Kleppa carbides without existing phase datasets,
  the archival convention is a single sublattice and the note
  “Extracted prior to phase implementation.” Do not fabricate comparison
  state points from incomplete source summaries; keep those in source notes.
- When an assessment introduces or revises a phase model, audit existing
  records for that phase, including disabled comparisons, against the
  selected model. Check model-facing phase IDs in `phases`, `ZPF` endpoints,
  and reference-phase fields. For site-resolved records, check ordered site
  ratios, allowed constituents, configurations and occupancies, and confirm
  the resulting composition and property normalization. Update only
  mappings supported by the source; retain reported phase labels, numeric
  observations and missing endpoints. Do not infer site fractions from a
  bulk composition. Verify that the intended workflow selects the mapped
  rows on a covering database; record any comparator-specific phase IDs.
- Record why each series is enabled, held, or excluded. Check row counts,
  order, shapes, units, conversions, flags, exact configurations and
  bibliographic links independently. Load the new records both with and
  without disabled datasets, then run `espei --check-datasets datasets`.
  These are structural checks; passing them does not establish scientific
  eligibility or that a fitter uses a row.
- Preserve the existing `disabled` flags and approved selections unless
  a selection change is explicitly requested. Keep transcriptions,
  source-derived JSON, and standalone source audits separate from
  generated fits, reports, and database exports. Review and stage only
  the source changes; do not commit generated run results or push
  without a request.
- In a later assessment, cite the exact input JSON files and selections in
  run provenance. Keep generated predictions and grids out of source
  datasets. Model comparisons use lines for predictions, broken at known
  gaps and discontinuities, and unconnected points for observations; fitting
  and model-review reports document equations, ranges, and weights.

See [the C–Fe cementite source audit](source-data/C-Fe-cementite.md)
for examples covering a shared derived-solvus calibration, low-temperature
Cp and integrated functions, 0 K corrected DFT, digitized theoretical and
experimental Cp, and bomb-derived formation energy.
