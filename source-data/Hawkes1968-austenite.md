# Hawkes and Morris (1968): carbon activity from an electrochemical cell

G. L. Hawkes and **D. R. Morris**, “A Study of the Thermodynamics of Carbon
in Austenite by an Electrochemical Method,” *Transactions of the
Metallurgical Society of AIME* **242**(6), 1083–1089 (June 1968),
`HawkesMorris1968`. The printed byline and the affiliation on p. 1083
both read D. R. Morris. The [AIME volume index](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol242.html)
and the scan's author metadata instead say O. R.; the printed article
controls. No DOI was verified. The seven-page snapshot has SHA-256
`f4bdf6ec848db194c61e9a8ca786675334444245fc8c8cde7580ca26882e10ff`.

## Assays and system boundary

[Table I](Hawkes1968-table-I.csv), p. 1084 (PDF p. 2), reports nine anodes
with 0.18–0.97 wt% C (weighted assays, ±0.02 wt% C as reported) and
0.12–0.30 wt% Mn. Column `a` is the supplier's pre-run analysis, two
combustion determinations with katharometric CO₂ measurement. Columns `b`
and `c` are independent post-run analyses by the supplier and Steel Co.
of Canada, one each; `c` used combustion and gravimetric CO₂ capture.
Preserve the blanks and use the **printed weighted** means, not an
unweighted average or a separately inferred post-run composition. The
weighting rule is not given. The Table II lattice ratios are printed
with ±0.001; these and the weighted carbon values are shared by all
temperatures for the same electrode. They are not new assays per mark.

The study treats Mn as negligible for carbon activity, citing the
1000 °C Smith experiments [10]. The Fe–C activity records adopt that
**binary approximation**, not a claim of pure binary material or an
independently calibrated Mn correction over 800–1000 °C. Use weighted
wt% C divided by \(M_C=12.011\) g/mol and the Fe balance divided by
\(M_{\rm Fe}=55.845\) g/mol, then normalize. The paper's
\(Z_C=n_C/(n_{\rm Fe}-n_C)=X_C/(1-2X_C)\) on the binary projection is
not an alloy atomic fraction or the \(y_C=n_C/n_{\rm Fe}\) atomic ratio
called \(X_C\) by Chipman in Eq. [19].

The [C–Fe–Mn assay archive](../datasets/3-ternary/C-Fe-Mn/assays/C-FE-MN-BULK_C_ASSAY_WT_PCT-Hawkes1968-table-I.json)
retains the measured manganese, \(M_{\rm Mn}=54.938044\) g/mol, and
normalizes Fe as the balance after C and Mn. Other constituents are
reported only as ranges or limits: Si <0.01, Ni <0.1, Cr <0.15, Sn <0.03,
Cu <0.15, S 0.03–0.08, P 0.03–0.08 wt%. No sample-specific values are
invented for them. These are bulk assays, with no separate measurements
of partitioning and no additional independent ternary activity series.
The cell materials are not other alloy experiments. The 17 electrolyte
analyses are reported only as a mass-inventory range (+2.16 to −1.97 wt
percentage points from 100%) and standard deviation (1.05 points), with
CaO the main impurity; no per-analysis chemistries or equilibrium
coordinates are available for a Ca–C–O or Ca–C–Cl dataset.

## Measured cell voltages and activity reduction

The cell was operated in purified Ar at **1 atm** (101325 Pa), with an
electrographite (Morganite EY9) cathode and an Fe-rich anode across the
CaC₂/CaCl₂ electrolyte. The authors subtract a measured thermoelectric
offset of about 2–4 mV in the temperature range. Fig. 2 (p. 1086, PDF p. 4)
already shows those corrected voltages; do not subtract the offset twice.
The authors' conversion assumes reversible carbon transfer and \(z=1\)
charge equivalent per C atom based on the acetylide assignment. Time
independence/reproducibility support the assumption, but the authors
explicitly state that reversibility is not fully established.

The [Fig. 2 CSV](Hawkes1968-fig-2.csv) contains the 121 individually
identifiable measurement crosses, in trace-number and left-to-right
order, not a sample of the fitted lines. Render PDF p. 4 at 400 dpi in
grayscale (3328×4361 pixels) and crop `1340x1055+285+2950`. Crop pixel
coordinates have their origin at the top left, \(x\) right and \(y\)
down. Calibrate both axes by separate affine least squares on the
following tick centers to account for the tilted scan:

| \(x\), px | \(y\), px | \(t\), °C | \(E\), mV |
| ---: | ---: | ---: | ---: |
| 35.7 | 862.2 | 800 | 0 |
| 654.0 | 856.4 | 900 | 0 |
| 1275.5 | 851.1 | 1000 | 0 |
| 33.6 | 621.0 | 800 | 100 |
| 31.8 | 377.0 | 800 | 200 |
| 29.5 | 130.0 | 800 | 300 |

The replay uses \(t=0.161326909x-0.00123766915y+795.371161\)
and \(E=-0.00418323217x-0.409863745y+354.028508\), then rounds the
readings to 0.1 °C and 0.1 mV for replay, **not** experimental precision.
The tick residuals are below 0.2 °C and 0.7 mV. One pixel corresponds to
about 0.16 °C horizontally or 0.41 mV vertically; thick and overlapping
strokes can shift a center by a few pixels. The source reports
electrometer accuracy of 1 mV below 100 mV and 2 mV at 100–300 mV
(no specification above 300 mV), and an empty-furnace vertical
temperature gradient of ±2 °C at 880 °C, not a pointwise calibration or
uncertainty budget. Multiplicity of coincident markers, measurement
order and exact setpoints cannot be recovered. No extra observations
were inferred under an axis, from line endpoints or from trace labels.

With \(T=t+273.15\) K, \(E\) entered in mV,
\(F=96485.33212\) C/mol of charge, and \(R=8.3145\) J/(mol·K),
Eqs. [3]–[4] give

\[
\mu_C-\mu_C^{\rm gr}=-zFE/1000 \quad [\mathrm{J/mol\ C}],\qquad
a_C=\exp\!\left(-\frac{zFE}{1000RT}\right).
\]

The [C–Fe activity records](../datasets/2-binary/C-Fe/activity/FCC_A1/)
contain one composition and an array of temperatures per record, with
the raw-row pointers, digitized EMF, and hold reason in array order.
Use a unary graphite reference at the same T and P in an activity
calculation. Stock ESPEI's reference lookup on the alloy component list
is not an established way to recover pure-graphite chemical potentials
for these data. No gas calibration, pressure adjustment, statistical
weight, or fit selection is assigned by ingestion.

**Phase holds (20 of 121 marks):**

- **Electrode 24, 0.18 wt% C (16):** the authors question the entire
  electrode because Fig. 2 does not resolve the expected ferrite onset
  near 840 °C. The pre/post assays are 0.17 and 0.21 wt% C. Do not
  recover an FCC branch by filtering on nominal temperature alone.
- **Electrodes 21/22, 0.31/0.28 wt% C (2/1):** hold the lowest marks,
  below 820 °C, near the low-carbon FCC boundary. The independent
  [Hasebe paired tie lines](../datasets/2-binary/C-Fe/zpf/C-FE-ZPF-BCC_A2-FCC_A1-Hasebe1985-table-II.json)
  show 0.319 wt% C at 800 °C and 0.152 wt% C at 850 °C on the FCC side.
  Use these to screen the low-temperature marks in light of ±0.02 wt% C
  and graph/temperature resolution, not to infer a new tie line or a
  sharp boundary at 820 °C.
- **Electrode 5, 0.97 wt% C (1):** the earliest visible cross is partly
  merged with the axis (814.3 °C, ~3.1 mV). A 4 mV near-zero screen at
  the resolution of this graph keeps it out of the single-FCC activity
  subset. Do not turn it into a measured \(a_C=1\) point.

## Published reductions and extrapolations

[Table II](Hawkes1968-table-II.csv), p. 1085 (PDF p. 3), gives the
published least-squares fits \(E=A+Bt\) (mV, °C), correlations \(r\),
and relative partial molar quantities based on those same fits:
\(S_C^M=zFB/1000\) in J/(mol C·K) and
\(H_C^M=-zF(A-273.15 B)/1000\) in J/mol C. The
transcription retains the printed cal values and \(t(E=0)\) rather than
recomputing them from rounded \(A,B\). The [disabled records](../datasets/2-binary/C-Fe/evaluated/)
convert the original cal to J with 4.184 J/cal. The \(H_C^M\) mean
reported in the paper is 10,610 ± 93 cal/mol C, not a pointwise
uncertainty. The 450–807 °C \(E=0\) values are fitted zero crossings,
mostly below the measurement window and several in a metastable
continuation of FCC. They are **not measured graphite solubilities**.

[Table III](Hawkes1968-table-III.csv), p. 1087 (PDF p. 5), gives
isothermal slopes of \(\ln\psi_C=\ln(a_C/Z_C)\), uncertainty and
correlation at 25 °C intervals, from **smoothed** EMF data, not 25 °C
spaced observations. In the authors' reduction the \(H_C^M=10560+
(1840\pm3390)Z_C\) fit (Eq. [13], cal/mol C, uncertainty on the slope)
was weighted by \(w_1=(1-f)r^2\). Their isothermal slopes used
\(w_2=(1-f)^2r^2\), with \(f\) the fractional carbon-assay error and
\(r\) the EMF fit correlation. The resulting Eq. [18] is

\[
\ln a_C=\ln Z_C+\frac{10560}{R_{\rm cal}T}
+\left(10.02+\frac{770\ \mathrm K}{T}\right)Z_C-2.350,
\qquad R_{\rm cal}=R/4.184.
\]

The numerator 10560 is in cal/mol C and the integration constant was
reported as \(-2.350\pm0.024\). The equation uses the graphite reference
at 1 atm and 800–1000 °C on the authors' measured composition scale,
with the low-C caveat above. Eqs. [20], [22], and [24] (Henry-standard
activity, relative partial entropy, and \(a_C=1\) locus) are algebraic
derivatives of Eq. [18], not additional evidence. Fig. 3 cell marks are
from smoothed data, Fig. 4 curves are equations, Fig. 5 cell marks
replot Table II, and the Fig. 6 cell marks are the same Table II zero
crossings. No LibreCalphad fit, model check, or installation was run.

## Citation and overlap audit

| Source in Hawkes and Morris | Use and overlap |
| --- | --- |
| [1], [5], [9], [11], [12] | Morris–Harry (1965) supports the electrode reaction and is earlier process work, not austenite activity data; Stackelberg and Edwards support acetylide/crystal and carbide analysis assignments. Alcock–Belford supplies a liquid-cell equilibration comparison and Barber–Sloan an electrolyte reference. No original tables from these sources are reproduced. |
| [2]–[4], [8], [13]–[15] | Wagner, Gurney, `Chipman1967LatticeRatio` and Hildebrand are methods/model sources; Elliott–Gleiser–Ramakrishna is a thermochemical reference for the Ca reaction discussion. Darken–Smith [13] is the modeling appendix on pp. 1172–1175, shared with `Smith1946`, not new runs. `Chipman1967AusteniteCementite` [14] gives the gas-based Eqs. [19] and [23] in the comparison, not independent activity measurements. |
| [6]–[7], [10] | Esin–Gavrilov and Sanbongi–Ohtani are separate liquid cell studies; no liquid observations from them are given here. `Smith1948FeCSiMn` is the primary 1000 °C gas study behind the low-Mn argument; recover both Fe–Mn–C and Fe–Si–C rather than assigning its results to binary Fe–C. |
| Fig. 3 / [16]–[22] | `Smith1946` circles and `DunwaldWagner1931` (through Chipman) are prior evidence. Bungardt–Preisendanz–Lehnert, Scheil–Schmidt–Wünning, Schenck–Kaiser Fig. 3 and Schenck–Frohberg–Jaspert Fig. 2 are gas-method checks; no duplicate digitization. `EllisDavidsonBodsworth1963` is shown as open squares at 925 °C. This is a selected, transformed replot without specimen IDs, original quotients/assays, or the 1050 °C series; prioritize the original paper and check water-vapor control. |
| Fig. 6 / [23]–[27] | `Soehnchen1931`, `Wells1938`, `Gurry1942` (printed as “Curry” [25]), `Benz1961`, and `Buckley1963` are literature comparison points, not new equilibria. Trace Söhnchen and Wells in the originals and distinguish graphite solubility from liquid/solid branches and legacy digitizations. |

The Fe–C activity subset remains available as an independent method
check, not automatically part of the frozen gas-series baseline.
Follow the [C–Fe](future-sources/C-Fe.md) and
[C–Fe–Mn](future-sources/C-Fe-Mn.md) checklists. Replay with
`python3 source-data/generate_hawkes1968.py --check datasets` and validate
with `espei --check-datasets datasets`.
