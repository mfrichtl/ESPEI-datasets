# JANAF graphite heat capacity used as a liquid-carbon proxy

[Chase et al. (1982), p. 729 (PDF p. 36)](https://srd.nist.gov/jpcrdreprint/1.555666.pdf#page=36)
tabulates spectroscopic-grade Acheson graphite, not liquid carbon. The
[current NIST-JANAF carbon index](https://janaf.nist.gov/tables/C-index.html)
does not list an elemental liquid-carbon table. Its
[C-002 table](https://janaf.nist.gov/tables/C-002.html) is the graphite reference
state; it identifies the previous tabulation as the March 1978 evaluation at
1 atm.

[Bigdeli, Chen, and Selleby (2018), Fig. 3](https://doi.org/10.1007/s11669-018-0679-3)
used a high-temperature subset of the graphite table as a proxy for liquid
carbon. The 19 open triangles labeled “JANAF, 1982” match the 4200–6000 K rows
in 100 K steps. Reading the marker centers from the vector figure against the
axes gives differences below 0.1 K and 0.0004 J/(mol C K) from the tabulation
after unit conversion. Neither of the model curves in that figure was imported.

The [CSV](Chase1982-carbon-liquid-proxy.csv) preserves the original printed Cp
values. The [ESPEI dataset](../datasets/1-unary/C/non-equilibrium-thermochemical/LIQUID/CPM/C-CPM-LIQUID-Chase1982-graphite-proxy.json)
uses the same one-site `LIQUID` layout as unary Fe, with `C` replacing `FE`, and
uses 4.184 J/cal to convert to J/(mol C K). It preserves the source reference
pressure (101325 Pa); no pressure correction was applied.

The dataset is disabled by default: it is not independent of the existing JANAF
graphite data, not a liquid-carbon measurement, and not evidence for an ambient-
pressure melting point. It can be selected explicitly as a proxy for a
metastable liquid assessment if that assumption is accepted.
