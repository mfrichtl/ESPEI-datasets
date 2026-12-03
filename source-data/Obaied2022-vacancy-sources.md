# Obaied et al. (2022): thermal-vacancy source leads

A. Obaied, I. Roslyakova and M. To Baben, “Including state-of-the-art
physical understanding of thermal vacancies in Calphad models,” *Scientific
Reports* **12**, 13385 (2022), [article](https://doi.org/10.1038/s41598-022-16926-5)
and [supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-022-16926-5/MediaObjects/41598_2022_16926_MOESM1_ESM.docx).
Snapshot SHA-256: PDF `236707c051f19ed16b05b7033ce03c56a65671862805c6b922c7fffe36108c7d`;
supplement `26c452ad5e20483e51e603f594178d34bdb10a469c8e2d9cc07d8ad47e56690c`.
This is a source guide; quantitative extraction and validation are pending.

## What to recover

| System | Locators and provenance to check |
| --- | --- |
| [Fe](future-sources/Fe.md#thermal-vacancies) | Model description and refs. 6, 8, 13, 18–22, 43–45. Use the distinction between vacancy-free and relaxed calorimetry and test high-temperature phase stability. Neither the paper nor supplement fits Fe vacancies. Trace the heat-capacity evidence in Chen–Sundman before treating their unary curves as independent of the existing assessment. |
| [Ag](future-sources/Ag.md) | Figs. 6c–d, 7a, supplementary Fig. S1 and Tables S1–S2. Separate differential dilatometry and the melting-point calibration from the fitted model. Check overlap between Hehenkamp [36] and Mosig et al. [53], and the separate resistivity comparison [S10]. |
| [Al](future-sources/Al.md) | Figs. 2, 4, 7b, 8a, supplementary Figs. S2, S6 and Tables S1–S2. Separate the modified SGTE baseline from atomistic predictions and vacancy measurements; Fig. 8a compares formation Gibbs energies derived from vacancy fractions, so trace shared observations. |
| [Cu](future-sources/Cu.md#thermal-vacancies) | Figs. 3a, 5a, 7c, 8b, supplementary Figs. S3, S7 and Tables S1–S2. Recover original dilatometry and distinguish the fitted melting-point anchor from other temperatures. Do not pool derived free energies with their source fractions. |
| [Ni](future-sources/Ni.md#thermal-vacancies) | Figs. 8c, 9a, supplementary Figs. S4, S9 and Table S2. Compare magnetic and vibrational contributions with Gong et al. [31]; crosswalk dilatometry, quench and positron evidence before using inferred free energies or entropies. |
| [Ti](future-sources/Ti.md) | Supplementary Figs. S5 and S11 and Table S2. Verify β-Ti range, heat-capacity cutoff and source of the vacancy calibration; the main-text Methods list of DFT series does not include Ti. |
| [W](future-sources/W.md#thermal-vacancies) | Figs. 6a–b, 9b, supplementary Fig. S10 and Tables S1–S2. Crosswalk Franke, Tang–Zhang and Zhang et al. and their shared observations, including the Table S1 comparison attributed to Chekhovskoi [S8]. |
| [Zn](future-sources/Zn.md) | Figs. 3b, 5b, supplementary Fig. S8 and Table S2. FCC is metastable. Reconcile the stated averaging of coefficients from other FCC metals with the Table S2 values and coupling parameter before replay. No measured FCC vacancy fraction is supplied. |
| [Cu–Zn](future-sources/Cu-Zn.md) | Supplementary Figs. S12–S13 compare predicted Cp and phase equilibria after changing the unary models. Main text says Cu–20% Zn; supplement text and S12 caption say 30% Zn. Verify composition, basis and the SGTE binary seed before replay. The supplement says experimental Cp is missing for the illustrated comparison. |

Table S1 separates original 0 K DFT reductions from literature values;
the latter need their primary sources, temperature conventions and
observables checked. Table S2 contains model coefficients. The authors
state that the underlying data are available on reasonable request.

## Secondary model and data guides

- [Kraftmakher (1998)](Kraftmakher1998-vacancies.md) [6] reviews vacancy
  calorimetry and dilatometry. The audit preserves its calorimetric
  vacancy models and entropy bounds; the specific melting-point
  anchors adopted by Obaied still need a primary-source crosswalk.
- [Rogal et al. (2014)](https://doi.org/10.1002/pssb.201350155) [8] and
  [Freysoldt et al. (2014)](https://doi.org/10.1103/RevModPhys.86.253) [27]
  review point-defect thermodynamics and first-principles methods. Check
  formation-energy references and how calculated entropies enter a fit.
- [Abe–Hashimoto–Shimono (2018)](https://doi.org/10.2320/matertrans.M2017328)
  [18], [Guan–Liu (2017)](https://doi.org/10.1016/j.scriptamat.2017.02.002)
  [19], [Franke (2014)](https://doi.org/10.1007/s11669-014-0348-0) [20],
  [Dinsdale–Khvan–Watson (2014)](https://doi.org/10.1179/1743284714Y.0000000589)
  [22], and [Ågren–Hillert (2019)](https://doi.org/10.1016/j.calphad.2019.101666)
  [43] are CEF comparisons. Check site versus atom normalization, near-empty
  stability, volume treatment and host dependence. Abe's English paper
  revises the 2017 Japanese version; crosswalk the equations before reuse.
  The [FCC vacancy-complex model](https://doi.org/10.1016/j.calphad.2018.08.010)
  [40] treats a separate observable from isolated vacancies.
- [Dinsdale (1991)](https://doi.org/10.1016/0364-5916(91)90030-N) [44],
  [Sundman et al. (2020)](https://doi.org/10.1016/j.calphad.2020.101737)
  [45], and [Schick et al. (2019)](https://doi.org/10.1007/s11669-019-00708-0)
  [23] provide evaluated unary references, a high-temperature extrapolation
  model, and a treatment of inherited heat-capacity artifacts, respectively.
- Other assessment leads include [Cr](future-sources/Cr.md) segmented
  regression [15] and [Mo–Nb–Ta–W](future-sources/Mo-Nb-Ta-W.md) phase
  stability [17]. References [24–25] are tracked under [Al–Ni](future-sources/Al-Ni.md),
  [Cu–Sn](future-sources/Cu-Sn.md) and [Al–Fe](future-sources/Al-Fe.md).
  The [Fe–Ni checklist](future-sources/Fe-Ni.md) tracks the inconsistent
  citation details for Ni₃Fe [46].
