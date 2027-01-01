# Output plan: one paper every two years, 1976 to 2026

Agreed 6 November 2026 (machine date).

* **Cadence.** One paper per even year from 1976 to 2026, in
  `outputs/<year>-<slug>/`: the paper, the code behind every number in
  it, a ledger update, and the history of its review. Each paper is tagged
  `y<year>`. Commit dates stay real; the fictional year lives in the
  tag and the folder name.
  QCDS-91/S1 is a separately numbered 1991 side paper. The biennial
  sequence includes the 1990 amplitude working note and the completed 1992 main article. QCDS-95/S1 is an odd-year corollary applying QCDS-92/1 after the 1994 gauge-theory result. QCDS-99/S1 is an odd-year supplement to QCDS-98/1 that computes the spectrum of the string in the 1998 compactified D4 background. QCDS-25/S1 uses the 2024 literature for a retrospective on the QCD flux tube and its breaking, outside the even-year sequence.
* **Paper length.** Starting with the 1990 paper, each completed manuscript
  must contain at least 15,000 tokens. Count the full `paper.md`, including
  equations, appendices and references, with the `o200k_base` encoding.
* **The world moves as it did.** Every published result appears on its
  historical date (Creutz 1979, Green-Schwarz 1984, Maldacena 1997, the
  lattice measurements), and other authors never read our papers. Our
  line reacts to those discoveries in the next slot, and its later
  papers cite its own earlier ones.
* **Era-bound computation.** Each paper's numerics are capped at the
  computing budget of its year: roughly a hundred hours of the best
  machine available to a university group.
* **Referee.** The second line (Astra 6.0) receives each draft without
  our notes and writes a report. In practice the
  report is written by a fresh agent instructed to act for the second line,
  given only the paper folder (and earlier papers of this line) and the
  second line's own package; Astra 6.0 itself is not consulted. The agent
  reads that package at commit 101bf13, before its briefs were condensed into
  `ideas/`. The report and our response are committed with the draft. Once the
  paper has absorbed them they are removed, and the folder README keeps a
  "Review history": dates, referee, verdict, any calculation of the referee
  that the paper does not hold, and the commit with the full texts. From the 1986
  report on, the referee reads and does not compute: it judges the paper, the
  stored printouts and the programs as text, and turns a check it would have
  liked to run into a requested change, which the authors then carry out in
  the response. (The referees of 1976 to 1984 reran programs, and those of
  1976 to 1982 ran small simulations of their own.) Since 1982 the referee is
  a different model from the author.
  **1986 exception:** the user explicitly waived the independent referee on
  13 November 2026 and requested author checks and publication without it.
  The 1986 package records the waiver at publication. A later AI hand check on the homogeneous saddle and printed values is dated separately in the [November joint review](outputs/1991-vortex-pseudoscalar/README.md#review-history).
* **Evidence.** Remembered numbers choose the work and sit in the ledger
  as predictions. A paper closes a ledger entry only by computing it.
* **Only the next slots are fixed.** Later slots are rewritten as results
  and historical discoveries arrive.
* **Theory first from 1984.** Agreed 10 November 2026 (machine date), while
  the 1982 runs were finishing. From the 1984 paper on, the papers
  concentrate on theoretical results. Two reasons: once computing becomes
  parallel, the budget of one machine no longer represents what scientists
  had; and string theory has never been a computational subject. Numerics
  from 1984 on are checks of derivations and refits of data already taken.
  The era-bound budget above applies to the papers up to 1982.
* **What the string is.** As throughout the repository: the string is
  never treated as a theory of gravity. At most it is a theory with a
  geometric formulation that includes more dimensions.
* **Off the remembered line (proposed 10 November 2026, from 1986).** Up to
  1984 every result of the papers has a counterpart somewhere in the
  remembered literature, usually later than the paper's date. From the 1986
  slot (the superstring years read from the hadron side) that stops being
  true. Each paper's memory appendix then separates three kinds of
  statement: remembered and re-derived; remembered and used only to choose
  the work; and statements with no remembered counterpart, for which the
  derivation in the paper is the only support and which the referee is
  asked to press hardest.
* **Lost and late.** A result is *lost to the chronology* only if nobody
  has published it and nobody will: it was within reach of one of our
  slots, has no counterpart in the real literature, and this line can no
  longer obtain it. Such a result gets an issue on the repository (label
  `lost-in-chronology`). A result that our slots passed over and that the
  world publishes at a later date is only *late to the chronology*: this
  line loses the priority and nothing else. Late items are worth a mention
  and are minor; they are collected in one issue per stretch of slots
  (label `late-to-chronology`). What the world had already published
  before our slot is neither.
  *Slots 1976-1984:* [issue #1](https://github.com/arivero/qcdstring/issues/1)
  holds the list; [`LATE_1976-1984.md`](LATE_1976-1984.md) gives the nine
  items their dated dispositions from primary sources (checked 26 November
  2026), with the unresolved parts named, the four controls the world had
  already published, and the related 1991 Abelian Higgs result. The two
  items the 1984 revision left for 1986, the direct area-action level at
  order L^-5 and the rules of QCDS-84/1 Section 4.2 beyond first order, are
  recorded unfinished by the 1986 and 1988 papers and carried in the 1990 row
  below; the world publishes them in 2009 and 2012-13, so they are neither
  late nor lost while the march stays before those dates.

| Year | Working title | Ideas | Status |
|---|---|---|---|
| 1976 | The Casimir energy of a flux tube, and an area law on the computer (Z2 in 3d, U(1) in 4d) | 001, 004, 009 | done: `outputs/1976-flux-tube-casimir/`, tag `y1976` |
| 1978 | SU(2) string tension and asymptotic scaling | 004 | done: `outputs/1978-su2-scaling/`, tag `y1978` |
| 1980 | Excited flux-tube levels, the square-root spectrum, roughening; longer strings to separate the Casimir coefficient from an endpoint term | 001, 011 | done: `outputs/1980-excited-flux-tube/`, tag `y1980` |
| 1982 | Hagedorn versus deconfinement: the closed flux tube at finite temperature (Z2 in 3d through the dual Ising model; SU(2) in 4d) | 005, 009, 001 | done: `outputs/1982-hagedorn-deconfinement/`, tag `y1982` |
| 1984 | The critical dimension as a statement about the effective string (theory; refits of the 1976-1982 data) | 002, 011, 012, 001 | done: `outputs/1984-critical-dimension/`, tag `y1984` |
| 1986 | Ten years of QCD strings: fermions, hidden dimensions, and the long flux tube. Review of 1976-1986; massive determinants and a homogeneous large-flavour Gross-Neveu sector; dimensional suppression as a conditional consistency requirement | 017, 020, 022, 027, 012 | issued with author checks under the explicit referee waiver, with a later scoped AI check: `outputs/1986-fermionic-flux-tube/`, tag `y1986` |
| 1988 | Thickness and curvature of a confining string: massive modes and the limits of rigidity. Exact quadratic normal-field model, determinant and boundary tests; scalar-curvature exchange and its leading L^-7 vacuum shift in d = 3 | 011, 012; boundary of 013 | done: `outputs/1988-thickness-curvature/`, tag `y1988`; independent read-only report and four clarifications addressed |
| 1990 | A pseudoscalar curvature coupling on the four-dimensional tube: derive the allowed normal-bundle interaction and its scattering channels, with mass and coupling left to matching. Compare physical exchange with the anomaly proposal of 1984. Carried over: direct area-action L^-5 calculation and the rules of 1984 Section 4.2 beyond first order. Solve the mixed endpoint problem before a rotating intercept is attempted | 013, 012, 011; 006 only if endpoints are controlled | Proposed paper. [Normal-bundle vertex and polarization amplitudes](outputs/1990-pseudoscalar-curvature/amplitudes.md) derived (working note, tag `y1990`). The 1988 referee also suggested the mixed endpoint calculation. |
| 1991 (extra) | A trapped electric field on an Abelian Higgs vortex. Match the odd pole to two transverse phonons and resolve the degenerate even partner at critical coupling. | 013, 012 | [QCDS-91/S1](outputs/1991-vortex-pseudoscalar/paper.md), outside the biennial march. GPT-6.2 Astra (max) authored the original and GPT-6.1 Sol (high) reviewed it as text. Tag `y1991` identifies the November 20 edition at `4a6c4da`. The [later response](outputs/1991-vortex-pseudoscalar/README.md#review-history) documents subsequent source and numerical checks. |
| 1992 | Two scalar poles from a single vortex shape resonance. Exact localized slopes, trace residues, probe charges and a detuning control, before the Seiberg–Witten identification. | 012, 013, 018 | [QCDS-92/1](outputs/1992-scalar-doublet/paper.md), tag `y1992`. Independent read-only referee and author response. |
| 1993 (supplement) | Fractional tunnelling and the spectrum of electric strings | P10, P43, P48, P51 | [QCDS-93/S1](outputs/1993-fractional-flux/paper.md), tag `y1993`. P51 reached for the tilted transfer experiment. Physical rates remain open. [Review](outputs/1993-fractional-flux/README.md#review-history) |
| 1994 | Calculate the flux tube and its validity range in a softly deformed monopole vacuum. | 018, 019 | [Working calculation of the monopole vacuum, electric flux and tension](outputs/1994-monopole-string/monopole-vacuum.md) and [test of the odd pole](outputs/1994-monopole-string/pseudoscalar.md). |
| 1995 (corollary) | What the vortex doublet predicts on a Seiberg–Witten electric string. Fundamental-source matching, odd spectral weight and the resolution hierarchy. | 013, 018, 019 | [QCDS-95/S1](outputs/1995-electric-string-corollary/paper.md), tag `y1995`. Independent read-only referee and author response. |
| 1996 | Compare flux sectors at weak deformation and identify a candidate carrier of center charge in the type IIA construction. | 018, 019 | [QCDS-96/1](outputs/1996-center-flux-response/paper.md), tag `y1996`. Derived the screened quartic-source response and narrowed the flat IIA candidate. [Referee and response](outputs/1996-center-flux-response/README.md#review-history). |
| 1997 (supplement) | When open and closed strings absorb the same light | 006, P52 | [QCDS-97/S1](outputs/1997-two-photon-cuts/paper.md), tag `y1997`. P52 reached for the single flat brane. The confining tensor remains open. [Review](outputs/1997-two-photon-cuts/README.md#review-history) |
| 1998 | Attempt the controlled superstring or M-theory tube before 2000. Derive the tension and light fields, then predict a polarized finite-length excitation from independent inputs. | 018, 019, 027 | Published [QCDS-98/1](outputs/1998-colour-across-dualities/paper.md), tag `y1998`. Center charge reached. The fixed-probe angular level is computed, and the scale-window test narrows the dynamical construction. The pure four-dimensional polarized spectrum remains open. [Referee and response](outputs/1998-colour-across-dualities/README.md#review-history) |
| 1999 (supplement) | What does the string at the tip carry? The complete quadratic spectrum of the confining string in the compactified D4 background, its two spin structures and its window of light fields. | 018, 021, 027; P21, P23 | [QCDS-99/S1](outputs/1999-string-at-the-tip/paper.md), tag `y1999`. P32 was registered before the checks; its string clauses are reached at quadratic order and its bulk clause is narrowed to the computed tower. The independent referee asked for major revision, which the response carries out. The D4 route to a pure four-dimensional polarized spectrum is narrowed: the controlled tube carries six light transverse bosons. [Referee and response](outputs/1999-string-at-the-tip/README.md#review-history) |
| 2000 | Two twists of a confining electric string | 019, 021, 027 | [QCDS-00/1](outputs/2000-twisted-electric-string/paper.md), tag `y2000`. P38 reached for the classical minimum and leading angular reduction. A surviving circle narrows the decoupling route. [Response](outputs/2000-twisted-electric-string/README.md#review-history) |
| 2001 (supplement) | Where the angular lines go on a string of higher charge | 014, 019, 021 | [QCDS-01/S1](outputs/2001-flux-sphere/paper.md), tag `y2001`. P39 reached for the local bosonic probe. The boundary operator remains open. [Response](outputs/2001-flux-sphere/README.md#review-history) |
| 2002 | Seeing a wrapped electric string through the boundary | 014, 019, 021 | [QCDS-02/1](outputs/2002-boundary-strain/paper.md), tag `y2002`. P45 reached for the finite-surface response and separate disk comparison. [Report and response](outputs/2002-boundary-strain/README.md#review-history) |
| 2003 (supplement) | The flavour radius and the tunnelling doublet of a non-Abelian vortex | 018, 019, 027 | [QCDS-03/S1](outputs/2003-flavour-vortex/paper.md), tag `y2003`. P40 reached for classical profiles and the leading orientational theory. Full microscopic spectroscopy remains open. [Response](outputs/2003-flavour-vortex/README.md#review-history) |
| 2004 | Three measurements of a pion on a joined flavour brane | 020, P49 | [QCDS-04/1](outputs/2004-pion-transmission/paper.md), tag `y2004`. Normalized current and equal-end interval test reached in the probe action. [Review](outputs/2004-pion-transmission/README.md#review-history) |
| 2005 (supplement) | Five flavours at the ends of the hadronic string | 016, 020, 022, P53 | [QCDS-05/S1](outputs/2005-five-endpoints/paper.md), tag `y2005`. P53 reached in the stated flavour projections. The scalar spectrum and microscopic charge remain open. [Review](outputs/2005-five-endpoints/README.md#review-history) |
| 2006 | Where a tensor trajectory begins, and how the pion scatters at large angle | 006, 007, P05, P08, P09, P50 | [QCDS-06/1](outputs/2006-tensor-and-hard-scattering/paper.md), tag `y2006`. P50 reached for the specified slice and two scattering prescriptions. [Review](outputs/2006-tensor-and-hard-scattering/README.md#review-history) |
| 2025 (supplement) | What could locate the QCD string in an internal dimension before dynamical quarks screen its sources? | 018, 021, 026, 027 | [QCDS-25/S1](outputs/2025-where-the-flux-lives/paper.md), tag `y2025`. The 2024 lattice and holographic papers set the earliest free odd year for this comparison. Revision y2025-v2 carries out the source displacement, measures both levels across breaking in a confining SU(3) strip, and compares with an ordinary-space QCD action-density profile. Edition y2025-v3 matches the first polar mode, calculates a strange-quark contribution to the short-distance colour response and extracts the distinct mass-probe response at the measured crossing. [Referee and response](outputs/2025-where-the-flux-lives/README.md#review-history) |

## Possible calendar after 2000

Updated 1 January 2027. **2008 is the next open main slot.** The 2001 and 2003 supplements keep their existing dates. Revisit the later choices after each result. A proposed comparison becomes a prediction only when its input, normalization and held-out test are registered in [the ledger](PREDICTIONS.md).

| Slot | Proposed question | Calculation that would decide it |
|---|---|---|
| 2002 | Completed in [QCDS-02/1](outputs/2002-boundary-strain/paper.md). | The boundary double ratio is $1/3$ in the leading D3 approximation. The finite-level comparison is conditional on the separate angular theory. [Issue 9](https://github.com/arivero/qcdstring/issues/9) |
| 2004 | Completed in [QCDS-04/1](outputs/2004-pion-transmission/paper.md). | The two scale-invariant arms in Section 9 fix a normalized external pion for the scattering calculation. |
| 2006 | Completed in [QCDS-06/1](outputs/2006-tensor-and-hard-scattering/paper.md). | The same pion probes the spin-two residue, the emergence of a Regge pole and a hard disk integral. A smooth D4 continuation and a common nonplanar amplitude remain open. |
| 2008 | Which fermions accompany the wrapped string? | Determine the fermion ground representation, the first spin-dependent energy and the leading correction to the polarized brane response. Distinguish the wrapped fivebrane from the deformed conifold. |
| 2010 | Which additional modes appear in four-dimensional closed tubes? | Compare the allowed polarizations with the first available four-dimensional lattice levels, fixing the tension independently. |
| 2012 | Which interactions distinguish a massive odd state from a shifted phonon level? | Use available spectra to predict a held-out length or polarization. Derive the channel amplitudes using only inputs then available. |
| 2014 | Does the proposed pseudoscalar reproduce the measured scattering pattern? | Confront the mass and antisymmetric residue with the 2013 analysis and levels outside the calibration sample. Report the scope of P04. |

The [long march](LONG_MARCH.md#a-common-test-for-the-next-duality-calculations) gives the physical comparison. In parallel, the [contemporary programme](RESEARCH_PLAN.md#current-research-choices) tests the geometric gluon, tensor charge of fractional events, twisted vacuum-angle dependence and a possible localized bulk phase. Use modern ConnesKK wall results as a present-day comparison to the flavour calculation. Keep their dates explicit.
