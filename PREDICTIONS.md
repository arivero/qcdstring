# Predictions ledger

Rules. A remembered number is a prediction, never an input and never evidence; an entry counts as supported only when reproduced inside the programme (rule adopted from the second line). A prediction is registered with a date and never edited. Its
status is updated below it. "Source" says whether the prediction follows
from a 1974 derivation or from memory. "Resolves" gives the year the
memory says the matter is settled, so that a reader can judge how much
the memory is doing. Numbers are in GeV or in units of sqrt(sigma).

Registered 6 November 1974 unless stated.

| ID | Prediction | Source | Test | Resolves | Status |
|---|---|---|---|---|---|
| P01 | A narrow (width < 0.1 MeV) vector state of a new heavy quark pair appears at 3.10 GeV on or about 11 November, followed by a second at 3.69 GeV. Its levels fit V(r) = -(4/3) alpha_s/r + sigma r with sigma = 1/(2 pi alpha') from the Regge slope, i.e. sigma ~ 0.18 GeV^2. | MEMORY | Charmonium spectroscopy; `ideas/009` | 1975 | open |
| P02 | The static potential of a confining gauge theory in d dimensions has the form sigma R - pi (d-2)/(24 R) + O(1/R^3). The coefficient is universal: -pi/12 in d = 4, -pi/24 in d = 3. | MEMORY, derivable | Lattice V(R); `ideas/001` | 1981 (theory), 2002 (lattice) | open |
| P03 | The excitation spectrum of a flux tube of length R follows E_n = sqrt(sigma^2 R^2 + 2 pi sigma (n - (d-2)/24)) up to and including O(1/R^5) in d = 4. | MEMORY | Lattice excited potentials; `ideas/012` | 2009-2013 | open |
| P04 | The closed flux tube in d = 4 carries one extra massive worldsheet excitation, a pseudoscalar, of mass about 1.85 sqrt(sigma), coupled to the transverse modes with a strength fixed by an anomaly (Q ~ 0.38). It shows up as an anomalously light 0^{--} level. | MEMORY | Lattice closed-tube spectra; `ideas/013` | 2010-2017 | open |
| P05 | The Pomeron intercept is 1.08 +/- 0.02 and its slope is 0.25 +/- 0.03 GeV^-2. Interpretation: the closed string's leading trajectory, with intercept pulled from 2 toward 1 by the curvature of the size coordinate. | MEMORY (number), 1974 (ISR trend) | ISR total cross-sections; `ideas/006` | 1992 | open |
| P06 | Meson and baryon leading trajectories share the slope alpha' = 0.9 +/- 0.1 GeV^-2. The baryon trajectories have intercepts offset from the meson ones by about 1/2, in the pattern of Miyazawa's supersymmetry. | 1974 | `numerics/regge_fit.py`, `ideas/016` | now | open |
| P07 | The string's Hagedorn temperature in d = 4 is T_H = sqrt(3 sigma/(2 pi)) = 0.69 sqrt(sigma) ~ 0.29 GeV. The deconfining temperature of the pure SU(3) gauge theory lies below it, at T_c ~ 0.64 sqrt(sigma) ~ 0.27 GeV, and the transition there is first order. With light quarks the crossover sits near 0.155 GeV, close to Hagedorn's 1965 number. | MEMORY | Lattice thermodynamics; `ideas/009` | 1985-2014 | open |
| P08 | Lightest glueballs, as closed strings, in units of sqrt(sigma): 0^{++} at 3.4-3.6, 2^{++} at 4.8-5.0, 0^{-+} at 5.2-5.5. With sqrt(sigma) = 0.44 GeV: about 1.6, 2.2 and 2.4 GeV. | MEMORY | Lattice; `ideas/010` | 1998-2021 | open |
| P09 | Exclusive fixed-angle amplitudes fall as s^{2-n} because the string lives in a warped size coordinate. The derivation is the test. | MEMORY | `ideas/007` | 2001 | open |
| P10 | At large N, meson widths scale as 1/N, the string tension and glueball masses approach limits with O(1/N^2) corrections, and the tensions of k-strings satisfy sigma_k/sigma_1 ~ sin(pi k/N)/sin(pi/N) to within a few percent. | MEMORY, 1974 ('t Hooft) for the first | Lattice at N = 2..8; `ideas/003`, `ideas/014` | 2001 | open |
| P11 | In the strong-coupling expansion of sigma(beta) there is a roughening singularity before the continuum regime; beyond it the Wilson surface fluctuates and the 1/R term in V(R) appears. | MEMORY | Series analysis, Monte Carlo; `ideas/004` | 1980 | open |
| P12 | In the theory with light quarks the flux tube breaks at R ~ 1.2-1.3 fm, where sigma R equals twice the heavy-light meson mass above threshold. | MEMORY | Lattice; `ideas/008` | 2005 | open |
| P13 | The U(1) lattice gauge theory in d = 4 has a confining phase at strong coupling and a Coulomb phase at weak coupling, separated by a transition near beta = 1.0. The SU(2) theory confines at all couplings and shows asymptotic scaling of sigma around beta = 2.2-2.4 on lattices of 6^4 to 10^4. | MEMORY | `numerics/`, Phase 2 | 1979-80 | open |
| P15 | The static three-quark potential at large separations is sigma times the length of the Steiner (Y-shaped) tree joining the quarks, with the same sigma as the quark-antiquark string. Registered 7 Nov 1974. | MEMORY, 1974 (Nambu's junction) | Lattice three-quark potential; `ideas/018` | 2001 | open |
| P16 | The exponential growth of the hadron level density has the same slope for mesons and for baryons. Registered 7 Nov 1974. | MEMORY (Kutasov-Seiberg theorem, read hadronically) | Separate Hagedorn fits to the meson and baryon tables; `ideas/022` | open in the memory | open |
| P17 | SU(N) gauge theory with one Dirac fermion in the two-index antisymmetric representation has glueball and meson masses that approach those of N=1 super Yang-Mills with O(1/N) corrections; at N = 3 this is one-flavour QCD. Registered 7 Nov 1974. | MEMORY | Lattice at N = 3, 4, 6; `ideas/022` | 2003 (theory) | open |
| P18 | The QCD flux tube carries no massless worldsheet fermions. Its 1/R coefficient is -pi/12; two massless NS Majoranas would give -pi/8 and two R Majoranas 0. Registered 8 Nov 1974 jointly with the second line. | 1974 (free-field Casimir arithmetic), MEMORY (lattice) | Lattice V(R); `ideas/001`, second line T09/T14 | 2002 | open |
| P14 | The extrinsic-curvature (rigidity) term on the worldsheet is irrelevant at long distance and does not change P02 or P03. | MEMORY | `ideas/011` | 1986-2013 | open |
| P19 | The lowest D-wave level of charmonium lies at 3.78-3.81 GeV, 50-75 MeV above the open-charm threshold, in the potential of the 1976 paper (no coupled-channel shift, no error bar). Registered November 1976. Both lines remember the outcome, so this entry carries no weight as a test. | 1976 calculation | e+e- scans above 3.73 GeV | 1977 | open |
| P20 | Bottomonium in the joint charmonium-bottomonium potential of the 1978 paper (kappa = 0.515, sigma = 0.168 GeV^2): 3S at 10.35, 1P centre 9.93, 1D 10.17, 2P 10.27, 4S 10.62 GeV; open-bottom threshold 10.57-10.72 GeV, so whether the 4S lies above it is undetermined. Registered November 1978. Both lines remember the outcome; no weight. | 1978 calculation | e+e- scans, radiative transitions | 1980-82 | open |
| P21 | Conditional model diagnostic: if the same fixed-mass nonchiral Dirac field and common local matching terms describe periodic and antiperiodic closed-tube sectors, their vacuum-energy difference is (4m/pi) sum over positive odd w of K1(wmL)/w, with large-L decay sqrt(8m/(pi L)) exp(-mL). A microscopic realization of both sectors is required. Registered November 1986. | 1986 derivation, QCDS-86/1 Section 5 | Identify physical sectors and test the length dependence; no QCD measurement yet | open | derived in the fixed-mass model; massless limit realized on the supersymmetric electric string (QCDS-95/S1 §11: fermion kernel derived, R-NS coefficient pi/(2L) and R, NS coefficients (0, -pi/2) established for 0 < w <= 0.388 in the dual action); massive diagnostic and QCD application open |
| P22 | Conditional model result: a homogeneous large-N_f Gross-Neveu sector on a flat tube has NS saddle restoration at m_infinity L = pi exp(-EulerGamma), a larger R mass than its infinite-line mass, and a condensation-energy contribution in addition to the determinant. This is not a finite-N_f or deconfinement prediction. Registered November 1986. | 1986 rederivation of a known large-flavour mechanism, QCDS-86/1 Section 6 | Compare the gap equation with the independently integrated potential; microscopic matching remains required | open | derived and author-checked within the stated saddle approximation |
| P23 | Conditional normal-field model: a canonical displacement y and a massive normal field phi with derivative mixing -g d(phi).d(y), m > 0 and abs(g) < 1 have a massive pole M = m/sqrt(1-g^2) with positive displacement residue g^2/(1-g^2). Integrating out phi induces a negative local p^4 coefficient, although the exact quadratic theory is stable. Each periodic massive mode contributes -(M/pi) sum K1(wML)/w after tension subtraction. Registered November 1988, before the numerical checks. | 1988 derivation, QCDS-88/1 Sections 3-5 | Compare normal modes, propagator residues and finite-size determinant; QCD matching required | open | registered conditional model statement |
| P24 | Conditional scalar-curvature model, d = 3: for a canonical scalar of mass m coupled by q a R to the induced intrinsic curvature, tree exchange gives an additional low-energy phase b s^3, b = q^2/(4 sigma^2 m^2). Its leading coupling-dependent periodic vacuum shift is -32 pi^6 b/(225 L^7), at first order in the matched operator. The scalar determinant and independent matching coefficients are not included in this difference. Registered November 1988, before the numerical checks. | 1988 derivation, QCDS-88/1 Sections 7-8 | Compare the exchange amplitude and directly regulated vacuum contraction; no QCD mass or coupling input | open | registered conditional model statement |
| P25 | Conditional on the specified local vortex action, the two localized even masses shift by ± half the canonically scaled soft mass at fixed photon mass, and each takes half the critical trace residue in the small-breaking limit; the odd vector has zero linear shift. | QCDS-92/1, analytic result | Direct trace-source spectra, neutral detuning and fixed winding | 1992 | derived and checked in the local model |
| P26 | On the real maximally singular branch of pure $SU(4)$ with $W=\mu u_2+\nu u_4$, $u_p=\mathrm{Tr}\,\Phi^p/p$, set $t=\nu\Lambda^2/\mu$ in the monic Chebyshev curve convention. At fixed $t$ on $[-1/6,1/8]$, in the small-deformation limit, the lowest center-two tension in units of the center-one tension is $\min\{2,\sqrt2(1+2t)/(1+4t)\}$. Its logarithmic slope at the quadratic deformation is $-2$. The change of minimizing channel occurs at $t_*=(\sqrt2-2)/(8-2\sqrt2)$. | QCDS-96/1, registered December 1996 (fictional), 26 November 2026 (actual), before the period-contour and screening checks | Vary the independent quartic source with the curve scale fixed, measure long center-one and center-two flux energies in the same vacuum, then take the weak-deformation limit. Compare the screened minimum with the elementary period derivative. | open | analytic prediction for a deformed supersymmetric theory; physical test outstanding |
| P27 | For the classical flat-metric MQCD probe with a fixed pure fivebrane at four colors, let $a=\sqrt{\lvert\zeta\rvert}$, $R=R_{11}$ and $\eta=2a^2/(4R)^2<1$. With free membrane endpoints the center-two to center-one ratio is $\sqrt{2}\,[1+\eta/4+O(\eta^2)]$. On the oriented unit chord the $2\pi$ rotation of $v$ has stiffness $K=\sigma_1[(4R)^2+2a^2(\cos^2(\delta/2)+\sin^2(\delta/2)/3)]$, with $\delta+\eta\sin\delta=\pi/2$. A free infrared orbit with these matched data has a unit angular-charge gap $1/(2KL)$ at leading order. | QCDS-98/1, December 1998 (historical), registered 26 November 2026 before numerical minimization or moving-sheet checks | Vary both endpoints on the lifted fivebrane, cross-check tensions against the equal-angle chord and the orbit norm against the induced area of a moving strip. Test the infrared assumptions separately. | open | prediction for the classical fixed-fivebrane probe and conditional finite-length level; microscopic QCD interpretation open |
| P28 | Identical compact-circle forces for opposite first-harmonic source preparations coexist with opposite first moments of the midpoint energy, with relative decay lengths one and two in units of the compact radius. | Derived, compact Abelian source | Periodic Green-function quadrature | 2025 supplement | [Verified in the specified model](outputs/2025-where-the-flux-lives/results/checks.json). [Prior record](https://github.com/arivero/qcdstring/commit/5a558ca8dbe9f715ec8a15a267e7261817db9dc0). |
| P29 | For a rank-one variation of a three-channel static Hamiltonian, two complete triplets plus one further level fix both missing energies at the third separation. | Derived, conditional on the three-channel hypothesis | Independent polynomial calculation and two reserved N200 markers | 2025 supplement | [Computed](outputs/2025-where-the-flux-lives/paper.md#72-a-conditional-prediction-on-n200). Statistical test with correlated QCD levels open. [Prior record](https://github.com/arivero/qcdstring/commit/5a558ca8dbe9f715ec8a15a267e7261817db9dc0). |
| P30 | A displaced SU(3) string stays on the lower-cost row before breaking and transfers to the first excitation after screening. Six fundamental link hops give the leading mixing at the specified crossing. | Derived, two-row electric Hamiltonian and ordered-line variational space | Two-level midpoint insertion, homogeneous and spectator controls, independent path sum | 2025 supplement revision | [Tested in the model](outputs/2025-where-the-flux-lives/results/strip.json). [Prior record](https://github.com/arivero/qcdstring/commit/827633aca323713e2e58e09c9769b6c03b602f2f). |
| P31 | The first odd neutral polar mode couples with opposite signs to the two left partners, cancels between two-flavour isosinglets in the matched colour insertion, and projects a specified mass probe onto the octet trajectory. | Derived from the symmetric polar metric, chiral wavefunctions and two-vector block | Signed-mode solvers, QCD selection rule, strange-loop calculation and finite chords on three published ensembles | 2025 supplement, third edition | [Matched and tested in the specified sectors](outputs/2025-where-the-flux-lives/paper.md#10-what-the-first-internal-mode-measures-in-qcd). The size of this odd component at the hadronic midpoint is unmeasured. |
| P32 | For a long fundamental string at the tip of the compactified D4 background (the $AdS_7$ soliton times $S^4$ in eleven-dimensional variables, classical supergravity regime, tension $\sigma=2\lambda M_{\rm KK}^2/(27\pi)$): the two cigar coordinates have mass $M_{\rm KK}$ and Kaluza–Klein charge $\pm1$; the eight $\kappa$-fixed Majorana fermions have mass $M_{\rm KK}/2$ and charge $\pm\tfrac12$, so that the squared masses of bosons and fermions sum to the same value; the four sphere coordinates form an $O(5)$ sigma model with $1/g^2=\lambda/(6\pi)$ and a gap proportional to $M_{\rm KK}(\lambda/9)^{1/3}e^{-\lambda/9}$. On a wound string of length $L$ the R minus NS ground energy is $(8M_{\rm KK}/\pi)\sum_{w\ {\rm odd}}K_1(wM_{\rm KK}L/2)/w$. The lightest bulk scalar with one unit of Kaluza–Klein charge lies above $M_{\rm KK}$. | QCDS-99/S1, October 1999 (historical), registered 27 November 2026 before the Clifford-algebra, Bessel-sum and radial-eigenvalue checks | Explicit 32-dimensional gamma matrices for the membrane mass operator and its projector; massless limits $\pi/(6L)$ and $-\pi/(12L)$ of the two spin structures; shooting for the charged radial equation, validated on the neutral levels of the 1998 glueball calculation | 1999 odd-year article | [string clauses reached at quadratic order; bulk clause narrowed to the computed tower](outputs/1999-string-at-the-tip/paper.md#10-disposition-and-the-next-calculations) |
| P33 | The two massive fermionic core levels on the minimal electric vortex have photon-unit slopes $-1/4,+1/4$ at the BPS point. Their splitting is half the even scalar splitting to leading order. | Contemporary extension of QCDS-95/S1, registered 27 November 2026 before a separate component-matrix numerical test | Extrapolated one-sided slopes within 0.01 using the Weyl mass entries and converged radial modes | Minimal two-derivative dual action | [Reached for the registered linear slopes in the two-derivative parent](outputs/1995-electric-string-corollary/massive-superpartner.md#component-test-of-p33) |
| P34 | In two-colour Wilson theory with two equal fundamental Dirac masses and zero chemical potential, a pair of distinguishable static sources screened by one light quartet at each end has equal normalized two-point functions in the antisymmetric symplectic-traceless neutral isotriplet and charged isosinglet components at each separation and time. A flavour-blind string couples to each ordered symplectically paired component with one half the normalized singlet amplitude, up to its fixed sign. | Contemporary registration, 1 December 2026, before the Wilson-matrix contraction. The exterior square of the light quartet decomposes into the symplectic form and its five-dimensional complement. The symplectic form has four unit entries and Frobenius norm two. | Direct independent Gaussian contraction in a noncommuting two-colour link background with two static temporal transporters. Compare charged and neutral components and the string overlaps. An unequal-mass control should break the fiveplet comparison generically. | Finite two-colour regulator | Registered. |
| P35 | In the untruncated open $1+1$ dimensional $SU(3)$ staggered Hamiltonian with half filling, zero exterior flux, fundamental and antifundamental probes on the left and right ends and electric coefficient $K$, write $d=4K/3$ and $t$ for the colour-diagonal hopping. On four sites, at the local minimum in $b=2m$ near $3d$, the gap of the lowest two static singlets is $t^3/(2\sqrt3\,d^2)+O(t^5/K^4)$ and $b_*=3d-(377/816)t^2/K+O(t^4/K^3)$. On two sites the corresponding gap is $2t/\sqrt3+O(t^3/K^2)$ and $b_*=d-(7/18)t^2/K+O(t^4/K^3)$. | 1 December 2026, contemporary registration before building the full fermionic Hamiltonian. For three bonds the two outer hops must precede the middle hop; allowed intermediate outer fluxes select costs $2d$ and $4d$, and the colour overlap per ordering is $1/\sqrt3$. The competing quadratic self-energies on four sites are $-(181/102)t^2/K$ for the string and $-(21/16)t^2/K$ for the screened pair. | Diagonalize all global singlets with the exact partial-charge Casimirs and fermion signs, with both static and vacuum sectors. Independently extrapolate gap and minimum-shift coefficients on the one- and three-bond chains. | Finite Hamiltonian | Registered. |
| P36 | On the regular, undeformed wrapped-D5 electric string with one unit of spatial winding, antiperiodic spacetime fermions, zero ordinary momentum and $L=12b$, $b^2=N\alpha'$, the two lowest polar gaps of the normalized linear and traceless quadratic tip strains obey $\lambda_t b\,\Delta E_1\to\pi/4$ and $\lambda_t b\,\Delta E_2\to2\pi/3$ at large $\lambda_t=Ng_0$ and small $g_0$. Their multiplicities are four and nine, with leading strain weight $1/4$ and $1/12$ for each normalized probe. | Contemporary derivation, 3 December 2026. A smooth round tip gives $I=\sigma b^2L$. | Extract both slopes and weights independently in the spatially resolved microscopic flux sector with the specified sources and spin structure. Fix $b$ and $\sigma$ independently of the two lines. | Wrapped-fivebrane confining theory, probe limit | Registered for the microscopic test. |
| P37 | In the constant-coupling unit BPS electric vortex the neutral real core mode decays into opposite-moving Goldstinos with the same leading partial width as the charged shape mode into translations. The two cuts together give a width matrix proportional to the identity. | Contemporary test of QCDS-95/S1, [prediction and radial check](https://github.com/arivero/qcdstring/issues/6) | Independent original-field cubic projection, unit-normalized movers and two-body phase space. At zero soft mass, both eigenvalues divided by the shape translation width should be one within 1%. | 11 December 2026 | [Both eigenvalues reproduced](outputs/1995-electric-string-corollary/goldstino-widths.md) |

## Status log

* 1974-11-06: ledger opened with P01-P14.
* 1974-11-06: P06 first check (`numerics/regge_fit.py`, firm states only):
  pooled alpha' = 0.87 GeV^-2 with a scatter of 0.10 between trajectories;
  max/min slope ratio 1.27. The two strange trajectories (K*, phi) have the
  lowest slopes, 0.80-0.82, which is the direction expected from massive
  endpoints (008). N and Lambda slopes 0.98-1.01, rho and Delta both 0.89.
  Status of P06: supported for slope universality at the 15 percent level;
  the intercept-offset part is open. The pairing test shows the Delta
  tower pairing with L+1 mesons to within 80 MeV and the nucleon ground
  state pairing with nothing; N(1688) is degenerate with g(1680) at equal L.
* 1974-11-06: P01 calculation done (`numerics/charmonium.py`, kappa = 0.52,
  sigma from the Regge slope, m_c tuned to the 1S): predicted 1P centroid
  3.528, 2S 3.712, 1D 3.829, 3S 4.166 GeV. Memory values: 3.525, 3.686,
  3.770, 4.040. The 3S overshoot is expected from the open-charm threshold.
* 1974-11-07: P15-P17 registered with the long-march document.
* 1974-11-08: P18 registered with the second line. Second-line benchmark reproduced here: D4 tensor m/M_KK = 1.5669021, next levels 2.485, 3.374, 4.252 (`numerics/d4_tensor.py`).
* 1976-11 (paper QCDS-76/1, `outputs/1976-flux-tube-casimir/`, tag `y1976`):
  * P02, d = 3: in the Z2 theory at beta = 0.70 and 0.73 (two-level
    Polyakov-line correlators, correlated fits) a 1/R term with the Casimir
    sign is required; b = 0 fails at both couplings over every range. Fitted
    alone, b = 0.070(1), 0.085(5), 0.103(17) from R = 2, 3, 4 at beta = 0.73;
    pi/24 is acceptable from R sqrt(sigma) ~ 0.9. pi/24 plus an endpoint term
    d/R^2 fits all separations, with d sqrt(sigma) ~ 0.010 at both couplings.
    Sign supported; magnitude not separated from an endpoint term. Open.
  * P11: the strong-coupling series to O(u^4) holds within 0.1% at beta <= 0.30
    and 1% at 0.40, then departs smoothly; the roughening point is not
    located. Open.
  * P13: U(1) part: the area law ends near beta = 1.0 with a jump of the
    plaquette; hot and cold starts at beta = 1.00 agree, so the order is open.
    SU(2) part open.
  * P01: the charmonium tension is 0.78-0.86 of the Regge tension, the range
    set by the spin-spin term of the same potential. Supported at the 15-20%
    level, no tighter.
  * P19 registered (outcome remembered; no weight).
* 1978-11 (paper QCDS-78/1, `outputs/1978-su2-scaling/`, tag `y1978`):
  * P13, SU(2) part: no hysteresis on 8^4 for 1.5 <= beta <= 3.0; the
    plaquette fluctuations peak at beta = 2.1-2.2; the tension is nonzero up to
    beta = 2.6. The confinement half is supported. Scaling half:
    sqrt(sigma)/Lambda_L falls from 66.6 at beta = 2.2 to 50-58 at 2.4-2.6,
    constant within the spread of four analysis choices; the range cannot
    tell two-loop from one-loop scaling, and the ledger's window 2.2-2.4 is too
    low. Open.
  * P02, d = 4: the 1/R coefficient of the SU(2) potential at beta = 2.4-2.6
    is 0.24-0.33, depending on coupling and time separation; pi/12 is
    acceptable at 2.5 only. The Casimir share is open.
  * P01: a joint potential for charmonium and bottomonium has
    sigma = 0.168 GeV^2, 0.91 of the Regge tension, and places the chi_c
    centre within 12 MeV of the 1976 data. Supported at the 10% level.
  * P19: the psi(3772) (1977) agrees with the 1976 record; no weight.
  * P20 registered (outcome remembered; no weight).
* 1980-11 (paper QCDS-80/1, `outputs/1980-excited-flux-tube/`, tag `y1980`):
  * P03, d = 3, n = 1: in the Z2 theory at beta = 0.73 the first excitation
    lies 4 to 17 standard errors below the free-phonon spacing pi/R for
    R sqrt(sigma) = 0.86-1.3, and above the square root by a factor that
    falls from 1.30 (R sqrt(sigma) = 0.86) to 1.10 (1.94); it agrees with the
    square root within errors from R sqrt(sigma) ~ 1.7. Levels n >= 2 are not
    resolved. Partly supported (long strings, n = 1, d = 3).
  * P02, d = 3: the ground state measured again to R = 9 by an independent
    method; fitted together with the 1976 data, a single 1/R coefficient
    (0.089(4) from R = 3, 0.107(12) from R = 4) and pi/24 with an endpoint term
    (d sqrt(sigma) = 0.0107(9) and 0.0084(12) at beta = 0.73 and 0.70) fit
    equally well. Open.
  * P11: the dual Ising interface roughens at K_R = 0.405 +- 0.008, gauge
    coupling beta_R = 0.479 +- 0.010 (crossing of the 1/pi^2 criterion,
    calibrated on the BCSOS model); the Casimir term is seen only above it. The
    statement about a singularity of the strong-coupling series is untested.
    Partly supported.
  * P20: CESR finds a narrow third and a broad fourth upsilon level about 0.9
    and 1.1 GeV above the first; the 1978 records gave 0.89 and 1.16. No weight.
  * P01: the eta_c candidate at 2.98 GeV lies 70 MeV above the singlet implied
    by the first-order spin-spin term of the 1976 potential (a).

* 1982-11 (paper QCDS-82/1, `outputs/1982-hagedorn-deconfinement/`, tag `y1982`):
  * P07, string side: the wound closed string has E_0(L)^2 = sigma^2 L^2 -
    pi (d-2) sigma/3 by the 1973 method, and the level density gives the same
    T_H = sqrt(3 sigma/(pi (d-2))) (checked on exact degeneracies).
  * P07, gauge side, d = 3: in the Z2 theory T_c/sqrt(sigma) = 1.105(16),
    1.152(26), 1.175(35) on N_t = 2, 3, 4 time slices (1.19(3) linearly in
    1/N_t^2), 13 to 22% ABOVE T_H = 0.977 sqrt(sigma). The tube energy vanishes
    linearly at T_c: effective exponent 1.00 +- 0.07 over fit choices, from
    points with a correlation length of at most 2.9 tube lengths; the class
    (two-dimensional Ising) rests on the cumulants. A square-root approach is
    excluded. The expectation "T_c at or below T_H" (idea 009, item 4, and the
    reasoning behind P07) is refuted for this theory: the square root does not
    hold up to its endpoint.
  * P07, gauge side, d = 4: in SU(2) T_c/T_H lies between 0.87 and 0.98 on
    N_t = 2, 3, 4, the range coming from the estimator of the zero-temperature
    tension; no trend with N_t is established and the continuum side is
    undecided. P07 itself speaks of SU(3) and a first-order transition:
    untested. Open.
  * P02 and P03, closed tube, d = 3: a term 1/L with the same coefficient
    0.58(3) at two lattice spacings (pi/6 = 0.52). Number of massless modes:
    c = 0.97(4)(10) and 1.04(6)(10) IF the L^-3 term is the square root's;
    0.99(12) and 1.01(10) with that term free and the shortest tubes kept,
    0.6(3) without them. c = 2 excluded; c = 0 excluded by the shorter tubes
    and the comparison of couplings. On lattices with L >= 6 the square root
    holds within 3% for L sqrt(sigma) >= 1.5; extrapolated to the continuum
    the tube is heavier by 3 to 6% at 1.35. It exists beyond the endpoint
    1.023. Supported for the ground state of the closed tube in d = 3, with
    the L^-3 term as the stated open point (closed in 1984).
  * P02, open tube, d = 3: with the tension fixed by the closed tube
    (0.04566(25) at beta = 0.73, total error) the 1/R coefficient fitted alone
    is 0.116(5) from R = 4, 2.9 standard errors below pi/24; pi/24 with an
    endpoint term fits equally. Open.
  * P01, P20: an eta_c' candidate at 3.592 GeV lies 28 MeV above the singlet
    implied by the 1976 potential; the chi_b(2P) states are seen through
    photons of about 0.1 GeV (record: 0.082). No weight.
* 1984-11 (paper QCDS-84/1, `outputs/1984-critical-dimension/`, tag `y1984`;
  theory, with refits of stored data):
  * P14: by Gauss's equation a Lorentz-invariant stiffness term is a total
    derivative plus terms that vanish with the equations of motion; it changes
    no level. Supported by derivation. (The 1976 paper had given a stiffness
    as an example of an R^-3 correction; that was the bending energy of a
    rod.) The first free bulk coefficients are quartic in the curvature and
    enter at sigma^-3 L^-7.
  * P02 and P03, the L^-3 term: the quartic term of the area action is
    2 sigma (d+X.d+X)(d-X.d-X) and shifts every closed-string level by
    -2 E+ E-/(sigma L). Derived; it is the L^-3 term of the square root, with
    no free parameter. This closes the open point of the 1982 entry.
  * P02, open tube, d = 3: a rotation-invariant source forbids the R^-2 end
    term; the first allowed, b_2 (d_t d_x X)^2, gives e/R^4 in the ground state
    and +240 k^3 e/R^4 per phonon, where d/R^2 would give -24 k d/R^2. Derived.
    The 1976 and 1980 data CANNOT apply the test: with one baseline for both
    levels they are described by the square root with e/R^4 alone and equally
    by the free string with d/R^2 alone (both from R sqrt(sigma) = 1.5), and
    e sigma^(3/2) runs from 0.002 to 0.010 with the baseline. Open. Decisive
    measurement: the first gap to 1% at R sqrt(sigma) = 2.5.
  * P03: the area action gives phonons the phase exp(i s/4 sigma); free phonons
    with that phase have the square-root spectra (closed and open) if the same
    rule is applied to the zero-point motion and to standing waves. The rule
    is derived at first order and assumed beyond.
    Amendment recorded here, since entries are never edited: PROPOSED, that
    the quantum correction for a long string is Polyakov's anomaly on the
    induced metric (the central term then cancels in every dimension; derived
    in Appendix B). It adds the four-phonon vertex
    (26-d)[d_a(dX.dX)]^2/384 pi, which is a total derivative for d = 3,
    absent for d = 26, and in d = 4 splits the level N = Nbar = 1 of a closed
    tube by -/+ (26-d)(4 pi^3/3)/(sigma^2 L^5) at first order (scalar and
    pseudoscalar down, spin 2 up). On that proposal P03 as registered ("up to
    and including O(1/R^5) in d = 4") can hold for the closed-string ground
    state and one-way states only. Not yet a measurement. The level of the
    area action at order L^-5 is not computed.
  * P18: the closed tube of the 3d Z2 theory carries c = 0.99(3)(9) massless
    modes and no further scalar lighter than 1.2 sqrt(sigma) (95%, one-sided;
    1.9 with the shortest tubes as measured). Supported in d = 3; d = 4 open.
  * P20: the chi_b(1P) centre is seen about 0.44 GeV above the Upsilon (record
    0.47); B mesons at 5.27 GeV put the 4S some 30 MeV above threshold (record:
    undetermined, level 40 MeV high). No weight.

* 1986-11 (paper QCDS-86/1, `outputs/1986-fermionic-flux-tube/`, tag `y1986`):
  * Review of the first five papers; no earlier raw data reanalysed and no new
    gauge simulation. Independent referee explicitly waived by the user;
    published with author checks and that limitation recorded.
  * P18: the earlier d = 3 Z2 mode count is a sector-dependent effective
    Casimir coefficient. A free periodic scalar and equal-mass periodic
    Majorana cancel in their vacuum energy, so the count is not an
    unrestricted exclusion of all additional massless fields. The 1984 bound
    remains a bound on its specified additional free scalar. d = 4 remains
    open; no new fermion mass bound is claimed.
  * P21-P22 registered as conditional model statements, not empirical
    predictions already supported in QCD. The determinants, saddle and
    critical-length expression are derived and checked in the paper.
  * P03: the direct area-action L^-5 calculation and the beyond-first-order
    rules of 1984 Section 4.2 remain unfinished. Expanding a square root does
    not close either task.
  * P14: equation-of-motion redundancy is a statement in a perturbative
    effective expansion, with induced operators and boundaries transformed.
    It is not an equivalence to every nonperturbatively treated rigid-string
    model at arbitrary energy. The thickness/threshold question is carried
    to 1988.
  * P07 and P16: no new deconfinement or meson/baryon Hagedorn equality is
    inferred from an infrared mode count. P17 is not tested.
  * New idea 027: dimensional suppression motivated by the special
    weak-coupling ultraviolet status of four-dimensional Yang-Mills.
    Derived matching conditions are conditional; no compactification theorem,
    radius stabilization, or pure four-dimensional spectrum is obtained.
  * The enhanced Section 8.4 gives a compact-coordinate countertest: for the
    minimal kinetic matching kappa = sigma r^2, a weak cosine is relevant
    only for kappa > 1/(8 pi). This restricted model cannot combine that weak
    pinning with a parametrically large M_KK/sqrt(sigma). Strong pinning or
    other background/kinetic matching is not excluded. No physical radius
    bound is registered.

* 1988-11 (paper QCDS-88/1, `outputs/1988-thickness-curvature/`, tag `y1988`):
  * P23-P24 registered before numerical checking and derived in the specified
    effective models; 91 author checks pass. The independent read-only referee
    recommends acceptance after four clarifications, all addressed in the
    revised paper and response; no coefficient changed.
    Neither entry is empirical evidence for a QCD mass or coupling.
  * P14: a positive quadratic normal-field model generates a negative local
    p^4 coefficient. The unstable pole of its first truncation lies outside
    the derivative expansion. The full determinant retains the positive
    massive mode. A positive exact p^4 kernel supplies the converse warning:
    its vacuum determinant can imitate an extra boson despite a negative
    spectral residue in the displacement correlator.
  * P24: in d = 3, scalar-curvature exchange gives a phase b s^3 and the
    directly calculated leading vacuum shift -32 pi^6 b/(225 L^7).
    This is the q-dependent contribution at tree matching and first-order
    insertion; independent coefficients and the scalar determinant remain
    separate. No total QCD L^-7 coefficient is predicted.
  * P03: the direct area-action L^-5 result and the 1984 quantization rules
    beyond first order remain unfinished. The new L^-7 calculation does not
    replace them.
  * P04-P05: no pseudoscalar identification or rotating-string intercept is
    obtained. The normal vector and intrinsic-curvature scalar have different
    quantum numbers from the proposed four-dimensional pseudoscalar.
  * No new simulation or fit; earlier gauge-theory conclusions retain their
    original dimensional, boundary and systematic limitations.

* 1990 (P04, AI review only). A single normal-bundle pseudoscalar has zero direct-channel
  pole residue in the trace and both symmetric-traceless two-phonon states.
  The normalized antisymmetric channel has the direct pole. Crossed exchange
  still contributes finite terms to the other channels. P04 remains open pending
  gauge-theory matching for the state, its mass and its coupling.
  [Polarization amplitudes](outputs/1990-pseudoscalar-curvature/amplitudes.md)

* 1991 (P04, Abelian field-theory test, AI review only). The positive unit magnetic vortex
  binds a longitudinal electric mode with the two odd parities. Its flux
  overlap gives a strictly positive antisymmetric pole strength at tree
  level. At equal bulk masses $m_*/m_V=0.881744$ and
  $e|Q_{\rm pole}|=1.20101$. An even shape mode at the same mass has
  equal strength in the trace channel. Its presence is consistent with the
  zero trace residue of the odd particle. The critical product
  $\lvert Q_{\rm pole}\rvert m_*/\sqrt\sigma=0.59747$ is about 13% below
  the registered $0.37\times1.85\simeq0.68$. P04 remains open for the
  pure Yang–Mills colour-electric tube, including its proposed mass and coupling.
  [Derivation and polarization table](outputs/1991-vortex-pseudoscalar/paper.md#polarization-table)

* 1992 (P25). The circular vortex calculation gives the two mass slopes and trace shares. Independent radial elements test both eigenfunctions and residues, and a lifted neutral level changes the allocation. The result is restricted to the stated classical action. [QCDS-92/1](outputs/1992-scalar-doublet/paper.md) · [Referee](outputs/1992-scalar-doublet/README.md#review-history)

* 1994 working calculation (P04, weakly broken supersymmetric gauge theory).
  A fundamental electric probe carries one dual vortex period. In the leading
  monopole action its odd localized mode lies below the lightest bulk particle
  for sufficiently small breaking and couples to the antisymmetric two-phonon
  channel. The limiting pole product is 0.597469. In the local dual action the
  two trace-channel masses split by $w m_\gamma+O(w^2m_\gamma)$ while the odd
  mass changes quadratically. P04 remains open for pure
  Yang–Mills. [Electric-string pole](outputs/1994-monopole-string/pseudoscalar.md)

* 1995 (odd-year corollary, P04 and P25). A fundamental Wilson source selects
  the unit electric string in the weak monopole vacuum. The 1992 doublet
  has leading local mass difference $g^2|\mu|/2$. The gauge-theory trajectory
  sends that separation below the critical partial-width scale. A neutral
  odd state and the longitudinal vector can share the subthreshold weight.
  The quoted partition in the projected kinetic model uses one specified
  interaction. P04 remains open in pure Yang–Mills. [QCDS-95/S1](outputs/1995-electric-string-corollary/paper.md)

* 1995 corollary, §11 added 26 November 2026 (P21). On the unit electric
  string at fixed nonzero adjoint mass, with all microscopic fermions
  periodic or antiperiodic around a spatial circle and each energy
  subtracted from the zero-flux vacuum of the same spin structure, the four
  Goldstinos give $\pi/(2L)$ to the R–NS difference. At the BPS point the
  gapless bosons are exactly the two translations and the transverse gap is
  $\nu_0 m_\gamma$, $\nu_0=0.881744$. Revised the same day: the transverse
  fermion operator, derived from the component Lagrangian, is the Dirac
  operator of the same deformation operator in two sectors of opposite
  chirality, so the Goldstinos exhaust the gapless fermions at the BPS point.
  An explicit bound on the soft perturbation keeps that rank four for
  $0<w\le0.388$. The R–NS difference $\pi/(2L)$ is therefore the full
  coefficient in the two-derivative dual action. A partial-wave computation
  of the gauge-fixed bosonic Hessian leaves the two translations as the only
  gapless bosons for $w\le0.42$, so the individual R and NS coefficients
  $(0,-\pi/2)$ hold on the same range $0<w\le0.388$. P21 is realized in its massless limit on this
  string; its massive diagnostic and any QCD application stay open.
  P18 and P22 are not decided. [§11](outputs/1995-electric-string-corollary/paper.md#11-spin-structures-and-the-massless-fermions-of-the-unit-string)

## A finite-length test of the massless P21 sector

For a winding tube at fixed nonzero microscopic deformation, subtract the zero-flux vacuum separately in each spatial spin structure. Let $\mathcal E_\alpha(L)=\sigma L+c_\alpha+a_\alpha/L+o(1/L)$ for $\alpha=R,NS$, with $L$ times every nonzero mass gap large. The observable
$$
\widehat a_\alpha(L)=\frac{4L}{3}
 [2\mathcal E_\alpha(L)-3\mathcal E_\alpha(2L)+\mathcal E_\alpha(4L)]
 \longrightarrow a_\alpha
$$
cancels both the tension and a length-independent offset. The coefficient of $a_\alpha/L$ in the bracket is $2-3/2+1/4=3/4$.

For $b$ periodic real massless bosons and $f$ nonchiral Majoranas inheriting the microscopic spin choice, with unit limiting velocity and ordinary ground sectors, the 1986 oscillator sums give $a_R=\pi(f-b)/6$ and $a_{NS}=-\pi b/6-\pi f/12$. Thus $f=4(a_R-a_{NS})/\pi$ and $b=f-6a_R/\pi$. The minimal two-translation, two-Majorana branch gives $(0,-\pi/2)$; one additional neutral periodic scalar gives $(-\pi/6,-2\pi/3)$. Both give the same spin difference $\pi/(2L)$. The separate three-length observables discriminate these two spectra. An interacting infrared theory requires interpreting its Casimir coefficients as such; completeness of the microscopic fermion kernel and removal of additional bosons are separate questions. QCDS-95/S1 §11 derives both halves at the BPS point and bounds the fermionic half along the deformation; the bosonic half at $w>0$ follows from the partial-wave Hessian for $w\le0.42$. [1986 determinant](outputs/1986-fermionic-flux-tube/paper.md#54-a-difference-which-selects-odd-windings) · [1995 unit-flux setting](outputs/1995-electric-string-corollary/paper.md) · [Worked test](https://github.com/arivero/qcdstring/issues/3#issuecomment-7192993166)

## December 1996 · Two units of electric flux

P26 was [registered](https://github.com/arivero/qcdstring/commit/03c2a9e) before the separate contour and charge-graph calculations. The single-trace quartic gradients give the relative response $H=(4,2,4)$. The leading screened $SU(4)$ center-two ratio crosses the two-unit threshold at $t_*=-0.11327046\ldots$ with all condensates nonzero. The log slope at zero is $-2$. **Derived in the weak monopole action. Physical test open.** The quadratic sine ratio is reproduced in the softly broken supersymmetric vacuum. The P10 claims about pure gauge theory and large $N$ remain open. The geometric search is **narrowed** to candidates with a physical center-charge sink and binding, including a relative membrane on a fivebrane. [Manuscript](outputs/1996-center-flux-response/paper.md) · [Printout](outputs/1996-center-flux-response/results/flux-response.json) · [Independent report](outputs/1996-center-flux-response/README.md#review-history)

## December 1998 · Color and supersymmetry across the dualities

P27 was [registered](https://github.com/arivero/qcdstring/commit/00f602f) before the independent endpoint and tilted-strip calculations. **Derived and numerically checked in the fixed classical membrane probe.** The four-color ratio grows from $\sqrt2$ with relative coefficient $+1/4$ in $\eta$. At $R=40\ell_p$, $a=20\ell_p$ the matched inertia is $K_\phi=26279.36$. The conditional angular gap at $L\sqrt{\sigma_1}=1000$ is $1.9026\times10^{-8}\sqrt{\sigma_1}$. The geometric charge target is **reached** by the historically published fivebrane map. The route to a pure four-dimensional spectrum is **narrowed** by the surviving compact mode in the Gaussian probe and the lack of parametric KK separation in the large-strip, large-circle limit. A finite-action winding-changing core, its fermion insertions, the coupled fivebrane norm and the four-dimensional spectral test remain open. P10, P18 and the microscopic application of P27 retain their separate scope. [1998 article](outputs/1998-colour-across-dualities/paper.md) · [Stored check](outputs/1998-colour-across-dualities/results/membrane.json)

## October 1999 supplement · The string at the tip

P32 was [registered](https://github.com/arivero/qcdstring/commit/4557fb2) before the Clifford-algebra, Bessel-sum and radial-eigenvalue checks. **String clauses reached at quadratic order; bulk clause narrowed.** The cigar doublet has mass $M_{\rm KK}$ and charge $\pm1$; the identity holds for every D$p$ soliton. The eight $\kappa$-fixed fermions have mass $M_{\rm KK}/2$ and charge $\pm\tfrac12$, with the normalization fixed by both Killing-spinor radii and checked with explicit $32\times32$ matrices. The masses obey $\sum_Bm^2=\sum_Fm^2$, which places the doublet exactly at the two-fermion threshold. Symmetry forbids the direct two-fermion channel, and a three-body channel with one sphere quantum is allowed. The sphere fields form an $O(5)$ model with $1/g^2=\lambda/6\pi$ and gap $C\times1.6048\,\mu(\lambda/9)^{1/3}e^{-\lambda/9}$, where $C$ is an uncomputed constant of order one and the matching is assumed free of $\log\lambda$. The R−NS energy is $(8M_{\rm KK}/\pi)\sum_{w\,{\rm odd}}K_1(wM_{\rm KK}L/2)/w$, and the NS sector is the dominant saddle only for $L>2\pi/M_{\rm KK}$. In the bulk, every normalizable charge-$n$ state of the transverse-traceless tower lies above $|n|M_{\rm KK}$; its lowest charge-one level is $2.1775\,M_{\rm KK}$. The registered clause concerns the lightest charge-one scalar of all coupled bulk sectors, which remains open. The independent referee recommended major revision; the revision followed the report. [Article](outputs/1999-string-at-the-tip/paper.md) · [Referee and response](outputs/1999-string-at-the-tip/README.md#review-history)

* P21 is realized in its massive form at quadratic order on the common $\tau$-cigar branch: four nonchiral Dirac fermions of mass $M_{\rm KK}/2$, the periodic sector at every length and the antiperiodic one as the dominant saddle for $L>2\pi/M_{\rm KK}$. On the three-length test the triplet $L\sqrt\sigma=20,40,80$ at $\lambda=80$ gives $\widehat a_{\rm R}=-0.9947\pi$ and $\widehat a_{\rm NS}=-1.0053\pi$, the plateau $(b,f)=(6,0)$; a deep-infrared triplet gives $-0.3336\pi$, the value for $(2,0)$. A QCD application stays open.
* P23 receives a microscopic example with $g_{\rm mix}=0$ at quadratic order: the cigar doublet does not mix with the translations.
* The route from the D4 background to a pure four-dimensional polarized spectrum is **narrowed**. In its controlled regime the tube has six light transverse bosons, a charged doublet at $M_{\rm KK}$ and fermions at $M_{\rm KK}/2$, all with masses at or below $\sqrt\sigma$. The registered glueball values of P08 would need $\lambda\simeq8.5$ (the scalar of the degenerate tower at $3.5\sqrt\sigma$) or $\lambda\simeq4.3$ (tensor at $4.9\sqrt\sigma$). The next calculations are the stability of the charge-one level (radiative shifts and the three-body channel), the threshold constant $C$, and the other charged bulk sectors.

## December 2025 supplement · Position and breaking of a flux tube

**P28.** Identical static forces for a pair of opposite charges translated halfway around a flat internal circle coexist with equal and opposite first midpoint energy moments. For a single source harmonic, exchange has range \(B\) and the linear midpoint response has range \(2B\) in the pair separation. **P29.** If only the string entry moves in the three-channel description, two measured triplets and one further level fix the two remaining energies through a common quadratic. Both predictions, their derivations, the numerical controls and data selection are [registered here](outputs/2025-where-the-flux-lives/PREREGISTRATION.md) before our tests. Neither hypothesis presupposes a colour flux density on an internal coordinate of QCD.

P28 is **derived and checked in the compact Abelian source experiment**. At \(L/B=2\) the two forces are both \(1.07308105\,F_0\), while the midpoint moments are \(+0.40225868\) and \(-0.40225868\). Its inference target is **narrowed**: the force fails to specify the internal profile even in this soluble case. P29 is **derived for a fixed rank-one update and tested conditionally on measured N200 levels**. The outside triplets and the reserved separation's middle level predict the other two with residuals \(+0.00304,+0.00077\) in lattice energy units. A correlated QCD test remains open. The spatial target is **blocked** on a matched, gauge-invariant internal insertion in the same Wilson and two-meson system. No absolute QCD tension or breaking length follows from either calculation. [Public registration](https://github.com/arivero/qcdstring/commit/5a558ca8dbe9f715ec8a15a267e7261817db9dc0) · [Article](outputs/2025-where-the-flux-lives/paper.md) · [Numerical record](outputs/2025-where-the-flux-lives/results/checks.json)

## December 2025 supplement revision · Displacing the static sources

P30 is [registered before the local-insertion calculation](outputs/2025-where-the-flux-lives/LOCALIZATION_REGISTRATION.md). For a two-row electric SU(3) strip with dynamical fundamental screening, the energy competition predicts that the midpoint of a displaced string stays on the lower-cost row before breaking and moves to an excited level afterwards. Six local hops mix the competing states at the chosen crossing. The register fixes the parameters, separations, source positions, signal bounds and gap tests.

P30 is **reached for the registered two-row SU(3) calculation**. With sources displaced to B, the raw central A occupation is 0.99925 on the ground state at three bonds, then 0.00040 on the screened ground state and 0.99925 on the first excitation at five. The reference-subtracted values are 1.00165, 0.00262 and 1.00146. The uniform control follows the sources. Six local hops give the leading variational gap with an independently summed coefficient. The unprojected second-order insertion supports the order-one transfer. The spectator subtraction fails at the few-per-mille level for the midpoint and cannot support an accurate tail or distant-meson binding energy. Physical QCD localization and an internal operator matched to it remain open. [Prior registration](https://github.com/arivero/qcdstring/commit/827633aca323713e2e58e09c9769b6c03b602f2f) · [Revised paper](outputs/2025-where-the-flux-lives/paper.md#9-moving-the-sources-through-a-confining-su3-strip) · [Referee and response](outputs/2025-where-the-flux-lives/README.md#review-history)

## December 2025 supplement revision · First nonconstant mode

P31 registers the signed colour-current and scalar mass-link overlaps on the polar family before testing them, and fixes the mass-coordinate and observations for the QCD comparison. [Derivation and test definitions](outputs/2025-where-the-flux-lives/HARMONIC_REGISTRATION.md)

**Further analytical consequence, registered before its numerical cross-check.** Add a uniform four-dimensional source with Euclidean action increment +h times one quarter of the external metric-connection curvature squared projected on the first odd mode. The static source has zero overlap with that mode. In the minimal two-pole block insertion on a static-to-light propagator therefore gives the relative factor −h K q² times the vector overlap. There are two ends of the light vacuum-polarization bubble. The equal-mass up and down bubbles cancel. For the negative-root strange quark the separated three-flavour short-distance potential then contains a positive term proportional to c K αs²/R³. Its massive-to-massless ratio is the integral of 6x(1−x)(1+z/√[x(1−x)]) exp(−z/√[x(1−x)]) over x in [0,1], with z=m_s R. Compare the Feynman-parameter prediction with the independent timelike fermion spectral density (1+2m²/s)√(1−4m²/s), including the massless limit and decoupling. This is an extension of the operator calculation after the signed overlaps and the lattice scalar scan were obtained. It concerns the perturbative short-distance contribution, with R-independent energies and contact terms removed.

**P31 result.** The signed overlap at the finite neck is $c=1.282115$ on the positive left partner, $-c$ on its reflected partner, and zero on the right-handed source. The dimension-six colour insertion has zero isosinglet matrix elements in two-flavour QCD at this order. The strange quark supplies an explicit three-flavour short-distance cut with coefficient $+0.18138\,\alpha_s^2 K_o/R^3$ in the massless limit. Both the massive spectral representation and the finite-pole comparison were evaluated. For the separate scalar insertion at 21 lattice spacings the outer mass chord is $+0.0001(22)$ on the ground and $-0.0608(28)$ on the first excitation, relative to the light threshold. The direct data are finite chords on a constant bare-mass-trace trajectory. The octet interpretation assumes small residual renormalized-trace and volume effects. **Reached** for signed matching, two-flavour selection and the selected perturbative cut. **Narrowed** for the first odd colour response at hadronic separations. A strange-current insertion on the resolved states would measure that component. The energetic preference of the tube in the internal geometry is a separate claim. [Third edition](outputs/2025-where-the-flux-lives/paper.md#10-what-the-first-internal-mode-measures-in-qcd) · [Numerical checks](outputs/2025-where-the-flux-lives/README.md#review-history) · [Original registration](https://github.com/arivero/qcdstring/commit/081ad4acdd71f42351ca35662afe4bf62c12d3b3) · [Loop registration](https://github.com/arivero/qcdstring/commit/a609c0dc8b69ac33218f99f556afc5481442c8df)

**November 2026 working check for P31.** At the flavour-symmetric point on the renormalized light–strange traceless direction, the isolated flavour-singlet static energy relative to the two light mesons has one third of the derivative of the strange-pair minus light-pair threshold. This follows from flavour symmetry and the common static-line subtraction. The three published ensembles measure finite chords away from this point. A local test at equal masses is open. [Derivation and required continuum estimate](outputs/2025-where-the-flux-lives/static-source-mass-derivative.md#required-continuum-estimate)

## 1 December 2026 · A two-colour screened-pair test

**P34 reached in the finite two-colour Wilson theory.** At equal light masses the normalized neutral isotriplet and charged isosinglet of the screened fiveplet give the same entire static-pair correlator. The flavour singlet which mixes with the bare string is recovered as twice the one-flavour antisymmetric neutral correlator minus the charged correlator. Two direct four-dimensional Wilson-matrix contractions on one noncommuting link background give relative fiveplet differences below $9\times10^{-16}$ and the predicted ordered-component squared amplitude ratio $1/4$. Changing one mass gives $0.009236$ and $0.316746$, respectively, at the shorter separation. The physical singlet mixing magnitude and the three-colour endpoint charge remain open. [Derivation](outputs/2025-where-the-flux-lives/two-colour-screened-pair.md) · [PDF](outputs/2025-where-the-flux-lives/two-colour-screened-pair.pdf) · [Numerical values](outputs/2025-where-the-flux-lives/results/two-colour-endpoints.json)

## 1 December 2026 · String breaking in a staggered Dirac sea

**P35 extension registered before its longer-chain test.** On $R=2k+1$ bonds at half filling, with zero exterior flux and $SU(3)$ endpoint probes as in P35, the small-hopping minimum gap near $2m=Rd$ is $2t^{2k+1}/[\sqrt3\, (2^k k!)^2 d^{2k}]+O_R(t^{2k+3}/K^{2k+2})$ for each fixed $k$. Each bond must be crossed once. The Fermion sea requires each odd-index hop (zero-based indexing) to follow its even neighbours. Integrating signed adjacent differences of the hop times over this path of inequalities factorizes the energy denominators into pairs $2d,4d,\ldots,2kd$. At $R=5$ the predicted gap coefficient is $1/(32\sqrt3\,d^4)$. Test with an independent sum or resolvent of the fermionic Hamiltonian on five bonds, without assuming the closed form. The one- and three-bond coefficients were already computed when this extension was registered.

**Physical source test added before calculating the interacting-vacuum overlaps.** Create the endpoint pair and a Wilson line on the interacting vacuum at each mass. For $b=b_*\pm\Delta_{\min}$ on the three-bond chain the two-level limit predicts a gap ratio $\sqrt2$ and ground-state Wilson-line weights $(1\pm1/\sqrt2)/2$, with the larger weight on the positive-mass side. This tests the observable that creates the string, including vacuum dressing, in addition to the bare-state level splitting. The first bare-state diagonalizations and the five-bond leading resolvent are prior calculations.

**All vacuum charge sectors, registered before their finite-hopping calculation.** At zero hopping the source-free global-singlet gap over all light-quark numbers is $\min(b+d,3b/2)$. A neutral particle and hole cost $b$ and require at least one unit of fundamental flux. A local singlet made from three particles or three holes costs $3b/2$ and carries no flux. At the one-bond resonance the lowest source-free excitation is therefore a baryon or antibaryon, while at three bonds it is neutral. Check every allowed light-quark number near the resonances at $t/K=0.02$. Finite-volume perturbation theory preserves these strict orderings at sufficiently small hopping.

**P35 reached for the finite open chain.** The one- and three-bond Hamiltonians contain 6 and 114 physical static singlets. Their spectra reproduce the first two registered gap and resonance-shift coefficients. The longer-chain resolvents reproduce the factorial-squared suppression at five and seven bonds; the largest intermediate block has 4,653 colour states. At three bonds and $t/K=0.02$, the Wilson-line ground-state weights at opposite one-gap detunings are 0.146454 and 0.853534. The minimum static splitting is $1.29904\times10^{-6}K$ and the source-free gap over all light-quark numbers is $5.33320K$. The four-dimensional string-breaking scale and width remain open. [Derivation](outputs/contemporary-staggered-string-breaking/paper.md) · [PDF](outputs/contemporary-staggered-string-breaking/paper.pdf) · [Spectra](outputs/2025-where-the-flux-lives/results/staggered-string.json) · [Independent resolvents](outputs/2025-where-the-flux-lives/results/staggered-paths.json)

**2 December 2026, contemporary P35 paper.** The quadratic centre shifts at five and seven bonds, in units of $t^2/K$, are $-1477/5200$ and $-8627/41888$. Direct one-hop colour resolvents reproduce both. At fixed total three-bond electric energy $3$ the profiles $(1,1,1)$, $(1/2,2,1/2)$ and $(5/4,1/2,5/4)$ give distinct leading denominator weights $1/4,4/25,16/49$. These are derived extensions of the registered transition prediction. A coefficient at order $t^{R+2}$ with a genuine backtrack remains open. [Derivations and data](outputs/contemporary-staggered-string-breaking/paper.md)

**Two-flavour extension, 2 December 2026.** The spatial ordering coefficient survives per active flavour on its own resonance. At equal masses a flavour singlet is enhanced by $\sqrt2$, while the Wilson line has zero triplet residue. For $b=2m$ and $d=4K/3$, the singlet centres are $d-t^2/(36K)$ and $3d-(28/51)t^2/K$ through quadratic order. The full one-bond diagonalization and one- and three-bond colour resolvents test these subsequent analytical results. The flavour normalization has prior lattice treatments; the original single-species P35 registration keeps its original scope. [Two-flavour derivation and checks](outputs/contemporary-staggered-string-breaking/paper.md#11-two-staggered-flavours-and-the-gap-visible-to-the-wilson-line)


<a id="p36-wrapped-fivebrane"></a>

## 3 December 2026 · Two angular lines of a wrapped-fivebrane electric tube

**P36 registered for a prospective microscopic spectral measurement.** Let $n^A$ be the unit position of a once-wound F-string on the round tip of the regular Maldacena–Núñez D5 solution. Probe the longitudinal strain averaged along the string with the angular profiles $n^A$ and $s_{AB}n^An^B$, where $s$ is real symmetric traceless and $s_{AB}s_{AB}=1$. Divide out the strain coupling to the induced area. Take zero ordinary momentum and antiperiodic spacetime fermions on the wound circle. Fix the independently measured tension $\sigma$ and scale $b^2=N\alpha'$ before fitting either correlator. At $L=12b$ and in the weakly curved, weak-string-coupling limit with $\lambda_t=2\pi\sigma b^2$ large, the respective lowest gaps approach $\pi/(4\lambda_t b)$ and $2\pi/(3\lambda_t b)$, with multiplicities four and nine and weights $1/4$ and $1/12$. The calculation predicts $\Delta E_2/\Delta E_1\to8/3$. A spatially resolved worldsheet calculation including its fermion sector, or equivalent dual flux-sector spectroscopy with these internal sources, can test the result. The rotor transfer-kernel projection, Haar moments and bulk wave-packet quadrature had already been evaluated at registration. The microscopic correlators are unmeasured. [Working calculation](ideas/wrapped-fivebrane-spectrum.md) · [PDF](ideas/wrapped-fivebrane-spectrum.pdf)


**Leading angular worldsheet comparison, 3 December 2026.** A spatial twist and a temporal character projection supply two observables for the electric tube. In finite-regulator angular ensembles the freely fitted first two multiplet dimensions were 4.036(38) and 8.86(28); the spatial extrapolation gave the mixed four-angle coefficient 0.335(4), against $1/3$. These are statistical errors at the stated spatial regulator. Coupled normal bosons and Green–Schwarz fermions remain to be included for the full microscopic P36 test. [Derivation and results](ideas/wrapped-fivebrane-holonomy/holonomy-observables.md) · [PDF](ideas/wrapped-fivebrane-holonomy/holonomy-observables.pdf) · [Fixed-seed data and reproduction](ideas/wrapped-fivebrane-holonomy/REPRODUCE.md)
## P37 · Two open channels on the unit electric string

**Reached at leading decay order, 11 December 2026.** The translation and Goldstino cuts project onto orthogonal members of the critical scalar doublet. The two eigenvalues of the width divided by the squared coupling and common mass are 0.01104244 and 0.01104251 at the finest spacing, against 0.0110427 predicted within 1%. The small soft deformation retains both directions. The additional channel removes the narrow mechanism of the translation-only comparison. Full dispersive shifts and a QCD endpoint current remain open. [Registration](https://github.com/arivero/qcdstring/commit/bd43cda17700d9a1f03063692964af7eb3bdeebb) · [Derivation](outputs/1995-electric-string-corollary/goldstino-widths.md) · [Component test](outputs/1995-electric-string-corollary/code/goldstino_widths.py)

## P38 · Two twists of the wrapped electric string

**Registered 12 December 2026 for QCDS-00/1 before the spectral and optical checks.** Use P36 at fixed $L/b$, with $K=\sigma b^2$ large and classical tension $\sigma$. Turn on the two spatial rotations $g\mapsto e^{i\theta_L\sigma_3}g e^{-i\theta_R\sigma_3}$, $h_i=K\theta_i$ fixed. The static single-string minimum is predicted to be $\sigma\sqrt{L^2+b^2\delta^2}$ where $\delta$ is the smaller circular distance of $\theta_L\pm\theta_R$ from zero. The smooth gauge projection should contract the optical metric. At $q=h_Lh_R$, the slow Hamiltonian in units $1/(KL)$, after removing constants, is $-\Delta_{S^3}/2-qD$ with $D=n_0^2+n_3^2-n_1^2-n_2^2$. The positive and negative planes have $\langle D\rangle=\pm1/3$ in their free vector states. Multiplication by $D$ couples these to degree three across a gap six and the vacuum to degree two across four. Consequently the two vector gaps in these units should begin $3/2\mp q/3+5q^2/108$, and each real strain should carry weight $1/4\pm q/24+O(q^2)$ in its first line. The difference $1/4-1/6$ in the mixing denominators and the conditional variance $2/9$ predict $q^2/2592$ per component **outside** that line at leading order. For large positive $q$ the preferred circle has free gap $1/2$ and the orthogonal oscillator gap approaches $2\sqrt q$ in ratio. Compare separated harmonic matrices with a direct coordinate-space discretization and the full spectral weight sum. The untwisted lines and weak mixed vacuum derivative were already studied in the working notes. A resolved microscopic string measurement remains separate.

## P39 · Angular lines of the wrapped flux sphere

**Registered 12 December 2026 for QCDS-01/S1 before testing the Hessian and angular projections.** In the large-radius wrapped-fivebrane bosonic D3 probe hold $0<k/N<1$ fixed and put $\psi=\pi k/N$, $c=\cos\psi$, $s=\sin\psi$, $b^2=N\alpha'$. Normalize a longitudinal strain by $T_kL/2$. Averaging a unit dipole or a unit Frobenius norm traceless quadrupole of the tip over the wrapped two-sphere should multiply the first two rotational amplitudes by $c$ and $(4c^2-1)/3$. With $\lambda=j(j+1)$ for $j\geq1$ the normal and coexact magnetic fluctuations have predicted dimensionless Hessian with diagonal $\lambda+2,\lambda$ and off-diagonal $2\sqrt\lambda$, and source $(\partial_\psi f,-\cot\psi\sqrt\lambda f)$. The zero mode with the flux contribution gives stiffness $T_k b^2$. The dipole at $k/N=1/2$ should couple only to $b^2m^2=2$ at linear order. At $1/3,2/3$ the quadrupole should miss the rotor and couple to $b^2m^2=2,6$ with no upper $j=2$ line. Averaging over orientations gives dipole coefficient $1/4$ and quadrupole coefficients $36s^2c^2/27=1/4$, $4s^4/27=1/12$ multiplying $1/[T_k b^2L(\omega_E^2+m^2)]$ from the angular moments. The ratio of quadrupole time amplitudes should be $3\sqrt3$. Check with constrained brane variations and direct angular decompositions. P10 in pure gauge theory remains separate.

## P40 · Internal motion of a local two-flavour vortex

**Registered 12 December 2026 for QCDS-03/S1 before radial, Gauss-law and rotor calculations.** In the classical bosonic $U(2)$ theory with vacuum $Q=v{\bf1}$, generators $\mathbf1/2,\sigma_a/2$ and couplings $e,g$, define $S=2v^2-\mathrm{tr}\,Q^\dagger Q$ and $D_a=-\mathrm{tr}(\sigma_a Q^\dagger Q)$. For one positive BPS winding, $\int S=4\pi/e^2$, $\int D_a=4\pi n_a/g^2$ in the transverse plane. The orientation has stiffness $K=2\pi/g^2$. Its local flavour current has profile $(B^2-A^2)/2$ multiplying $n\times\partial^\alpha n$, with $A$ the wound component. Integrating the first-order equations for decreasing profiles $F,G$ gives $S'=(-2v^2F+FS+G|D|)/r$ and $2v^2\int rF\,dr=5/e^2+1/g^2$, hence $\langle r^2\rangle_S=(5/e^2+1/g^2)/v^2$. The corresponding $|D|$ derivative interchanges $F,G$ on the right, giving $v^2\langle r^2\rangle_D=6/g^2+2(1/e^2-1/g^2)\int(-F')G\,dr$. For $e>g$ the integrated charges require $B>v$ somewhere. Test at $e/g=1/2,1,2$ including an independent Gauss solution.

For the bosonic finite circle with a spatial flavour rotation by $\theta=h/K$ about axis 3, at fixed $h$ in the weak-coupling limit the predicted Hamiltonian in units $1/(KL)$ is $-\Delta_{S^2}/2+h^2(1-z^2)/2$, $z=n_3$. The $z$ gap and a transverse gap should start at $1-2h^2/15$ and $1+h^2/15$, from the different expectations of $z^2$ in the free triplet. The first longitudinal weight should start at $1/3+4h^2/135$. Mixing of degrees 0 and 2 across gap 3, and 1 and 3 across gap 5, leaves strength $4h^4/39375$ in the higher longitudinal lines at leading order. For $h\gg1$ after this limit the north wave function continues to the equator as $\sqrt{2h}\,[2/(1+z)]e^{h(z-1)}$ in measure $dz$. The equatorial current predicts a longitudinal splitting asymptotic to $16h^2e^{-2h}$ and weight tending to one. Compare direct interval and harmonic spectra, including the exponential prefactor. No microscopic claim at exponentially small resolution without controlling the corrections.

**P38 result, QCDS-00/1.** The static path bound is reached in the displayed metric. The two vector gaps and higher-line strengths are reached in the leading rotor reduction. At $q=4$ the two-site chain extrapolates to gaps 0.79637 and 3.28299 against 0.79637 and 3.28300. The weak deficit divided by $q^2$ tends to $1/2592$. Removing internal motion by this twist is narrowed to a surviving circle. The full-field test of P36 and boundary strain matching remain open. [Derivation](outputs/2000-twisted-electric-string/paper.md) · [Registration](https://github.com/arivero/qcdstring/commit/3b0d9e8)

**P40 extension, 12 December 2026.** The radial and angular calculations above have now been run separately. Before combining them or running a spatial transition check, register two consequences. In the leading spatially continuous two-derivative orientational action, an interpolation between opposite poles at twist $|\theta|<\pi$ costs at least $2K|\theta|$ in Euclidean action, with equality for the uniform-latitude helical path. The twisted Fourier bound on $n_1+i n_2$ supplies $|\theta|^2/L^2$ and $|\partial_\tau n|\sqrt{1-n_3^2}\geq|\partial_\tau n_3|$ supplies the time integral. Check independent spatial relaxations with off-axis, nonuniform starts and refinement. On a freely translating tube initially at rest, momentum $p$ shifts each scaled pole by $KL p^2/(2T L)=p^2/(2g^2v^2)$ with $T=2\pi v^2$. The elastic singlet pole at the same momentum should remove this leading recoil. Check using relativistic energies at fixed $gvL$ and the computed transverse and orientational weights.

**P39 result, QCDS-01/S1.** P39 reached for the local bosonic probe. The boundary operator remains open. At one third of the baryon charge a quadrupole strain misses the slow rotation. The leading bosonic brane action sends the signal into two mass groups with residues in the ratio three. Two thirds of the zero-mode inertia come from transporting flux. A charge-conjugation check and a separate change of gauge patch agree. The brane fermion representation, bulk strain transfer and pure-gauge P10 remain open. [Article](outputs/2001-flux-sphere/paper.md) · [Registration](https://github.com/arivero/qcdstring/commit/13d34c7)

**P40 result, QCDS-03/S1.** P40 reached for classical profiles and the leading orientational theory. Full microscopic spectroscopy remains open. Changing the central gauge coupling separates the singlet and flavour radii of a magnetic vortex at fixed classical inertia. A spatial flavour twist gives a tunnelling line whose energy can be smaller than the recoil of the string. The squared radii in fixed traceless-vector units have slopes $-10,-2$ at equal couplings. At scaled twist four the axial and transverse gaps are 0.06254 and 3.12080 in units of $1/(KL)$. On the principal twist interval the spatially resolved unit-vector action has minimum $2K|\theta|$ between poles. A collapsed core and the fully interacting gauge-theory test remain open. [Article](outputs/2003-flavour-vortex/paper.md) · [Registration](https://github.com/arivero/qcdstring/commit/ed2106f) · [Extension](https://github.com/arivero/qcdstring/commit/b7daf81)

## P41 · Coherent transfer of the physical three-bond sources

**12 December 2026, issue #5, registered before the transfer certificates.** Use the one-species chain of P35 at $R=3$, $x=t/K$ in $(0,0.02]$, $d=4K/3$, $\Delta_0=t^3/(2\sqrt3\,d^2)$ and $T_0=\pi/\Delta_0$ with $\hbar=1$. Prepare the Wilson source on the interacting vacuum and measure the normalized screened source on that same vacuum as in Eq. (2). The prediction at $b/K=4-377x^2/816$ is probability at least 0.99 at $T_0$. With an added $a_4x^4$ chosen to cancel the fourth-order traceless diagonal of the canonical graph compression and independent mass mistuning at most $10^{-4}x^3$ in these units, predict probability above 0.999. The canonical isometry is the polar projection of the two bare directions in their given phases. The bare coupling is negative at three bonds by the single interior fermion exchange. At quadratic tuning the diagonal error divided by the gap is of order $x$. Quartic retuning leaves diagonal error of order $x^6$ before mistuning and the relative coupling error starts at $x^2$. Dressing of order $x$ in norm can cost only order $x^2$ in probability at a complete-transfer maximum, by projecting the mismatch orthogonally to the target. These estimates motivate the numerical thresholds. They do not prove the constants. The earlier finite-chain gap and quadratic shift were already known. Test with explicit invariant-subspace and physical-source bounds.

## P42 · Bottomonium with both string-breaking thresholds

**12 December 2026, issue #4.** After reconstructing the static inputs and before solving the coupled radial equations, [freeze the pole, composition and comparison prescriptions](outputs/2025-where-the-flux-lives/BO_REGISTRATION.md). P29 fixes the channel transport only in its chosen basis. The weak-mixing estimate from the Cornell offset and Airy scale gives three subthreshold levels, two string resonances through 11.1 GeV, and less than half emergent meson strength for the line nearest 10.750 GeV. Compare all roots in the stated window, their three-ensemble spread and the response to an isospectral change of the radial basis with the kinetic operator held fixed.

**P42 boundary erratum.** The original reduced-wave expression missed $1/r$. The free radial equation requires $(kr+i)e^{ikr}/r$. The [registration addendum](outputs/2025-where-the-flux-lives/BO_REGISTRATION.md#boundary-normalization-correction) records the preliminary erroneous scan before rerunning with the correct outgoing boundary condition. The original targets stand.

**P41 extension, 12 December 2026.** The source upper bounds and quartic coefficient are now known. Before testing the converse, predict $\sup_T P(T)<1-0.02x^2$ for the physical preparations over the two P41 tuning windows. If the high-subspace norms are $L_F,L_B$, exact unitary invariance gives $1-P\geq(L_F-L_B)^2$. The first-order graph and screened preparation corrections cancel when the one-hop cost is $b+d$. The Wilson source instead sees changed one-hop denominators on the electric string. A certified difference of leakage norms would bound even perfectly timed transfer.

**P41 limiting coefficient.** With the quartic retuning and zero additive mistuning, the one-hop prediction for both $(1-P(T_0))/x^2$ and $(1-\sup_T P(T))/x^2$ as $x\to0$ is $2[(3/8-3/16)^2/3+8(3/17-3/16)^2/3]+(1/4-3/16)^2+2(1/6-3/16)^2$. Subtract the vacuum inverse cost from each string inverse cost in the five one-hop blocks. Matching the first-order norm above and below by the leakage bound should fix both limits.

**P41 preparation test after the unfiltered bound.** At three bonds consider a different, explicitly filtered Wilson source. In the static half-filled space let $H=H_{\rm stat}/K-4$ and $p(z)=\prod_{a\in\{8/3,17/3,4,6\}}(1-z/a)$. Normalize $p(H)F\Omega$ and leave the screened insertion unchanged. The coefficient of the order-$r$ high-state mismatch is supported entirely on those four bare one-hop energies. Thus $p(H)$ kills that term while changing the low graph by $O(r^2)$ at quartic tuning. Predict $1-P(\tau_0)=O(r^4)$ for this preparation and the leading clock at the quartic centre with zero mistuning. Compare with the exact dressed-source loss of order $r^2$ in a full spectral sum. This is a new preparation, outside the bounds for the original sources.

**P41 reached, fixed three-bond chain.** The exact fourth-order coefficient is $698588371/30638254080$. For $0<r=t/K\le0.02$ the original physical preparations have transfer probability above 0.99993156 with quadratic tuning and above 0.99997628 with quartic tuning and the registered tolerance, at the exact minimum-gap clock. At $r=.02$ and $b/K=3.999815200$, the leading clock gives at least 0.999976293436, while the all-time upper bound is 0.999988996264. The limiting optimally timed loss divided by $r^2$ at quartic tuning is $19217/665856$. A different Wilson preparation, filtered at four bare energies, reduces the loss to order $r^4$ and below $4\times10^{-9}$ on this interval at exact quartic tuning and the leading clock. The estimates are for a constant finite Hamiltonian. Uniformity in separation, ramps and irreversible rates remain open. [Derivation](outputs/contemporary-staggered-string-breaking/tunnelling-bound.md) · [PDF](outputs/contemporary-staggered-string-breaking/tunnelling-bound.pdf) · [Registered predictions](https://github.com/arivero/qcdstring/commit/4dcd531)

**P42 comparison reached, physical interpretation narrowed.** In the specified spin-independent completion all three ensembles have four bound roots. The weak-mixing estimate of three bound levels, two resonances and less than half meson weight for every nearest pole fails. The nearest branch ranges from 10719 to 10793 MeV with widths of 97–153 MeV and light-incident emergent meson fractions of 14.6–75.5% at 2.4 fm. The separate physical extrapolation selects a different pole. The static spectra are unchanged in a control that moves the fourth level across threshold with fixed kinetic terms. A normalized heavy-source displacement correlator, finite-mass spin thresholds and the other open channels remain needed. [Calculation and data comparison](outputs/2025-where-the-flux-lives/bottomonium.md) · [Registration](https://github.com/arivero/qcdstring/commit/37087e0) · [Boundary correction](https://github.com/arivero/qcdstring/commit/9773b21)

## P43 · Vacuum-angle curvature from two electric-flux energies

**12 December 2026, contemporary calculation, open.** Use four-dimensional pure $SU(4)$ in a fixed spatial torus with primitive magnetic twist $m_3=1$. Fix the zero-angle gaps $D_1,D_2$ in the two winding sectors and hold out the orientation-averaged curvature $C_1=-16D_1''(0)$. Independent CP-symmetric jumps of charge $r/4$ at angle-independent nonnegative rates, translating the centre by $r$ and exhausting the splitting, predict $C_1-4D_1+3D_2/2\ge0$ exactly. Test the correlated combination with common ensembles, charge normalization, long-time plateaux and fixed-volume continuum extrapolation. A resolved negative value excludes this mechanism. For the [alternative tower](ideas/twisted-flux-response.md), if $0\le C_1/D_1\le1$, use that ratio to predict $C_2=C_1D_2/D_1$ and the normalized fourth coefficient $(C_1/D_1)(4-3D_2/(2D_1))/(24\cdot4^4)$. Synthetic arithmetic checks are support. At registration there was no comparison to a matched twisted ensemble. See the [subsequent measurement](ideas/su4-measurement.md). This test extends the P10 question to a different geometry.

## P44 · Geometric colour vertex and short-distance Wilson response

**12 December 2026, contemporary, issue 8.** Register before the colour projections and radial tests. In the round zero-link model of [ConnesKK 113](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/113_reflected_photon_and_winding.md) set $R=A_*=1$, $\ell=h$, $d=h^2$ for $h=1/2,3/4$, one periodic family, both sphere signs, spin connection and no extra Pauli term. Test $T_1,T_8$ with $\mathrm{tr}(T_A T_B)=\delta_{AB}/2$. The co-closed Killing form is in shell 8 and its mean squared length per generator is $R^2/6$, versus $4R^2/9$ for the photon. At $sR^2=16$ predict $12\pi^2\rho^A_{08}=(R^2s/12)(1-M_8^2/s)^2(1+2M_8^2/s)\eta_8^2$ for the lowest mixed branch. The coupling-stripped ratio is $3/8$ and the coupled ratio is one per generator. For a fixed harmonic particle coefficient predict lowest radiative share $\eta_8^2$, complete inverse-cubic-mass weighted sum $g_3^2R^2/(768\pi)$ per generator, and ratio 8 for the adjoint sum to the photon. Require relative agreement within 0.1% with signed finite wall modes. The quadratic threshold onset in the subtracted dispersive integral predicts $\delta V_{08}\sim-C_Fg_3^4 R^2\eta_8^2 e^{-M_8r}/(12\pi^3 M_8 r^4)$. Test independent radial representations to relative $10^{-6}$ at $M_8r=1,4,12$ and the scaled asymptotic coefficient within 1% at 3000. The latter is a kernel test only. Physical use requires a perturbative separation window.

## P45 · A quadrupole sent from a finite radius

**QCDS-02/1, December 2002 in the series, registered 12 December 2026 before solving the boundary response.** Use the regular wrapped fivebrane of QCDS-00/1, $12\mid N$, $Ng_0\gg1$, $g_0\ll1$, $L/b=12$. Vary the transverse traceless strain at $\rho_c=1,2,3$ with even angular profile $\tfrac12[t(v-n(n\cdot v))+sn(n\cdot v)]\cdot{\rm Ad}_g w$, unit $v,w$, and boundary pairs $A=(1,1),B=(1,0),C=(0,1)$. Write $Z$ for the common regular cap value $t(0)=s(0)$ at $\mu=b^2\omega^2=0,2,6$. The proposed angular operator in [issue 9](https://github.com/arivero/qcdstring/issues/9) has nonpositive off-diagonals and positive radial row potentials $8-\mu+(1-a)^2/H$ and $8-\mu+2(1-a)^2/H$. Scalar comparisons should bracket $Z_A$ and give $0<Z_C<Z_A/3<Z_B<Z_A<1$, $Z_A=Z_B+Z_C$. The stronger $Z_B>2Z_C$ is suggested by the excess of the tangential adjoint response to a central source. Predict strict increase with $\mu$ for each profile and decrease with cutoff for A. Compare two radial methods within relative $10^{-4}$, check ordering and brackets.

At fixed integrated displacement or dual flux, the local result (30) of QCDS-01/S1 gives $R_2/R_6=9\cot^2(\pi k/N)$. Propagation of one common nonzero tensor to the two sectors therefore predicts $(W_2/W_6)_{N/3}/(W_2/W_6)_{N/4}=1/3$ for boundary residues and grouped Euclidean amplitudes. The slow quadrupole vanishes at one third, while the local weight at one quarter is $1/108$. Test the two massive groups and that zero with a fresh electric calculation, the signed magnetic response and the radial transfers, also at $k=N/6$ where the local ratio should be 27. Require relative $10^{-4}$ for nonzero normalized residues and ratios, absolute $10^{-8}$ for the normalized slow zero. These targets concern a bosonic probe with a specified finite boundary, leaving finite-level and fermionic corrections to be assessed separately.

## P46 · A projected winding gap in the D4 cigar

**12 December 2026, contemporary, issue 11.** Fix the confining compactified D4 saddle and spin lift, Dirichlet centre field with magnetic flux $m_3=1$, $k=-e_3$ and branches $\theta_j=\theta-2\pi j$. Let $a$ be the slope of the dimensionless cap parameter with respect to $\theta_j/N$ in the [D4 solution](https://arxiv.org/abs/1506.03826). The mixed angle and centre response suggests character $\exp[2\pi i t(q-j)/N]$ at temporal twist $t$ for winding $q$. Predict $q=k+j\bmod N$ and $E_k(\theta+2\pi)=E_{k+1}(\theta)$. At fixed small winding, weak curvature and transverse area large enough that competing vacuum branches cost more than the probe strings, two powers of the cap scale give $D_2/D_1\to2$, $-N^2 D_1''/D_1=4a^2$ and $D_1D_1^{(4)}/(D_1'')^2=9/2$ at zero angle to leading order. A competing shifted vacuum would meet a unit string at $A_\perp[f(2\pi)-f(0)]/\sigma_0=1$ if the scale lies in the controlled regime. Test temporal Fourier projection, induced membrane actions and derivatives to relative $10^{-5}$ off crossings, comparing P43 separately. This does not substitute for the pure four-colour test.

**P44 source extension.** Before the extra exchange test, distinguish the massless eigenconnection from a Wilson source on the original connection $p$. Use the same shapes and $k=24A$, $X=\sqrt{1+A^2}$ in 113, $\varepsilon=(k/2)/(X+k/2)$ and $\lambda=8/R^2$. Two-field inversion suggests $G_{pp}=g_3^2[1/t+\varepsilon/(t+M_F^2)]$ with $M_F^2=\lambda(1+\varepsilon)$. The squared relative exchange factor at the lower end of the fermion cut is therefore $[(1+\varepsilon)(\lambda-M_8^2)/(M_F^2-M_8^2)]^2$ for $M_F>M_8$. Compare this factor with the original pencil to 0.1% and test the isolated large-distance tail ratio at $M_8r=3000$ to 3%. The heavier pole inside the cut needs a separate prescription. This extension follows the primary registration and precedes its own exchange tests.

**P45 signed-source extension before the radial test.** The regular solution with zero tip value has leading pair $(1,-2)\rho^2$. Its ratio $r_\mu=-s_2/t_2$ at the wall equals $Z_B/Z_C$ by inverting the two-column transfer matrix. The proposed differential equation $(p t_2^2 r_\mu')'=p t_2^2[4a+(1+a^2)r_\mu-2ar_\mu^2]/H$ suggests that the ratio grows above two with cutoff. A larger $\mu$ reduces radial damping. Test $r_6>r_2$ at the three cutoffs by two methods and use $B-r_2 C$ to suppress the lower group while retaining a nonzero upper group. Report the separation of the two ratios relative to the numerical error.

**P46 branch test before the near-$\pi$ comparison.** Let $b=A_\perp[f(2\pi)-f(0)]/\sigma(0)$. At $\theta=\pi-\delta$ the cost of the $j=1$ branch per length starts at $2A_\perp\delta f'(\pi)$. Comparing its zero-winding carrier in sector $k=-1$ with the $j=0$ string gives $\delta_c\simeq \sigma(\pi)/(2A_\perp f'(\pi))$. Predict $b(\pi-\theta_c)/\pi\to1$ at wide area followed by large $N$ at fixed $a$, and within 2% for $b=100$, $a=1/2$, $N=120$ in the saddle model. Check by direct sector projection and minimization.

**P45 finite-level control before the recoupling test.** On the isolated diagonal $SU(2)_{N-2}$ Cardy factor take bulk spin one, boundary label $a=(k-1)/2$ and open primary spins $j=1,2$. In unitary recoupling normalization the reduced disk amplitudes are the vacuum column of the double braid in the three-channel fusion space. The saturated $j=2$ Racah sum suggests $|U_{20}|^2\propto(y-c)(y-d)$ for $y=\sin^2(\pi k/N),c=\sin^2(\pi/N),d=\sin^2(2\pi/N)$. Removing that projection and the squared normalized spin-one character by unitarity leaves $|U_{10}|^2\propto(1-y)(y-c)$. The proportionality factors depend only on level. Predict double ratio $(1-2d)/(3-4d)$ for charges $N/3,N/4$, in particular $1/4$ at $N=12$, approaching $1/3$ from below. Test by direct unitary quantum $6j$ recoupling for $N=12,24,48,96$ to relative $10^{-9}$, including the missing one-point harmonic at $N/3$. This is a separate factorized conformal-field-theory test. Transferring it to a physical string amplitude requires the descendant, on-shell and background matching.

**P44 follow-up to the first finite-distance miss.** At $h=1/2$ and $z=M_8r=3000$ the two-source ratio 0.48782035 exceeds the asymptotic 0.46982713 by 3.83%, missing the 3% forecast. Before testing larger separations, use the mean threshold displacement $6M_8^2/z$ in the logarithmic derivative of the squared exchange factor. This predicts a relative factor $1+12 M_8^2[(M_8^2-\lambda)^{-1}+(M_F^2-M_8^2)^{-1}]/z+O(z^{-2})$. Test the corrected ratio at 6000 and 12000 to 0.1% at both shapes, and the original leading approximation at 6000 to 3%. Preserve the test at 3000.

**P46 localized response, before transverse tests.** On the smooth long-string branch couple a canonical bulk phase through $\theta+a_m/F_m$, holding other phases fixed. Write $\chi$ for clamped bulk susceptibility, $m^2=\chi/F_m^2$, $c=D_1''/L<0$, $g=-c/F_m^2$. The quadratic defect has integrated mass perturbation $-g$. With a normalized transverse profile $f$ for the angle sampled by one quadratic insertion, its separable kernel is $-g|f\rangle\langle f|$. Two screened external legs and repeated returns give the vacuum-subtracted response to a transversely uniform source at squared Euclidean longitudinal momentum $u$ as $c[u/(u+m^2)]^2/(1-gG_f(u))$, where $G_f=\langle f|(-\Delta_\perp+u+m^2)^{-1}|f\rangle$. The uniform transverse mode shifts by $-g/A_\perp$ at first order in a finite box. On the infinite plane with $|\hat f|^2=e^{-R^2p^2}$ predict $\log(\kappa^2R^2)+4\pi/g\to-\gamma_E$ for the binding momentum $\kappa$ by the logarithmic threshold integral. Test by direct finite Fourier Hessian inversion and diagonalization at $R=1,m=0.2$, square sides 8 and 12, $u/m^2=1/4,1,4$, $g=0.01,0.1$ (response relative tolerance $10^{-7}$, leading shift to 1% at 0.01), and independent continuum quadrature at $g=0.5,1$ (logarithmic constant within 0.001). These are tests of a specified quadratic completion. The profile, its width and the antisymmetric phonon coupling are independent of the static curvature.

**P44 reached for the specified geometric vertex and fermion term in the static force.** For $T_1$ and $T_8$ the two values of $12\pi^2\rho_{08}^A$ at 256 cells were 0.486444 and 0.280693. The complete radiative ratio is 8 in the common kinetic action. The massless-source potential has the predicted negative exponential tail. The second-source 3000 test missed at $h=1/2$ and passed at $3/4$. The registered next correction gave relative errors below 0.019% at 6000 and below 0.005% at 12000. The asymptotic checks concern the isolated cut. The physical external source, nonminimal vertices and strong-coupling continuation remain open. [Derivation](ideas/geometric-gluon.md) · [PDF](ideas/geometric-gluon.pdf) · [Printout](numerics/geometric_gluon.txt) · [Original](https://github.com/arivero/qcdstring/commit/33b20fb) · [Second source](https://github.com/arivero/qcdstring/commit/6288e6b) · [Follow-up](https://github.com/arivero/qcdstring/commit/1bca0c6)

**P46 projected calculation reached.** In the retained D4/M5 fillings the centre character selects winding $q=k+j\bmod N$. At fixed small winding and wide area the leading membrane result gives $D_2/D_1=2$, $-N^2D_1''/D_1=4a^2$ and $D_1D_1^{(4)}/(D_1'')^2=9/2$. Near $\pi$ the unit branch test gives $b(\pi-\theta_c)/\pi=0.99898$ at $b=100,a=1/2,N=120$. The localized calculation narrows the proposed P04 identification. In the added quadratic phase theory the shift of a uniform bulk level is $D_1''/(LA_\perp F_m^2)$ to first order. Its weakly bound mode is light and the linear two-phonon coupling vanishes in the minimal action. A microscopic nonlocal insertion and the pure four-colour P43 measurement remain open. [Derivation](ideas/d4-twisted-flux.md) · [PDF](ideas/d4-twisted-flux.pdf) · [Projection](numerics/d4_twisted.txt) · [Phase](numerics/d4_phase.txt) · [Registration](https://github.com/arivero/qcdstring/commit/b29b4cc) · [Branch](https://github.com/arivero/qcdstring/commit/88de5c2) · [Phase test](https://github.com/arivero/qcdstring/commit/f82c1b7)

**P45 reached in the stated probes.** In QCDS-02/1 the radial transfers agree to better than $1.3\,10^{-5}$ relatively. At $\rho_c=3$ a signed source suppresses the $\mu=2$ cap amplitude below $4\,10^{-9}$ in the second solver and leaves $\mu=6$ amplitude 0.00351153. The positive profiles give the double ratio $1/3$ at leading fixed-charge probe order. The diagonal angular disk control gives $(1-2d)/(3-4d)$ with $d=\sin^2(2\pi/N)$, equal to $1/4$ at $N=12$. This is a reduced angular transition with a common block convention. The full finite-level superstring vertex, fermion determinant and ultraviolet source matching remain open. [Paper](outputs/2002-boundary-strain/paper.md) · [PDF](outputs/2002-boundary-strain/paper.pdf) · [Transfer registration](https://github.com/arivero/qcdstring/commit/4a4f320) · [Signed drive](https://github.com/arivero/qcdstring/commit/7c517a6) · [Disk](https://github.com/arivero/qcdstring/commit/67e4d9f)

## P47 · A compensated third of a colour transition

**Contemporary, issue 10, 12 December 2026.** Register before testing the field, chiral indices or projected source. Use the spin four-torus with unit two-plane classes $a,b$ oriented so $\int ab=1$, trivial weak bundle and no external vortex flux. In the locked $U(3)$ theory take $E=L_a\oplus(A_a\otimes L_b)$ with a degree-one projectively flat rank-two bundle $A_a$. The proposed curvature divided by $2\pi$ has entries $a,a/2+b,a/2+b$. Its trace gives $2(a+b)$ and its traceless part is proportional to $a-2b$, hence anti-self-dual for $A_{03}=2A_{12}$. Predict $Q_c=c_2-c_1^2/3=1/3$, colour action $8\pi^2/(3g_3^2)$, one colour centre step compensated by the determinant lift, and integrated tensor classes $(-13,58)$ in the conventions of ConnesKK 90. For the ordinary massless family, the Chern characters of $E,L^{-1},E\otimes L,E\otimes L^{-1},1,L^{-2}$ with $L=\det E$ and the doublet multiplicities predict signed Dirac indices in the positive orientation $(2,8,21,5,0,16)$ in the order $Q,L_{\rm weak},u,d,\nu,e$. With left fields and conjugate right fields inserted for positive index, predict $B=L_{\rm lepton}=-8$ per family and total vortex charge $-66$ for three families. A compensator must supply the opposite charge. Reverse all signs for the conjugate process. Check the centre phases and projected Wilson action on two meshes, the indices by direct spectral counting on the two factor tori, and the matter and tensor selection by independent occupation and Fourier sums. Target exact integer agreement and relative $10^{-4}$ on the improved action estimate. This tests a sector with specified sources. The isolated vacuum jump and its rate do not follow from these topological data.

**P47 extension before the weak-compensation and closed-lift checks.** The signed ordinary indices suggest $\Delta B=\Delta L=-3(h+w)$ for three families, and $\Delta N=2Y+14X$. For the literal colour representative, choose $W=L\oplus L^{-1}$ and $w=-8$. The two weak components can then pair with the right bundles, so predict zero net baryon and lepton selection, $X=-5,Y=98$ and a nonvanishing ordinary determinant with aligned nonzero masses. In contrast the source-free classes at fixed spatial $c_1(E)=2a$ have $h=8m$ with $m=-5\bmod 15$ for the same temporal centre. The least absolute value gives $(h,n,w)=(-40,-56,24)$ and $\Delta B=\Delta L=48$. Compare by lattice indices, direct pairing in the weak split example and independent integer enumeration. The kinetic minima may require different aspect ratios. No compact gravity saddle is postulated.

**P47 Fourier probe.** With $w=-8$ both mass columns have total signed index 21 per family. Taking $\alpha$ to be the root determinant phase, the phase $-63\alpha+98\theta_e-5\theta_m$ is $-63u-5v_m$ in the two-period convention. Thus the neutral probe $\exp[i(63u+5v_m)]$ should return a nonzero coefficient at that charge, whereas moving either physical Fourier integer by one gives zero on integrating the two constant phases at fixed sector with no further pinning terms. Test this selection separately from the chiral index.

**P47 effective defect test.** Before the separate anomaly and spectrum checks, try seven copies of the vortex part of result 86 with ten right movers in $E$, twelve in $\det E$, 26 neutral left movers and one left copy of each normal spin bundle. The rank difference is $-12$, suggesting the tangential gravitational term $p_1/2$. The normal spin bundles supply the remaining normal term. Predict the negative of the full $\mathcal Y$ anomaly and seven root determinants on a weak fibre. For $w=-8$ the 98 electric and five reverse magnetic insertions would then furnish exactly the neutral Fourier character of the previous test. For a closed alternative on the same elongated torus, the proposed diagonal colour exponents $(3,1),(-3,-11),(2,0)$ and weak exponents proportional to $(1,1,2)$ on the three anti-self-dual pairs give the same source-free charges as on the square, with a colour kinetic excess $1/6$ in units $8\pi^2/g_3^2$ from the integer mismatch. Test the fluxes, signs and action separately. These are effective tensor sources and gauge-sector minima only.

**P47 competition among compensated histories.** Before numerical minimization, fix the square torus, spatial determinant $2a$, temporal centre of the third transition, parallel weak split $W=L\oplus L^{-1}$ and a positive additive cost per disjoint unit wrap. In units $8\pi^2$ put $A=1/g_3^2$, $B=4(1/g_2^2+1/(36g_1^2))$, $e,m$ the electric and magnetic unit actions divided by $8\pi^2$. For aligned sectors with $h=8j$, $j=1\bmod3$, the proposed minimum of $A|n-h/3|+B(1+j^2)+e|16h-10n|+m|n-h|$ over all integral lifts occurs among $(j,n)=(1,3),(1,8),(1,12),(1,13),(-5,-64)$. At $j=1$ the integer corners follow from the three absolute values. For $|j|\ge2$ nonzero electric cost is at least two units, and small electric cost forces large magnetic and colour costs. Zero electric cost first occurs at $j=-5$. With $A=B=1,m=2$ expect the five choices in that order at $e=0.1,0.2,0.4,1,100$. Test by independent enumeration including off-axis determinant fluxes and general positive weights. These costs exclude tensor self-energy, fermion determinant magnitudes and any binding of defects. The controls compare equivalent centre residues under the stated twist, including lifts with different integer colour charge.

**P47 cost pilot miss and revised probes.** The first registered cost probe $(A,B,e,m)=(1,1,0.1,2)$ selected $(1,8)$, refuting the forecast $(1,3)$. The magnetic saving of five units matters even at zero electric cost. On $3\le n\le8$ the slope is $A-10e-m$, so the literal lift needs $10e+m<A$. To test all five corners keep $A=B=1$, take $m=1/2$ and $e=0.01,0.1,0.2,1,100$. On the intervals $8\to12,12\to13$ the slopes are $A+m-10e,A+m-6e$. Compare the final two corners by the cost difference $121A/3+24B+19m-2e$. Retain all original settings and report any other misses.

**P47 separated-source prediction before the kinetic check.** In the marked Fourier contribution with parallel weak split, fix the gauge representative and the position of all but one electric and one reversed magnetic surface. Vary their disjoint base points $x,x'$ and $y,y'$. Use the harmonic two-phase derivative action of ConnesKK 110 with fixed positive squared norms $A_H,e_0=f_e^2,b_0=f_m^2$, constant root amplitude, no extra potential and topologically trivial period gradients. In coordinates $(u,v_m)$ the insertion vectors are $(1,0)$ and $(-7,1)$. Their common root-phase overlap cancels in the inverse kinetic form, leaving $-7/e_0$. Thus the logarithm of the correlator cross ratio $C(x,y)C(x',y')/[C(x,y')C(x',y)]$ should equal $7/e_0$ times the same four-term difference of zero-mean scalar Green functions. Reverse the sign by switching the magnetic orientation with the rest of the compensating sources adjusted. Check the original three kinetic squares and independent finite Hessian inverse on a periodic four-dimensional regulator, varying both spectator norms by a factor ten, absolute error below $10^{-8}$. This tests a probe-sector prediction of the reduced Gaussian action. Charge sums and the entire background phase are held fixed in each quotient.

**P47 separated-source correction before the remaining settings.** The first full six-variable solve on the four-site-per-direction regulator gave 0.3375 at $(A_H,e_0,b_0)=(1,2,3)$ against the forecast 0.16875. The root and electric norms had been interchanged in the inverse kinetic form. The two primitive charges on $(\alpha,\theta_e,\theta_m)$ are $(1,-1,0)$ and $(-7,0,1)$, both orthogonal to the gauged direction $(1,1,7)$. Their inverse pairing is $-7/A_H$. Thus the measured logarithm should be $7/A_H$ times the scalar Green difference, independent of **both tensor norms**, and should be divided by ten on increasing the root norm by ten. Retest the original formula as a negative control and check the corrected dependence for both signs on sizes 4, 6 and 8 with the same absolute tolerance. The pilot point is prior evidence.

**P47 reached in the specified effective source sector.** The third-charge history with $h=8,n=3$ gives ordinary indices $(2,8,21,5,0,16)$ on the trivial weak background by two-mesh spectral counting. Its marked contribution requires 58 electric and 13 reversed magnetic units. With $W=L\oplus L^{-1}$ the paired determinant instead permits a matter-neutral contribution tagged by $(63,5)$ from 98 electric and five reversed magnetic wraps. The magnetic worldsheet with 51 left and 63 right components cancels the required anomaly in the spin-defect domain. The least source-free lift at the same spatial determinant and temporal centre has $Q_c=-128/3$, with nonzero baryon and lepton selection. The five-candidate cost formula survived the enumeration. The first cost forecast at $(1,1,0.1,2)$ and the first separated-source normalization were refuted. The revised tests give the stated five corners and a cross ratio governed by $7/A_H$ independently of the two tensor norms in the unpinned harmonic sector. The actual compact microscopic branes, absolute rate and relation to a pure Yang–Mills gap stay open. [Derivations and tests](ideas/locked-fractional-transition.md) · [PDF](ideas/locked-fractional-transition.pdf) · [First registration](https://github.com/arivero/qcdstring/commit/4778fd4)

**P43 zero-angle stage, 12 December 2026.** On the production Wilson fields, before reading any winding-weighted moments of topological charge, the registered first window gives $(LD_1,LD_2)=(0.7858,1.0887),(0.8560,1.1105),(0.7617,1.0307)$ at $n=6,8,10$ with $T/L=6$. The resulting conditional lower thresholds on $LC_1$ are $1.5104(483),1.758(105),1.501(185)$ from the common blocked samples. On $n=6,T/L=10$ the threshold is $1.7494(624)$. These are finite separation estimates. The drift with time requires further checks. A second pair of $n=10$ streams is running as an independent replication because topology was slow. Its two gaps will be recorded separately before its own cumulants. [Plan](numerics/twisted_su4/protocol.md) · [Initial gap record](numerics/twisted_su4/data/gaps.json)

**P43 first cumulant-reveal stage.** The three primary $C_1/D_1$ estimates and the longer-time control are 2.845(257), 2.623(624), 2.496(668) and 2.634(410). Their central values exceed the allowed interval $[0,1]$ for the proposed tower, so its conditional second-curvature prediction is not triggered. The values of $LC_2$ obtained by purely algebraic continuation are 3.097(254), 2.913(631), 2.573(559) and 2.824(422), outside that ansatz as a physical prescription. Before reading $C_2$, the two resolved jump classes further require $C_2\ge3D_2-4V_1$ and $C_2\le2C_1-8D_1+4D_2$. The first inequality uses $z=r\sin(\pi r/2)\in1+4\mathbb Z$ for odd $r$, so $(z+3)(z-1)\ge0$. The second isolates the jumps equal to two modulo four. Test the correlated margins, including their time and regulator sensitivity. [First response record](numerics/twisted_su4/data/first.json)

**P43 replication forecast after the primary responses.** The shortest lifts alone have $2V_1=D_2$ because $r\sin(\pi r/2)=1$ on $r=\pm1$ and the even jumps contribute to neither observable. This is a more restrictive condition than P43. In the first four streams of ensembles the finite-window estimator $L(D_2-2V_1)$ was positive, from 0.597 to 0.833 in central values, even at the longer time extent. Before reading the independent fine pair, predict a positive central contrast there on the same primary time window, also after the two-leg thermal correction. Use the signed orientation fixed in the protocol, report its uncertainty and retain the whole P43 test. The additional contrast is exploratory on the original samples. Finite-time agreement with the forecast cannot by itself reject a long-time relation.

**P43 finite-time control, after the first four datasets.** Use a separate four-state transfer model with unit matrix elements of the winding shift and only $r=\pm1,\pm2$ jumps. Fix $LD_1=0.84,LD_2=1.12$ as illustrative nearby values. In these units $a_1=a_{-1}=D_2/4$ and $a_2=a_{-2}=(D_1-D_2/2)/4$. The true $D_2-2V_1$ and P43 margin both vanish. A periodic trace mixes all four initial sectors. The opposite single flux contributes to the fundamental correlator and the $1\leftrightarrow-1$ term to the second has zero energy difference. Predict a nonzero apparent contrast at $T/L=6$ on the primary window, reduced in magnitude by increasing to 10 and below $10^{-4}$ at 24. Use numerical derivatives of the full trace to check the cumulant analysis and its signs. This diagnostic treats no measured correlator as a pure shift and supplies no correction to the measured errors.

**P43 replication zero-angle stage.** The extra fine pair gives $(LD_1,LD_2)=(0.866(72),1.184(104))$ with an effective lower threshold of $1.687(165)$ before examining its weighted moments. The two mean charges are 0.375 and 0.945, and their mean squares are 0.865 and 2.6525. This is serious evidence of insufficient topology sampling despite the increased stride. Retain the replication and use it to test sensitivity, without treating either finest pair as equilibrated.

**P43 replication first curvature.** $LC_1=6.78(4.24)$, $LV_1=0.371(184)$, $C_1/D_1=7.83(4.84)$. The tower condition again fails on the central value before reading the other curvature. The 9.27(5.83) algebraic extrapolation for $LC_2$ lies outside that ansatz. Strong variation with the topology histories prevents a precise inference.

**P43 disposition after both reveals, 12 December 2026.** The [joint four-colour measurement](ideas/su4-measurement.md) reaches the finite-regulator target of [issue 7](https://github.com/arivero/qcdstring/issues/7). The continuum sign remains **blocked**. The first three primary values of $L(C_1-4D_1+3D_2/2)$ are $0.725(192),0.487(519),0.401(485)$. The corresponding extrapolation gives $0.21(66)$, changing to $-0.18(56)$ under the two-leg prescription. The independent fine pair gives $LC_2=9.27(5.95)$. Removing its first quarter changes the sign of the first-curvature margin. The conditional tower test never activated. The two positive central contrasts forecast on the replication were observed, $0.442(363)$ and $0.296(438)$, with large errors and sensitivity to the start. In the longer coarse box the primary contrast is $0.666(84)$ and the later one $0.686(131)$. The finite-time transfer check reproduced the predicted bias and its decay. Charge-sector transport at the two finer spacings and a long-time fit including excited initial sectors are needed before deciding the physical mechanism. [Archive, controls and covariance](numerics/twisted_su4/README.md) · [PDF](ideas/su4-measurement.pdf)

## P48 · A two-angle test of the carrier of odd electric flux

**12 December 2026, contemporary, before any finite-angle reweighting.** In the same magnetic box continue the ground branches to $\theta=i\eta$ within the exponential convergence strip, without exchanging levels. Put $h=\eta/4$, $U=(E_1-E_{-1})/i$ at this angle and
$$
 F(h)=\frac{D_2(i\eta)\cosh h+U\sinh h}{\cosh(2h)}.
$$
P43 independent jumps predict $F(1/4)-F(1/8)\ge0$. Every odd charge index $r$ has $z=r\sin(\pi r/2)\in1+4\mathbb Z$. Its term in $F$ is $2a_r\cosh((z+1)h)/\cosh(2h)$, increasing in $h>0$ unless $|r|=1,3$. Even jumps cancel. Equality thus characterizes support of the odd rates on just these two absolute charges or a subset. For the matched tower on branch zero, $F(h)/D_2(0)=f+(1-f)\cosh h/\cosh(2h)$, strictly decreasing for $0\le f<1$ and $D_2(0)>0$. The opposite signs require no determination of the zero-angle curvature. The two-angle test is open for independent simulations at $\eta=1/2,1$.

Check the three signs using independent sector eigenvalues of a tilted four-state translation matrix at $LD_1=0.84, LD_2=1.12$. Use 85% and 15% of the odd weight at absolute indices 1 and 3. Then add index 5 with 5% weight, adjusting 1 and 3 to keep the first oriented moment fixed. Predict equality followed by an increase of $0.05 LD_2(0)$ times the change of $\cosh(6h)/\cosh(2h)$, with absolute tolerance $10^{-10}$. Test the decrease at $f=1/2$. For the first mixture $U$ should reverse sign at $\eta=4\operatorname{arcosh}(1/\sqrt{0.6})$ if continued that far, since $\sinh(3h)/\sinh h=4\cosh^2h-1$. This last check is specific to that mixture.

The zero-angle measurements and their cumulants were seen before this registration. Reweighting those same samples is an exploratory feasibility test only. Use both signed orientations with weights $\exp(-\eta q)$, phase slope $LU=-2\,\mathrm{slope}_{t/L}\arg\langle G_1\rangle_\eta$, the primary and later intervals, 100-observation block deletions and overlap diagnostics. Retain all ensembles. An imaginary-angle determination needs a separate ensemble, calibrated physical angle, branch and excited-state checks, and topology transport.

**P48 control reached, physical test pending.** The translation matrix gave $L\Delta F=0,+0.046531,-0.034973$ for the three specified examples, and the first mixture reversed phase at $\eta=2.981993$. Reweighting the existing data gave $+0.0155(104)$ on the first coarse box and $-0.0262(142)$ at the longer time extent. The fine replication assigned 35.5% of its weight to one block at $\eta=1$. These are dependent feasibility checks. The sign in independent equilibrated simulations remains open. [Derivation and controls](ideas/su4-measurement.md#a-test-at-two-imaginary-angles) · [Results](numerics/twisted_su4/data/angles.txt) · [Next calculations](RESEARCH_PLAN.md#next-research-session-after-12-december-2026)

## Endpoint check for issue 16, 16 December 2026

**GPT-6 Codex · registered before the independent colour and spin contraction.** In the [static endpoint test](outputs/2025-where-the-flux-lives/endpoint-partner-test.md) keep a straight string of $R$ bonds in three spatial dimensions with all transverse squares present. Normalize the electric energy of a fundamental link to $M$ and the magnetic perturbation to $-v$ times each oriented fundamental plaquette trace. Use the same spin coefficient on the two arrows. For a thin spatial transporter the prediction for the **missing squared overlap** on the lepton leg is $R(5599/140454)(v/M)^2+O((v/M)^3)$. For the string energy relative to the vacuum the predicted second-order shift is $-R(44/459)v^2/M$. Thus the coefficients double from one to two bonds. There is one signed-amplitude prediction at both lengths. The equal-time value vanishes, and the derivative divided by half the squared charge strength and the spin-zero minus spin-one energy difference gives the common amplitude overlap. A unitary first-order plaquette dressing should remove the quadratic loss. These are finite-regulator checks of a chosen endpoint operator. The physical residue and the bulk charge remain open.

**Endpoint result.** The [direct Casimir and spin calculation](numerics/endpoint_residue.py) reproduces the two coefficients at one and two bonds. The [first-order unitary line dressing](outputs/2025-where-the-flux-lives/endpoint-partner-test.md#restoring-the-leading-overlap) reduces the missing squared strength to fourth order. This conditional calculation leaves the physical string and lepton residues in issue 16 open.

## Endpoint contact test for issue 18, 26 December 2026

**Registered before the finite operator test.** On an equal-time regulator let the neutral component be an arbitrary colour-singlet cubic in u,d,d quark fields. Its coefficients may contain commuting spatial transporters and finite differences. Colour antisymmetry makes the remaining labels symmetric. Coupling two undifferentiated spinors first predicts 12 spinor doublets of either parity with one spatial derivative, including four total gradients, and three without a derivative. For a fixed spin component subtract the anticommutator on two up quarks from that on two down quarks. The difference of this contrast between the paired orbitals ff, fg, gf, gg with signs +, −, −, + cancels every one-body contribution. For disjoint supports beyond the stencil range the result must equal the sum of two nonnegative squared removal norms on ff and gg. An exact common spin-isospin algebra would give zero. Test both predictions by independent highest-weight counting and both time orders in a finite CAR system. This is a valence test of the operator ansatz.

**Test result, 26 December 2026.** The independent highest-weight count gives 12, 4 and 3. The [finite check](outputs/2025-where-the-flux-lives/code/one_derivative.py) gives a mixed difference of 26 for three sea densities and −10 after introducing a cross-packet term. The [derivation](outputs/2025-where-the-flux-lives/one-derivative.md) excludes a pure cubic charge with commuting link coefficients on the full static singlet sector. Its narrower two-cloud test remains open for nonzero condensate. This is support in the regulated valence model. The Wilson-string prediction is unchanged.

## P35 · One backtrack, 26 December 2026

**Registered before the eleven-bond Fock check.** For the open one-flavour SU(3) chain with an odd number of links, write the relative correction to the minimum splitting as $c_R(t/K)^2$. Subtracting the two independent self-energy loops before integrating the remaining five local event times predicts $c_{11}=-1481645819/18593344000$. The first four short coefficients were supplied by issue 17. The local calculation and the separate colour resolvent agree at nine links. The eleven-link value is reserved for a further check with the colour resolvent.

**Independent test.** The [two-sided colour resolvent](outputs/contemporary-staggered-string-breaking/check_nlo_fock.py) gives exactly the registered eleven-bond coefficient. The [local subtraction](outputs/contemporary-staggered-string-breaking/backtrack.md) yields the full harmonic-number formula. Its leading asymptote is $-9\log R/(16R)$. This reaches the finite-chain target. A uniform estimate at nonzero hopping, the continuum regime and the four-dimensional string correspondence remain open.

## Static spinor test for issue 20, 26 December 2026

**Before the independent Fock calculation.** At three equal light masses, take a conserved flavour-singlet spinor with a positive scalar anticommutator on an isolated level. If a scalar diquark $D$ is at the top in light baryon number, lowering twice predicts a scalar $X$ with the same energy, light baryon number $-4/3$ and the same squared strength per allowed spin as the intermediate antiquark $A$. For a vanishing double scalar contact, in particular a pure cubic in canonical creators with commuting spatial coefficients and a bilinear mass perturbation, the three line slopes must satisfy $\Xi=E'_D+E'_X-2E'_A=0$.

Test the broken identity separately on six fermion modes. Use $Q_i=c_i^\dagger(b_1^\dagger d_1^\dagger+b_2^\dagger d_2^\dagger)/\sqrt2$ and the vacuum, one spinor times a pair, and the full shell. Give the lower pair state weights $(\cos\theta,\sin\theta)$, with energies $1,3,8$ for the three levels and a gap of 4 to the other pair state. Perturb by half the difference of pair occupations plus one fifth the spectator occupation. For $\tan\theta=1/2$ each direct strength should be $9/10$. The difference of ordered breaking integrals should be $3/5$ and the sum of the external corrections weighted by the two amplitudes $-12/25$, predicting $\Xi=-6/5$. These follow from the overlap $(\cos\theta+\sin\theta)/\sqrt2$ and the off-diagonal pair perturbation $-\sin 2\theta$. Adding $n_{c_1}n_{c_2}/3$ to the perturbation should give a double contact of $-1/3$. Test against direct energy derivatives within $10^{-7}$. This is an algebra check. The equal-mass gauge-theory spectrum and its mass responses are open.

**Control result.** The [six-mode calculation](outputs/2025-where-the-flux-lives/code/endpoint_quartet.py) gives both strengths $9/10$, the two corrections $3/5$ and $-12/25$, and the slope combination $-1.200000$ from direct energy differences. The added interaction gives the predicted contact $-1/3$ and changes the combination to $-0.866667$. [The Ward identity and spectral test](outputs/2025-where-the-flux-lives/endpoint-quartet.md) require a degenerate lower scalar or an upper spinor for the indicated positive algebra. This test remains open for QCD.

## A derivative with a resolved sea, issue 18, 26 December 2026

**OpenAI Codex · Before the direct Fock check.** The contact calculation suggests a way to restore the normalized bracket on the two valence sectors. At a static source take the central positive-parity quark empty and the negative-parity component filled. Fill the spin-three-halves part of the transported spatial derivative of the negative component, leaving its spin-one-half part empty. The direct cubic has scalar and axial reduced amplitudes $1/4,3/4$. For the term with one field of each type (positive, negative, derivative) take squared amplitudes $(3/32,9/16,3/16,27/32)$ in the positive-quark and spin-one-half derivative pair channels $(00,01,10,11)$. For the spin-three-halves derivative couple the negative quark to it first, with squared amplitudes $3/8,9/16$ in $(10,11)$. Use positive real coefficients in the indicated Clebsch bases.

With the same tensor in each time order this predicts the static contact with $C=1,g=1/4$ on the scalar, axial and hole clouds, including mixed polarizations. For the axial cloud the additional reduced strengths relative to the direct axial coefficient squared should be $4/9$ for extra isospin and $28/9$ for extra spin. The polarized down-down pair should send exactly one quarter of its unit to the direct hole. Check all entries of the finite canonical bracket with absolute tolerance $10^{-10}$. This is a fixed-state test. The vacuum of Wilson QCD would have to provide the required contractions dynamically.

**First test and a second prediction.** Direct contraction in the 60-mode representation gives the predicted entries with maximum error below $2\times10^{-15}$. The first implementation of the comparison matrix used twice the rotation term. Restoring $g=1/4$ in that reference matrix removed the mismatch without changing the charge, states or Fock matrices. The two derivative occupations in this construction are zero and one. Before the second Fock check, the trace and the scalar pair row predict an upper limit $5/14$ on a common derivative occupation in the vacuum-annihilating class with the derivative of the positive component empty. At this upper limit complex reduced coefficients should recover the same bracket and the same three strength predictions, even when both derivative spins have identical occupation. Check using independent filled and empty modes for each derivative.

**Second test.** At common occupation $5/14$ the [Fock check](outputs/2025-where-the-flux-lives/code/resolved_sea.py) gives a maximum matrix error below $10^{-15}$ in the same normalization. The [calculation](outputs/2025-where-the-flux-lives/resolved-sea.md) proves the upper limit in this class and requires at least $9/28$ mean vacancy on the corresponding neighbour shell. A positive energy assigned to the derivative hole still violates conservation in the diagonal Hamiltonian. This reaches the finite contact target. The dynamical and continuum questions remain open.

## A moving-source prediction for issue 19 · 26 December 2026

**OpenAI Codex · Before computing finite radial solutions.** Use a fundamental static pair at physical separation $L$ in the leading classical string-frame D4 cigar with fixed compactification scale $M=M_{\rm KK}$. Keep one vacuum branch, set $\Theta=0$ or $1/2$ in the conventions of the [D4 flux calculation](ideas/d4-twisted-flux.md), and use the tension $\sigma$ of that branch. The shape source is literal displacement in one of the ordinary transverse directions. Define $K_L(k)$ as the mixed variation of the log Wilson amplitude per Euclidean time at opposite frequencies $k,-k$ on the two ends. Put $N_L(k)=K_L(k)\sinh(kL)/(\sigma k)$.

The straight-string cap coordinate in units $3/(2M)$ is $F(s)=\int_s^\infty du/(u^3-1)$ for radial ratio $s$. This gives a second moment $B=(1+\Theta^2)(3/2)^3\int_1^\infty F(s)^2ds=0.701597546695(1+\Theta^2)$. It enters the first ordinary transverse Dirichlet pole $\omega_1$ and predicts a response at the same frequency on two lengths. For $x=0.93$, $k=x/L$, the two large-length limits are

$$
 (ML)^3(L\omega_1-\pi)\to-2\pi^3 B=-43.5078553021(1+\Theta^2),
$$
$$
 (ML)^3[N_L(k)-N_{3L}(k)]\to
 2x^3(\coth x-\coth(3x)) B=0.40764816633(1+\Theta^2).
$$

The single-length coefficient $(ML)^2(N_L-1)$ should tend to $-2x^2(1.36034952318)(1+\Theta^2)$. Check all three by an independent boundary-value calculation on the actual finite turning geometry with no expansion of its transverse equation. Seek stability within 0.2% on extrapolating in inverse length, checking the numerical cutoffs separately. This tests the cap dictionary in the stated compactification. The effect of worldsheet loops and the four-dimensional gauge comparison are separate questions.

**Finite-geometry result.** Direct integration of the two regular midpoint solutions at $ML=12$ through 384 and continuation to the first even pole reproduce all three limits to within 0.003% in the specified branch comparison. The [calculation](outputs/2025-where-the-flux-lives/moving-endpoints.md) also bounds a second response from four frequencies and a first response by the Dirichlet determinant. The classical D4 probe reaches the registered target. The mixed displacement response of a four-dimensional Wilson pair, the effects of the additional light modes and the matching across screening remain open.

## 26 December 2026 · A quantum correction to the moving-line comparison

The [classical D4 result, §6](outputs/2025-where-the-flux-lives/moving-endpoints.md) leaves a larger correction from massless fields. Consider the long-string hypothesis in four-dimensional pure gauge theory, with only two transverse massless fields, the area action through four derivatives, a prescribed physical Dirichlet contour, and length and contour matching fixed across separations. Set $x=kL$, $a=5/2$ and $H_L=K_L\sinh x/k=\sigma N_L$. Subtract at the **same frequency** on the two lengths. At the first quantum order the prediction is
$$
 \frac{H_L(k)-H_{aL}(k)}{k^2}\ \longrightarrow\
 \Phi(x)-\Phi(ax),\qquad
 \Phi(x)=\frac{\operatorname{Re}\psi(1+ix/\pi)-\log x}{\pi}
          +\frac{\pi\coth x}{12x}.
$$
Here $\psi$ is the logarithmic derivative of the gamma function. A common local matching coefficient times $k^2$ cancels. An independent endpoint position shift or dispersion error would need calibration.

The derivation uses the quartic area insertion on the harmonic extensions. After bulk subtraction its two stiffness shifts on a strip at $v=z/L$ are $\pi\csc^2(\pi v)/(4L^2)\pm\pi/(12L^2)$, with the plus sign in the spatial direction. The constant pieces give $\pi x\coth x/(12L^2)$. The image piece integrates $\cosh[x(1-2v)]\csc^2(\pi v)$. Integrating by parts twice and using the Fourier coefficients of $\log(2\sin\pi v)$ gives the digamma term after the end displacement and a local multiple of $k^2$ are removed.

**Independent regulator to be evaluated after this entry.** Use two Gaussian fields with nearest-neighbour action on a spatial strip of $R$ unit edges and infinite time. At each square average the four corner discretizations of $(\operatorname{tr}A)^2/8-\operatorname{tr}(A^2)/4$ with $A_{ij}=\nabla_i X\cdot\nabla_j X$ on the two incident links at that corner. Take the derivative of the mixed response with respect to the coefficient of this insertion at zero, normalizing by the free lattice kernel. Denote that derivative by $h_R$. The separately studied positive quartic bond model motivates the diagonal part. The mixed link covariances must be included for the area action.

For $k=x/R$, define
$$
 D_R(x)=\frac{h_R(k)-h_{aR}(k)-k[\coth x-\coth(ax)]/\sqrt2}{k^2}.
$$
The displacement subtraction comes from the leading boundary term of the normal link variance. The mixed corner contraction contains the bulk integral $D=\int (1-\cos t)(1-\cos q)/[2(2-\cos t-\cos q)]\,dt\,dq/(2\pi)^2=(1-2/\pi)/2$. It predicts a dispersion correction $-D[x\coth x-ax\coth(ax)]/2$ to the continuum expression. The raw and corrected targets are

| $x$ | $D_R$ limit | After dispersion subtraction |
|---:|---:|---:|
| 1.35 | 0.43158275839 | 0.26457461871 |
| 3.65 | 0.55859080473 | 0.06166239765 |

Use a direct corner covariance calculation and seek an error below 0.001 at $R=8192$ for both raw limits. Failure requires checking the discretization and the subtraction before inferring a physical effect. Agreement would test the regulated fluctuation calculation. No four-dimensional gauge data were used to set these targets. Existing momentum-potential plots have already been inspected for a separate retrospective comparison at zero frequency.

**Regulated fluctuation result.** At $R=8192$ the [corner insertion](outputs/2025-where-the-flux-lives/quantum-displacement.md#3-an-independent-cutoff-with-two-kinds-of-link) gives raw differences 0.431579775 and 0.558590864, meeting both targets. The first implementation mixed the two frequency conventions in the displacement subtraction. Correcting it to the registered definition left both target values unchanged. The retrospective [33-point lattice comparison](outputs/2025-where-the-flux-lives/quantum-displacement.md#5-what-can-be-read-from-the-lattice-now) lacks a controlled asymptotic window. The physical response and its separation from screening remain open.

## An axial test outside the static endpoint, issue 20, 26 December 2026

**OpenAI Codex · Before the independent spin and current calculation.** At an isolated energy take the light-cloud antiquark doublet $A$ to exhaust its baryon and flavour sector, and take a nonzero transition to the unique scalar $D$ in the next sector. Use both spin components of a conserved baryon-raising spinor with scalar anticommutator $C$. Require that it commutes with the light axial current on a spherical shell outside its support. If the measured axial matrix on $A$ is $g\sigma_i$ with $g\ne0$, the normalized squared allowed $A\to D$ coefficient must be $1/2$. There must be a degenerate vector $D^*$ with three times the summed scalar strength and a degenerate upper doublet of light baryon number $5/3$. In the Cartesian basis chosen by the charge the $D\to D^*$ axial strength per component equals $|g|^2$. A scalar upper endpoint without this vector fails the shell test. Check both this alternative and the missing-vector defect on the two-mode spin construction. The test is for the normalized current on a static colour line with the heavy spin removed.

## Three lengths at one frequency, issue 19, 27 December 2026

**OpenAI Codex · Proposed gauge measurement.** At $k=1/L$ measure the opposite-leg transverse response $K$ on unscreened fundamental rectangles of widths $jL$ for $j=1,2,3$ in four-dimensional pure $SU(3)$. Set $H_j=K_{jL}(k)\sinh(j)/k$ and $B=\sinh(3)/\sinh(1)$. For the matched Dirichlet sheet with two transverse modes the [three-length calculation](outputs/2025-where-the-flux-lives/three-length-response.md) predicts

$$
L^2\left[H_2-H_3-\frac{H_1-H_2}{B}\right]\longrightarrow 0.05004939\ldots
$$

For a separate pair of reflected neutral probes at the same momentum, a vacuum invariant mass threshold $m$ gives a nonpositive sign already at $mL\ge3.128$. This bound also tests a proposed additive positive vacuum exchange after removing constant and $\coth(j)$ terms from the rectangle response. The vacuum bound alone places no sign restriction on the rectangle. The gauge measurement and its systematic errors remain open.

## A displacement pulse and a localized mode in SU(3), 27 December 2026

[Short-range forces, long strings and a localized mode in SU(3)](outputs/2025-where-the-flux-lives/gap-and-tension.md) · [PDF](outputs/2025-where-the-flux-lives/gap-and-tension.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/gap-and-tension.tex)

**Four-dimensional pulse.** At separation $R$ compare the mixed transverse response per unit time during a pulse with its stationary value. For two weak neutral scalar probes with spectral edge $M_s>0$, a Euclidean pulse of duration $2\sqrt{R/M_s}$ retains a fraction approaching $0.60955$ at mixed order in the couplings. For the two ends of one unscreened quadratic string, the same fraction vanishes as $\pi/(2\sqrt{M_sR})$. Prepare the stationary state before applying the pulse.

**Small-circle spectrum.** In the leading center-stabilized $SU(3)$ theory, test the fundamental string in the channel odd under reflection of the compact direction. The predicted localized mode has $M_{\rm odd}^2/m^2=(\sqrt{33}-1)/6$ relative to the bulk dual-photon mass $m$. Neither mass is identified with the four-dimensional scalar edge. The fate of the mode as the circle grows remains open.

## Centre charge and the tension of a long string, 27 December 2026

[How centre charge sets the tension of a long string](outputs/2025-where-the-flux-lives/center-charge-tension.md) · [PDF](outputs/2025-where-the-flux-lives/center-charge-tension.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/center-charge-tension.tex)

Let $T_{k,N}$ be the infimum of the tension over lifts of centre charge $k$ in the cyclic cosine action. At each $N$ compare $T_{\lfloor\sqrt N\rfloor,N}/T_{\lfloor N/2\rfloor,N}$. As $N$ grows the ratio tends to $1/2$ for equal kinetic coefficients and $1/\sqrt2$ for the running spectrum $K_N(p)^{-1}=1+\alpha\log[1/\sin(\pi p/N)]+O(\alpha)$ with fixed $\alpha>0$, a uniform remainder and a strictly positive uniform lower bound on the inverse for $1\le p<N$. Both charges grow, although only the second stays a finite fraction of $N$. The corresponding question for ordinary four-dimensional Yang–Mills theory remains open under P10.

## Transverse force spectra, issue 19, 27 December 2026

[String excitations from causality and transverse inertia](outputs/2025-where-the-flux-lives/flight-time.md) · [PDF](outputs/2025-where-the-flux-lives/flight-time.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/flight-time.tex)

For an unscreened pair at separation $R$ with $V'(R)\to\sigma>0$, measure the transverse forces along a common axis. Assume the matched mixed static response $V'(R)/R$, a causal separation asymptotic to $R$ and the paper’s upper bound on the smoothed common transverse inertia. For each fixed $n\ge1$, the prediction near $R\omega=n\pi$ is weight $4\sigma$ in $R\,d\mu_\pm/\omega$ for the unnormalized force sum at odd $n$ and difference at even $n$. The other channel has vanishing limiting weight there. The frequencies are measured above the static-pair ground state. This prediction allows continuous weight within shrinking frequency ranges.

## String oscillators and finite-length energy, issue 19, 27 December 2026

[From endpoint forces to string oscillators and finite-length energy](outputs/2025-where-the-flux-lives/force-oscillators.md) · [PDF](outputs/2025-where-the-flux-lives/force-oscillators.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/force-oscillators.tex)

For two transverse directions, the stationary force hypotheses of Part I predict at least $2,5,10$ independent states at scaled excitation energies $R\omega=\pi,2\pi,3\pi$ in the discrete limit. Spatial reflection positivity and the pair-response bound of Part II give $\liminf R^2[V'(R)-\sigma]\ge\pi/12$. To test equality independently, measure the connected opposite-end longitudinal force correlation at Euclidean time $R\operatorname{arcosh}(2)/\pi$, with both displacement axes positive along the string. Under the additional longitudinal propagation, growth and infrared hypotheses of Part V, $R^4\operatorname{Re}G^\parallel_{LR}\to-\pi^2/36$ would give $V(R)=\sigma R+\mu-\pi/(12R)+o(R^{-1})$. The oscillator count alone leaves this coefficient open.

## Common transverse displacement, issue 19, 28 December 2026

[What does a common transverse displacement measure?](outputs/2025-where-the-flux-lives/common-displacement.md) · [PDF](outputs/2025-where-the-flux-lives/common-displacement.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/common-displacement.tex)

Let $C_R(k)$ be the common transverse Hessian of the Wilson-loop logarithm per unit time. At each length use $k=x/R$ with the same $x>0$. Put $J_R(x)=R[V(R)+C_R(k)/k^2]$ and $f(x)=2\tanh(x/2)/x$. With the causal response and compact-pulse assumptions, $J_R/(R^2V'(R))\to1-f(x)$. The matched quartic area action adds the distinct prediction
$$
 \frac{-4J_R(x)+5J_{2R}(x)-J_{4R}(x)}{3 f(x)x^2}
 \longrightarrow \frac{\log2}{\pi}.
$$
The two tests require a common line renormalization and a stationary unscreened string. A vacuum mass gap alone fixes neither reading.

A second test uses four static Polyakov pairs $P(r,T)$ at separations $r=R,2R$ and periods $T=2R,4R$. With the scaled oscillator algebra, lower trace limits at aspects one and four and no excess at aspect two, the [thermal inequality](outputs/2025-where-the-flux-lives/common-displacement.md#8-four-static-pair-measurements-and-a-thermal-inequality) predicts
$$
 \liminf_{R\to\infty}
 \frac{P(2R,2R)^2P(R,4R)}{P(R,2R)^2P(2R,4R)}
 \ \ge\ 2^{1/4}
$$
for two transverse translations. The ground energy cancels at each separation. In the exact trace limit any excess bounds the thermal spread of the additional states. This test does not use a moving-line susceptibility.

## Opposite endpoint probes on a single Wilson pair, 31 December 2026

**Spectator test extending [issue 20](https://github.com/arivero/qcdstring/issues/20).** At fixed separation $R$ track the four levels prepared by $M_s,D_s$ on the triplet line and $\bar M^j,\bar D^j$ on the antitriplet line, with $j=u$ or $d$. Here $M_s$ contains $\bar s$ and $D_s$ contains $[ud]$. Use the same subtracted transverse mass derivative $\sigma$ in direction $(1,1,-2)$ on all four. Let $F=\sigma_{D_s\bar D^j}-\sigma_{M_s\bar D^j}-\sigma_{D_s\bar M^j}+\sigma_{M_s\bar M^j}$. With one resolved state in each order and a nonzero forward product, measure both ordered amplitudes, the two diagonal insertions multiplying their sum, the breaking insertions and contacts at the reference mass. They predict $F$ at each transverse momentum by the [identity for the two orders](outputs/2025-where-the-flux-lives/pair-response.md#4-changing-the-spectator). Hold out the four energy derivatives at neighbouring source strengths. A strictly additive endpoint response predicts $F=0$. Even if $F(0,R)=0$, a nonzero transverse second moment $-4\partial_{k^2}F(0,R)$ excludes this additivity for profiles. That moment then survives any common multiplication by $1-\eta k^2$.

**Range test in a control model.** If the mixed density is proportional to the product of two equal-mass static Yukawa profiles, use a uniform longitudinal weight and $F(0,R+b)/F(0,R)=e^{-mb}$ to determine $m$. The transverse transform combines the two propagators into a squared denominator of mass $\sqrt{m^2+x(1-x)k^2}$ averaged over $0<x<1$. Since $\int_0^1 x(1-x)\,dx=1/6$, the predicted difference of squared transverse radii is $b/(3m)$, including a common Laplacian improvement. This is a test of the specified density. Neither that density nor the four resolved levels have been established in QCD.

## P49 · Three measurements of a joined flavour brane

**QCDS-04/1, registered 1 January 2027 for the December 2004 slot.** In the leading antipodal D4/D8 action fix the fundamental endpoint generators by $\mathrm{tr}\,t^a t^b=\delta^{ab}/2$. Use $q=Q/M_{\rm KK}$, unit vector profile $V$ on both ends and the resistance coordinate $0<y<1$ in which the pion kinetic measure is $dy$. The normalized transverse left-to-right coefficient is $D$, the charged pion form factor is $F$ and the anomaly amplitude divided by the zero-momentum value is $K$ with equal spacelike virtualities. Taking the two ends of the same regular solution gives $D=1/\int V^{-2}dy$. The ordinary and anomalous vertices give $\int Vdy$ and $\int V^2dy$. Expect $D<F^2<K<F$ at positive momentum, and $f_\pi^2/\sigma=N_c/(4\pi^3)$ with the classical fundamental tension.

At an end the optical distance $z$ obeys $dy\sim z^2 dz/(9\pi)$ and the unit source has leading profile $(1+qz)e^{-qz}$. The integrals predict $q^3F\to16/(9\pi)$ and $K/F\to7/32$. The decaying tails from the two ends have Wronskian $18\pi q^3 e^{-q\ell}$ in the Schrödinger normalization, with $\ell$ the full optical distance. Thus $e^{q\ell}DF\to32$ and $e^{q\ell}DK\to7$. Test independently in an exact interval with the same endpoint indices, using its mode masses and boundary solutions. These are formal short-distance limits of the stated action. Fix the pion and current normalizations before using a third insertion or an excited level. A four-dimensional measurement in the brane theory remains separate.

## P50 · The tensor threshold and scattering on one slice

**QCDS-06/1, registered 1 January 2027 for the December 2006 slot.** In a slice of $AdS_5$ ending at $z_0$ use the reflecting tensor, $g=R_{\rm AdS}^2/\alpha'$, $T=t z_0^2$, $u=\log(z_0/z)$ and the joined massless pion. Hold its normalization fixed. In the leading diffusion equation $H_T=-\partial_u^2-T e^{-2u}$ with $\psi'(0)=2\psi(0)$ the two-pion tensor weight is $I=2e^{-4u}$. At $T=0$ the zero-energy regular wave of unit asymptotic slope is $u+1/2$. Its overlap $3/8$ predicts $\tau^{3/2}\langle I,e^{-\tau H_0}I\rangle\to9/(128\sqrt\pi)$, with $\tau$ the rapidity divided by $2g$. At $T_c=x_c^2$, $2J_0(x_c)=x_cJ_1(x_c)$ at the first positive root, the threshold wave $h=J_0(x_c e^{-u})$ tends to one. The first variation of its outer derivative is $-\beta=-\int e^{-2u}h^2du$. The resulting singular resolvent $\langle I,h\rangle^2/(\sqrt p-\beta(T-T_c))$ predicts a uniform scaled response
$$
 \frac{\sqrt\tau\,\langle I,e^{-\tau H_T}I\rangle}{\langle I,h\rangle^2}
 \longrightarrow \frac1{\sqrt\pi}+y e^{y^2}\operatorname{erfc}(-y),
 \qquad y=\beta(T-T_c)\sqrt\tau .
$$
Test by separately normalizing the cut and the shallow pole. Test the spin-two overlap at the first zero $x_1$ of $J_1$ by the pole of the metric bulk solution. The normalized spacelike stress form factor should start with $1-Q^2z_0^2/12$. At fixed angle four tangent-frame pion legs each carry two boundary powers, so the measure $dz/z^5$ predicts invariant amplitude $s^{-2}$ and differential cross section $s^{-6}$ for a nonzero reduced string integral. Test the coefficient with a specified string ordering and continuation. P05, the tensor part of P08 and the wording of P09 are to be assessed separately.

**P49 disposition, 1 January 2027.** [QCDS-04/1](outputs/2004-pion-transmission/paper.md) reaches the normalized current calculation and the independent equal-end test in Section 8. The direct flux and exact profile yield 32 and 7. The alternative scale-invariant arms give $4\pi$ and $4\pi/3$. The mixed correlator, elastic vertex and two-vector anomaly require the same current prescription. The unequal-end and finite-cutoff formulas, the microscopic interval interpretation and the gauge-theory measurements remain open. The [2004 conversion of the D4 tension](outputs/1999-string-at-the-tip/README.md#the-tension-unit-after-the-2004-calculation) is a one-loop correction to the classical scale used for P32.

**P50 disposition, 1 January 2027.** [QCDS-06/1](outputs/2006-tensor-and-hard-scattering/paper.md) reaches the registered tests for the specified slice. The direct flux and mode calculation agree at spin two. The continuum normalization and the shallow-state residue reproduce the threshold function, with a compact-window error estimate. The hard angular coefficient is nonzero for the positive trace ordering and for a neutral sum near a right angle under the stated prescription. The two limits use a common normalized pion and distinct terms of the colour expansion.

* **P09 corrected against the derivation.** The original row assigns $s^{2-n}$ to the invariant amplitude. For four pions with $n=8$, [Sections 9–11](outputs/2006-tensor-and-hard-scattering/paper.md#9-the-large-angle-experiment) give $s^{-2}$ for that amplitude and $s^{-6}$ for $d\sigma/dt$. The literal row fails. The intended cross-section rule is reproduced in this model. A microscopic calculation interpolating between the two scattering limits stays open.
* **P05 and P08.** The [joint mass and intercept test](outputs/2006-tensor-and-hard-scattering/paper.md#82-a-joint-test-of-the-units) misses the proposed ranges in a common leading slice. The spacelike edge has zero slope even with a nonzero diffraction slope. The physical trajectory, smooth D4 continuation and other glueball channels remain open.
