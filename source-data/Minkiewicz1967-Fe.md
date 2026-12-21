# Minkiewicz, Shirane & Nathans (1967) — BCC Fe

[Physical Review 162, 528–531](https://doi.org/10.1103/PhysRev.162.528),
`MinkiewiczEtAl1967Fe`. Supplied scan SHA-256
`a8313f2c15b9d8e354877944b169c690fafca765574c4cdd2a1728272ccef1c2`.
Checked rendered pp.528–531 (PDF 1–4) and enlarged Table III, not OCR.
Crossref confirms title, authors, pages and DOI. Two held records in
`datasets/1-unary/Fe/evaluated/*Minkiewicz1967.json`. Neither observable
is calorimetry or supported by the assessment fitter.

## Measurements and reductions

[Tables I–II transcription](Minkiewicz1967-Fe.csv): 76 + 50 room-temperature
phonon groups, preserving repeated endpoints and printed ± values without
assigning a confidence level. Read Table I by column including T1 below
T2; Table II by row block, left then right. Wave-vector entries in Å⁻¹
are the common component q, not the length of [q,q,0] or [q,q,q].
The H endpoint is 2π/a = 2.192 Å⁻¹ and N has q = 1.096 Å⁻¹.
Fig.4 instead labels a magnitude; the authors explicitly decline lifetime
extraction because of resolution. Fig.5 specifies 295 K, used as the
room-temperature index, not measured run-by-run temperatures. Pressure
unspecified, indexed nominally at 101325 Pa. No isotope enrichment stated.

Table III is a fifth-neighbor tensor fit to the same data. Each printed
unit equals 10 N/m. Eq.1 gives the force on the origin per unit neighbor
displacement. For (220), XX and YY must agree under exchange of x and y,
yet α3 and β3 differ. For (311), XZ and XY must agree under exchange
of y and z, yet γ4 and δ4 differ. Preserve all printed components;
any reconstruction must state and test its symmetry assignments.
Figs.1–3 reuse the data and fit with elastic slopes from [13]. Fig.5 is
an arbitrary-unit computed distribution, not another measured spectrum.
The printed 8.58×10²² cps attribution to [14] conflicts with the THz axis;
do not use it as a frequency. No independent elastic or volume table.
[Hill](Hill2008-Fe-Ga.md) [21] and [Mauger](Mauger2014-Fe.md) [17]
reuse this work; the latter's separate NRIXS measurements are distinct.

## Reference audit

See [Fe leads](future-sources/Fe.md) for [2] `Low1962Fe`, [3]
`BrockhouseEtAl1967Fe` (both Crossref checked; use indexed initials),
[4] Bergsma (reported ~5% [110] longitudinal boundary discrepancy),
Woods notation, [13] Rayne–Chandrasekhar and [14] Gilat. [1,5–9]
are technique/theory background; [10] Woods on other BCC metals differs
from the Table III footnote. [11] Gilat–Raubenheimer is the integration
method despite the apparent [12] citation on p.531; [12] Cooper–Nathans
was pending. [15] is a potassium analogy. No further numerical transfers.
