# QCDS-91/S1 · A trapped electric field on an Abelian Higgs vortex

November 1991, an extra paper in the qcdstring programme. The longitudinal electric field carries the pseudoscalar pole allowed in the 1990 note. The linear bound mode and the critical partner have published spectral precedents. The canonical two-phonon matrix element follows from its overlap with the magnetic flux. At equal bulk masses an even mode produces a second pole at the same frequency. Equations (21) and (28) and the polarization table distinguish the two. [Manuscript](paper.md) · [PDF](paper.pdf)

## Reproduce the results

From this directory run the commands below. The radial program requires Python 3, NumPy, SciPy and Matplotlib. The independent critical-disk check uses NumPy and SciPy. Building the PDF requires Pandoc, XeLaTeX and the Latin Modern fonts.

~~~sh
python3 code/vortex.py
python3 code/check_critical.py
pandoc paper.md --from=markdown+tex_math_dollars --pdf-engine=xelatex -V papersize=a4 -V geometry:margin=25mm -V fontsize=11pt -V colorlinks=true -o paper.pdf
~~~

The program solves the backgrounds and the odd radial problem, compares boundary conditions and mesh sizes, tests the two projections of the electric source and differentiates the translation norm of the even mode. It writes the profile figure and five runs, with the three longest runs first. On each critical profile the field `curvature_eq27` records the two terms of the unreduced journal integral, the signed coefficient and the plane norm including the exterior tail. [Radial program](code/vortex.py) · [Stored results](results/radial.json)

The disk check instead solves the first-order BPS background in logarithmic variables and uses a Dirichlet endpoint for the fluctuation. It prints mesh convergence for the squared frequency, the unit plane norm and the two ways to compute the curvature coefficient.

[Sources](SOURCES.md)

## Review history

18 November 2026: a gpt-6.1-sol agent reviewed the text of the side paper and recommended acceptance with minor revisions (766b845). 19 and 20 November: Claude Opus 5.5 and Claude Fable 5.2 reviewed the 1991 paper and the 1990 note; Fable also checked by hand selected results of the 1986 and 1988 papers. 24 November: a source and numerical revision answered their eight points, corrected the curvature coefficient and reran the 1986 and 1988 programs, which reproduced their stored records in all 174 and 91 checks (8ba2bce). All reviews were by AI. `REFEREE.md`, `JOINT_REVIEW_2026-11-20.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in 7e208cc1. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1991-vortex-pseudoscalar)

Mesh convergence of `code/check_critical.py`, with $q=\log(f/\rho)$, the first-order background and a Dirichlet outer face at $R=30$:

| Cells | $m_*^2/m_V^2$ | Partner norm | Direct $\lvert\kappa\rvert/\pi$ | Flux projection over $\pi$ |
|---:|---:|---:|---:|---:|
| 5,000 | 0.7774720266 | 0.9999993992 | 0.3822942105 | 0.3822949741 |
| 10,000 | 0.7774726160 | 0.9999998498 | 0.3822941821 | 0.3822943730 |
| 20,000 | 0.7774727634 | 0.9999999625 | 0.3822941750 | 0.3822942228 |

The collocation program, with the full second-order background and a matched vector tail, gives $0.7774728125$. A direct quadrature of Eq. (27) of [arXiv:2603.05243v1](https://arxiv.org/html/2603.05243v1) on the critical profile, with scalar and vector peaks 0.16258 and 0.10250 as in its Fig. 1, gives $\lvert\kappa\rvert/\pi=0.3822942$, half the number of that version and equal to the published one.
