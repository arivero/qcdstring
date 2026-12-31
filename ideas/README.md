# ideas

One file per idea that still has work of its own; the rest have a row in "Ideas without a file". Numbers are permanent. Each file follows the template
below so that the folder can be scanned quickly and so that every idea
has a test attached to it. An idea without a test goes in `journal/`
until it has one.

    # NNN. Title
    **Status:** open | in progress | supported | refuted | superseded by NNN
    **Depends on:** other idea numbers
    **Predictions:** IDs from PREDICTIONS.md

    ## Claim
    ## Known in 1974                     [1974]
    ## What the memory says              [MEMORY]
    ## Test                              [TEST]
    ## Expected outcome, and what would refute it
    ## References                        keys from papers/

Index:

| N | Title | Phase |
|---|---|---|
| 001 | The Luscher term and the Arvis spectrum | 1 |
| 002 | The Liouville field is the size coordinate | 1, 4 |
| 003 | 1/N is the string coupling | 1, 4 |
| 004 | Strong coupling, roughening, and a 1975 Monte Carlo | 1, 2 |
| 005 | The tachyon is a short-string instability | 1 |
| 006 | The massless spin-2 state is the Pomeron | 3, 4 |
| 007 | Hard scattering from a warped size coordinate | 4 |
| 008 | Quarks at the ends: massive endpoints and string breaking | 3, 5 |
| 009 | One tension: Regge slope, charmonium, Hagedorn, deconfinement | 0, 1, 5 |
| 010 | Glueballs are closed strings | 5 |
| 011 | Rigidity is irrelevant | 1 |
| 012 | The worldsheet S-matrix is a phase | 1 |
| 013 | A pseudoscalar lives on the four-dimensional worldsheet | 1, 2 |
| 014 | Casimir scaling and k-strings | 2 |
| 015 | Two-dimensional QCD is the solvable case | 5 |
| 016 | Mesons and baryons on one trajectory: the diquark string | 3 |
| 017 | Type 0 strings are the non-supersymmetric string of QCD | 6 |
| 018 | The flux tube is a membrane at strong coupling | 6 |
| 019 | k-strings are (p,q) strings and S-duality is the dual superconductor | 2, 6 |
| 020 | Two walls, two chiralities: the heterotic string as the flavoured flux tube | 6 |
| 021 | Geometry is the vacuum: the geometric transition is confinement | 6 |
| 022 | Supersymmetry from the hadron side | 3, 6 |
| 023 | Gravity-free strings: little strings and NCOS as existence controls | parallel |
| 024 | One heavy quark: a rank-one Yukawa | targets |
| 025 | A bound on generations that survives removing gravity | targets |
| 026 | Why the QCD and Fermi scales are only three decades apart | targets |
| 027 | Hidden dimensions from gauge dynamics: two decoupling conditions | 4, 6 |
## Ideas without a file

These fifteen ideas have been executed or merged. Each row keeps what is still to be done and what would refute it. The numbers stay reserved. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/ideas)

| N | Idea | State, open tests and refutation |
|---|---|---|
| 004 | Strong coupling, roughening, and a 1975 Monte Carlo | First run: Z2 on 12³, χ(2,2) = 1.23, 0.95, 0.68, 0.41, 0.17 at β = 0.3 to 0.7. Executed in QCDS-76/1, 78/1 and 80/1. Open: extend the strong-coupling series for sigma a^2 to several orders and locate the roughening singularity by ratio tests (P11); compare with the interface value beta_R = 0.479(10). |
| 005 | The tachyon is a short-string instability | Executed in QCDS-82/1: the first half is supported, and T_H as the deconfinement temperature is refuted in the three-dimensional Z2 theory. The Wilson action is reflection positive (Osterwalder–Schrader 1973), so the transfer matrix has a positive spectrum and a confining gauge theory has no tachyon; the tachyon belongs to the flat-space approximation. Refuted only by a tachyonic signal in a reflection-positive theory. |
| 008 | Quarks at the ends: massive endpoints and string breaking | Open: fit the K*, phi, charmonium and D* trajectories with J = alpha' E^2 [1 - (8 sqrt(pi)/3)(m/E)^(3/2)] for equal end masses (half the coefficient for one massive end, see idea 026) and extract m_s, m_c; Schwinger pair-creation rate in a flux tube of field sigma, hence R_b and the multiplicity per unit rapidity in jets. Refuted if strange and charmed trajectories need another slope (P12). |
| 009 | One tension: Regge slope, charmonium, Hagedorn, deconfinement | Items 1–3 (Regge slope, charmonium, Hagedorn) supported at 10–20%. Item 4, T_c ≤ T_H, refuted in the three-dimensional Z2 theory (QCDS-82/1). The tension used today is in `numerics/nucleon_scale_026.txt` and idea 026. |
| 010 | Glueballs are closed strings | Open: glueball masses against sqrt(sigma) on the same lattice, SU(2) in d = 3 first; closed-string levels in a warped geometry beyond the tensor tower; isoscalar 0++ and 2++ in central production and radiative decays. Refuted by a scalar below 2 or above 5 sqrt(sigma), or by an ordering other than 0++ < 2++ < 0-+ (P08). |
| 011 | Rigidity is irrelevant | Redundancy derived in QCDS-84/1 §2.3, massive examples in QCDS-88/1. Open: compare Z2 and compact U(1) flux-tube spectra in d = 3 with SU(2) in d = 3 at matched sigma a^2 and look for a deviation that scales like a rigidity term; remembered: Caselle, Panero, Pellegrini and Vadacchino 2014 (arXiv:1406.5127) find one for U(1), tied to the monopole scale. One-loop running of the rigidity coupling not rederived. |
| 012 | The worldsheet S-matrix is a phase | Tree phase, first-order shift and the (26-d) vertex: QCDS-84/1 §§4–5. Open: derive the rule for zero-point motion and standing waves beyond first order (a thermodynamic Bethe ansatz with this phase is the candidate); direct area-action level at L^-5; phase shifts from excited closed-tube levels. Refuted if low-energy phase shifts leave 2 delta = s/4 sigma. |
| 014 | Casimir scaling and k-strings | At intermediate R, sigma_R is proportional to C_2(R): 9/4 for the SU(3) adjoint, 8/3 for SU(2) (remembered: Bali 2000, eight SU(3) representations out to 1 fm). At large R only the N-ality k counts and the adjoint string breaks by gluon pairs. k-strings: QCDS-96/1, 01/S1, 02/1. Open: where the string part overtakes one-gluon exchange; adjoint/fundamental ratio in SU(2) at beta ~ 2.3, R = 2-4 a; binding of two strings in SU(4) by a 1/N interaction. Refuted by a ratio 2 at all R in SU(2), or by sigma_k = k sigma_1 (P10). |
| 015 | Two-dimensional QCD is the solvable case | 't Hooft's planar 2d model as a string without transverse modes: the phase-space area of 2\|p\| + sigma \|x\| <= E is E^2/sigma, so Bohr–Sommerfeld gives m_n^2 = 2 pi sigma n, the dual-model formula; numerics/thooft2d.py reproduces the slope pi^2 in units g^2 N/pi. Partons and strings coexist there. Open: WKB intercept against the numerical one; are form factors and fixed-angle scattering powers? (toy version of 007). |
| 016 | Mesons and baryons on one trajectory: the diquark string | Slopes and pairing table done (P06, numerics/regge_fit.py). Open: intercept shift of a rotating string with a diquark end against the registered offset of about 1/2; idea 026 has the one-massive-end trajectory. Refuted by slopes differing by more than 20 percent or by a pairing no better than random. |
| 017 | Type 0 strings are the non-supersymmetric string of QCD | Remembered: D3-branes of type 0B give SU(N)xSU(N) with bifundamental scalars and logarithmic running; pure QCD was never reached. Open: type 0 spectrum as the diagonal modular invariant without the GSO projection; tachyon potential with flux and the condition for a positive mass; does the short-string instability of 005 sit at the ultraviolet end of the radial profile? Refuted if flux cannot lift the tachyon in any confining background. Scope: QCDS-86/1 §4.4. |
| 018 | The flux tube is a membrane at strong coupling | Executed in QCDS-96/1 §9 and [QCDS-98/1](../outputs/1998-colour-across-dualities/paper.md). The test in pure gauge theory, P10, stays open. |
| 019 | k-strings are (p,q) strings and S-duality is the dual superconductor | Monopole vacuum: QCDS-94 note and 95/S1; sine ratio from the SU(4) curve: 96/1; wrapped D3: 01/S1; non-Abelian vortex: 03/S1; bare (p,q) labels are not N-ality: 98/1 §2.1. Open: monopole currents in the maximal Abelian gauge and their correlation with the flux tube, with a U(1) version in four dimensions. Refuted by a confining phase without monopole condensation. |
| 021 | Geometry is the vacuum: the geometric transition is confinement | D4 tip: QCDS-99/S1; wrapped fivebrane: 00/1 to 02/1 and [finite-tube spectrum](wrapped-fivebrane-spectrum.md). Open: tension at the tip of the deformed conifold as a function of Lambda alone; the N vacua as the N ways to place the flux, with theta dependence and the domain wall as a wrapped brane; gluino condensate of the geometry against the weak-coupling instanton result (Novikov, Shifman, Vainshtein and Zakharov 1983) in its N dependence. Refuted if they disagree. |
| 027 | Hidden dimensions from gauge dynamics: two decoupling conditions | Conditions derived in QCDS-86/1 §§8.3–8.4 and 10. Open: one background or anisotropic gauge action with a computed suppression scale, stable radius, every scalar, fermion and gauge zero mode accounted for, Lambda4 << M_KK << Lambda_UV with matching errors, gapped internal modes on its long tube, and anomalies checked. The D4 route is narrowed (QCDS-99/S1), and an exact three-sphere survives on the wrapped fivebrane (00/1). |

Ideas 023-026 come from the second line (`second_line/README.md` maps
their tests T01-T14 onto this index).
