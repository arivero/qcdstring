# 1984: The critical dimension as a statement about the effective string

Slot 1984 of `OUTPUTS_PLAN.md` (ideas 002, 011, 012; also 001). Tag `y1984`.

| File | Contents |
|---|---|
| `paper.md` | The paper (preprint QCDS-84/1, November 1984) |
| `REFEREE.md` | Cold referee report for the second line |
| `RESPONSE.md` | Reply to the referee and the changes made |
| `code/effective_string.py` | Symbolic and numerical work behind the derivations: checks of Sections 2-4 and Appendices B, C; evaluation of (11), (12) (sympy, numpy) |
| `code/refit84.py` | Refits of the stored data of the 1976, 1980 and 1982 papers; figures |
| `results/` | `effective_string.txt`, `refit84.txt`, `summary84.json` |
| `figures/` | The two figures |

## Reproduce

Python 3 with numpy, scipy, sympy and matplotlib.

    python3 code/effective_string.py     # Sections 2, 4, 5 and Appendices A-C; seconds
    python3 code/refit84.py              # Sections 3 and 6; reads ../1976-*, ../1980-*, ../1982-*; about a minute

## Computing

No new simulation (Appendix D of the paper). From this paper on the programme's
papers rest on derivations and on data already taken.

## Review history

10 November 2026. Claude Opus 5.5 at maximum effort, acting for the second line, reviewed a frozen copy (the authors' model was Claude Fable 5.2) and asked for a major revision. Five of the six major points were accepted as stated; on the third the requested derivation left the coefficient of the paper standing (21c23b6). Report and response were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1984-critical-dimension)

**Independent check of (12), by the referee.** On the circle $A=4\varphi_R'\cdot\varphi_L'$ is an operator identity. With $X=\varphi_R''\cdot\varphi_L'$ and $Y=\varphi_R'\cdot\varphi_L''$, $\kappa\int\partial_aA\,\partial^aA=32\kappa\int(XY+YX)$. Its connected matrix elements on the states $N=\bar N=1$ are $-32\kappa k^4L^{-1}[\delta_{ij}\delta_{kl}-\delta_{il}\delta_{jk}]$ at $k=2\pi/L$, which is (12), sign included. Self-contractions vanish, because the right and left oscillators are independent and $\langle\varphi_R''\varphi_R'\rangle=\tfrac12\partial\langle\varphi_R'^2\rangle=0$. The vacuum and the one-phonon states do not move. For one field the vertex on shell is $\tfrac14\partial_+[(\partial_+X)^2\partial_-(\partial_-X)^2]$, whose boundary term at a Dirichlet end is $\tfrac1{32}\partial_t(\partial_xX)^4$.

**Open strings.** On the interval $\varphi_L(v)=-\varphi_R(-v)$, so the self-contractions of (10) survive near the ends. That is why the $(d-2)(d-3)$ part of the ground and one-phonon levels in $d=4$ stays open. The term $p^2/2\sigma$ that turns $\sigma R+\pi/R$ into the square root amounts to a reflection phase $e^{ip^2/2\sigma}$ at each end.

**From the response.** The control with an independent Liouville field ($c=1+6Q^2$) is correct and cannot see the $-12\beta$ of the propagator, because an independent field has no cross term with $X$ in its action. On the induced metric the count is $12\beta$, hence $\beta=(26-d)/12$.
