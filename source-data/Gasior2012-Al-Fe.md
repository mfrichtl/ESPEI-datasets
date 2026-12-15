# Gąsior, Dębski & Moser (2012) — Al–Fe formation calorimetry

W. Gąsior, A. Dębski and Z. Moser, “Formation enthalpy of intermetallic
phases from Al–Fe system measured with solution calorimetric method,”
*Intermetallics* **24**, 99–105, [DOI 10.1016/j.intermet.2012.02.001](https://doi.org/10.1016/j.intermet.2012.02.001);
BibTeX `GasiorDebskiMoser2012AlFe`. The supplied publisher PDF
(printed p. 99 = PDF p. 1) has SHA-256
`63ea7da47621b852efccb14210e3f7a0c290650750887842ec451d7cfe734284`.

## Calorimetry and specimen state

| Record | Initial T (K) | Drops | Mean drop heat | Mean formation enthalpy | Reported SD (drop / formation) |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Table 5, ζ specimen](../datasets/2-binary/Al-Fe/evaluated/AL-FE-HM_FORM_SPECIMEN-Gasior2012-table-5-held.json) | 298 | 5 | 29.8 | −27.8 | 1.9 / 1.9 |
| [Table 6, η specimen](../datasets/2-binary/Al-Fe/evaluated/AL-FE-HM_FORM_SPECIMEN-Gasior2012-table-6-held.json) | 300 | 6 | 38.1 | −30.5 | 1.7 / 1.7 |

All heats and scatter are in kJ/mol atoms. [Tables 5–6](Gasior2012-tables-5-6.csv)
(p. 103 / PDF p. 5) preserve each drop and its derived formation value,
the printed averages, and the run-to-run sample standard deviations. The
reported scatter does not include a documented total uncertainty budget.
The two JSONs store the means in J/mol atoms (multiply by 1000) and the
as-printed drops and scatter in source metadata. The drops, their derived
values, and their means share the same measurements. Table 7 and Fig. 6
repeat the authors' two means.

The alloys were melted at 1873 K under high-purity Ar, mixed in alumina
crucibles, and furnace-cooled. Table 1 (p. 102 / PDF p. 4) lists 99.99 mass%
Al and 99.97 mass% Fe starting metals. The liquid Al bath was at
1271 ± 2 K for both series. The formation temperature is the initial
temperature of each solid specimen. Pressure is unreported.

- **ζ (`AL2FE_AP19`):** Figs. 3 and 5 (p. 101 / PDF p. 3) show η-family
  inclusions in the ζ specimen. [Table 3](Gasior2012-tables-2-3.csv)
  reports 64.67–65.22 at.% Al for the matrix and three inclusion assays
  at 68.75–69.36 at.% Al. A fourth point labelled “Inclusions” is
  64.91 at.% Al, within the matrix range. The paper calls the inclusion
  effect small but gives no phase fraction or correction for the dropped
  pieces. Table 7 lists the rounded alloy label Al₀.₆₇Fe₀.₃₃; neither it
  nor the local EDS gives the bulk composition of any drop.
- **η (`AL5FE2_OC24` family):** Fig. 2 (p. 100 / PDF p. 2) identifies
  dark areas as pores; Fig. 4 and [Table 2](Gasior2012-tables-2-3.csv)
  show the parent diffraction pattern and two EDS zones at 69.21 and
  69.15 at.% Al. Table 7 lists Al₀.₇₁Fe₀.₂₉. The available microscopy
  and diffraction establish the η-family assignment, but do not resolve
  the order or phase fractions of the furnace-cooled pieces at 300 K;
  compare [Hamada's ordered-phase evidence](Hamada2021-Al-Fe.md).

[Table 4](Gasior2012-table-4.csv) preserves the two measured lattice
triplets and two quoted comparisons, including citations as printed.
The text points to [36,37], whereas the comparison rows cite [37,38].
[36] is Ellner–Mayer (`EllnerMayer1992AlFe`), [37] is Bastin et al.,
and [38] is a Watson private communication associated with an energy
value in Table 7. These locators require reconciliation before reusing
the two literature rows. The introductory `aP18`/`hP28` labels and the
`Al2Fe5` spelling in §4 do not change the phase crosswalk. Neither the
cell dimensions nor local EDS identify CEF site fractions or equilibrium
tie-line endpoints. The archive uses no `solver` or endmember assignment.

## Eq. 1 and the shared Fe reference

The authors' Hess cycle for forming one mole of specimen atoms is

$$
x_{\mathrm{Al}}\,\mathrm{Al(fcc},T_0)
+x_{\mathrm{Fe}}\,\mathrm{Fe(bcc},T_0)
\longrightarrow \mathrm{Al}_{x_{\mathrm{Al}}}\mathrm{Fe}_{x_{\mathrm{Fe}}}(\mathrm{s},T_0).
$$

The product denotes the dropped solid specimen on a bulk atom basis.
Equation 1 (p. 100 / PDF p. 2; definitions on p. 102 / PDF p. 4) is

$$
\Delta_{\mathrm f}H(T_0)=x_{\mathrm{Al}}q_{\mathrm{Al}}
+ x_{\mathrm{Fe}}q_{\mathrm{Fe}}-q_{\mathrm{specimen}},
\qquad x_{\mathrm{Al}}+x_{\mathrm{Fe}}=1.
$$

The \(x_i\) are elemental atom fractions. Each \(q\) is a dissolution
heat per mole of atoms of the material dropped, with its initial state
at \(T_0\) and a common dilute final bath state at the bath temperature.
The Al leg heats and melts FCC Al into liquid Al; ten room-temperature
Al drops set the calorimeter constant. The Fe leg dissolves BCC Fe into
dilute liquid Al. The liquid Al bath is an intermediate in the cycle;
neither pure liquid Al nor dissolved Fe is the standard for the reported
formation values.

The Al–Fe paper quotes −120 kJ/g-atom Fe at 1273 K from [34],
[Gąsior, Moser & Dębski (2009)](https://doi.org/10.1016/j.jallcom.2009.07.160)
(`GasiorMoserDebski2009FeNi`), a FeNi₃-region study. Its full text and
original Fe drop details were not recovered.
[Gąsior & Dębski's Fe–Ni–Ti paper](https://doi.org/10.2478/v10172-012-0122-4),
§2 and Table 2 (pp. 1098, 1100 / PDF pp. 4, 6,
[inspected copy](https://bibliotekanauki.pl/articles/356183.pdf), SHA-256
`dfdafb2828f47285dc5af771146faf43255f6a08cc8a8509c48e4831d6633033`),
confirms the lineage as its ref. [25]: −120.0 ± 0.7 kJ/g-atom Fe at
1273 ± 2 K. It uses room-temperature solid elemental references and
SGTE thermochemical inputs. This corroborates the citation; it does not
supply this Al–Fe run's calibration or an independent formation result.
Both Al–Fe series share the quoted Fe reference.

The eleven printed pairs imply \(q_{\mathrm{specimen}}+\Delta_{\mathrm f}H\)
of 2.0–2.1 kJ/mol atoms for ζ and 7.6–7.7 for η. A literal substitution
of −120 for \(q_{\mathrm{Fe}}\) and the rounded Table 7 compositions into
Eq. 1 with the printed means would require \(q_{\mathrm{Al}}\) of about
62.1 and 59.7 kJ/mol Al, respectively. These are algebraic implications,
with no evidence that they are the authors' calibration values. The paper
does not tabulate the Al calibration heats, the precise alloy fractions
used in the reduction, or any 1273-to-1271 K or Fe reference correction.
The individual reductions cannot be reproduced independently; preserve
the published signs and results without substituting an assumed correction.

**Selection:** Both means are held under the archival `HM_FORM_SPECIMEN`
output. The ζ record describes a mixed specimen, and the η record
cannot yet be assigned to a disordered or ordered branch. Neither can
serve as a phase-specific formation anchor. To revisit them, recover the
original Fe reference and per-run Al calibration/reduction, a bulk assay
and quantitative phase fractions for ζ, and phase-resolved diffraction
or thermal history for the η pieces. Retain 298 K for ζ; any later workflow
must evaluate the stated solid references at the measured temperature.

## Citation and overlap audit

- **Primary thermochemistry:** Table 7 gives [8] Breuer et al.
  (`BreuerEtAl2001AlFeNi`), [9] Rzyman et al. (`RzymanEtAl2000AlFe`;
  Table 7 prints 2001), and [10] Feutelais et al. (`FeutelaisEtAl2001AlFe`).
  The journal gives 913–918 for [8], whereas ref. [8] prints 1865–1867.
  Its 1073 K results are listed against liquid Al and FCC Fe. Earlier
  Al-rich values [12] Oelsen–Middel come through [11] Kubaschewski–Dench,
  whose own validation trials must be separated. Biltz [13], Ferro [14],
  and Meschel/Kleppa [15–17] are separate leads; verify specimen identity
  and whether the latter entries repeat runs.
- **Activities and derived enthalpies:** [1] Eldridge–Komarek (Table 7
  says “Eldrich” and includes an Al₀.₆₇Fe₀.₂₃ label that does not sum to one),
  [2] `RadcliffeAverbachCohen1961FeAl`, [3] Kleykamp–Glasbrenner, and
  [5] `BenczeEtAl2003AlFe` require the original measurements and
  temperature-dependent reductions. [6] `BenczeEtAl2006AlFeNi` is a
  ternary study; check the lineage of the single binary value quoted
  under [6]. [4] `BeltonFruehan1969` and [7] Ichise et al. are existing
  source leads. No Table 7 value from another study was duplicated as a
  primary record.
- **Models and source guides:** [18–21] give Ansara/COST and Fries–Jantzen
  assessments (the Table 7 Ansara values are quoted through [21]);
  [22] Chang–Neumann comes through [39] Gomozov et al.; verify its
  bibliographic locator and provenance before using the row. Fig. 6
  highlights one Al-FCC/Fe-FCC branch of [23] Lechermann et al.; Table 7
  also lists BCC references and separate spin states. [24] Maugis et al.,
  [25] Gonzales-Ormeño et al., and [26] de Boer et al. are calculations.
  Trace original structures, elemental standards and magnetic treatments
  before quantitative comparison. Fig. 1 redraws [27–28], the
  `KattnerBurton1993AlFe`/Massalski diagram evidence; [29–33] are model
  comparisons, including the existing Du, Sundman and
  `JacobsSchmidFetzer2009AlFe` leads.
- **Method:** [35] Moser et al. describes the apparatus in its Ni–Ti
  calorimetry study; Maciąg et al. (2011) describes pure-Al calibration
  assumptions separately. See the [Al–Fe checklist](future-sources/Al-Fe.md)
  and the linked systems for follow-up.
