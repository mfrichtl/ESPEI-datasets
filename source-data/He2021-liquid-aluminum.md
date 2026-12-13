# He et al. (2021): published unary liquid Al model

[He, Kaplan, Mao and Selleby (2021)](https://doi.org/10.1016/j.calphad.2021.102250),
*Calphad* **72**, 102250, `HeKaplanMaoSelleby2021AlC`. The supplied
PDF SHA-256 is `50980b910c2a1473acde604dc54e2d35ddf00727c6c65ca4909c7e36e00e9257`.
Rendered Table 4, printed and PDF p. 9, lists the pure Al liquid-amorphous
endmember under \((\mathrm{Al},\mathrm C)\), on a one-mole-Al basis.
The [model JSON](../datasets/1-unary/Al/evaluated/AL-GIBBS_MODEL_EINSTEIN_TEMPERATURE-LIQUID-He2021-table-4.json)
preserves its printed coefficients and reference conventions. There is
no pressure dependence in this equation.

Section 3.2.1, Eqs. (8), (11), (13) and (14), define the model. The
Table 4 auxiliary functions give
\(G_\mathrm{E}=\frac32R\theta+3RT\ln(1-\exp(-\theta/T))\) and
\(G_\mathrm{2ST}=-RT\ln(1+\exp(-\Delta G_d/(RT)))\).
The Al row is \(G_\mathrm{E}(254)-209-3.777T-0.00045T^2+
G_\mathrm{2ST}(13398-RT-0.16597T\ln(T/1\,\mathrm K))\).
Thus the linear electronic heat-capacity coefficient is \(0.0009\)
J/(mol·K²). The paper fixes \(B=R\) (communal entropy); it is not an
independently measured state entropy. The analytic functions require
positive temperature; the JSON's nominal conditions are archive indices.

This description is an assessment and supplies no new calorimetric
observations. The constant and linear Gibbs terms are the authors'
offsets, which cancel from the \(C_p\) calculation. Section 3.2
cites the two-state framework and uses prior thermochemical
evaluations. Table 1 and §2.2.1 use the
[Desai (1987) fusion recommendation](Desai1987-aluminum-thermochemistry.md#fusion-recommendation-and-quotations),
10580 J/mol, derived from Desai's evaluated solid and liquid enthalpy
branches. Keep their lineage distinct from new primary fitting
rows. The remaining [Al](future-sources/Al.md),
[C](future-sources/C.md) and [Al–C](future-sources/Al-C.md) model
and source crosswalks remain separate; this record is scoped to
the Table 4 pure liquid Al coefficient set.
