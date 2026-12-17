# Joubert, Kaplan & Selleby (2023): Illeková Cp source audit

[Calphad **81**, 102562](https://doi.org/10.1016/j.calphad.2023.102562);
accepted manuscript [HAL v1](https://hal.science/hal-04246748v1),
SHA-256 `4b1b3622fc7cb01763b46aaf0d5eab6bb6ec96566d616289902910c25a09764f`.
The relevant Al–Fe plot is **Fig. 4** (printed p. 8 / PDF p. 9); Fig. 3
is Al–Ni. Both archives below are attributed to Illeková, Gachon & Kuntz,
“The validity of the Neumann–Kopp rule,” *Thermophysics 2002*, Kočovce,
24–25 Oct 2002, pp. 71–76 (Joubert [35], Rank [32], Lafaye [28]).

## Publisher supplements

The manuscript has no attached workbook, but the publisher hosts these files:

| File | Contents | SHA-256 |
| --- | --- | --- |
| [mmc1.xlsx](https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000342-mmc1.xlsx) | Literature Cp compilation, reductions, comparisons and references across 24 Al–X systems. The two Illeková readouts come from this file. | `455752b82a51e4e62870d3d434fd5167fd14e9495b5c94582944cc9f709465b2` |
| [mmc2.xlsx](https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000342-mmc2.xlsx) | Blank NKR and modified-NKR calculation template; unset inputs produce division errors in cached cells. | `bfcc9ec29218528a90fd1fda80f6793449dcf20a1a0af78dc2aa7f39ad691c99` |
| [mmc3.xlsx](https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000342-mmc3.xlsx) | Worked NKR spreadsheet with an `Al3Nb` block (`Feuil1!K22`) using the numeric second-component inputs in `D12:E22`; the upper `GHSERPT` text is explicitly informational. | `e7ebd19a452de9189bacf7e7fc333f90b6a9276050d238ce122dc166f0f90338` |
| [mmc4.docx](https://ars.els-cdn.com/content/image/1-s2.0-S0364591623000342-mmc4.docx) | Supplementary Figs. S1–S3. The S1 Al–Fe panel omits experimental markers. | `cf8df85f51c5d9be0cb3a5c138fcec8a583574f3bff015fbffe9cdb359227f87` |

Conventional NKR inherits the SGTE fcc-Al kink. The temperature-scaled
variant (§5, Eqs. 4–5) is a compound Cp estimate and needs a melting
temperature for the compound, potentially metastable for peritectic
melting. The workbook and S1 curves are model evidence, outside the Cp
objective; no model predictions were imported here.

## Illeková readouts and identity check

The [CSV](Joubert2023-Illekova2002-cp.csv) retains the literal workbook cell
values and coordinates in sheet order. The JSONs preserve the same numeric
pairs and source labels, with no formula-unit conversion, temperature
snapping, or per-point uncertainty inferred from the digitization.

| Workbook cells | Manuscript series | Rows | Coverage | Disabled archive |
| --- | --- | ---: | --- | --- |
| `Fe!AO11:AP85` | `Al75Fe25 [Illekova 02]`, Fig. 4; workbook `Al3Fe`, `x(Al) = 0.75` | 75 | 330.35–1070.55 K | [Al–Fe JSON](../datasets/2-binary/Al-Fe/evaluated/AL-FE-CPM_SECONDARY_DIGITIZATION-AL3FE-Illekova2002-via-Joubert2023-held.json) |
| `Nb!I11:J82` | `Al3Nb`, `[Illekova 2002]`, Fig. 16 (printed p. 21 / PDF p. 22) | 72 | 311.06–1080.99 K | [Al–Nb JSON](../datasets/2-binary/Al-Nb/evaluated/AL-NB-CPM_SECONDARY_DIGITIZATION-AL3NB-Illekova2002-via-Joubert2023-held.json) |

The Fig. 4 olive vertical ticks match the workbook one-to-one in order.
Using the 400/1600 K and 20/80 J/(mol·K) major ticks and the midpoints
of the vector strokes gives maximum coordinate differences of 0.30 K
and 0.024 J/(mol·K); those are plot-rendering differences, not Cp
uncertainties. Fig. 16 shows the other readout as open squares.
Rank Fig. 8 (p. 80 / PDF p. 8) gives the same Al–Fe attribution and
shape, including the dip near 1041 K; above 900 K the median mismatch
to nearby cyan marker centers is about 1 image pixel in each axis.
Rank’s `[Ill02]` overlay is the same source and adds no independent
observations. It is separate from Rank’s own θ scans.

The workbook’s `Fe!AO5` note explicitly records that Pisch considered
the Al₃Fe and Al₃Nb assignments reversed and that Joubert did not
agree. The indexed text of the original pp. 71–76 confirms that
monoclinic `Al3Fe` and tetragonal `Al3Nb` were separately prepared for
step DSC, gives nominal 310–1080 K coverage and an overall ±5%
uncertainty, and identifies the Fig. 2 symbols as diamonds and
downward triangles, respectively. It also mentions an Al-rich impurity
melting feature in the Nb specimen. The accessible text does not show
the marker locations. The original page images and binary specimen
assays have not been verified. Do not infer which series belongs to
which specimen from the two secondary plots, assign the Al–Fe record
to exact Al₁₃Fe₄, or redistribute the ±5% as fitted row weights. The
records preserve the secondary labels and are disabled without CEF
phase assignments. The plotted numbers are consistent with an atomic
molar basis; the primary mass-to-mole reduction remains unverified.

The [Wayback capture](https://web.archive.org/web/20240424102838/http://www.tpl.fpv.ukf.sk/engl_vers/thermophys/proceedings/illekova.pdf)
is indexed but could not be rendered. [CiteSeerX](https://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.623.5884)
is a second index. Verify the Fig. 2 and 3 symbols, Table 1 and the
normalization directly once the original pages are accessible. The
original also reports separately measured Al and binary specimens,
and multiphase Al–Fe–Nb bulk and ribbon Cp. The minor-phase and
melting remarks belong to the original experiment, not a new set of
observations in Joubert's compilation.

## Other source leads

- Fig. 4 and workbook `Fe` reuse Zienert 2016 [41], 2017 [42], 2018 and
  Rank 2018 [43]. The Zienert 2017 Al-rich curves contain bulk mixed
  specimens; the Rank curves reuse the pooled study, whose
  [individual-run values](Rank2018-Al-Fe.md#appendix-a-individual-run-values)
  are separately archived. Kass [36], Piątkowski [39] and Troschkina &
  Kutcherenko (workbook ref. 2908, also spelled Troshkina) are primary
  bcc leads in the [Al–Fe checklist](future-sources/Al-Fe.md). The
  workbook reduces the Kass and Troschkina units; verify those against
  the originals before using them. Piątkowski also covers Al–Ni and Al–Ti.
- [Pisch & Pasturel (2019), Joubert [45]](https://doi.org/10.1016/j.tca.2018.11.009)
  is the independent Al₃Nb drop-calorimetry lead. The Fig. 16 filled
  squares are sampled from the derived Cp expression (`Nb!A4:D8`,
  per mole of compound), not individual measured Cp values. The
  [publisher supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0040603118310372-mmc1.docx)
  supplies the drop-level heat-content and dissolution evidence for a
  separate ingestion in the [Al–Nb checklist](future-sources/Al-Nb.md).
- The [Al–Fe–Nb checklist](future-sources/Al-Fe-Nb.md) tracks the original
  master-alloy and ribbon work. For θ, the [Al–Fe checklist](future-sources/Al-Fe.md)
  tracks Lafaye’s new calorimetry separately from the Illeková replot in
  Lafaye Fig. 7 and the independent Saâdi formation/enthalpy evidence.

To replay with the publisher's Cp workbook:

```sh
python source-data/generate_al_fe_cp_supplements.py --joubert /path/to/mmc1.xlsx
```
