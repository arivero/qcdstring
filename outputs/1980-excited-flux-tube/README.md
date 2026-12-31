# 1980: Excited flux tubes, the square root, and roughening

Slot 1980 of `OUTPUTS_PLAN.md` (ideas 001, 004, 011). Tag `y1980`.

| File | Contents |
|---|---|
| `paper.md` | The paper (preprint QCDS-80/1, November 1980) |
| `REFEREE.md` | Cold referee report for the second line |
| `RESPONSE.md` | Reply to the referee and the changes made |
| `code/` | Every program behind a number in the paper |
| `results/` | Raw outputs (NPZ, JSON), `analysis80.txt` (printout of `code/analyze80.py`), `checks80.txt` |
| `figures/` | The three figures |

## Reproduce

Python 3 with numpy, scipy and matplotlib. Times are for a 16-core machine of 2026.
The Z2 programs import the update routine of `../1976-flux-tube-casimir/code/z2core.py`.

    python3 code/checks80.py             # gauge covariance of all operators, seconds
    sh code/run_excited.sh               # first production, 32 processes, about 10 minutes
    sh code/run_gevp.sh                  # second production (two operators per channel), about 15 minutes
    python3 code/z2_excited_direct.py --beta 0.73 --nconf 1000 --Rmax 9 --seed 1   # third production, one of 8 chains (seeds 1-8), about 25 minutes each
    python3 code/bcsos_calibration.py    # Section 5 calibration, 24 runs, about 15 minutes
    sh code/smearing_tests.sh            # the three smearing tests of Appendix B
    python3 code/ising_interface.py      # Section 5, 36 runs, about 10 minutes
    python3 code/analyze80.py            # tables, fits, figures, budget

## Budget

99 of 100 Cray-1 hours (Appendix B of the paper). Runs beyond the budget are in `results/over_budget/` and enter no number.

## Review history

6 November 2026. A fresh agent acting for the second line reviewed the draft and asked for a major revision: the first excitation as an upper bound, the endpoint reading and the bias of K_R. The third production, the revision and the response came the same day (a882568). Report and response were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1980-excited-flux-tube)

The referee's own numbers that the paper does not give:

* Second production at β = 0.73. The two (−,+) operators are correlated at 0.986–0.990 at T = 4, and at most 41–44% of their norm sits in the lowest state, against 81–91% for the ground-state operator. A three-phonon contaminant would need 1.5–2.5 times the weight of the target state, and a single state at the Nambu–Goto n = 3 spacing cannot produce the drop between the first two windows (χ² = 4.1, 11.8, 27.4 for one degree of freedom at R = 4, 5, 6). A two-state description of R = 5 admits E1 from 0.47 to 0.77.
* In the window T = 8–12, `nanvar` in `code/analyze80.py` silently drops 48 of 480 jackknife samples at R = 5.
* BCSOS heat bath at the exact roughening point, L = 16, 32, 64, 4 chains of 3×10⁴ sweeps: slope 0.1142(12), 13% above 1/π² (0.116 for L = 16–32, 0.111 for 32–64), and 0.1037(13) at 1.04 K_R. The Ising slope reaches 0.114 at K ≈ 0.4107.
* Ground state, E(4→8) − E(8→12): 0.0018(9) at R = 5 and 0.0066(95) at R = 9.
* The Ising interface stays at least 5 layers (6 widths) from the fixed layers for K ≥ 0.40 and L ≥ 16.
