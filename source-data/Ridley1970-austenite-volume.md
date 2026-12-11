# Ridley and Stuart (1970): high-temperature Fe–C austenite lattice parameters

[Metal Science Journal **4**, 219–222](https://doi.org/10.1179/msc.1970.4.1.219),
paper MS 196. The supplied four-page snapshot is identified by SHA-256
`07b0243e1d8e632ae791fe0be6f8d3fc53ceccec127a3aec3580929c3559bf72`.
Only the references at the top of p. 222 (PDF p. 4) belong to this article.
The [source transcription](Ridley1970-fe-c-austenite.json) retains the
Table I assays, Fig. 1 marker/axis coordinates and pp. 220–221 printed reductions.

## Primary alloy observations

Table I and Experimental (p. 219/PDF p. 1) identify six BISRA alloys.
The authors homogenized the rods for 2 h at 1100 °C in vacuum. They found
no metallographic decarburization and no significant difference from the
nominal C contents in Quantovac checks on the larger bars; individual assay
results were not printed. Use nominal C and Fe by balance. The reported
general impurity levels are retained separately and are not specimen assays.
The specimens were filings sealed in evacuated quartz capillaries, annealed
at 800 °C for strain relief, and measured by high-angle Co Kα diffraction
with TSNR extrapolation. The principal camera was Unicam S150, with some
measurements on an S70; Fig. 1 does not distinguish cameras or repeated runs.
The paper gives ±0.0002 Å reproducibility and ±2 °C temperature control, not
pointwise confidence limits. The specimen pressure is not quantified.
`P=101325` in the observation records is a nominal comparison index without
a correction from vacuum to 1 atm.

Fig. 1 (p. 220/PDF p. 2) supplies **44 in-situ FCC markers**, digitized
at marker centers from the native scan. The two-axis affine calibration
uses the lower 700/1200 °C frame intersections and the left 3.65/3.71 Å
ticks. The plotted readings were rounded to 1 °C and 0.0001 Å, stored
as \(T=T_{^\circ\mathrm C}+273.15\) and lattice parameter in nm; those
digits do not improve the experiment's precision. Solid regressions and
the dashed \(A_{\mathrm e3}\)–\(A_{\mathrm{cm}}\) guide were excluded.

| Specimen | mass% C | at.% C (binary) | Markers | Digitized °C |
|---|---:|---:|---:|---:|
| C32 | 0.32 | 1.471 | 8 | 833–1186 |
| V1462 | 0.62 | 2.819 | 7 | 827–1076 |
| V1750 | 0.86 | 3.877 | 6 | 818–1120 |
| V64 | 1.02 | 4.572 | 9 | 831–1112 |
| 5959 | 1.17 | 5.217 | 8 | 921–1189 |
| V495 | 1.44 | 6.361 | 6 | 990–1186 |

## Molar-volume basis and fitting eligibility

Let \(w\) be the C mass fraction, \(M_\mathrm{C}=12.011\) and
\(M_\mathrm{Fe}=55.845\) in g/mol, and \(y=(w/M_\mathrm{C})/[(1-w)/M_\mathrm{Fe}]\).
Then \(y=n_\mathrm C/n_\mathrm{Fe}\), \(x_\mathrm C=y/(1+y)\), and
the `(FE)₁:(C,VA)₁` site fractions are \((1),(y,1-y)\). Each conventional
FCC cell has four Fe atoms; interstitial C adds to the atom count without
replacing Fe. With \(a\) in metres and \(N_A=6.02214076\times10^{23}\)
mol⁻¹, the volume per mole Fe is \(N_A a^3/4\); the total volume per mole
atoms is

\[
V_m=(1-x_\mathrm C)N_A a^3/4.
\]

The six `VM` records are enabled for opt-in ESPEI `StepLogVA`. Its
`FCC_A1` binary interaction selection was checked on the existing detached
`joint-011-pressure` XML: all 44 responses are finite and agree with
\(\ln(V_m/V_0^{\rm atom})-VA\) at the supplied site fractions, where
\(V_0^{\rm atom}\) is the pycalphad `Model.V0` on the atom basis and
`VA` is the seed's dimensionless integrated expansivity. The checked seed
has positive `V0` from the reviewed Fe:VA contribution at these compositions.
The archived lattice and enabled `VM` records represent the same 44
observations; use one representation. No optimization, volume-model
selection, extrapolation, or database change was performed.

## Derived values and pressure comparison

The five individually resolved pure-Fe markers in Fig. 1 belong to
Basinski et al. [3] (solid circles with stems) and Goldschmidt [4]
(open circles). They are disabled literature replots. The overlapping
cluster near 911–927 °C is excluded rather than splitting its symbols.
Lu Fig. 11(a) already contains separate [Basinski](../datasets/1-unary/Fe/volume/FE-VM-FCC_A1-Lu2005-atmospheric-a11a-basinski1955.json)
and [Goldschmidt](../datasets/1-unary/Fe/volume/FE-VM-FCC_A1-Lu2005-atmospheric-a11a-goldschmidt1962.json)
reductions from those studies; do not pool the replots as independent
unary anchors. Ridley and Stuart report no new pure-Fe or Ag series.

Fig. 2 is interpolation/extrapolation of Fig. 1 temperature regressions,
including the pure-Fe inputs. The three explicitly printed coefficient
pairs and their error limits are archived separately: \(a=a_0+m c\),
where \(a,a_0\) are in Å, \(m\) is Å per mass percent and \(c\) is
numerical mass% C. The 25 and 727 °C relationships are extrapolations
below the primary alloy measurements, and 1200 °C is just above them.
The other Fig. 2 curves and Figs. 3–4 are dependent curves and were
not sampled into additional observations. The room-temperature Fe partial
volume of 6.871 ± 0.010 cm³/mol Fe is an extrapolated result. Ogino's
298 K C value of 3.91 cm³/mol C is a secondary reduction/comparison,
not a new exact tabulated value in the 1970 paper.

For the authors' volume calculation \(V=n_\mathrm{Fe}N_A(a\,10^{-10})^3/4\)
with \(a\) in Å and \(c=100 n_\mathrm C M_\mathrm C/(n_\mathrm{Fe}M_\mathrm{Fe}
+n_\mathrm C M_\mathrm C)\), the partials are
\(\bar V_\mathrm C=(\partial V/\partial n_\mathrm C)_{T,P,n_\mathrm{Fe}}\)
and \(\bar V_\mathrm{Fe}=(\partial V/\partial n_\mathrm{Fe})_{T,P,n_\mathrm C}\).
Figs. 3–4 connect the evaluated limits \(n_\mathrm C=0\) and
\(n_\mathrm C=0.1\) per mole Fe (printed as 2.10 mass% C), extending
beyond the measured composition range. At 727 °C, substituting the
printed coefficients reconstructs \((\bar V_\mathrm C,\bar V_\mathrm{Fe})\)
as about \((3.757,7.203)\) cm³/mol component at the upper limit and
\((3.778,7.202)\) at \(x_\mathrm C=0.0346\). The paper uses the quoted
\((3.76,7.203)\) together with \(x_\mathrm C^\gamma=0.0346\) in its
eutectoid pressure calculation, without explicitly assigning that
composition to the partial-volume evaluations. Accordingly, the two
partial records keep their evaluation composition unspecified.

At the 1-atm, 727 °C metastable eutectoid reference state, the paper uses
\(V_{\rm Cm}=24.03\ \mathrm{cm^3/mol\ Fe_3C}\) from [6]
(\(6.0075\ \mathrm{cm^3/mol\ atoms}\)), \(x_\mathrm C^{\rm Cm}=0.25\),
and FCC activity factor \(1+\partial\ln f_{\rm C,\gamma}/\partial\ln
x_\mathrm C^\gamma=1.28\). In the printed relation, the right-hand side
is \((1-x_\mathrm C^\gamma)/(x_\mathrm C^{\rm Cm}-x_\mathrm C^\gamma)\)
times \([V_{\rm Cm}/4-(1-x_\mathrm C^{\rm Cm})\bar V_\mathrm{Fe}
-x_\mathrm C^{\rm Cm}\bar V_\mathrm C]\); divide by \(RT\), the activity
factor and \(\ln 10\) to get \(\partial\log_{10}x_\mathrm C^\gamma/\partial P\).
The rounded inputs reproduce about \(-6.12\times10^{-3}\ \mathrm{kbar^{-1}}\).
The archived value remains the printed \((-6.2\pm1.7)\times10^{-3}\)
per kbar. Hilliard's quoted \(-9.5\times10^{-3}\) calculated and
\(-5.9\times10^{-3}\) experimental slopes are comparisons from [12].
None of these is a new solvus endpoint, cementite volume determination,
or direct compression measurement by Ridley and Stuart.

This source constrains the composition dependence of **FCC** volume at
near-ambient pressure, and hence the pressure derivative of FCC carbon
chemical potential in a volume model. It does not constrain the
ambient-pressure BCC insertion entropy `VBBS` or the 1-atm peritectic.

## Citation and overlap audit

| Ref. | Role and remaining source work |
|---|---|
| [1] | Pearson (1958), p. 921: handbook of retained-austenite XRD; trace the primary specimen and quench conditions. |
| [2] | [Esser–Müller (1933)](Esser1933-lattice-expansion.md): primary Fe and Fe–C high-temperature lattice comparator. Hilliard used it for the earlier FCC partial volumes; his reduction is dependent on it. The archived alloy series has bulk assays and no local FCC composition measurements. |
| [3–4] | `BasinskiHumeRotherySutton1955` and `Goldschmidt1962`: pure-Fe calibration and replot sources. The Goldschmidt contribution is cited as 1962; the online conference metadata dates it 1961. |
| [5] | `HumeRotheryReynolds1938`: primary Ag standard, no Ag measurements in the results of the present paper. |
| [6] | Stuart–Ridley (1966), *JISI* **204**, 711–717: earlier camera/workflow and cementite thermal expansion; verify the basis and 727 °C reduction of 24.03 cm³/mol formula in the original. |
| [7–8] | [Taylor–Sinclair](https://doi.org/10.1088/0959-5309/57/2/306) and [Nelson–Riley](https://doi.org/10.1088/0959-5309/57/3/302): diffraction extrapolation methods, not new Fe–C observations. |
| [9–11] | `Roberts1953` gives retained-γ \(a=3.555+0.044c\) Å. `TrivediPound1967` reduces that relation; Ridley–Stuart–Zwell (1969) discuss the discrepancy with the 1970 extrapolation. Their quenched datasets and the present in-situ measurements must be kept distinct. |
| [12, 16] | `Hilliard1963FeC` is the high-pressure primary study; [16] credits Hilliard and Cahn's equation as quoted by [12]. The AIME catalog identifies the article, but its PDF link returned HTML; the primary rows were not verified. |
| [13–15] | Fe–N and Fe–Mn room-temperature FCC extrapolations and `Kaufman1963`'s Fe–Pt/Pd/Ni high-volume interpretation are comparisons. No independent values for those alloy systems are recoverable from the 1970 paper. |
| Later reuse | [Okamoto Fig. 15 and Table 4](Okamoto1992-C-Fe.md) replot/derive results from this source. The six graph-derived alloy compositions correspond to Table I after mass-to-atomic conversion and rounding. Table 4 gives no measurement temperature for these values; Fig. 15 is not a new series. [Ogino Table 3](Ogino1984-liquid-density.md) repeats dependent partial volumes. |

Regenerate with `python source-data/generate_ridley1970.py datasets --check`.
See the [Fe–C checklist](future-sources/C-Fe.md#carbide-and-fe-c-solution-volumes)
for primary volume and pressure follow-ups.
