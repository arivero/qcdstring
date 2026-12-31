# 1978: The SU(2) string tension between strong coupling and asymptotic freedom

Slot 1978 of `OUTPUTS_PLAN.md` (idea 004, with the hadron checks of 009). Tag `y1978`.

| File | Contents |
|---|---|
| `paper.md` | The paper (preprint QCDS-78/1, November 1978) |
| `REFEREE.md` | Cold referee report for the second line |
| `RESPONSE.md` | Reply to the referee and the changes made |
| `code/` | Every program behind a number in the paper |
| `results/` | Raw outputs (JSON), `analysis78.txt` (printout of `code/analyze78.py`), `checks78.txt` |
| `figures/` | The three figures |

## Reproduce

Python 3 with numpy, scipy and matplotlib. Times are for a 16-core machine of 2026.

    python3 code/checks78.py              # exact checks of the programs, about a minute
    python3 code/su2_runs.py loops        # Wilson loops at twelve couplings, 12 processes, about 15 minutes
    python3 code/su2_runs.py cycle        # thermal cycle on 8^4, about 10 minutes
    python3 code/su2_runs.py heat         # plaquette fluctuations, 7 processes, a few minutes
    python3 code/su2_runs.py fv           # referee checks: 8^4 at 2.4, 12^4 hot start at 2.5, a few minutes
    python3 code/bottomonium78.py         # Section 7, reads the 1976 potentials, seconds
    python3 code/analyze78.py             # tables, fits, figures, budget

`code/su2core.py` holds the SU(2) heat bath, one-link averages, smearing and
Wilson loops. `code/bottomonium78.py` imports the radial solver of
`../1976-flux-tube-casimir/code/charmonium76.py` and reads its results.

## Budget

95 of 100 CDC 7600 hours, referee checks and disk traffic included (Appendix A of the paper).

## Review history

6 November 2026. A fresh agent acting for the second line reviewed the draft and asked for a major revision: the scaling claim, the errors at β ≥ 2.4, the finite-volume paragraph and Section 7. The revision and the response came the same day (07f2676). Report and response were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1978-su2-scaling)

The referee's own numbers that the paper does not give:

* Smaller boxes, run with `su2core.py` and fresh seeds. At β = 2.6 the 12⁴ box (L√σ = 1.8, 160 measurements) puts V(6) 0.040(8) below the 16⁴ value at T = 4, and the tension at 0.47–0.64 of its 16⁴ value. The paper cites this effect without measuring it. At β = 2.4, 8⁴ lies 4–9% below 12⁴ at T = 2. At β = 2.5, 12⁴ against 16⁴ gives tension ratios of 0.98–1.03 ± 0.1, while the paper, from a hot start, measures 14–19% less.
* A fit of R∞(1 + c g²) to the three ratios at β = 2.4–2.6 gives R∞ = 21 ± 51, so these points do not fix the continuum value.
* In a constant Abelian field the code returns W(R,T) = [cos(fRT) + 2]/3 to 10⁻¹⁶. Kolmogorov–Smirnov tests of the heat-bath draw pass for βk = 0.3–15 (pooled pull 1.45 over 2·10⁷ draws). The series term −4u⁴ was derived again.
