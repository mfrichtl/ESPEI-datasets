# Campbell (1961): Al₄C₃ formation from capillary-vessel measurements

C. S. Campbell, “The Free Energy of Formation of Aluminum Carbide,”
appendix to [Gross et al. (1961)](Gross1961-Al-Fe.md), *Physical Chemistry of
Process Metallurgy*, Part I, Interscience, pp. 412–416 (PDF pp. 10–14),
`Campbell1961Al4C3`. Inspected scan SHA-256
`7ffa89921a80e05bf77ca07be78cd8d92787a54c2e0fadda97a7dc0826ed1d60`.

## Measurement and references

Campbell reacted aluminum carbide over residual graphite with AlF₃ in
the 920 °C capillary vessel and compared AlF vapor against pure liquid
Al. The 1500 °C hold was preparation, not a second measurement. No
total pressure is reported. The table below summarizes the printed
condensate Al/Pb mass ratios archived in the
[activity record](../datasets/2-binary/Al-C/evaluated/AL-C-ACTIVITY_AL_CARBIDE-Campbell1961-appendix.json).
The two carbide reductions use the same batch of 40 successful runs.
Residual graphite was generally of order 0.1%; no separate free-Al assay
is reported. No individual runs are numbered or tabulated.

| Series or reduction | Printed mass ratio | Number of runs |
|---|---:|---:|
| Pure liquid Al | \(1.92\pm0.004\) | 13 |
| Carbide, total Al in Cu | \(0.18_2\pm0.006_7\) | 40 |
| Carbide, hottest zone only | \(0.14_2\pm0.0072\) | Same 40 |
| Carbide, adopted | 0.155 | Weighted judgment from both reductions |

The reported carbide mean errors are 4–5% and the single-run random error
about 25%. For the pure-Al ratio p. 414 also prints a single-run mean
deviation of 0.138 (about 7%); the relation between this dispersion and
the printed 0.004 is unclear. Preserve both without choosing an activity
weight. The pure-Al mean 1.92 is the same calibration reported by Gross
et al. for their 920 °C series.

For matched Pb normalization, the ratio of Al/Pb mass ratios \(q\)
represents the ratio of AlF reaction pressures. With graphite as the
carbon standard and unit activity of the carbide, the equations are

$$
a_{\rm Al}=\left(\frac{q_{\rm carbide}}{q_{\rm Al(l)}}\right)^{3/2},
\qquad
\Delta_{\rm f}G(T)=4RT\ln a_{\rm Al},
\qquad
4\,\mathrm{Al}(l)+3\,\mathrm{C}(\mathrm{graphite})\to \mathrm{Al_4C_3}(s).
$$

The ratio gives 0.02294, consistent with the reported 0.023.
Using 0.023 and 1193.15 K gives −35.78 kcal per mole of formula units,
consistent with −35,800 cal in the appendix. The abstract prints
\(\Delta G_{1192}=+35.8\) kcal; the appendix's formation sign and its
1193 K subscript agree with the activity and the 920 °C experiment.
Furukawa et al. (1965), §6 Eq. (10), quote the **reverse** reaction with
+35.8 kcal mol⁻¹ and replot a reduction of this same datum in Fig. 5b.
The reporting offsets −1200 and +2300 cal are asymmetric systematic
changes from alternative ratios, not independent measurements or a
standard deviation.

## Thermal reduction

The appendix derives \(\Delta_{\rm f}H^\circ=-36\pm3\) kcal/mol formula
from the Gibbs observation using tabulated Al and C enthalpy/entropy
functions, an adopted carbide entropy of \(31.3\pm2.5\) cal/(mol formula·K),
and the following carbide heat-capacity continuation:

$$
C_p(T)=
\begin{cases}
24.08 + 0.0316T, & \text{lower expression, extended to }650\ {\rm K},\\
41.70 + 0.0045T, & \text{upper continuation above the join}.
\end{cases}
$$

\(T\) is in K and \(C_p\) is in cal/(mol formula·K); the expressions
give 44.62 and 44.625 at the join. The upper expression gives
47.1 cal/(mol formula·K) at 1200 K, or 6.73 cal/(mol atoms·K), compared
with the rounded 6.7 reported. The source does not specify a separate
temperature or pressure for its \(\Delta_{\rm f}H^\circ\) entry.
Use 4.184 J/cal for archival conversions. For a later molar-atom model
comparison, divide formula-molar energies by seven once and preserve
the elemental phase references.

All four [Al–C records](../datasets/2-binary/Al-C/evaluated/) are disabled.
The phase label `AL4C3` denotes the source compound only. There is no
implemented shared phase or selected fitting workflow for this activity,
and the Gibbs value, enthalpy estimate and inferred heat capacity must not
be counted as independent measurements. No elasticity, volume or expansion
values are printed.

## Citation and overlap audit

- [1] Meichsner–Roth, *Z. Elektrochem.* **40**, 19 (1934), is the primary
  combustion lead. The quoted ~−21 kcal/mol and Roth's ~−40 kcal/mol
  (1942 reevaluation with an updated alumina heat) share the same
  combustion evidence. The 1942 original citation remains unresolved.
- [2] `KubaschewskiEvans1958` is the adopted carbide entropy and one of
  the older formation estimates. [3]
  [NBS Circular 500](https://doi.org/10.6028/NBS.CIRC.500) is the other
  compilation, cited as 1951; the bound volume is cataloged as 1952.
  Trace the individual table leaves and inputs. These older reductions
  remain comparisons.
- [4] `Kelley1949`, Bulletin 476, supplies the lower carbide heat-capacity
  expression and elemental heat-content inputs. [5] `Kelley1950Bulletin477`
  supplies elemental entropies. See the [Al–C checklist](future-sources/Al-C.md)
  for these sources and later independent calorimetry.
