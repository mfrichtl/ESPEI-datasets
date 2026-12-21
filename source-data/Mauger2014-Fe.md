# Mauger et al. (2014) — iron spectral archive

[Publisher](https://doi.org/10.1103/PhysRevB.90.064303), metadata checked
against Crossref. Read [v2](https://arxiv.org/pdf/1404.4998v2), SHA-256
`a0ea16acf4651ff8e5bb5342b2f78fba741d668444d5e4f12732f6821bfb3d0d`;
[source](https://arxiv.org/src/1404.4998v2) SHA-256
`1afb1e2b3e913ca1a4aa1bde1d19693eeefdc5f88a5b38099c0f628197940b18`.
Printed and PDF pages agree. See `datasets/1-unary/Fe/evaluated/*Mauger2014*`.

Section II p.2: APS 16ID-D, 25 µm Fe foil, 99.9% purity, 95% Fe-57,
He flow cryostat below ambient, vacuum furnace for heating. Temperature
accuracy stated ±20 K in furnace discussion. Phoenix reduction, 2.3 meV
incident FWHM; these are plotted reductions, not counts, deconvolutions
or independent calorimetry. Pressure unspecified; P is a layout placeholder.

PyMuPDF get_drawings, top-left PDF points, zero-based paths 16–53
bottom up in AllBCCDOS (Fig.1 p.3), 4–6 in RealfccDOS (Fig.11 p.9).
Use first move and successive line ends inside the printed energy window
only. Linear axes; subtract first y from baseline with sign reversed,
divide by signed trapezoidal area in meV. No ordinate ticks: only shape
recoverable; retain negative noise. Raw coordinates and calibration in
JSON, one temperature per vertex, no appended boundary or hidden tails.
FCC 1428 K is convolved neutron-derived [20], not a third NRIXS run.
All records disabled: unsupported spectral observable, isotope and resolution
limitations. Section III replaces tails for fitting; do not transfer this
processing to the displayed spectra.

P.9 entropy differences are dependent on these spectra. Figs.2–10 and
12 include peak tracking, force-constant inversions, dispersions, heat
capacity/entropy decompositions, magnetization and recoil-free fractions;
seek unambiguous numeric series before separating competing overlapping
predictions and literature points. See [Fe checklist](future-sources/Fe.md)
for [20,21,38]; [17] is Hill's Minkiewicz source and [40] Adams is
already listed. No independent verification of these cited papers here.
