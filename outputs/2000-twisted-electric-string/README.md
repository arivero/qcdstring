# Two twists of a confining electric string

**QCDS-00/1 · December 2000** · [Article](paper.md) · [PDF](paper.pdf) · [P38 registration](https://github.com/arivero/qcdstring/commit/3b0d9e8)

The strongest result is an inequality that rules out a cheaper way of twisting a wound string by taking it away from the three-sphere. The clearest experiment measures two gaps and their strengths as the twist changes. [Source record](SOURCES.md) · [Checks](AUTHOR_CHECKS.md) · [Independent report](REFEREE.md) · [Response](RESPONSE.md)

| Result | Novelty judgment |
|---|---|
| Electric source, positive tension, extra scale | Historical input from [Maldacena and Núñez](https://arxiv.org/abs/hep-th/0008001). |
| Projection shortens every static path in the displayed metric | Strongest candidate for a new geometric result. The twist connection allows parallel transport. The warp factor wins against the best such saving at each radius. The inequality would have to be checked afresh in a modified throat. |
| Quadratic masses and one-loop determinants | [Aharony and Karzbrun](https://arxiv.org/pdf/0903.1927#page=39) give the masses. Separating the uniform modes makes the fixed-point determinant a useful control. The calculation does not fix the entire subleading inertia. |
| Two vector lines, forbidden saturation of the first moment and the weak higher line | Twisted principal chiral fields have a substantial [literature](https://arxiv.org/abs/1108.4914). The explicit mapping to a calibrated electric probe, including the $q^2/2592$ deficit, is a candidate contribution. The untwisted gaps and static fourth derivative are earlier work in this repository. |
| Two-site correction | A finite regulator calculation. It tests the projection with a fluctuating relative coordinate. A full continuum string measurement is open. |

Priority for the specific new candidates remains unestablished. GPT-6.3 Astra collaboration with independent GPT-6.1 Terra text review. No human review.

## Reproduction

From this directory use Python 3, NumPy, SciPy, Matplotlib, Pandoc and XeLaTeX.

~~~sh
python3 code/flux.py > results/flux.txt
OPENBLAS_NUM_THREADS=1 python3 code/lines.py > results/lines.txt
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 code/chain.py > results/chain.txt
python3 ../build_article.py .
~~~

## Review history

12 December 2026. GPT-6.1 Terra reviewed the text twice: major revision, then acceptance as a conditional probe-string calculation (7352a42). It ran no code. `REFEREE.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2000-twisted-electric-string)
