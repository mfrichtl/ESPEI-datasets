# Smith (1959): solubility of cementite in austenite

R. P. Smith, *Transactions of the Metallurgical Society of AIME*
**215**(6), 954–957, December 1959. Use the date on the printed article,
not the 1960 date on the [OneMine catalog entry](https://www.onemine.org/documents/institute-of-metals-division-the-solubility-of-cementite-in-austenite).
Source: supplied four-page PDF, SHA-256
`befe1fca2b81e8635f49ea3a73ddb0ffd4267347e2479df4e685dd4229daabf7`.

## Table I: primary solvus data

[Table I](Smith1959-table-I.csv), printed p. 956 (PDF p. 3), gives
**14 austenite compositions at the metastable austenite–cementite
boundary** and **two austenite compositions at the ferrite–austenite
boundary**. Equilibrated iron rods were quenched, then machined in
layers for combustion analysis; metallographic sections helped locate
the interfaces. The ferrite-side break concerns a different interface
in the same rod, not a three-phase equilibrium: each of the first two
rods yields two distinct local austenite compositions at one temperature.
For both `ZPF` files only the austenite composition is known. Leave the
cementite and ferrite endpoints `null`; these are not bulk compositions.

- The CSV preserves table order, trailing zeroes, equilibration days,
  and the separate specimen labels: `H` = National Research high-purity
  iron; `I` = ingot iron. `a` = carburization followed by partial
  decarburization and equilibration; `b` = partial carburization followed
  by equilibration.
- Six cementite-column entries are starred for nonuniform austenite.
  Smith retained them and says that the local interface composition
  can still be determined within 0.01 wt% C. Retain the flags and
  accepted values without treating that estimate as an inferred
  per-row standard deviation or using it to set weights.
- Keep the **24-day** hold at **800.5 °C** from Table I. Fig. 2's
  example at that temperature says 10 days; it is not used to edit the
  table or add a point. Fig. 3's caption labels both breaks as
  equilibrium with α-iron; the separate assignments are taken from
  Table I and the procedure on p. 955. Figs. 2–5 are not digitized:
  the raw profiles and the provenance-mixed curves are not extra
  independent solvus observations.

Both records are enabled. The printed cementite series spans 733.7 to
1012.0 °C (1006.85 to 1285.15 K). Convert by
\(T/\mathrm K=t/{}^\circ\mathrm C+273.15\) and
\(x_\mathrm C=(w_\mathrm C/M_\mathrm C)/
[(w_\mathrm C/M_\mathrm C)+(1-w_\mathrm C)/M_\mathrm{Fe}]\),
where \(w_\mathrm C\) is the weight percent divided by 100 and
\(M_\mathrm C=12.011\), \(M_\mathrm{Fe}=55.845\) g/mol. No impurity
correction is inferred. The hold was in helium; the source does not
specify the pressure. Stored 101325 Pa is nominal.

## Appendix: distinct evidence, held for comparison

Darken and Sommer (p. 957) equilibrated rods with boro-cementites,
then extrapolated the austenite carbon contents to zero boron in
cementite. The reported binary limits are **1.32 wt% C at 927 °C**
and **1.69 wt% C at 1011 °C**, with an experimental precision stated
as about 0.05 wt% C. They regard the second value as probably high.
The disabled appendix `ZPF` record uses the same binary conversion,
but encodes neither ternary observations nor measured cementite
compositions. The capsules were sealed under vacuum before heating;
the hot pressure was not reported.

## Derived thermochemistry and data dependencies

Smith reports a mean dissolution enthalpy of **7560 cal** from the
slope in Fig. 6. The quantity for
\(\mathrm{Fe_3C(s)}\rightarrow3\,\mathrm{Fe}(\gamma)+\mathrm C(\gamma)\)
uses \(\Delta H_\mathrm{sol}=-4.575\,d\log_{10}(a_\mathrm{Fe}^3a_\mathrm C)/
d(1/T)\), with \(T\) in K and 4.575 in cal/(mol·K). For the ratio
\(r=N_\mathrm C/N_\mathrm{Fe}\), Smith uses
\(\ln a_\mathrm C=\ln r+6.6r\) and
\(\ln a_\mathrm{Fe}=-r-3.5r^2\). Thus the formula has a dilute
carbon convention (\(a_\mathrm C/r\rightarrow1\)), not graphite
activity; the prose statement that both activities approach unity is
not consistent with the printed carbon equation.

The 3:1 activity product supplies the reaction basis, one mole of
Fe₃C. Convert the printed slope result at 4.184 J/cal and divide
by four: **+7907.76 J/mol atoms**. The slope is a mean, not an enthalpy
at a specified temperature. The disabled custom `DH_SOLUTION` record
uses `T=0` only as an indexing placeholder because the ESPEI loader
requires a number; the source temperature is `null`. It is not a new
calorimetric measurement, a formation enthalpy, or a mixing enthalpy.
The 7500 cal comparison at
1000 °C is from Darken and Gurry's book, not a second Smith result.
Fig. 6 combines activities inferred from solubilities with Darken and
Gurry comparison points. No new independent activity or formation
records were inferred from it.

Smith's **0.765 wt% C** austenite eutectoid estimate is an intersection
of curves, not a third interface measured on a rod. The **727.2 °C**
temperature is attributed to the separate Smith–Darken study (Ref. 8),
not a new thermal arrest in this paper. No duplicate eutectoid `ZPF`
was created. Benz–Elliott already used these sources in their
evaluation; keep their six solvus rows comparison-only and identify
shared provenance if using their eutectoid alongside Smith in a fit.

Smith's references are represented in `references.bib`: Darken–Gurry
1951, Mehl–Wells 1937, Smith 1953, Hansen 1958, Wells 1938,
Heumann–Große-Wördemann 1959, Smith 1946, Smith–Darken 1959, and
Darken–Gurry 1953, in the order cited. Ref. 7 refers to Smith's 1946
activity work (actual starting page 1163); Ref. 8 omits Darken,
whose authorship is listed in the volume contents. These are
bibliography links, not newly transcribed source data.
