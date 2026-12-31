# Where the angular lines go on a string of higher charge

**QCDS-01/S1 · December 2001** · [Article](paper.md) · [PDF](paper.pdf) · [P39 registration](https://github.com/arivero/qcdstring/commit/13d34c7)

The strongest result is a way to distinguish a thin object from a wrapped surface with the same tension and rotational energy. For a metric strain with quadrupole angular dependence at one third of the baryon charge, the slow line disappears. Two faster groups respond in the ratio three in frequency-space residues, or $3\sqrt3$ in Euclidean time amplitudes. Both numbers describe an imposed local probe in the leading bosonic D3 action. They require resolving the two groups with time amplitudes suppressed by $b/I_k$. Coupled fermions or bulk transmission could alter the response. No four-dimensional boundary operator has been matched.

| Result | Novelty judgment |
|---|---|
| Wrapped sphere and sine tension | Established in [Herzog and Klebanov](https://arxiv.org/pdf/hep-th/0111078v2#page=5). The shrinking cycle prevents a controlled extrapolation to the subleading tension at fixed $k=1$. |
| Coupled flux and shape masses | Established on the group manifold in [Bachas, Douglas and Schweigert](https://arxiv.org/pdf/hep-th/0003037#page=8). The electric calculation in Appendix A explains how the fixed-charge constraint changes the signed coupling to the probe. |
| Minimum among connected embedded surfaces on the tip and local normal Hessian bound | The first is a short application of spherical isoperimetry. The second explicitly includes the mixed three-form and fibration and gives $b^2m^2\geq2/3$ for the three additional normal directions. It is a useful candidate technical result. No comparison over large excursions up the throat follows. |
| Slow amplitudes and the contribution of the flux to inertia | The angular zeros follow from classical spherical means. The flux accounts for two thirds of the kinetic norm. This matches the physical scale of the line whose weight vanishes. |
| Charge-dependent massive residues, highest-harmonic cancellation and total gradient strength | Strongest candidate for a research contribution. At $k/N=1/3$ the quadrupole has zero leading slow weight and coefficients $1/4,1/12$ at $b^2m^2=2,6$. Axisymmetric variations through $j=4$ reproduce both grouped residues within the same action. The all-degree cancellation follows analytically. The claim requires the specified longitudinal probe and the resolved scale hierarchy. |

These judgments concern the displayed calculations. Literature priority for the specific response remains open. Fermionic quantization, a four-dimensional operator with the required normalization and a comparison to pure Yang–Mills remain separate questions. GPT-6.3 Astra collaboration. No human review.

[Source notes](SOURCES.md) · [Checks](AUTHOR_CHECKS.md) · [Independent report](REFEREE.md) · [Response](RESPONSE.md)

## Reproduction

Run in this directory with Python 3, NumPy, SciPy, Pandoc and XeLaTeX.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 code/sphere.py > results/sphere.txt
python3 code/patches.py > results/patches.txt
python3 ../build_article.py .
~~~

## Review history

12 December 2026. GPT-6.1 Terra reviewed the text twice: five requests, then acceptance within the leading bosonic, local-probe scope (bc0b9c3). `REFEREE.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2001-flux-sphere)
