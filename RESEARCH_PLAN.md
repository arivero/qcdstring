# Research plan

Started 6 November 1974. Horizon: five years, with a hard review each
January. The aim is to establish, with the tools and data of the 1970s,
that the dual string is the confining flux tube of a non-Abelian gauge
theory, and to extract from it quantitative hadron physics. The memory of
the next fifty years is used to choose which calculations to do and in
which order; every remembered result is rederived before it is used.

## Present-day Wilson and string goal

Construct a gauge-invariant correlator that tests a scalar–fermion partner relation on a colour string and determines which part survives toward Wilson gauge theory or QCD. Use the established vortex, fivebrane and spin-structure calculations. Search the YM release first on each visit, commit and verify each partial result, then rotate. The BPS shape mode has a normalized massive fermion partner and a predicted soft splitting. The static meson/baryon correlator now specifies the required baryon-changing charge, normalized residue and independent scalar response. The separate component calculation reproduces P33. The next physical input is a conserved or explicitly broken baryon-changing transition with a normalized residue on a Wilson line. [QCD endpoint test](outputs/2025-where-the-flux-lives/endpoint-partner-test.md) [Massive partner and registered slope test](outputs/1995-electric-string-corollary/massive-superpartner.md)

## Next research session after 12 December 2026

Continue the present-day calculations. The [measurement archive](numerics/twisted_su4/README.md) contains the observations, holdout protocol, controls and reproducible analysis. No simulation is left running.

1. **Restore topological sampling first.** On $L/a=8,10$ test replica exchange with a local weakened seam and the intact twisted action as the measurement replica. Verify detailed balance, sector round trips, agreement of hot and cold starts and stability under long startup cuts. The extra fine streams with tripled stride still sampled different charge distributions.
2. **Resolve the long-time limit of P43.** At $T/L\ge10$ repeat both gaps, the signed first moment and both curvatures with the same charge calibration and covariance analysis. Test the four-sector thermal subtraction against fits with additional levels. Establish plateaux and matched spatial scales before using a continuum sign. The [current result](ideas/su4-measurement.md) leaves that sign open.
3. **Test [P48](PREDICTIONS.md#p48--a-two-angle-test-of-the-carrier-of-odd-electric-flux) independently.** Simulate calibrated imaginary angles $\eta=1/2,1$ on the same line of constant physics. Track the oriented phase and the charge-two gap on the same branches. The reweighted coarse sign changes with time extent. A fresh comparison can discriminate the two proposed mechanisms.
4. **Return to the [compensated colour transition](ideas/locked-fractional-transition.md).** Construct the magnetic defect in a microscopic theory, determine allowed electric and magnetic tensions and test which lift dominates. Establish separately whether any amplitude survives matching to pure gauge dynamics. The effective surface construction alone leaves the absolute rate undetermined.

## Current research choices

Proposed on 12 December 2026. All four investigations below have produced calculations. The separate pure gauge measurement has reached finite cutoffs. The [possible calendar](OUTPUTS_PLAN.md#possible-calendar-after-2000) and [duality strategy](LONG_MARCH.md#a-common-test-for-the-next-duality-calculations) explain the historical sequence. The following order is a recommendation for the next visits, subject to what the calculations show.

### The geometric gluon and the boundary strain

1. **Contemporary calculation · [issue 8](https://github.com/arivero/qcdstring/issues/8).** Extend [ConnesKK 113](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/113_reflected_photon_and_winding.md) to the colour generators with the same zero-link wall action. Derive the spin-connection vertex. With $\mathrm{tr}_3(T_A T_B)=\delta_{AB}/2$ the mean squared Killing lengths per generator and for the photon are $R^2/6$ and $4R^2/9$. Their ratio suggests $3/8$ for the coupling-stripped mixed fermion cut between the harmonic and squared-frequency-eight modes. With $e^2/g_3^2=3/8$ the candidate colour-summed radiative ratio is 8. Register the normalization and precision before explicit mode sums. An independent Pauli term would test sensitivity to the action. Match the nonlocal contribution to a static singlet force using [the dispersive method of QCDS-25/S1](outputs/2025-where-the-flux-lives/paper.md#103-a-separated-source-signal-from-the-strange-quark-loop), including the external Casimir and contact subtraction. The partonic ratio alone does not determine the force.
2. **2002 main paper · [issue 9](https://github.com/arivero/qcdstring/issues/9).** The local residues are known. The unknown is whether a single regular outer source reaches both mass groups and couples by the assumed insertion at both charges. Start with the finite-radius boundary problem in the 2000 fivebrane solution. Derive the pullback and its dual before testing the double ratio. A charge-dependent transfer would make the first correction itself the target. No new lattice ensemble is needed for either first calculation.

**First decision for issue 8.** Isolate the fermion contribution with one harmonic and one excited leg. In a convention with the coupling removed from $\rho^A_{08}$, the candidate subtracted potential at separation $r>0$ is
$$
 \delta V_{08}(r)=-\frac{C_F g_3^4}{4\pi r}
 \int_{M_8^2}^{\infty}\frac{ds}{s}\,\rho^A_{08}(s)e^{-\sqrt{s}r}.
$$
Determine whether the non-Abelian vertex gives this term after fixing the low Coulomb coefficient. Test the threshold coefficient and its radial dependence separately. Even a successful comparison would be a short-distance result requiring a perturbative interval below the confinement length.

**Result of issue 8.** [P44](ideas/geometric-gluon.md) derives the mixed term, including its response to a second connection. The next comparison would match the ultraviolet source and any independent dipole coupling in a specified gauge theory. The calculation does not determine confinement at large distance.

**First decision for issue 9.** The [contemporary tensor calculation](ideas/wrapped-fivebrane-spectrum.md#matching-the-bulk-polarization) puts the degree-two tensor edge at $3/b$, above both $\sqrt2/b$ and $\sqrt6/b$ in the unmodified throat. This suggests trying the regular boundary problem now. A gap alone does not ensure a nonzero value at the cap. Derive the even radial equations and test whether a common set of boundary data has a nonzero projection at both frequencies. Reproduce the needed spectral estimate within the historical calculation if used there.

**Result of issue 9.** [QCDS-02/1](outputs/2002-boundary-strain/paper.md) derives a finite boundary measurement, including a signed preparation suppressing one peak. The next main slot is 2004. Use the joined-brane current as a second way to fix a detector, checking the normalization of the pion pole. For the later fermion calculation, compare the charge-dependent shifts of both fast groups before extrapolating the disk ratio.

### Establish the allowed sectors before estimating rates

3. **Tensor-dressed transitions · [issue 10](https://github.com/arivero/qcdstring/issues/10).** Audit the two integral conditions of [ConnesKK 90](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/90_a_tensor_completion_without_light_mirrors.md) and [108](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/108_hopf_global_flux_and_anomaly_domain.md) on the specified spin torus with zero external vortex class. The proposed restriction $Q_c\in(128/3)\mathbb Z$ concerns complete source-free histories. For the literal $Q_c=1/3$ example, construct the compensating sources for the candidate obstructions $(-13,58)$ and calculate the phase and allowed centre translation. Try a neutral pair or a cylinder with boundary flux if the isolated insertion fails. A rate requires an admissible configuration and its weight. The matter-coupled $U(3)$ model needs a separate matching to a centre-flux observable.
4. **Vacuum angle · [issue 11](https://github.com/arivero/qcdstring/issues/11).** Project the D4/M5 description onto the same twisted electric sectors as [P43](ideas/twisted-flux-response.md) before differentiating the gaps. If the [ordinary tension law](https://arxiv.org/pdf/1506.03826#page=12) carries over, $D_1 D_1^{(4)}/(D_1'')^2=9/2$ at zero angle. Derive the actual branch response and its large-colour scaling. [Issue 7](https://github.com/arivero/qcdstring/issues/7) independently tests both gaps and the curvature in the same pure $SU(4)$ box. Neither ordinary tension data nor internal angular twists supply that measurement.

**Result of issue 10.** [The compensated transfer](ideas/locked-fractional-transition.md) specifies disjoint electric and magnetic surfaces which pass the anomaly and zero-mode tests. The parallel split weak bundle gives a massive, matter-neutral amplitude at literal colour charge $1/3$. The next input is the spectrum and action of the magnetic source in a microscopic realization, including any charges outside the two-period description. The five-candidate cost comparison can then determine which lift is favoured if the additive approximation holds.

**Result of issue 7.** [The Wilson simulations](ideas/su4-measurement.md) give the two winding gaps, both curvatures and the signed first derivative in the same primitive magnetic twist. The strongest lead is $L(D_2-2V_1)=0.666(84)$ at $L/a=6,T/L=10$. It would vanish in the ground state if the only odd jumps were $\pm1$ in units of quarter charge. The continuum P43 sign remains open. Prioritize a charge-transport test with replica exchange across a local weakening of the action. Keep the target twist intact, monitor round trips, then measure the oriented contrast at $L/a=8,10$ with $T/L\ge10$. Check long-time fits against the transfer trace, including thermally occupied sectors. Repeating the fine box with increased stride alone left large differences in sector occupation.

### From the topological response to a localized state

The second part of [issue 11](https://github.com/arivero/qcdstring/issues/11) asks whether a bulk phase binds to a string. First derive the connected two-density correlator on a tube of length $L$ with the vacuum contribution removed. In a common theory with a canonically normalized bulk field shifting the angle by $a_m/F_m$, local quadratic matching would give $\int d^2x_\perp U_k=D_k''/(L F_m^2)$ with the angle held fixed. [ConnesKK 110](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/110_quark_sources_and_the_magnetic_period.md) distinguishes this response from relaxation of dynamical phases. Its magnetic normalization requires matching to the same matter content. Use momentum and transverse-volume dependence to separate continuum weight from a localized pole. Compare its mass, parity and antisymmetric two-phonon residue with [P04](ideas/013-a-pseudoscalar-on-the-worldsheet.md) before proposing a common origin.

## Guiding principles

1. **Rederive before you cite.** A `[MEMORY]` tag on a result means it is
   a conjecture here. Promote it to `[1974]` only with a derivation or a
   check against present data.
2. **Long strings first.** Everything robust about the hadronic string
   is a statement about a string whose length is large compared with
   1/sqrt(sigma). Start there. Short-string questions (the tachyon, the
   exact meson spectrum) come later and need the warped coordinate.
3. **Compute.** A Monte Carlo of a lattice gauge theory is a 1975 project
   on a 1975 machine. Do it before anyone else thinks it is worth doing.
4. **Phenomenology is the anchor.** Regge slopes, the Pomeron intercept,
   total cross-sections, charmonium (from next week), and the hadron level
   density are the data. Every theoretical step must point at one of them.
5. **Keep the ledger.** `PREDICTIONS.md` is written before the results
   arrive and is never edited after.
6. **Remembered numbers are never evidence.** Adopted from the second
   line. A `[MEMORY]` number may rank calculations and may be registered
   as a prediction. It never enters a calculation as an input, and a
   ledger entry counts as supported only when reproduced inside the
   programme.

## Explanatory targets

Adopted 8 November 1974 from the second line (`second_line/astra-6.0/SUCCESS_CRITERIA.md`,
which also states what counts as a prediction and what counts only as
accommodation for each one).

| Target | Ideas | First meaningful success |
|---|---|---|
| Confinement and the long string | 001, 004, 009, 012 | Luscher term and tension from one microscopic description |
| Hard scattering with Regge behaviour | 007 | Both limits from the same background |
| The spin-two object | 006, 010, 021 | Its operator, mass gap, residues and companions, with factorization intact |
| Supersymmetry | 022 | Which charges exist, why, and how they are broken |
| An exceptionally heavy top | 024 | One unsuppressed up-type Yukawa, protected suppression of the rest |
| A limit on generations | 025 | A finite bound that survives the limit removing gravity |
| A QCD-Fermi scale relation | 026 | A ratio with its residual parameter dependence stated |

The last three come from the user's brief to the second line and enter
this plan as qualitative targets: no measured top mass, generation count
or coupling is used as an input. A candidate must face all seven with
the same data; seven unrelated models do not answer the question.

## Phase 0: November 1974 to January 1975. Ledger and data.

* Write `THESIS.md`, register the first predictions.
* Tabulate the 1974 Review of Particle Properties: masses, spins, widths
  for the leading meson and baryon trajectories (`data/`).
* Fit the Chew-Frautschi plots. Extract alpha' per trajectory, test
  universality, compute sigma and the string's Hagedorn temperature
  (`numerics/regge_fit.py`). **Deliverable:** one table, one figure.
* Charmonium (from 11 November): fit the levels with V(r) = -(4/3)
  alpha_s / r + sigma r using the Regge sigma. `[MEMORY]` This is the
  Cornell potential of 1975; sigma comes out near 0.18 GeV^2, i.e. the
  Regge value. **Deliverable:** a short note, before Cornell's.
* Secure computer time (Cornell via Wilson, or BNL, or CERN).
* Letters: see `people/correspondents.md`.

## Phase 1: 1975. The long string in four dimensions.

Analytic work, pencil and paper.

* **Casimir energy of a finite string.** Extend Brink-Nielsen (1973) to a
  string of length R with fixed ends: E_0 = sigma R - pi (d-2)/(24 R).
  Then show the coefficient is fixed by the Nambu-Goto leading term and
  is independent of everything else in the effective action (the
  argument that becomes Luscher 1981). `ideas/001`.
* **Full fixed-end spectrum.** Light-cone quantisation of the open
  string with Dirichlet ends (Goddard-Goldstone-Rebbi-Thorn 1973 methods)
  gives E_n(R) = sqrt(sigma^2 R^2 + 2 pi sigma (n - (d-2)/24)) (the
  Arvis formula of 1983). Note where d = 26 enters and argue that in an
  effective theory the formula holds to a definite order in 1/R.
  `ideas/001`, `ideas/012`.
* **Non-critical quantisation.** Reproduce Polyakov's 1981 path integral
  with the conformal factor as a Liouville field; identify the Liouville
  direction as a candidate for the size coordinate of Phase 4. `ideas/002`.
* **Strong-coupling expansion.** Push Wilson's expansion for sigma(beta)
  in Z2, U(1), SU(2) to several orders. Predict a roughening singularity
  where the Wilson surface stops being flat and the transverse string
  modes become massless; argue that the Luscher term appears only beyond
  it. `ideas/004`.
* **Hagedorn temperature.** T_H = sqrt(3 sigma / (2 pi)) ~ 0.29 GeV in
  d = 4 from alpha', against Hagedorn's 0.16 GeV from the resonance
  spectrum. Understand the discrepancy (quarks, string breaking, and the
  distinction between the pure-glue deconfinement temperature and the
  physical crossover). `ideas/009`.

## Phase 2: 1975-1976. Monte Carlo.

* Z2 in 3d (self-dual to the Ising model; a clean check), then U(1) in 4d
  (expect a confining phase at strong coupling and a Coulomb phase at
  weak coupling, with a transition near beta ~ 1), then SU(2) in 4d
  (expect no transition, and asymptotic scaling of sigma with the
  two-loop beta function at beta ~ 2.2-2.4). `[MEMORY]` Creutz 1979-80.
* Observables: Wilson loops, Creutz ratios chi(R,T), the string tension,
  the heavy-quark potential V(R).
* Stretch goal: the 1/R term in V(R). `[MEMORY]` This needs R > 0.5 fm
  and a variance-reduction trick (Luscher-Weisz 2001 multilevel); a
  1976 machine will see the area law clearly and the Luscher term
  marginally. Design the measurement so that the sign and rough size of
  the 1/R coefficient are testable. `ideas/001`, `ideas/004`.
* `numerics/z2_lattice.py` is the prototype written in the language of
  2026 for convenience; the 1975 version is Fortran.

## Phase 3: 1975-1977. Regge and Pomeron phenomenology.

* Total cross-sections from the ISR (rising since 1973) and Serpukhov:
  fit sigma_tot = X s^epsilon + Y s^-eta. `[MEMORY]` epsilon ~ 0.08.
  Interpret the Pomeron as the closed string's leading trajectory with
  its intercept pulled down from 2 by curvature. `ideas/006`.
* The Pomeron slope, alpha'_P ~ 0.25 GeV^-2, is smaller than half the
  rho slope. A flat closed string would give exactly half. Treat the
  ratio as a measurement of the background geometry. `ideas/006`.
* Meson and baryon trajectories: same slope, intercepts offset. Quark-
  diquark string. Test the Miyazawa supersymmetry on the 1974 tables.
  `ideas/016`.
* Quark masses at the string ends: the trajectory of a string with
  massive endpoints bends at low J; fit the strange and charmed mesons.
  `[MEMORY]` Sonnenschein and collaborators 2014. `ideas/008`.

## Phase 4: 1976-1978. The warped size coordinate.

This is the phase on which the whole program turns.

* Rederive the fixed-angle power laws: a string in a five-dimensional
  space with metric (r/L)^2 dx^2 + (L/r)^2 dr^2 and an infrared wall,
  amplitudes computed as the flat-space exponential convolved with
  wavefunctions in r. Target: the Brodsky-Farrar exponent. `ideas/007`.
* Rederive the Pomeron intercept shift: the leading closed-string
  trajectory in the warped space is a diffusion problem in r with
  alpha(0) = 2 - 2/sqrt(lambda). `ideas/006`.
* Identify r with the renormalisation scale. In the language available
  now: Wilson's renormalisation group with the scale promoted to a
  coordinate; Polyakov's Liouville field. Discuss with Wilson. `ideas/002`,
  `ideas/007`.
* Connect to 't Hooft's expansion: the string coupling is 1/N, and the
  curvature radius in string units grows like (g^2 N)^(1/4). Formulate
  the strong-coupling, large-N limit as the one where the string is
  weakly curved and the flat-space dual model is a good first
  approximation. `ideas/003`.

## Phase 5: 1977-1980. Quarks, chiral symmetry, glueballs, temperature.

* Quarks as string endpoints with mass and spin (Bardeen-Bars-Hanson-
  Peccei 1976). Spin-orbit forces from the string. `ideas/008`.
* Glueballs as closed strings; masses in units of sqrt(sigma) from the
  lattice. `ideas/010`.
* Finite temperature: the string's Hagedorn temperature versus the
  deconfinement temperature; prediction that T_c < T_H in pure gauge
  theory. `ideas/009`.
* Chiral symmetry as a property of the surfaces on which the endpoints
  live. This is the most speculative item and may have to wait.
  `ideas/008`.
* Two-dimensional QCD ('t Hooft 1974) as the exactly solvable string:
  the meson equation is a string with massive ends in d = 2. `ideas/015`.

## Phase 6: 1980 onward. The long march.

The superstring theories and M-theory, as they arrive in the memory's
chronology, are absorbed as descriptions of confining vacua. The
document is `LONG_MARCH.md`; the ideas are 017 to 022. The hadronic
order of business is the dual superconductor, then branes as the
surfaces for the string ends, then the membrane string, then the
geometric transition, then type 0 and planar equivalence as the bridges
to QCD with light quarks.

The working deadline for a controlled four-dimensional example from a
critical superstring or M theory is the 1998 paper. A successful example
identifies the sources and conserved flux, obtains a positive tension,
derives the two translations and accounts for the other light fields.
With the tension and microscopic inputs fixed, predict an independent
polarized finite-length gap in a regime shared by the descriptions or
justified by protection. Record any incompatible scale requirements and
the range of the construction they exclude. Extension to pure Yang–Mills
requires decoupling the extra bulk states. [Long march, target for 1998](LONG_MARCH.md#target-for-the-1998-paper)

The extra 1991 study supplies a worked example of pole matching in an
ordinary magnetic vortex. The [1992 article](outputs/1992-scalar-doublet/paper.md) distinguishes unit magnetic probes from screened electric probes and predicts how a neutral field divides a localized trace pole.
In 1994 test confinement in the weakly deformed monopole
vacuum. In 1996 compare charge sectors, leading small-deformation tension
ratios and the type IIA lift. In 1998 attempt the membrane ending on the
fivebrane, including the angular mode and the fermions required by
supersymmetry. Each step uses the physics available in its own year.
The Abelian pole parameters must be recalculated in a theory with
different matter or charges. [1991 side paper](outputs/1991-vortex-pseudoscalar/paper.md)

## Parallel line: existence of gravity-free strings

Independent of hadrons, the second line asks whether finite-tension
interacting strings survive a limit removing gravity. Little string
theory and NCOS say yes in specific limits. The calculations (their T02,
T07, T08; our idea 023) are scheduled alongside Phase 1, at about one
tenth of the effort, because the thesis leans on the answer.

## Milestones and kill criteria

| When | Milestone | Kill criterion |
|---|---|---|
| Jan 1975 | Universal slope table; charmonium note | Slopes differ by > 20% between meson and baryon trajectories with no diquark explanation |
| Jun 1975 | Luscher term derived; Arvis spectrum derived; Hagedorn note | Coefficient found to depend on the effective action beyond Nambu-Goto |
| Dec 1975 | Z2 and U(1) Monte Carlo running; area law seen | Area law absent at strong coupling (would contradict Wilson, so very unlikely) |
| Dec 1976 | SU(2) Monte Carlo: sigma(beta) with asymptotic scaling | No scaling window on a 6^4 to 8^4 lattice |
| Jun 1977 | Pomeron intercept and slope analysed as curvature effects | Intercept at the ISR consistent with 2 or with 0 |
| Dec 1978 | Hard-scattering power laws from the warped string | No warped metric reproduces the counting rules |
| 1980 | Lattice V(R) with a 1/R term of the right sign | 1/R coefficient positive or zero with small errors |

## Resources

* People: see `people/correspondents.md`. The three most valuable
  conversations are with Wilson (lattice, renormalisation group as a
  coordinate), 't Hooft (1/N, planar diagrams, the 2d model) and Nambu
  (strings from gauge fields).
* Computing: a few hundred hours per year on a CDC 7600 class machine.
* Data: the 1974 Review of Particle Properties; ISR total cross-sections;
  SLAC and Brookhaven e+e- and hadroproduction results from this month.

## Risks

1. **Credibility.** Results that arrive without derivation are
   indistinguishable from guesses. Mitigation: principle 1.
2. **The warped coordinate.** In the memory it needs D-branes and
   supergravity to be understood. Here it is a phenomenological ansatz.
   Mitigation: sell it as a generalised dual model with a size variable,
   and let the counting rules and the Pomeron intercept argue for it.
3. **Machines.** A 1975 Monte Carlo is slow. Mitigation: Z2 and small
   lattices first; the area law is visible on tiny systems.
4. **The field moves to gravity anyway (1984).** Mitigation: by 1984 the
   lattice program and the effective string should have produced enough
   numbers that the hadronic interpretation stands on its own.

## Projected angle response after P46

[The D4/M5 projection](ideas/d4-twisted-flux.md) selects the electric carrier on each homogeneous branch, including the orientation which can change branch near $\theta=\pi$. The weakly bound bulk phase in the minimal quadratic extension has no linear coupling to the odd phonon pair. The next microscopic measurement is the mixed two-phonon and topological-density correlator with the transverse volume varied. [The pure four-colour measurement](https://github.com/arivero/qcdstring/issues/7) remains independent of the D4 result.
