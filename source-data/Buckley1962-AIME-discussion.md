# Buckley–Hume-Rothery and Benz–Elliott (1962): Fe–C peritectic discussion

“The Austenite Solidus and Revised Iron-Carbon Diagram,” discussion,
*Transactions of the Metallurgical Society of AIME* **224**, p. 625
(June 1962). [AIME volume catalog](https://aimehq.org/themes/custom/aime/doclibrary/transactions/vol224.html),
item 224-121; [OneTunnel catalog](https://www.onetunnel.org/documents/iron-and-steel-division-the-austenite-solidus-and-revised-iron-carbon-diagram-discussion-).
The rendered supplied PDF (p. 1) has SHA-256
`e92bbb4af31ddaeb003780b98f2ba5f07747c8e7e376985ebbfc74a143b6a0ba`.
The item is indexed under Benz and Elliott, the authors of the paper under
discussion. The printed page names R. A. Buckley and W. Hume-Rothery as
discussors and M. G. Benz and J. F. Elliott as the authors replying.
OneTunnel's abstract starts with the unrelated item below the page's divider.

## As printed on p. 625

| Speaker / locator | Statement and disposition |
| --- | --- |
| Buckley and Hume-Rothery, left column | They object that Benz and Elliott used American tables to convert Adcock's thermocouple EMFs and cite **B.S. 1826:1952** for why the tables do not apply to British thermocouples. They say that with the correct tables **their own peritectic horizontal is higher than Adcock's**, reversing the ordering disputed in their comment. They give no EMFs, numerical offset or newly converted temperature. They describe good agreement between the two studies on γ-solidus composition and direct readers to the *Journal of the Iron and Steel Institute* for the differences. |
| Benz and Elliott reply, top right | They acknowledge the table difference. Combining their diffusion-couple solidus with Adcock's thermal analysis, they place the peritectic for \( \delta + L \rightarrow \gamma \) **above 1494 °C and below 1498 °C**. They regard thermal analysis as more informative about the composition than about the invariant temperature. No phase endpoint compositions or pressure are specified in this reply. |
| Benz and Elliott reply, end of right column | The reply relates **0.01 wt% C** to almost **2 °C** along the solidus, and a discrepancy of **±0.03 wt% C** to **±5.3 °C**. The last **±1.5 °C** is explicitly the uncertainty “in our data,” referring to Benz and Elliott; it does not give a signed temperature-scale correction. |

Archive the [authors' strict open bracket](../datasets/2-binary/C-Fe/evaluated/C-FE-PERITECTIC_BRACKET_T_K-BenzElliott1962-reply.json)
as \(1767.15<T<1771.15\) K, by adding 273.15 to the printed °C bounds.
This is one evaluated interval from previously published evidence. It is
disabled because it is neither a new experiment nor a supported interval
likelihood. The bounds coincide numerically with the endpoints of the
[August 1961 \(1496\pm2\) °C evaluation](Benz1961-austenite-solidus.md#august-discussion);
do not fit both, add a new midpoint, supply unreported compositions, or
assign a statistical meaning to the 1962 bracket. The archival `P`, `T`
and `X_C` index values do not specify experimental conditions.

[Okamoto (1992), p. 547](Okamoto1992-C-Fe.md) attributes a possible 1.5 °C
high bias in the April 1961 1499 °C evaluation to this discussion
([62Buc]). The primary page supports the qualitative table objection;
its sole 1.5 °C figure is the authors' uncertainty. It gives no basis
to subtract 1.5 K from the April evaluation, recalibrate Buckley's Table I,
or infer an absolute corrected temperature for Adcock. The separate
[*JISI* **200**, 142–143](https://archive.org/details/sim_iron-and-steel-institute-journal_1962-02_200_2/page/142/mode/1up)
discussion is the follow-up to inspect for the detailed comparison;
its contents are not established by this page.

## Citation and shared-page audit

| Printed citation | Existing evidence and open scope |
| --- | --- |
| Vol. 221 p. 888 | `ElliottBenz1961Discussion`, the verified August revision, distinct from the April paper and the present reply. |
| [35] F. Adcock, *JISI* **135**, p. 281 | `Adcock1937`, primary δ-region evidence. Recover original EMFs, junction materials, calibration and specimen assignments before re-reducing any temperatures. The known Fig. A reprint does not supply this information. |
| [36] M. G. Benz and J. F. Elliott, vol. 221, p. 323 | `Benz1961`; 19 accepted diffusion-couple solidus assays are already encoded. The 1962 reply's inline “Ref. 11” and “Ref. 12” are printed separately from footnotes [35]–[37]; the prose names the evidence as diffusion couples and Adcock. No new assays or conversion table accompany the reply. |
| [37] R. A. Buckley and W. Hume-Rothery, *JISI* **196**, p. 403 | `BuckleyHumeRothery1960`; Table I already encoded at the authors' reported Ni-calibrated temperatures. The 1962 comment concerns the conversion of Adcock's EMFs, not a recalibration of these rows. |
| British Standards Institution, [B.S. 1826:1952](https://knowledge.bsigroup.com/products/reference-tables-for-platinum-rhodium-i-v-i-platinum-thermocouples/standard) | `BS1826_1952`; the publisher identifies the platinum/rhodium versus platinum standard. The historical table values are still needed, along with the applicable American table and Adcock's original calibration. Benz–Elliott cite NBS Circular 561 for their own calibration; the 1962 comment does not identify the precise U.S. table used for Adcock's conversion. |

The bottom of the same page starts Otto Schaaber's discussion of
Langenberg, Pestel and Honeycutt's “Grain Refinement of Steel Ingots by
Solidification in a Moving Electromagnetic Field” (vol. 221, p. 993).
Schaaber cites a heat flux of **40,000–70,000 kcal/(m²·h)** in describing
a steady solid/liquid temperature profile, with no alloy identification,
assay, temperatures, distances, or accessible reference [3] on this
page. The separate item continues beyond the supplied page. There is no
assignable binary or higher-order equilibrium or thermochemical dataset
from that excerpt. The [Fe checklist](future-sources/Fe.md#other-sources)
tracks this unassigned steel evidence pending the original experiments
and continuation; it is not evidence for liquid Fe–C pair ordering.

The next calibration sources are indexed in the
[Fe–C checklist](future-sources/C-Fe.md#high-temperature-and-invariant-checks).
P. H. Wells's [1973 thermocouple note](https://technology.matthey.com/article/17/3/96-97-2)
is a secondary lead on the NPL tables and their later harmonization.

## Validation

The one new interval record passes ESPEI `check_dataset`; its isolated
load counts are zero by default and one with disabled records included.
The source hash, bound order and conversion, bibliography, and overlap
with the August record were checked independently. The full
`espei --check-datasets datasets` check passes.
