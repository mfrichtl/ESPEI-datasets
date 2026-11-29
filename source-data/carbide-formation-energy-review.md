# Comparing bomb-derived carbide formation energies

`UM_FORM` stores a formation internal-energy estimate inferred from
combustion calorimetry and a Hess cycle. The measured signal was heat
released by burning a specimen, not heat of direct formation and not
formation Gibbs energy. An indirect cycle can yield a valid formation
energy; it needs consistent reference states and a defensible reduction
of the measured heat to those states.

For \(3M(s)+\mathrm{C(graphite)}\rightarrow M_3\mathrm C(s)\), with
\(M=\mathrm{Fe}\) or \(\mathrm{Mn}\), a model comparison at common \(T,P\)
on a per-mole-of-atoms basis is
\[
\Delta_\mathrm f U_m =
\Delta_\mathrm f H_m-P\Delta_\mathrm f V_m,\qquad
\Delta_\mathrm f X_m=X_m(M_3\mathrm C)-\tfrac34 X_m(M)
-\tfrac14 X_m(\mathrm{graphite}),\quad X=H,V .
\]
Here \(H_m\) is in J/mol atoms, \(V_m\) in m³/mol atoms, and \(P\) in Pa.
For the **final all-solid formation reaction** the \(P\Delta_\mathrm f V_m\)
term is usually small near one atmosphere. The ideal-gas
\(\Delta n_\mathrm{gas}RT\) term there is zero. It is not zero for the
Fe₃C **combustion** step (\(\Delta n_\mathrm{gas}=-2\) per mole of
Fe₃C); in a consistently reduced Hess cycle its gas contribution
cancels against the matching reference legs. Do not apply that term
to the final formation value. Small solid-state \(P\Delta V\) also
does not prove that the bomb and reference legs were consistently
reduced to a common standard state (e.g. oxygen/CO₂ state, products,
auxiliary fuel, and sample corrections). A nominal pressure is not
evidence that those corrections were made.

| `UM_FORM` record | What is usable now | What prevents like-for-like calibration |
| --- | --- | --- |
| **Watasé (1930), Fe₃C: +2.615 kJ/mol atoms at 293.15 K** | A quantitative, labeled historical **\(\Delta_\mathrm f U\)** sensitivity at the source temperature, relative to α-Fe and ordinary graphite. If using \(\Delta_\mathrm f H\) as a proxy, state the condensed-phase approximation and its limits. | The reference pressure/state reduction is not fully documented. The binder means differ by **4.5 kcal/mol Fe₃C** (about **4.71 kJ/mol atoms**); the quoted ±0.1 kcal/mol is for the weighted combustion summary, not a formation uncertainty. This is a reduction of the same eight 1928 burns with adopted Roth oxide heats, not another independent observation or an independent check on Roth's combined recommendation. |
| **Roth–Doepke (1929), Fe₃C: +4.0794 kJ/mol atoms** | Historical magnitude/sign comparison only; the degassed result can be discussed separately from the rejected undegassed artifact and the combined recommendation. | No verified formation temperature. The stored 0 is an index, 400 °C is the degassing temperature, and Watasé's 20 °C is for a different experiment. Do not assign a model state or residual. Verify the longer Roth paper and the underlying reduction before using a numerical target. |
| **Roth (1929), Mn₃C: −17.782 kJ/mol atoms** | Historical comparison for the Mn–C system only. | No verified temperature or Mn allotrope, and no implemented phase here. The specimen required substantial impurity and oxide-product corrections; increasing the assumed fraction oxidized to Mn₃O₄ from 55% to 60% changes the reported heat evolved by 3 kcal/mol formula units. Roth's Mn₃C recommendation reuses this result. |

See the original-source audits for [Watasé](Watase1930-cementite.md)
and [Roth](Roth1929-carbides.md). The three records remain disabled:
ESPEI does not fit custom `UM_FORM`, and its built-in thermochemical
path filters 293.15 K. Do not relabel the raw data as `HM_FORM`, invent
a temperature, or move them above the filter. A detached Watasé
comparison could report a difference without a statistical weight;
using it to calibrate would also require a defensible weighting policy.
No numerical comparison was run here.

For a fixed-Cp model with an affine formation Gibbs correction
\(G_{\rm new}=G_{\rm base}+a+bT\), with \(G\) and \(a\) in J/mol atoms
and \(b\) in J/(mol atoms·K), the correction is \(+a\) in formation
enthalpy and \(-b\) in formation entropy. A formation-energy target
(\(U\), or \(H\) after the appropriate volume correction) can constrain
the enthalpy offset, not the entropy offset. For the latter use
independent absolute entropy or formation-Gibbs evidence with matching
references. No optimization or model evaluation was performed in this review.
