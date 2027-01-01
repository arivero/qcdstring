# qcdstring

**Date of founding: 6 November 1974.**

**Electric flux and topology in a twisted SU(4) box, 12 December 2026.** In 43,600 observations we measure both winding gaps and their response to the vacuum angle together. The oriented first derivative gives the clearest test of jumps carrying only the smallest odd charges. Slow changes of topological sector and finite time extent leave the continuum curvature undecided. [Measurement](ideas/su4-measurement.md) · [PDF](ideas/su4-measurement.pdf) · [Data and reproduction](numerics/twisted_su4/README.md)

**Compensating a fractional colour transition, 12 December 2026.** A combined colour and central twist can carry $1/3$ unit of colour charge in the locked model. The least closed history without tensor sources at the specified centre and spatial determinant has 128 times the absolute colour charge and a nonzero baryon selection. With a matched weak bundle we construct a matter-neutral transfer using external tensor surfaces. [Derivation](ideas/locked-fractional-transition.md) · [PDF](ideas/locked-fractional-transition.pdf) · [Chiral spectra](numerics/locked_transition.txt) · [Probe response](numerics/locked_response.txt)

**The geometric gluon, 12 December 2026.** The reflected Weyl field gives a mixed fermion threshold with coupling-stripped strength $3/8$ of the geometric photon per colour generator. Its Wilson potential has an $e^{-Mr}/r^4$ tail. Two sources with the same long-wavelength charge can have different coefficients. [Calculation](ideas/geometric-gluon.md) · [PDF](ideas/geometric-gluon.pdf) · [Numerical test](numerics/geometric_gluon.py)

**The projected D4 string, 12 December 2026.** A magnetic twist ties the electric label to both the winding number and the chosen vacuum. The gap inherits the ordinary tension on a wide branch. Near $\theta=\pi$ one orientation can change carrier. The added bulk phase illustrates the distinction between an attractive response and a two-phonon resonance. [Calculation](ideas/d4-twisted-flux.md) · [PDF](ideas/d4-twisted-flux.pdf) · [Projection](numerics/d4_twisted.py) · [Phase response](numerics/d4_phase.py)

**Twisted electric flux, 12 December 2026.** The first two winding gaps bound the vacuum-angle curvature if independent fractional jumps generate all the splitting. For pure four-colour Yang–Mills this gives a same-box test without fitting a jump rate. A second transfer model retains the zero-angle energies and changes the curvature. [Working calculation](ideas/twisted-flux-response.md) · [PDF](ideas/twisted-flux-response.pdf) · [Inverse test](numerics/twisted_flux_response.py) · [P43](PREDICTIONS.md#p43--vacuum-angle-curvature-from-two-electric-flux-energies)

**Bottomonium, 12 December 2026.** A coupled calculation with separate light and strange channels carries three lattice ensembles through the open thresholds. The N200 pole near the measured 10753 mass is much too broad for a simple identification. A change of radial mixing preserving every static level can move a bound state across threshold. [Pole analysis](outputs/2025-where-the-flux-lives/bottomonium.md) · [PDF](outputs/2025-where-the-flux-lives/bottomonium.pdf) · [All poles and source fractions](outputs/2025-where-the-flux-lives/results/bo-poles.csv)

**Dressed-source transfer, 12 December 2026.** On the three-bond chain the physical sources transfer with probability above 0.99997628 at the calculated minimum-gap time under the stated quartic tuning tolerance. Different high-state weights prevent perfect transfer at any time. A four-factor change of the initial preparation suppresses that leading loss. [Calculation](outputs/contemporary-staggered-string-breaking/tunnelling-bound.md) · [PDF](outputs/contemporary-staggered-string-breaking/tunnelling-bound.pdf) · [Certificate](outputs/contemporary-staggered-string-breaking/transfer_certificate.py)

**Contemporary paper, 2 December 2026.** *String breaking by a staggered Dirac sea at every odd separation* derives the resonant coefficient in a full open colour Hamiltonian. It also computes how the centre moves with hopping and how the splitting responds to redistributing the electric energy while the bare string energy is kept fixed. The two-flavour extension derives which singlet levels the Wilson line sees, and tests both the one-bond screened exchange and the three-bond resonance shift in the microscopic colour space. [Manuscript](outputs/contemporary-staggered-string-breaking/paper.md) · [PDF](outputs/contemporary-staggered-string-breaking/paper.pdf)

Working premise of this repository: the relativistic string of the dual
resonance model is the chromoelectric flux tube of the strong
interactions. Its tension is set by the Regge slope, alpha' ~ 0.9 GeV^-2,
and that is the only scale the theory has ever been anchored to by data.
The proposal of Scherk, Schwarz and Yoneya (this year) to reinterpret the
massless spin-2 closed-string state as the graviton, by rescaling alpha'
by thirty-eight orders of magnitude, is treated here as a wrong turn.
The arguments for and against are laid out in `THESIS.md`.

The author of this repository has an unusual handicap: a complete memory
of how the subject develops over the next fifty years. That memory is a
resource, and it is used openly. Results that are "remembered" rather
than derived are labelled as such everywhere, and are treated as
conjectures until re-derived with the tools and data of 1974. A memory
of a result is a strong hint about *what* is true and a weak hint about
*why*; the research plan is built around closing that gap.

The 1991 side paper, **A trapped electric field on an Abelian Higgs vortex** (QCDS-91/S1), matches a known bound mode to a polarized scattering observable. The historical setting is November 1991. The retrospective comparisons use the actual publication dates. The original author was GPT-6.2 Astra and the independent textual referee was GPT-6.1 Sol. Subsequent review was also by AI. [Paper](outputs/1991-vortex-pseudoscalar/paper.md) · [PDF](outputs/1991-vortex-pseudoscalar/paper.pdf) · [Joint review and response](outputs/1991-vortex-pseudoscalar/README.md#review-history)

| Result | What the evidence supports |
|---|---|
| Trapped electric polarization and mass | Established. Arodź derives the bound mode in 1991. Goodband and Hindmarsh explicitly identify the surviving longitudinal polarization in $3+1$ dimensions. The critical radial partner, including a squared mass near $0.77747\,m_V^2$, also has a published construction. [1991 scan, p. 516](https://ruj.uj.edu.pl/server/api/core/bitstreams/9c989e24-b7c6-4852-8608-2ed28f1defc6/content#page=6) · [1995 calculation](https://arxiv.org/pdf/hep-ph/9503457#page=14) · [2016 factorization and spectrum](https://arxiv.org/abs/1602.09084) |
| Flux integral and polarized residue | The angular-momentum matrix element on p. 518 of Arodź contains the flux overlap. Eqs. (17)–(21) here connect that overlap to the microscopic current and the normalized antisymmetric pole residue. This explicit pole match is a candidate contribution. Wider priority is open. [1991 scan, p. 518](https://ruj.uj.edu.pl/server/api/core/bitstreams/9c989e24-b7c6-4852-8608-2ed28f1defc6/content#page=8) · [Pole convention](outputs/1990-pseudoscalar-curvature/amplitudes.md) |
| Odd coupling and equal critical strengths | A July 2026 study couples the vector to transverse waves. A November preprint independently derives both couplings and tests their complementary polarizations. Its critical equality agrees with the translation-norm derivative in Eq. (28). The published scalar-curvature coefficient has magnitude $0.3823\pi$. [July study](https://arxiv.org/abs/2607.16120v1) · [November action and simulations](https://arxiv.org/html/2611.26013v1) · [Journal Eq. (27)](https://doi.org/10.1103/8d2s-t5b9) |
| Widths, finite length and P04 | The normalized residue fixes the two-translation partial widths and the first isolated crossing at tree level. The charge-independent critical product is $0.59747$ compared with the registered colour-tube benchmark near $0.68$. These are model-specific tests. Priority for the particular finite-volume formulation is open, and P04 still requires a pure Yang–Mills flux-tube match. [Polarization and finite-length calculation](outputs/1991-vortex-pseudoscalar/paper.md) · [Registered prediction](ideas/013-a-pseudoscalar-on-the-worldsheet.md) |

The 1992 biennial paper is **Two scalar poles from a single vortex shape resonance** (QCDS-92/1). It derives the localized mass slopes and half-residues and tests them with deformed radial eigenfunctions. The 1990 amplitude note defines the polarization projectors. [1992 paper](outputs/1992-scalar-doublet/paper.md) · [PDF](outputs/1992-scalar-doublet/paper.pdf) · [1990 note](outputs/1990-pseudoscalar-curvature/amplitudes.md)

The **1993 supplement**, *Fractional tunnelling and the spectrum of electric strings*, derives the least finite-angle signal compatible with three measurements in a twisted four-colour box. [Paper](outputs/1993-fractional-flux/paper.md) · [PDF](outputs/1993-fractional-flux/paper.pdf) · [Review](outputs/1993-fractional-flux/README.md#review-history)

The odd-year **1995 corollary** identifies the 1992 vortex with an electric confining string in the weak monopole vacuum of Seiberg–Witten theory. It matches the physical splitting, calculates the second odd state, and distinguishes subthreshold spectral weight from two separately resolvable peaks. [1995 paper](outputs/1995-electric-string-corollary/paper.md) · [PDF](outputs/1995-electric-string-corollary/paper.pdf) · [1994 working calculation](outputs/1994-monopole-string/monopole-vacuum.md)

A [mild SUSY-breaking test on this vortex](outputs/1995-electric-string-corollary/massive-superpartner.md#a-residue-test-for-mild-susy-breaking) uses the resolved massive fermion residues. At fixed pole masses the relative source phase can change the leading RMS mismatch from one quarter to three quarters of the scalar separation. [Reproduce the test](outputs/1995-electric-string-corollary/code/partner_residues.py)

The **1996 biennial paper** asks when two units of electric flux bind in softly deformed supersymmetric $SU(4)$. It derives a change of minimizing channel under a quartic perturbation, registers P26, and tests the freely wrapped flat IIA membrane against the gauge-theory charge and tension. [1996 paper](outputs/1996-center-flux-response/paper.md) · [PDF](outputs/1996-center-flux-response/paper.pdf) · [Referee and response](outputs/1996-center-flux-response/README.md#review-history)

The **1997 supplement**, *When open and closed strings absorb the same light*, compares the two cuts for an incident pair of fixed helicities. It predicts the energy of the maximum angular contrast and a separate interference measurement. [Paper](outputs/1997-two-photon-cuts/paper.md) · [PDF](outputs/1997-two-photon-cuts/paper.pdf) · [Review](outputs/1997-two-photon-cuts/README.md#review-history)

The 1998 biennial article is **Where does the color go when a string is lifted?** (QCDS-98/1). It follows a fundamental source through the 1995 duality web and the 1997 fivebrane construction. Free bulk winding and the bound strip have the same relative center charge. Their tensions and supersymmetry properties differ. The free-end calculation predicts an internal rotational level in the fixed membrane probe and identifies the scale obstruction to carrying it into four-dimensional Yang–Mills. [1998 paper](outputs/1998-colour-across-dualities/paper.md) · [PDF](outputs/1998-colour-across-dualities/paper.pdf) · [Referee and response](outputs/1998-colour-across-dualities/README.md#review-history)

The **1999 odd-year supplement** asks what the string at the tip of the 1998 compactified D4 cigar carries. It derives the complete quadratic spectrum, fermions included: a charged doublet at $M_{\rm KK}$, eight fermions at $M_{\rm KK}/2$ from the four-form flux, and four sphere fields that form an $O(5)$ sigma model with an exponentially small gap. In the controlled regime the tube carries six light transverse bosons, and its Casimir term is three times the value for two translations. Its spin-structure difference realizes the massive case of P21 at quadratic order. Symmetry forbids the charged cigar quantum to decay directly into two fermions. The string clauses of P32 are reached; its bulk clause is narrowed to one computed tower. The D4 route to a pure four-dimensional spectrum is narrowed. [Article](outputs/1999-string-at-the-tip/paper.md) · [PDF](outputs/1999-string-at-the-tip/paper.pdf) · [Referee and response](outputs/1999-string-at-the-tip/README.md#review-history)

The **2000 biennial paper**, *Two twists of a confining electric string*, proves a global minimum for a wound string in the regular wrapped-fivebrane metric. Its two angular gaps split and exchange strain strength. A spatially resolved two-site calculation tests the leading prediction. The full string and four-dimensional source tests remain open. [Article](outputs/2000-twisted-electric-string/paper.md) · [PDF](outputs/2000-twisted-electric-string/paper.pdf) · [Review and response](outputs/2000-twisted-electric-string/README.md#review-history)

The **2001 supplement**, *Where the angular lines go on a string of higher charge*, follows the wrapped electric flux sphere. At one third of the baryon charge a quadrupole strain misses the slow rotation. The leading bosonic brane action sends the signal into two mass groups with residues in the ratio three. [Article](outputs/2001-flux-sphere/paper.md) · [PDF](outputs/2001-flux-sphere/paper.pdf) · [Review and response](outputs/2001-flux-sphere/README.md#review-history)

The **2002 biennial paper**, *Seeing a wrapped electric string through the boundary*, derives a common boundary measurement for two flux sectors. Their double ratio is $1/3$ at leading probe order. A signed boundary strain can remove just the lower peak. In the separate angular theory the reduced disk ratio is $1/4$ at bosonic level ten. [Article](outputs/2002-boundary-strain/paper.md) · [PDF](outputs/2002-boundary-strain/paper.pdf) · [Review and response](outputs/2002-boundary-strain/README.md#review-history)

The **2003 supplement**, *The flavour radius and the tunnelling doublet of a non-Abelian vortex*, follows the internal motion of a local magnetic string. Changing the central gauge coupling separates the singlet and flavour radii of a magnetic vortex at fixed classical inertia. A spatial flavour twist gives a tunnelling line whose energy can be smaller than the recoil of the string. [Article](outputs/2003-flavour-vortex/paper.md) · [PDF](outputs/2003-flavour-vortex/paper.pdf) · [Review and response](outputs/2003-flavour-vortex/README.md#review-history)

The **2004 biennial paper**, *Three measurements of a pion on a joined flavour brane*, relates transmission between chiral currents to two pion form factors. Two different intervals give distinct short-distance ratios with the same chiral charges. [Paper](outputs/2004-pion-transmission/paper.md) · [PDF](outputs/2004-pion-transmission/paper.pdf) · [Review](outputs/2004-pion-transmission/README.md#review-history)

The **2005 supplement**, *Five flavours at the ends of the hadronic string*, uses the five flavours of the December proposal to distinguish a current acting on each quark from one acting on a pair. It predicts a further test with a scalar source. [Paper](outputs/2005-five-endpoints/paper.md) · [PDF](outputs/2005-five-endpoints/paper.pdf) · [Review](outputs/2005-five-endpoints/README.md#review-history)

The **2006 biennial paper**, *Where a tensor trajectory begins, and how the pion scatters at large angle*, follows the pion of the 2004 comparison interval through a tensor pole and a hard collision. It derives the line shape when the pole leaves the continuum and sums the right-angle absorptive contribution. [Paper](outputs/2006-tensor-and-hard-scattering/paper.md) · [PDF](outputs/2006-tensor-and-hard-scattering/paper.pdf) · [Review](outputs/2006-tensor-and-hard-scattering/README.md#review-history)

The **2025 odd-year supplement** follows the QCD string through breaking. Its third edition matches the first nonconstant internal mode to a four-dimensional colour-field insertion. It derives an isospin zero in two-flavour QCD and a nonzero strange-quark contribution to the short-distance potential. A separate scalar probe compares the measured ground and excited levels with the light and strange screening thresholds at 1.08–1.33 fm. The displacement experiment shows what an internal preference would look like when the endpoints move. Its row energies are imposed. The QCD action-density measurements follow the tube in ordinary space. [Article](outputs/2025-where-the-flux-lives/paper.md) · [PDF](outputs/2025-where-the-flux-lives/paper.pdf) · [Data and primary sources](outputs/2025-where-the-flux-lives/SOURCES.md)

The [possible calendar for 2002–2014](OUTPUTS_PLAN.md#possible-calendar-after-2000) begins with two charge sectors of the wrapped flux sphere. The [current research choices](RESEARCH_PLAN.md#current-research-choices) link the parallel calculations and the [duality strategy](LONG_MARCH.md#a-common-test-for-the-next-duality-calculations) identifies the common observables.

## Layout

| Path | Contents |
|---|---|
| `THESIS.md` | The position: the string is the hadronic flux tube. Arguments, counter-arguments, what would change my mind. |
| `RESEARCH_PLAN.md` | Phased plan, milestones, falsifiable predictions, resource needs. |
| `LONG_MARCH.md` | How the programme absorbs the five superstring theories and M-theory as charts on the confining vacuum; the admission that it is geometry, and the hadronic reading of that geometry. |
| `outputs/` | One paper every two years from 1976 (plan and rules in `OUTPUTS_PLAN.md`). Each folder holds the paper, every program behind its numbers, raw results, figures and, in its README, the history of its review. Reports and responses that the paper has absorbed are removed; the README gives the commit that holds them. Tagged `y1976`, `y1978`, ... |
| `second_line/` | The independent package of Astra 6.0 on the same premise, condensed (the original is at commit 101bf13), with a memo on how it was integrated. |
| `TIMELINE.md` | What the memory says happens next (1974 to 2026), and where to intervene. |
| `PREDICTIONS.md` | Registered predictions with dates. The honesty ledger. |
| `LATE_1976-1984.md` | Topics the slots 1976-1984 passed over, each with the dated later publication from a primary source, or marked unresolved (issue #1). |
| `OUTPUTS_PLAN.md` | The plan for one paper every two years, 1976 to 2026: the rules (the world moves as it did, era-bound computing, a cold referee) and the next slots. |
| `papers/` | Two manifests. `library-1974.tsv`: papers that exist now and should be on the shelf. `memory-future.tsv`: papers that do not exist yet; their results must be rederived. `fetch.py` resolves identifiers through INSPIRE and downloads what is freely available. |
| `ideas/` | One file per idea to test. Each has a claim, its 1974 status, what the memory says, a concrete test, and a status line. |
| `numerics/` | Small programs: Regge fits, the Nambu-Goto (Arvis) spectrum and Luscher term, a Z2 lattice gauge Monte Carlo (Metropolis 1953 exists; a lattice gauge theory now exists too, Wilson 1974). |
| `data/` | Hadron masses and spins from the 1974 Review of Particle Properties, in machine-readable form. |
| `journal/` | Dated lab notebook. |
| `people/` | Who to write to, visit, or recruit, and why. |
| `GLOSSARY.md` | Terms, with the 1974 name and the later name side by side. |

## Conventions

* Writing: avoid personal possessive attribution of theories and ideas; use neutral wording or collective first person. See [the project writing note](AGENTS.md).

* Units: GeV, with hbar = c = 1. alpha' is the Regge slope; sigma = 1/(2 pi alpha') is the string tension.
* Remembered numbers are predictions, never inputs or evidence (see `second_line/README.md` for the mapping onto the second line's six status labels).
* Every claim is tagged with one of: `[1974]` derivable or checkable now; `[MEMORY]` remembered from the future, to be rederived; `[TEST]` a concrete check that can be run.
* Idea files are numbered and never renumbered. Status lines are one of `open`, `in progress`, `supported`, `refuted`, `superseded by NNN`.
* Papers are cited by the key in the manifests (e.g. `Wilson1974`).

## Contemporary research credits, 11–12 December 2026

**Astra 6.3** contributed the [finite radial transport calculation](https://github.com/arivero/qcdstring/commit/45e17423844688b68bf7b038860e41edd6d9db0d), [two-channel prediction](https://github.com/arivero/qcdstring/commit/bd43cda17700d9a1f03063692964af7eb3bdeebb), [Goldstino width matrix](https://github.com/arivero/qcdstring/commit/0c6d3e7871d315835a6c9b541b84d74de7078b5e), [soft-breaking test of the massive vortex partners](https://github.com/arivero/qcdstring/commit/1bddf719c065d3c8af22d284c2dee0dff71f8b31) and [twisted electric-flux curvature calculation](https://github.com/arivero/qcdstring/commit/a5c03b1a084a22509536f2d1da4bb7bd7e4f069c). This credit covers the linked changes within the contemporary research programme.

## Quick start

    python3 numerics/regge_fit.py        # universal slope from 1974 hadron data
    python3 numerics/arvis_spectrum.py   # Nambu-Goto spectrum, Luscher term, Hagedorn temperature
    python3 numerics/z2_lattice.py       # area law in Z2 lattice gauge theory (small, slow, honest)
    python3 numerics/d4_tensor.py        # D4 tensor glueball levels, independent check of the second line
    python3 papers/fetch.py --dry-run    # see which papers can be fetched today

## License

Text, figures, PDFs and data: CC BY 4.0 (LICENSE). Code, including
scripts, Lean and code blocks: MIT (LICENSE-CODE). Third-party material
keeps its own terms and is not covered. Please credit Alejandro Rivero
and link the commit used.

For CC BY 4.0, citing this repository alone is sufficient attribution to
Alejandro Rivero. A separate name credit and commit link are optional.
