# Where a tensor trajectory begins, and how the pion scatters at large angle

**QCDS-06/1 · 12 December 2006 · Counterfactual series** · [Paper](paper.md) · [PDF](paper.pdf) · [Sources](SOURCES.md) · [P50 registration](https://github.com/arivero/qcdstring/commit/dd6d0d0c4d34ed0f8a119c31ea4c737543b615e6)

We keep the pion of [the 2004 comparison interval](../2004-pion-transmission/paper.md#9-two-scale-invariant-arms) fixed in a stress measurement, a closed-string exchange and a local disk collision. The tensor pole separates from a continuum at positive transfer. The fixed-angle calculation gives different powers for the invariant amplitude and the differential cross section.

| Result | Assessment |
|---|---|
| Leading diffusion operator, wall and moving Bessel poles | Established in the [March preprint](https://arxiv.org/pdf/hep-th/0603115v1). The pion overlap fixes the coefficient and the reduced slope in this experiment. Section 3 compares two determinations of the tensor residue. |
| Threshold measurement in Eqs. (25)–(31) | Strongest candidate for a specific result here. The scaled difference cancels the leading continuum and compares the new pole with the wave at threshold. The square-root singularity itself is familiar. This is a result at continued transfer for the chosen operator. |
| Fixed-angle power and neutral absorption | The power has direct precedents in the actual literature. The signed sum in (44)–(46) tests noncancellation of the right-angle coefficient in the specified local prescription. General radial averaging and its cuts are also known. Wider priority for the closed expression is open. |
| P05 and the tensor of P08 | Their target ranges are incompatible with the joint leading slice relation. The forward intercept in the D4 geometry and a microscopic calculation connecting the two scattering limits remain open. |

## Reproduction

The proofs are analytical. Equations (16)–(19) compare the continuum and resolvent, (28)–(30) normalize the pole and cut separately, and (43)–(45) compare the signed tower with an integral. Section 8.2 supplies the rational bounds on the Bessel zeros. No numerical data or fits are required. Run `python3 ../build_article.py .` here to rebuild the tagged PDF.

## Review history

1 January 2027. OpenAI Codex wrote the manuscript. A fresh GPT-6.2 Astra second-line agent read it in full and recommended acceptance after targeted revisions. The revision locates the prescribed metric at the ultraviolet boundary, gives a compact-window error order for the threshold, controls the squared endpoint logarithm for bounded averaging weights, and specifies the colour orders, angular domain and historical inputs. No human review. [Draft](https://github.com/arivero/qcdstring/tree/c3ec787ba9f53b214f52ba210fa6736e296f768f/outputs/2006-tensor-and-hard-scattering) · [Report](https://github.com/arivero/qcdstring/blob/c3ec787ba9f53b214f52ba210fa6736e296f768f/outputs/2006-tensor-and-hard-scattering/REFEREE.md) · [Response](https://github.com/arivero/qcdstring/blob/c3ec787ba9f53b214f52ba210fa6736e296f768f/outputs/2006-tensor-and-hard-scattering/RESPONSE.md)
