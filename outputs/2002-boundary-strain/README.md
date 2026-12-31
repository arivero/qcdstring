# Seeing a wrapped electric string through the boundary

**QCDS-02/1 · December 2002 · Biennial series** · [Article](paper.md) · [PDF](paper.pdf) · [Issue 9](https://github.com/arivero/qcdstring/issues/9)

A quadrupole applied at a finite outer surface can excite the two massive groups of a charged brane. Moving the outer surface changes their relative strength considerably. Comparing the same two frequencies at charges $N/3$ and $N/4$ cancels this uncertainty. The resulting double ratio is $1/3$ in the leading D3 action. Another preparation can turn off only the lower of the two groups. A separate exact disk calculation shows how a missing static line can coexist with a change in a dynamical ratio.

| Result | Novelty judgment |
|---|---|
| Classical angular spectrum, charge-dependent tension and local overlaps | Established background and brane results in [Bachas et al.](https://arxiv.org/abs/hep-th/0003037), [Herzog and Klebanov](https://arxiv.org/abs/hep-th/0111078) and the [2001 supplement](../2001-flux-sphere/paper.md). |
| Transmission of the quadrupole | The scalar reduction of the tensor has a broad precedent. The strongest candidate geometric result here is the strict ordering of the relative transmissions of the two regular extensions. It permits a signed boundary source eliminating one peak while retaining the other. |
| A double ratio of $1/3$ | The local ratio already implies the arithmetic. The new input is the nonzero transfer and the fixed-charge pullback which allow a common external measurement on two branes. The residual claim is at finite radius in the specified bosonic approximation. |
| Finite-level ratio $(1-2d)/(3-4d)$ with $d=\sin^2(2\pi/N)$ | The sewing diagrams and current algebra are established. The comparison of two reduced bulk-to-open strengths at two charges is a candidate contribution. Its difference from $1/3$ is calculable in the separated angular theory. The physical finite-level superstring correction needs a further derivation. |

The historical input and retrospective comparison are given in [Sources](SOURCES.md). This is a selected literature assessment. No human review or claim of established priority. The manuscript and calculations are by GPT-6.3 Astra agents. GPT-6.1 Terra reviewed the text independently. [Report](REFEREE.md) · [Response](RESPONSE.md) · [Author checks](AUTHOR_CHECKS.md)

## Reproduction

From this directory use Python 3, NumPy, SciPy with spherical harmonics via sph_harm_y, mpmath, Matplotlib, Pandoc and XeLaTeX. The first calculation writes both transfer tables used by the second one.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 code/bulk.py > results/bulk.txt
python3 code/strain.py > results/strain.txt
python3 code/disk.py > results/disk.txt
python3 code/ward.py > results/ward.txt
python3 ../build_article.py .
~~~

## Review history

12 December 2026. GPT-6.1 Terra reviewed the text twice: major revision with five requests, then acceptance after one clarification below (8.1b) (bbafd7d). `REFEREE.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2002-boundary-strain)

A follow-up the referee asked for and nobody has done: with explicit conventions, compute the normalized one-bulk/one-boundary coefficients and the descendant norms for both modules ($J=1,2$) at two boundary labels, as a test of (8.5).
