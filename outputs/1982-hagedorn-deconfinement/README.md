# 1982: Hagedorn versus deconfinement: the closed flux tube at finite temperature

Slot 1982 of `OUTPUTS_PLAN.md` (ideas 005, 009; also 001). Tag `y1982`.

| File | Contents |
|---|---|
| `paper.md` | The paper (preprint QCDS-82/1, November 1982) |
| `REFEREE.md` | Cold referee report for the second line |
| `RESPONSE.md` | Reply to the referee and the changes made |
| `code/` | Every program behind a number in the paper |
| `results/` | Raw outputs (NPZ, JSON), `analysis82.txt` (printout of `code/analyze82.py`), `hagedorn.txt`, `gauge_check.txt`, `checks82.txt`, `pilots/` |
| `figures/` | The three figures |

## Reproduce

Python 3 with numpy, scipy and matplotlib. Times are for a 16-core machine of 2026.
The SU(2) Wilson loops use `../1978-su2-scaling/code/`; Section 6 reads the raw data of
`../1976-flux-tube-casimir/` and `../1980-excited-flux-tube/` through `../1980-excited-flux-tube/code/analyze80.py`.

    python3 code/hagedorn.py             # Section 2: level density, T_H, open and closed channels; seconds
    sh code/run_paths.sh                 # Sections 3-4: integration paths of the dual Ising model, about 30 minutes
    sh code/run_films.sh                 # Section 4.3: Ising films for the critical couplings, about 3 minutes
    sh code/run_su2.sh                   # Section 5: SU(2) at finite temperature, 18 processes, about 15 minutes
    python3 code/su2_tension82.py        # Section 5: SU(2) Wilson loops at beta = 1.88 and 2.17, 2 minutes
    sh code/run_gauge_check.sh           # Sections 3.1, 3.4: gauge-theory wall correlators, 2 minutes
    python3 code/analyze82.py > results/analysis82.txt   # tables, fits, figures, budget
    python3 code/checks82.py > results/checks82.txt      # Kaufman's formula against exact enumeration

`code/tube82.py` holds the analysis routines (integration with covariance, formula (4), cumulant crossings);
`code/ising_twist.py` the Ising lattice with an antiperiodic plane and Kaufman's exact two-dimensional formula;
`code/z2ft.py` the gauge theory at finite temperature. Random seeds are fixed.

## Budget

88 of 100 Cray-1 hours, pilots included (Appendix C of the paper; `code/pilots/README.md`).

## Review history

10 November 2026. Claude Opus 5.5 at maximum effort, acting for the second line, reviewed a frozen copy (the authors' model was Claude Fable 5.2) and asked for a major revision. All five major points were accepted the same day (4fedd1d). This was the last referee who ran simulations. Report and response were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1982-hagedorn-deconfinement)

The referee's own numbers, which the paper leaves out on purpose:

* New runs with the paper's programs, fresh seeds, K = 0.15–0.24, for the tube of length 6 at β = 0.73: E0 = 0.1732(36) on 32×20 and 0.1710(48) on 32×28 (E0·L_y = 4.8), against 0.1745(33) in the paper. The three together lie 5.0(1.3)% above the square root.
* Replicas. Pulls of ⟨S⟩_P − ⟨S⟩_A: q16/q16r rms 0.84 (χ² = 18.9/27), q12/q12r 0.87 (20.7/27), c2d/c2dr 1.09 (24.8/21). E0 from each replica: 0.6910(45) and 0.6954(41) at L = 16; 0.5082(38) and 0.5003(39) at L = 12.
* Thermalization, first fifth against the rest in all 1140 runs: rms pull 0.89, 3.3% beyond 2σ, 0.2% beyond 3σ. Cold and hot film chains agree within 1.8σ.
* Integration grid: dropping every other coupling above K = 0.20 changes F only within noise (χ² = 14.2/22). The Euler–Maclaurin term at β = 0.73 is at most 0.013 in F.
* Error of formula (4), ratio of three to two dimensions on the four N_t = 8 lattices: 1.34(21), 0.88(29), 0.64(38) at K = 0.2325, 0.235, 0.2366.
