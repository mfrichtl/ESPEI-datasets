# Brooks–Stansbury (1974): aluminum and alumina crosswalk

C. R. Brooks and E. E. Stansbury, “An assessment of the accuracy of the
high-temperature heat capacity of solid metals,” *Can. Metall. Q.*
**13**(2), 345–349, [DOI](https://doi.org/10.1179/cmq.1974.13.2.345),
`BrooksStansbury1974HeatCapacity`. Reviewed the rendered [OSTI
preprint](https://www.osti.gov/servlets/purl/4458436) (SHA-256
`d0c061a7d615750d7cd0e20a9dc07213fbc5a9daa571e0bfd3be6af1b3b6c43a`).
Page numbers below refer to that PDF. This review covers the Al and
alumina sections cited by Takahashi; other figures concern other metals.

## Aluminum: Fig. 1

Fig. 1 (PDF p. 4) compares **curves** of molar heat capacity in
J/(mol·K) against temperature in °C. It gives seven labeled source
curves and no separately identifiable run markers. The reported
roughly 5% spread between Brooks–Bingham and Leadbetter at 500 K is an
illustration of between-method disagreement, not a new measurement or
an uncertainty for the individual runs. Keep source temperatures,
units and error statements from the originals; no plot points are
ingested.

| Figure label | Source and independence |
|---|---|
| Giauque and Meads | `GiauqueMeads1941AlCu`, primary crystal heat capacities in [Table I](GiauqueMeads1941-low-temperature-calorimetry.md). The curve adds no observations; that paper's Table III smoothing is already archived separately. |
| MacDonald (1967) | `McDonald1967Al`; spelling in the figure. The Al \(C_p\) curve is derived from high-temperature enthalpy and low-temperature literature data. [Table III](McDonald1967-aluminum-drop-calorimetry.md) has the primary drops; Table IV and Fig. 2 there summarize the derived Cp. |
| Brooks and Bingham (1968) | `BrooksBingham1968Al`, a continuous-heating adiabatic study; distinct from Leadbetter. The figure represents a source curve. Ditmars Fig. 5 separately uses smoothing of the same study via Brooks's 1970 communication. Recover the original observations and identify any vacancy/anharmonic reductions. |
| Leadbetter (1968) | `Leadbetter1968Calorimetry`, Part I, begins on p. 1481. Its Al adiabatic measurements use a separate specimen/calorimeter from Brooks–Bingham; its alumina and Pb comparisons are separate specimens. Keep Part II derived analysis with the same lineage. |
| Pochapsky (1953) | [`Pochapsky1953AlPb`](Pochapsky1953-aluminum-lead.md), original wire calorimetry and normalized resistance. The figure has the correct year; the preprint bibliography reads “1963” and p. 1303. The matching article begins at p. 747. Use the archived Fig. 2 observations once; overlap with the 1954 method paper remains unresolved. |
| Eastman et al. (1924) | `EastmanWilliamsYoung1924`, primary calorimetry across multiple metals. Trace the Al curve to the heat-content measurements and the author's heat-capacity reduction; the other specimens are separate. |
| Wüst (1918) | [Wüst–Meuthen–Durrer](https://doi.org/10.1007/978-3-642-91075-3), *Forschungsarbeiten auf dem Gebiete des Ingenieurwesens* 204. Recover the solid Al curve's provenance separately from the liquid heat-content and fusion values cited by McDonald. |

## Alumina: calibration comparison

The text on PDF pp. 3–4 gives two distinct pieces of calibration evidence:

- The adopted NBS / Calorimetry Conference lineage traces to
  [Ginnings–Furukawa (1953)](https://doi.org/10.1021/ja01099a004),
  [Furukawa et al. (1956)](https://doi.org/10.6028/jres.057.008),
  and [Ditmars–Douglas (1971)](https://doi.org/10.6028/jres.075A.031).
  Brooks–Stansbury refers to the last paper's literature comparison
  at 300–1200 K (about ±0.6% maximum deviation as summarized).
  Martin–Snowdon [(1966)](https://doi.org/10.1139/p66-121) and
  [(1970)](https://doi.org/10.1063/1.1684432), and Macleod
  [(1967)](https://doi.org/10.1039/tf9676300300) are separate author
  comparisons to recover. Check for shared Calorimetry Conference
  material and repeated measurements across Martin–Snowdon publications.
- Brooks's own test used a single fabricated piece, approximately
  0.25 kg and stated about 99.5% pure, with about ±0.5% scatter. Its
  fitted curve lay within the spread summarized by Ditmars–Douglas;
  the preprint also reports agreement with NBS to better than about 1%
  for Brooks's and Leadbetter's alumina tests. The test piece is
  distinct from the NBS reference specimen. The text cites “Brooks et
  al., 1965”; the matching author combination in the bibliography is
  the [1968 copper paper](https://doi.org/10.1016/0022-3697%2868%2990023-1).
  Check whether that paper gives the alumina test rows or only an
  apparatus check, and whether a separate 1965 report exists.

No individual alumina heat capacities, fitted coefficients, or
temperatures for Brooks's own test are supplied here. No Al₂O₃ dataset
is assigned from the quoted scatter or agreement. The source-specific
follow-ups are in the [Al–O checklist](future-sources/Al-O.md).
