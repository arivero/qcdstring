# 1976: The Casimir energy of a flux tube, and an area law on the computer

Slot 1976 of `OUTPUTS_PLAN.md` (ideas 001, 004, 009). Tag `y1976`.

| File | Contents |
|---|---|
| `paper.md` | The paper (preprint QCDS-76/1, November 1976) |
| `REFEREE.md` | Cold referee report for the second line |
| `RESPONSE.md` | Reply to the referee and the changes made |
| `code/` | Every program behind a number in the paper |
| `results/` | Raw outputs (JSON, NPZ) and `analysis.txt`, the printout of `code/analyze.py` |
| `figures/` | The three figures |

## Reproduce

Python 3 with numpy, scipy and matplotlib. Times are for a 16-core machine of 2026.

    python3 code/casimir.py              # Section 2, seconds
    python3 code/z2_strong.py            # Section 3.2, 8 processes, about 2 minutes
    python3 code/z2_validate.py          # Section 3.3 validation, about 5 minutes
    sh code/run_z2_production.sh         # Section 3.4, 24 processes, about 5 minutes
    python3 code/u1_4d.py cycle          # Section 4, under a minute
    python3 code/u1_4d.py loops          # Section 4, 9 processes, a few minutes
    python3 code/charmonium76.py         # Section 5, seconds
    python3 code/z2_direct_check.py      # referee check, 4 processes, about 5 minutes
    python3 code/u1_4d.py two_starts     # referee check, a few minutes
    python3 code/analyze.py              # tables, fits, figures, budget

`code/z2core.py` holds the Z2 update and the two-level estimator; the 1980
paper reuses it. Random seeds are fixed, so reruns reproduce the numbers up to
floating-point summation order.

## Budget

98 of 100 CDC 7600 hours with the referee checks and the pilot runs
(Appendix A of the paper; pilot scripts in `code/pilots/`).

## Review history

6 November 2026. A fresh agent acting for the second line reviewed the draft and asked for a major revision: correlated fits, endpoint operators and the model error of charmonium. The revision and the response came the same day (682c9e9). Report and response were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1976-flux-tube-casimir)

The referee's own numbers that the paper does not give:

* Z2 heat bath with a site-parity checkerboard and a direct correlator, sharing no code with ours, 8 chains of 10⁴ sweeps. At β = 0.73, V(1–4) = 0.12810(19), 0.20535(48), 0.26660(95), 0.32258(182), with pulls +0.8, +0.5, +0.3, +0.6 against Table 5. At β = 0.70 and R ≤ 3 the pulls are +0.7, −0.6, −0.2. In the cost model of the paper this takes 7 hours and, per hour, beats two-level averaging for R ≤ 4.
* Jackknife errors are steady for blocks of 1 to 10 configurations. Whole-chain blocks give up to 35% more at R ≥ 6.
* The local coefficient at R√σ ≈ 0.65 is 0.0740(21) at β = 0.73 and 0.0634(9) at β = 0.70 in the first draft, a scaling violation of 4.6σ.
* Numerov shooting reproduces both charmonium fits to 0.1 MeV.
