# Herlach–Maier (1976): integrated positron source and specimen

D. Herlach and K. Maier, “Integrated Source-Specimen System for
High-Temperature Positron Annihilation Experiments,” *Applied Physics*
**11**(2), 197–199, [DOI: 10.1007/BF00920606](https://doi.org/10.1007/BF00920606),
`HerlachMaier1976IntegratedSource`. Verified all three pages of the
supplied scan against the publisher citation. SHA-256:
`b3ab57070e1d152fbeb0239ca7c08214fbc5b05f7a9a2329e9be534419bf36e1`.

## What carries over to Schaefer's Fe experiment

This is [Schaefer et al. ref. 8](Schaefer1977-iron-vacancies.md#citation-and-overlap-audit)
(cited by the last page, 199) and
[Herlach et al. (1977) ref. 9](Herlach1977-positron-lifetimes-lineshape.md#citation-and-overlap-audit).
Fig. 1a (p. 198, PDF p. 2) is a schematic of a specimen with a
sealed source, using two 1 cm diameter host-metal discs and a
nominal source activity of about 10 µCi. The source-facing deposit
is covered with about 2000 Å (0.2 µm) of host metal. The paper
describes operation from 5 K to near melting without a detectable
activity loss, but gives no detection limit or measured pressure
for the Au and Cd tests below. The stated high vacuum refers to
specimen fabrication.

Schaefer instead describes source material on Fe foil welded inside
an Fe tube. This paper establishes the sealed-source lineage, but
contains no Fe specimen measurements. The Au activity assay and the
Cd lifetime comparison do not quantify source contamination,
background counts, detector response, or positron capture in
δ-Fe. They also do not define the Doppler-wing window; the 1977
[Cd/Au paper gives the wing definition](Herlach1977-positron-lifetimes-lineshape.md#what-transfers-to-schaefers-fe-experiment).

## Original observations and source reductions

**Au, Fig. 1b, p. 198 (PDF p. 2).** Serial sectioning of a sealed
Au specimen after 50 h at 1310 K gives a stepped relative \(^{22}\)Na
activity profile with an arbitrary ordinate scale. The
[transcription](HerlachMaier1976-fig-1b-pixels.csv) preserves all 22
visible plateaus and approximate left/right edge locations. The
numeric record pairs each plateau with its plotted section center,
relative to the figure's \(x=0\). The source reports that oblique
sectioning accounts for most of the apparent width; there is no
measured sectioning angle or reconstructed true profile. The
published profile cannot be interpreted as an absolute concentration
profile or as thermodynamic activity. The annealing temperature is
known; the temperature at which section activities were counted
and the annealing and measurement pressures are unspecified.

The same profile underlies two [reported estimates](HerlachMaier1976-au-reported.csv):
a strict upper bound \(D_{\rm NaCl}<10^{-12}\,\mathrm{cm^2/s}
=10^{-16}\,\mathrm{m^2/s}\) at 1310 K, and an approximate mean
introduced impurity atom fraction \(5\times10^{-8}\). The latter is
a conditional estimate for the Au test, without an independent
chemical assay, a separate Na/Cl allocation, or a printed
uncertainty. Both are source-derived and correlated with the
profile. The bound is on source material in Au; the claim that
it is at least three orders below Au self-diffusion is a prose
comparison without a separate observation or primary citation.

**Cd, Fig. 2, p. 198 (PDF p. 2).** The
[transcription](HerlachMaier1976-fig-2-pixels.csv) holds readable
detector spectrum marks for annealed 99.9999% Cd at unspecified room
temperature: (a) conventional \(^{22}\)NaCl/Mylar (65 pluses,
two 3.5 µm foils); (b) sealed source (46 open circles). These are
counts versus instrument delay, with the time origin as plotted.
The comparison shows a smaller long-lived tail for (b). There is
no raw acquisition normalization, time-response function,
measurement pressure, fitted lifetime, or stated source-background
fraction. The positive delays retained in (a) and the sparse
coverage near the peak reflect glyph separation, not the physical
acquisition range. Where the two series or neighboring symbols
merge, retain only marks with distinguishable centers and series
assignment; do not trace the peak, plot labels, or draw in
unresolved channels.

The two series are a paired **geometry comparison**. The 1976
paper does not identify a specimen ID or give a pairing key to the
1977 temperature scan. The annealed Cd purity and sealed geometry
match the 1977 description, whose plotted observations are mean
lifetime and Doppler \(W\) versus temperature rather than delay
channel counts. Exact reuse of the Cd specimen or the room-temperature
spectrum is unverified. Do not count them as independently calibrated
lifetimes or derive a Cd vacancy fraction from the tails. The
Au sectioned specimen likewise has no ID tying it to the subsequent
lifetime or lineshape series. The Cu/Au prior wet-deposit weld
failures above 800 °C are preparation history, without a separate
Cu spectrum or quantitative diffusion assay.

## Digitization and replay

In `pdfimages -png` page order, use the second 2475×3300 image.
The CSVs use zero-based coordinates local to the crops below,
positive x right and y down; crop right and bottom are exclusive.
Plateaus were read from the step trace. For Cd, candidate marker
boxes came from connected ink and candidate ring centers from
enclosed white regions. Enlarged views were used to verify glyphs,
choose discernible centers in the separated branches, and reject
merged marks. Neither plot has individual error bars.

| Panel | Crop `(left, top, right, bottom)` | Axis | Raw `(x,y)` tick intersections in printed-value order | Printed values |
| --- | --- | --- | --- | --- |
| Fig. 1b | `825,555,1120,1480` | depth | `(17,916); (147.5,917.5); (279,918)` | `0,110,220` µm |
| Fig. 1b | same | activity | `(21,17); (20,317.5); (18.5,617); (17,916)` | `0,-1,-2,-3` log₁₀(activity) |
| Fig. 2 | `1325,1750,2235,2675` | delay | `(69.5,913.5); (184,914.5); (298.5,915.5); (413.5,917.5); (528,917.5); (642.5,918); (757,918.5); (872,919.5)` | `-10,0,10,20,30,40,50,60` in \(10^{-10}\) s |
| Fig. 2 | same | counts | `(12,913); (13,753); (15,594); (15.5,435); (16.5,274); (17.5,114)` | `0,1,2,3,4,5` log₁₀(counts) |

Correct the small scan skew using \(x'=x+4(y-916)/900\),
\(y'=y-2(x-17)/262\) for Au and \(x'=x+7(y-913)/899\),
\(y'=y-7(x-12)/882\) for Cd. Apply the same corrections to tick
locations, then fit separate straight lines by unweighted least
squares from \(x'\) to depth or delay and from \(y'\) to the
base-10 log of activity or counts. For Au use the midpoint of
the raw plateau ends for \(x\). Exponentiate the log ordinates
and round to three significant figures. Round depth to 0.1 µm and
convert delay via \(10^{-10}\,\mathrm{s}=100\,\mathrm{ps}\), then
round to 1 ps. These are transcription conventions, not uncertainty
estimates or exact integer count recoveries.

The five JSONs use the nominal unary host phase (FCC Au, HCP Cd).
For Au, \(T=1310\) K indexes the anneal that generated the profile;
for Cd, \(T=-1\) indexes an unspecified room temperature. \(P=-1\)
indexes unreported pressure. These are disabled: stock ESPEI does
not fit radioisotope assays, source-diffusivity bounds, contamination
estimates, or positron channel spectra. No scientific fit was run.

## Citation and overlap audit

| Ref. | Source and role |
| --- | --- |
| [1] | [MacKenzie et al. (1967)](https://doi.org/10.1103/PhysRevLett.19.946), `MacKenzie1967PositronMeanLives`: primary temperature-dependent lifetime precursor. Check original metal assignments and source geometry before comparing the rise toward melting. |
| [2] | [Goland, BNL-16517](https://doi.org/10.2172/4668152), `Goland1972PositronDefectReview`: secondary defect-method guide. The paper prints 1970; the matching report is catalogued as 1972 by OSTI and cited as 1972 by Campbell et al. (1975). |
| [3] | [Seeger (1973)](https://doi.org/10.1088/0305-4608/3/2/003), `Seeger1973EquilibriumPointDefects`: secondary vacancy-method review linking positron trapping, expansion and self-diffusion. Distinct from the same year's *Crystal Lattice Defects* **4**, 221. |
| [4] | [West (1973)](https://doi.org/10.1080/00018737300101299), `West1973PositronStudies`: secondary guide to source and lifetime-component interpretation; also cited by Schulte for trapping. |
| [5] | [Campbell et al. (1974)](https://doi.org/10.1016/0029-554X%2874%2990625-9), `Campbell1974RadionuclideEmitters`: primary source/backing methods comparator, also cited by Schulte's apparatus paper. Resolve material, thickness and spectrum normalization before using any correction. |
| [6] | [Weisberg–Berko (1967)](https://doi.org/10.1103/PhysRev.154.249), `WeisbergBerko1967PositronLifetimes`: primary evidence on source-related lifetime components and experimental baselines. Also cited for free lifetimes by Matter; trace individual specimens rather than importing a correction. |
| [7] | [Campbell–Schulte–Dieterly (1975)](https://doi.org/10.1007/BF00883650), `Campbell1975HighTemperatureEmitters`: primary high-temperature emitter comparator. The supported-source and sealed-disc geometries differ; verify the quartz and metal-foil runs independently. |
| [8] | [Hall–Goland–Snead (1974)](https://doi.org/10.1103/PhysRevB.10.3062), `HallGolandSnead1974PositronLifetimes`: wet-deposit welded-source predecessor, with Al and Au temperatures reaching 400 and 760 °C respectively, quoted here. The primary paper also has a separate Al–1.7 at.% Zn experiment (publisher abstract). These are leads, not duplicate observations or the distinct 1975 Hall Au study. |
| [9] | [Herlach et al. (1977)](Herlach1977-positron-lifetimes-lineshape.md), `Herlach1977CdAuPositron`: the announced Cd/Au follow-up, matching the eight authors (reordered), technique and experimental scope. It explicitly cites this paper in return. Shared specimen or scan identities are unresolved. |
