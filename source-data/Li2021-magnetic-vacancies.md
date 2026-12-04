# Li–Fu–Schneider (2021): magnetic effects on vacancy formation in Fe and Ni

K. Li, C.-C. Fu and A. Schneider, *Phys. Rev. B* **104**, 104406
([DOI](https://doi.org/10.1103/PhysRevB.104.104406), [preprint](https://arxiv.org/abs/2108.02440)),
`LiFuSchneider2021VacancyMagnetism`. The supplied published PDF has 12
pages, printed 104406-1 through 104406-12. SHA-256:
`602b27a045ccb5e46e5bf4005a135dcfb87e369b530f595687c4c31941faf2ed`.
The [publisher supplement, ref. 80](https://link.aps.org/supplemental/10.1103/PhysRevB.104.104406)
was not recovered via the publisher link; the arXiv PDF and HAL file listing
did not supply it. The full EIM coefficients, definition of the spin-integration
measure, magnon scaling and Monte Carlo free-energy details still need a
supplement check. No EIM or thermodynamic assessment was fitted or rerun.

## Vacancy formation basis and what can be used

Eq. (2) uses \(E_f=E_{\mathrm{tot,V}}-(N-1)E_{\mathrm{tot,0}}/N\).
The vacancy cell has \(N-1\) atoms on \(N\) sites; the removed atom returns
to the perfect parent of the same element, structure and magnetic state.
The free-energy difference in Eq. (10) uses the same reservoir. Reported
defect energies are eV per isolated monovacancy; \(S_f/k_{\mathrm B}\)
is per vacancy event, equivalent to \(S_f/R\) per mole of events.
The paper does not specify a numerical equilibrium pressure. Eq. (1),
\(c_v=\exp[-G_f/(k_{\mathrm B}T)]\), is the dilute site fraction;
it uses the **nonconfigurational** formation free energy. Site mixing is
already implicit in this concentration law and must not be added to \(G_f\).

The FCC calculations use PAW/VASP with 3d and 4s valence, 400 eV cutoff,
0.1 eV smearing, and predominantly PBE. Ordered collinear structures
were fully relaxed; disordered states retain atomic positions from the
collinear ground state while cell shape and volume relax. Vacancy
calculations used 108/128 sites for relaxed spins or 54/72 for constrained
spins. Static magnetic special quasirandom structures (`mSQS`) represent
disorder with optimized moments at 0 K; they are different from thermal PM
averaging. The FCC effective interaction models (EIMs) are new; the BCC
EIM is explicitly reused from [Schneider et al. [24]](Schneider2020-bcc-iron-diffusion.md).
Treat the BCC model outputs as shared lineage, retaining differences
between the reported values and spin treatments.

Eq. (3) combines onsite \(\varepsilon_i+A_iM_i^2+B_iM_i^4\) and
exchange \(J_{ij}\mathbf M_i\cdot\mathbf M_j\), weighted by the site
occupancies, with exchanges through the fourth shell. The parameters
distinguish bulk and the first two neighbor shells of an isolated vacancy.
GH permits changes in spin magnitude and direction; CH fixes magnitudes
at ground-state values. The supercells have 16,384 FCC or 16,000 BCC
sites. In the ideal PM onsite-only approximation (Eqs. 5–10), let
\(z_i=\int \exp[-(A_iM_i^2+B_iM_i^4)/(k_{\mathrm B}T)]\,d\mathbf M_i\),
\(g_i=-k_{\mathrm B}T\ln z_i\), and
\(G_f^{\mathrm{mag}}=\sum_{i=1,2}n_i(g_i-g_0)\) for the shell-dependent
part; \(n_i\) is the shell coordination and 0 denotes bulk. Spin
directions cancel in this ideal PM difference. The model energy and
free energy in Table IV include the reference formation energy:
\(G_f^{\mathrm{mag}}=E_f^{\mathrm{mag}}-TS_f^{\mathrm{mag}}\).
They omit vibrational, electronic-thermal and other nonmagnetic entropy.
The name “magnetic-model energy” in the archive preserves that distinction
from either a pure magnetic **increment** or a full formation free energy.

| System at 1500 K (Table IV) | \(E_f^{\mathrm{mag}}\), eV | \(G_f^{\mathrm{mag}}\), eV | \((E-G)/(k_{\mathrm B}T)\), approximate |
| --- | ---: | ---: | ---: |
| BCC Fe | 2.00 | 2.03 | −0.23 |
| FCC Fe | 1.85 | 1.78 | +0.54 |
| FCC Ni | 1.48 | 1.50 | −0.15 |

The last column is an arithmetic check on rounded table values, not an
independent entropy observation; Fig. 4c displays the model entropy directly.
BCC Fe's −0.17 eV PM free-energy shift relative to 2.20 eV in the FM
ground-state model is mainly associated with loss of exchange ordering.
It can inform a **magnetic correction**. The small PM slope and magnetic
entropy do not determine total PM formation entropy, and the paper gives
no independent δ-resolved measurement or full δ temperature series.
In particular, 1500 K is a BCC model evaluation, not a measurement of
stable δ-Fe. The 1.59 eV BCC mSQS (Table III) is not the 2.00 eV
1500 K EIM energy. Neither the mSQS number nor the 2.00 eV PM value
should be silently substituted for the positron-inferred formation
enthalpy. [Hatcher's \(2.1k_{\mathrm B}\)](Hatcher1979-vacancy-entropy.md)
is a different, harmonic nonconfigurational α-Fe calculation and has no
independent δ calibration here.

FCC Fe and Ni show a continued PM free-energy slope in GH with opposite
signs; the fixed-magnitude CH versions saturate. The Ruch Eq. (11) uses
\((G_f^{\mathrm{mag}}(T)-G_f^{\mathrm{mag}}(0))/
(G_f^{\mathrm{mag}}(\mathrm{PM})-G_f^{\mathrm{mag}}(0))=1-S^2\),
where \(S\) is long-range magnetic order. A plateau reference is
plausible for this BCC model but ambiguous for the FCC systems. Li's
FCC Fe GH transition is 220 K. The 67 K comparator [37] comes from
50–60 nm FCC Fe precipitates in Cu at ambient pressure, according to
the original abstract. It does not establish a transition temperature
for bulk pure FCC Fe.

For Fig. 5, the PBE harmonic FM Ni entropy \(2.15k_{\mathrm B}\) is
used at every temperature as a model input. The plotted combined
prediction uses \(G_f=G_f^{\mathrm{mag}}(T)-T S_f^{\mathrm{vib}}\);
vibration-only uses \(G_f^{\mathrm{mag}}(0)-TS_f^{\mathrm{vib}}\)
and magnetic-only uses \(G_f^{\mathrm{mag}}(T)\). The two LDA alternatives
shift the ground-state energy to 1.65 and 2.02 eV and use 0.43 and
0.44 \(k_{\mathrm B}\) at the respective LDA and PBE cell sizes while
retaining the GH magnetic change. Both neglect magnon–phonon coupling
and explicit anharmonicity. The authors' comparison to Scholz's
\(3.3\pm0.5\,k_{\mathrm B}\) concerns an experimentally inferred **total**
entropy. The Figure 5 log base is verified as base 10: at 1000 K the
PBE vibration-only law gives \((2.15-1.43/(k_{\mathrm B}1000\,\mathrm K))
/\ln 10\simeq-6.27\), matching the plotted trace.

## Transcription and digitization

- [Calculated values](Li2021-calculated-values.csv) transcribes Tables I–V
  and key stated comparison-model inputs in §IV. A dash is missing, not
  zero; the Table I DFT Noncol-AF cell is absent. Table V PM exchange
  entries are printed “≈0”; the JSON uses numeric zero with row flags.
  The printed Table V totals repeat Table IV and are only archived there
  as JSON. The rounded components do not sum exactly for some FCC rows;
  the printed totals and components are retained. Table IV labels the
  1.84 eV FCC Fe model value AFD; Table III/Fig. 4 give 1.83 eV for the
  collinear AFD reference, and §IV C 2 gives a 0.01 eV higher vacancy
  cost in the lower bulk-energy EIM spin spiral. The printed label,
  distinct references and reported differences are all preserved.
- [Secondary values](Li2021-comparisons.csv) retains the values as
  attributed. In particular, the 1.60/1.53 eV in Table IV are correlated
  [Schaefer reductions](Schaefer1977-iron-vacancies.md#reported-reductions-and-arithmetic),
  and 2.0/1.79 eV are the distinct samples/reductions in
  [De Schepper](DeSchepper1983-iron-vacancies.md). Table IV has no new
  experimental row. It also repeats [Matter](Matter1979-positron-angular-correlation.md#tables-and-shared-comparisons)
  and [Schulte](Schulte1978-positron-annihilation.md) FCC results; they
  should be used via their primary archives. Ref. [31] points to the
  [Maier proceedings](Maier1978-bcc-positron-annihilation.md), not a
  new detector calibration or a separate δ-only enthalpy in this paper.
- [Figure pixels](Li2021-figure-pixels.csv) and
  [axis calibration](Li2021-axis-calibration.csv) use the embedded images
  extracted in their PDF order with `pdfimages -png -f 4 -l 9` (image
  indices 0–7, pixel centers counted from the top left, y down).
  The calibration is \(v=v_1+(p-p_1)(v_2-v_1)/(p_2-p_1)\) on each axis.
  Rows distinguish visible marker centers and samples of calculated traces.
  For trace samples, choose distinct colored stroke centers on selected
  columns, omitting legends, axes, guides, and unresolved intersections;
  dashed Fig. 8 traces retain visible strokes only. Use the digitizer
  precision in the CSV for replay, not as source uncertainty.
  Fig. 1 preserves the new DFT and EIM evidence; the blue curve is from
  [55] and is not re-archived as primary. Fig. 2 retains traces of the
  bulk spin statistics, and Fig. 3 retains readable DFT markers. At the
  Fig. 3 limits and crowded intersections, clipped or indistinguishable
  markers remain unassigned. The Figure 4 GH curves are the reference
  source; their duplicates in Figs. 6–7 are not resampled. The CH
  abscissa in Fig. 6 is \(T_{\rm plotted}=T_{\rm CH}
  T_{\rm trans,GH}/T_{\rm trans,CH}\), and is marked as a rescaled
  coordinate. Use Fig. 7 simplified-model points as related alternate
  model results and not independent evidence. Fig. 8 plots local
  polynomial energy, not a formation energy or a 1000 K state;
  the horizontal line indicates \(k_{\mathrm B}T\) at 1000 K.
- Fig. 5 uses \(x=1000\,\mathrm K/T\), \(y=\log_{10}c_v\);
  JSON model values use \(T=1000/x\) K and \(c_v=10^y\).
  The distinct green centers retained in the CSV are an unassigned subset:
  the plot puts [98,100–102] behind a single symbol, some points overlap,
  and [102] includes secondary comparisons. The pooled points are excluded
  from JSON and any assessment comparison pending primary attribution.
  Track Scholz's \(E_f\), entropy, and individual dilatometry markers as
  related evidence; the quoted Ni slope ranges depend on the temperature
  subset. The prose calls 1.48 eV “higher” than the recommended 1.79 eV;
  the printed values have the opposite ordering and were not corrected.

Records are disabled: the custom defect, spin-constrained, and magnetic
component observables have no corresponding stock ESPEI likelihood here.
The files retain the original eV, meV or \(k_\mathrm B\) basis; the
moment variable is in \(\mu_\mathrm B\). Conditions of `-1` are indexing
placeholders for an unreported state or non-thermodynamic abscissa.
Temperatures of 0 K on the static DFT data are explicit.
The inputs, EIM curves, their thermodynamic derivatives, and the model
variants for a given structure are related; archive size does not imply
independent constraints.

## Citation and overlap audit

- **Fe model lineage:** [18](https://doi.org/10.1016/j.actamat.2009.11.041)
  and [19](https://doi.org/10.1016/j.actamat.2014.01.025) are BCC formation/
  diffusion calculations, [20](https://doi.org/10.1103/PhysRevB.92.184102)
  is Sandberg's separate spin-disorder model,
  [21](https://doi.org/10.1016/j.jnucmat.2015.12.005) Wen–Woo treats spin–lattice effects,
  [22](https://doi.org/10.1103/PhysRevB.98.064105) and
  [23](https://doi.org/10.1103/PhysRevB.102.144101) treat disordered or
  high-temperature BCC Fe, and [24](https://doi.org/10.1103/PhysRevLett.124.215901)
  supplies the reused BCC EIM. [92](https://doi.org/10.1103/PhysRevB.65.024103)
  is the separate PW91 comparator (volume 65, article 024103; check
  edition rather than the year printed by Li). [9](https://doi.org/10.1016/0001-6160%2888%2990127-7)
  measures self-diffusion and isotope effect; activation includes migration.
- **FCC Fe:** [37](https://doi.org/10.1103/PhysRevB.50.3532) is
  neutron diffraction on Fe precipitates in a Cu single crystal;
  recover pressure and matrix/precipitate strain before comparing
  the pressure series. [55](https://doi.org/10.1039/C4CP01366B)
  is the prior Fe–Ni magnetic model reused for Table I/Fig. 1.
  [62](https://doi.org/10.1103/PhysRevB.93.054111) is the PM vacancy
  calculation and [93](https://doi.org/10.1103/PhysRevB.85.174111)
  the ordered-state point-defect comparator. [25–28] and
  [63](https://doi.org/10.1103/PhysRevB.102.014402) address spin
  fluctuations/ab-initio magnetic treatments; no new measurement follows
  from their reuse. The [2022 Fe–Ni continuation](https://doi.org/10.1103/PhysRevB.106.024106)
  is a distinct alloy model.
- **Experimental crosswalk:** [29], [30], [31], [33] and [96] already
  have Fe source audits. [32](https://doi.org/10.1088/0305-4608/8/5/001)
  is Kim–Buyers; [97](https://doi.org/10.1002/pssa.2211020104)
  is Schaefer's review, requiring a primary provenance check for its
  1.81/1.74 eV pair. [38](https://doi.org/10.1103/PhysRevB.6.4250)
  contains BCC Fe and FCC Ni Curie comparators under pressure. [95]
  Bandyopadhyay–Gupta is a Ni lattice-parameter compilation.
- **Ni evidence:** [5](https://doi.org/10.1103/PhysRevB.97.214106)
  contrasts anharmonic calculations with several of the same Ni sources.
  Ullmaier et al. [6] (*Atomic Defects in Metals*, Landolt–Börnstein 25)
  is the evaluated 1.79 eV recommendation; Smedskjaer et al.
  [34](https://doi.org/10.1088/0305-4608/11/11/005) discusses the spread
  among techniques. [35](https://doi.org/10.1016/0375-9601%2889%2990805-0)
  supplies two reported estimates, and [36](https://doi.org/10.1016/S1359-6454%2897%2900112-2)
  includes pure Ni and separate Ni–C specimens.
  [39](https://doi.org/10.1016/j.jnucmat.2010.08.003) Tucker et al. and
  [103](https://doi.org/10.1103/PhysRevB.85.144118) provide prior
  DFT functional comparisons. Fig. 5 combines Scholz [98]
  ([ISBN 9783898733342](https://cuvillier.de/en/shop/publications/3412-messungen-der-absoluten-leerstellenkonzentration-in-nickel-und-geordneten-intermetallischen-nickel-legierungen-mit-einem-differentialdilatometer)),
  [100](https://doi.org/10.1051/rphysap:0197700120120181500),
  [101](https://doi.org/10.1016/0022-3115%2878%2990293-3) and
  [102](https://doi.org/10.1063/1.4867543). Li lists Scholz as 2001
  (also used by Gong); Obaied cites 2002. Verify defense and publication
  dates and exact pure-Ni subset from the thesis. [99] is the earlier
  Wycisk–Feller-Kniepmeier publication; check specimen overlap with [101].
- The other citations support methods (e.g., [47–54,59] for disordered
  spins, [64–72] for DFT and phonons, [74–75] for beyond-harmonic defects
  and [80–85] for simulation/free energy), spin-spiral/ground-state context
  [86–91,94,105], or transport interpretations. None is an extra
  experimental vacancy observation in this paper. Follow-up leads are
  indexed in the [Fe](future-sources/Fe.md#thermal-vacancies),
  [Ni](future-sources/Ni.md#thermal-vacancies),
  [Fe–Ni](future-sources/Fe-Ni.md), [Cu–Fe](future-sources/Cu-Fe.md),
  [Co](future-sources/Co.md), [C–Ni](future-sources/C-Ni.md) and
  [Cr–Ni](future-sources/Cr-Ni.md) checklists.
