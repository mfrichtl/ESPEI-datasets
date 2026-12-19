# Mihalkovič & Widom (2012) — Al–Fe structures, energies and phonons

`MihalkovicWidom2012AlFe`, [Phys. Rev. B 85, 014113](https://doi.org/10.1103/PhysRevB.85.014113),
25 January 2012. Inspected the [published PDF on Widom's site](https://euler.phys.cmu.edu/widom/pubs/PDF/PRB85_2012_014113.pdf),
SHA-256 `3a3d64da4363c8b491cb1bb95b8488be1e8ab41248f3544a535c88444b40e271`.
Printed 014113-1 through -5 = PDF 1–5. Use this version, not an additional
copy from the preprint. See [Al–Fe follow-ups](future-sources/Al-Fe.md).

36 disabled JSON files ending `-MihalkovicWidom2012-held.json` under
[Al–Fe](../datasets/2-binary/Al-Fe/evaluated/), [Al](../datasets/1-unary/Al/evaluated/)
and [Fe](../datasets/1-unary/Fe/evaluated/). No direct CPM, calorimetry or
measured phase boundaries. No selected likelihood for these configuration-specific
DFT, dependent or quoted quantities. A future comparison needs matched cell,
spin, composition and energy basis. No changes to model definitions.

## Table I and formation energies

[Transcription](MihalkovicWidom2012-table-I.csv), p. 2, includes the
reported phase ranges (at.% Fe), Pearson symbols, group labels and
stability classifications separately from the computational indexing
compositions. S = stable to low T, S? = uncertain lower limit below
400 °C, M = metastable, HT = high T only. These are not calculated solvi.
Keep the printed D8d entry in the group column. The reported mean is
the average absolute moment per Fe, not a net magnetization.

Sec. I.B uses spin-permitted VASP PAW PW91 GGA, relaxed cells and positions,
267.9 eV cutoff, increasing k-point density, medium precision. LDA/PBE are
qualitative checks. Equation (1) subtracts the elemental tie line between
FCC Al and ferromagnetic BCC Fe at the structure's Fe atomic fraction.
Static T = 0 indexing excludes vibrational zero point. No pressure or
uncertainty supplied. Convert meV/atom to J/mol atoms by multiplying by
96.48533212. Above-hull energies use the authors' full set, including
hypothetical tetragonal Al₂Fe. Do not use as independent formation data.

| Source family | Model crosswalk | Formation (meV/atom) | Above hull (meV/atom) |
|---|---|---:|---:|
| ε cI52 | `CU5ZN8_D82` | −286 | 74.6 |
| ζ aP18(19) | `AL2FE_AP19` family only | −337 | 29.1 |
| η oC24 | `AL5FE2_OC24` family, optimized oP44 | −349 | 1.5 |
| θ mC102 | `AL13FE4_MC102` | −347 | 0 |

- ε: nominal 5/13 Fe; neither temperature-dependent site fractions nor
  experimental high-temperature formation heat follow from this result.
- θ: “Al3Fe” here is Al13Fe4 per Sec. I.A. The −0.347 eV/atom in
  [Fang Table 1, theory row 3, ref. 17](../datasets/2-binary/Al-Fe/evaluated/AL-FE-FORMATION_ENERGY_QUOTED-table-1-theory-Fang2019-held.json)
  is the same datum.
- ζ: do not assign the table energy to an exact 2:1 cell. Sec. II.B
  separately reports a 114-atom cell 29 meV/atom above the hull. Figure 3
  FFFA is close but not proof of identity. For aP19, AA, FA and FF
  carry 5, 6 and 7 Fe per 19; FFFA has 13 Fe per 38. The latter favors
  long-period AFM over FM by 3 meV/atom. The old aP18 AFA magnetic energy
  drop of 26 meV/atom belongs to a different structure. None of the eight
  aP18 assignments was stable. The ±2 μB values initialize random spins,
  not measured moments. The 0.337 experimental composition and quoted
  occupancies need primary refinement checks.
- η: Sec. II.C and Fig. 2 have two channels, each with four Al in three
  repeats, staggered between channels. Three repeats of Al8Fe4 framework
  plus eight channel Al give Al32Fe12. A five-in-four variant costs
  4 meV/atom; channel Fe substitution costs 18 meV/atom and gives 2.2 μB.
  Neither is a reservoir-referenced cost per defect. The 1300 K, 15 ps
  MD illustration shows channel motion, not a quantitative diffusivity.
- The remaining rows distinguish B2, D0₃, metastable compounds and the
  AFMD FCC Fe endpoint. The latter's +80 formation and 80.2 above-hull
  values retain different printed precision. Alternative structures and
  unimplemented phase labels are archival identifiers only.

## Figures and free-energy comparisons

Figure 1 illustrates the original hole and layering, not refined site
coordinates. Figure 2 is a projected occupation map without a calibrated
density scale. Figures 3–4 were read from vector paths on p. 3 using
`pdftocairo -svg -f 3 -l 3 input.pdf mw.svg` (Poppler 26.12.0).
Indices are zero-based XML document order including the root. Use the
pre-transform path coordinates in the CSVs; all axes are linear, y up.

- [Figure 3](MihalkovicWidom2012-fig3.csv): markers 5, 7–12 only; other
  phases are tabulated. Square centers are diagonal midpoints; use triangle
  centroids, not bounding-box centers. x = 151.013685 to 488.497801 spans
  0–1 Fe fraction, y = 544.180435 to 733.172322 spans −0.4 to +0.1 eV/atom
  (zero line 695.34658). Marker 9 is the predicted MoSi₂-type Al₂Fe,
  not observed ζ. Markers 5 and 7 are Al–Fe calculations in foreign
  prototypes. Preserve the hP28 legend versus hP24 prose conflict.
- [Figure 4](MihalkovicWidom2012-fig4.csv): all 6,033 plotted vertices;
  `M` begins a segment, `L` continues it. Black = oP44, red = FFFA,
  green = tI6. Main electronic paths 3588/3590/3592: x 110.107467–290.104208
  maps to −4…14 eV, y 113.726931–239.729341 to 0…4 states/eV/atom.
  Preceding dashed paths give Fermi levels. Inset 3681–3683:
  x 124.505173–196.505433 maps to −2…2 eV relative to each Fermi level,
  y 155.125713–227.125973 to 0…2. It repeats the main data. FFFA's
  electronic trace omits spin polarization. Keep the caption's 0.11 eV
  predicted gap separately. Phonons 3711–3713: x 328.144958–508.145608
  maps to 0…60 meV, same main y frame to 0…0.2 states/meV/atom.
  Trapezoidal areas are within 0.001 of three modes/atom. Preserve
  clipping breaks and slight plotting overshoot. Digits are for tracing,
  not physical accuracy, independent samples or optimization weights.

Sec. III Eq. (2) integrates harmonic DFPT modes including zero point
(minimum supercell edge 8 Å, accurate precision). At 1000 K the authors
report reductions of 38 meV/atom for FFFA versus tI6 and 20 for oP44
against the competing phases. The quoted stabilization temperatures
above 380 and 320 K are model comparisons, not observed transitions.
The first neglects a composition correction (text says “AlFe.cI2” and
“oP19” despite cP2 and aP19 elsewhere). The second compares against
weighted mC102 + tI6; the authors caution that harmonic modes poorly
represent channel diffusion. The statement about excess entropy as low
as 30 K is qualitative, not a numerical entropy anchor. The two quoted
atomic volumes provide no expansion or elastic tensor.

## Citation audit

Numbering on p. 5. DOI metadata checks do not establish data eligibility.

- [1,9] `ContrerasSolorioEtAl1988AlFe`, `SundmanEtAl2009AlFe` (assessments).
- [2,6,11,20] `CorbyBlack1973AlFe`, `ChumakEtAl2010AlFe`,
  `HirataEtAl2008AlFe`, `BurkhardtGrinEllnerPeters1994AlFe` (structures).
- [3,10] [Alloy Database](https://alloy.phys.cmu.edu/published/AlFe)
  and its home page are related, not independent runs. The cited route
  now serves the database app; the legacy directory returned 403. Recover
  a versioned 2012 snapshot before assigning exact coordinates or energies.
- [4,5,18,19,21] `WeinertWatson1998Aluminides`, `KrajciHafner2002Aluminides`,
  `KaptasEtAl2006AlFe`, `LueEtAl2001AlFe`, `ChiEtAl2010AlFe` (electronic
  and magnetic comparisons; [21] is η, [18,19] ζ).
- [7,8,17] `GuEtAl2006AlCoNi`, `WolvertonOzolins2001AlCu`,
  `MihalkovicWidom2007AlCo`. See [Al–Co–Ni](future-sources/Al-Co-Ni.md),
  [Al–Cu](future-sources/Al-Cu.md), [Al–Co](future-sources/Al-Co.md) and
  [Al–Mn](future-sources/Al-Mn.md). No quantitative results for those
  systems in this article.
- [12–16,22,23] `MihalkovicWidom2004Fe`, `KresseHafner1993`,
  `KresseFurthmuller1996`, `Blochl1994PAW`, `KresseJoubert1999PAW`,
  `KresseEtAl1995Phonons`, `AshcroftMermin1976` (methods; [22] also a
  [carbon](future-sources/C.md) lead).
