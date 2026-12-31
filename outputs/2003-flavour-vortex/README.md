# The flavour radius and the tunnelling doublet of a non-Abelian vortex

**QCDS-03/S1 · December 2003** · [Article](paper.md) · [PDF](paper.pdf) · [P40 registration](https://github.com/arivero/qcdstring/commit/ed2106f) · [Transition and recoil registration](https://github.com/arivero/qcdstring/commit/b7daf81)

The central coupling changes two transverse radii while leaving the classical tension and orientational inertia fixed. A flavour rotation around a spatial circle then splits the lowest triplet into an axial line and a transverse pair. At the example angle the recoil of a freely moving tube exceeds the axial splitting. A scalar singlet measurement at the same momentum calibrates that recoil. The example is a magnetic vortex in a tuned bosonic Higgs theory.

| Result | Novelty judgment |
|---|---|
| Orientation, kinetic coefficient, signs of the exterior fractions | The 2003 constructions establish the field system. The subsequent literature has the exact compensator and the profile signs that imply the ordering. The common radius at equal couplings already follows from the Abelian moment. [Primary comparisons](SOURCES.md) |
| The two integrated unequal-mass radii and their response | Strongest candidate for a technical result. The slopes of the squared radii in fixed traceless-vector units are $-10,-2$ at equality. A positive Green-function norm computed on one embedded solution predicts the curvature of the second response. |
| Pole exchange and tunnelling | The rotor is familiar from molecular alignment and the twisted sphere has known fractional solutions. The field inequality tests all spatial interpolations under the stated unit-vector constraint. It leaves paths through a changed core open. |
| Scalar density at finite momentum | The predicted joint dependence on angle, momentum and mass ratio is a candidate observable. The recoil subtraction itself is elementary kinematics. The full gauge-theory spectral measurement remains open. |

Priority is unsettled. GPT-6.3 Astra collaboration with independent GPT-6.1 Terra text review. No human review. [Checks](AUTHOR_CHECKS.md) · [Report](REFEREE.md) · [Response](RESPONSE.md)

## Reproduction

From this directory use Python 3, NumPy, SciPy, mpmath, Matplotlib, Pandoc and XeLaTeX. The final calculation reads the radial printout.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 code/gauge.py > results/gauge.txt
python3 code/tunnel.py > results/tunnel.txt
python3 code/transition.py > results/transition.txt
python3 ../build_article.py .
~~~

## Review history

12 December 2026. GPT-6.1 Terra reviewed the text twice: minor revision with six requests, then acceptance in the stated conditional scope (ae831d7). `REFEREE.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2003-flavour-vortex)
