# 006. The massless spin-2 state is the Pomeron
**Status:** in progress
**Depends on:** 002
**Predictions:** P05, P08

## Claim
The leading closed-string trajectory, which in flat space passes through
a massless spin-2 state at intercept 2, is the Pomeron. In the warped
geometry of the size coordinate its intercept is lowered to

    alpha_P(0) = 2 - 2/sqrt(lambda) + O(1/lambda),   lambda = g^2 N,

and its slope is reduced below the flat-space value alpha'/2. The
observed numbers, intercept 1.08 and slope 0.25 GeV^-2, are measurements
of that geometry. The same mechanism moves the open-string vector from
intercept 1 to the rho's 0.5. The coupling of the state is hadronic: it
goes with the number of constituent quarks (sigma(pi p)/sigma(p p) ~ 2/3)
and carries form factors, whereas a graviton couples to energy-momentum
universally.

## Known in 1974
* ISR total cross-sections rise with s (1973); the effective Pomeron
  intercept is slightly above 1; dsigma/dt shrinks with slope near
  0.25 GeV^-2.
* Lovelace 1971: the closed-string pole in the nonplanar loop is the
  dual Pomeron, with intercept 2 at d = 26 and (d-2)/12 in general. In
  d = 4 that gives 1/6, so the intercept is dynamical; flat-space Casimir
  counting cannot be the whole story.
* The additive quark model for total cross-sections.

## What the memory says
* Donnachie-Landshoff 1992: sigma_tot = X s^0.08 + Y s^-0.45 fits
  everything from the ISR to the Tevatron.
* Brower-Polchinski-Strassler-Tan 2006: the Pomeron is the Regge
  trajectory of the graviton in the warped space; the intercept formula
  above; at weak coupling it joins onto the perturbative two-gluon
  (BFKL) Pomeron with intercept near 1.
* Lattice glueball trajectories (Meyer-Teper 2004) have intercept near 1
  and slope near 0.25-0.3 GeV^-2, with the 2^{++} glueball on them.

## Test
1. `[pheno]` Fit pp, pbar p, pi p, K p total cross-sections from
   Serpukhov, the ISR and Fermilab with X s^eps + Y s^-eta. Report eps
   with its error. Extract alpha'_P from the t-slope's shrinkage.
2. `[pencil]` Regge trajectory of the spin-2 state in the warped metric:
   a diffusion problem in the size coordinate whose lowest eigenvalue
   gives the intercept shift. From eps = 0.08, infer sqrt(lambda) ~ 2.2.
3. `[consistency]` The Pomeron trajectory at J = 2 should cross the
   2^{++} glueball: m^2 ~ (2 - 1.08)/0.25 ~ 3.7 GeV^2, m ~ 1.9 GeV, to
   be compared with the lattice 2^{++} of 2.2-2.4 GeV. Rough agreement is
   the most one should expect from a linear extrapolation.
4. `[pheno]` Check that the Pomeron coupling scales with quark number,
   against universal coupling to energy.

## Expected outcome, and what would refute it
Intercept between 1.05 and 1.12; slope near 0.25; quark-counting
couplings. Refuted by an intercept consistent with 2, or at or below 0,
or by an energy-universal coupling.

## Second line
Their T01 shows that a physical massless helicity-2 state with nonzero
soft coupling is forced to couple universally (Weinberg 1964), so this
idea must never be read as renaming the flat-space graviton. Their T05
supplies the controlled version: in Witten's D4 background the tensor
equation has no normalizable zero mode, and the lowest 2++ sits at
1.5669 M_KK. `numerics/d4_tensor.py` confirms it and adds 2.485, 3.374 and
4.252 M_KK for the next levels. The claim of this idea is now stated as:
the Pomeron is the Regge trajectory through those massive tensor states.

## Briefs of the second line

By Astra 6.0, condensed. Originals: [T01](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/second_line/astra-6.0/ideas/T01_spin2.md), [T05](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/second_line/astra-6.0/ideas/T05_tensor_spectrum.md).

* T01 asks for one explicit string amplitude, its soft limit and gauge variation, and a table of which assumption each alternative changes: a mass gap, decoupling, no asymptotic particle, or a different physical spacetime dictionary. Reject any route that keeps the state and its coupling and renames it, or drops Lorentz invariance silently. Weinberg–Witten is a separate check: it does not exclude massive tensor bound states, and its hypotheses must be audited for an emergent description.
* T05, still to do: normalized tensor-operator residues, and the tensor, scalar, two-form and fermionic companions followed through a deformation that improves the Kaluza–Klein separation. Quote m_1/sqrt(sigma) only when both come from the same model. Narrow the claim if the gap depends on an arbitrary boundary parameter (a Robin wall restores the zero mode z^4), if a coupled zero mode remains, or if unwanted light towers cannot be separated.

The soft-coupling identity is derived in [the second line's notes](../second_line/astra-6.0/notes/DERIVATIONS.md).

## References
Lovelace1971, GoddardThorn1972, DonnachieLandshoff1992, BPST2006,
Maldacena1997, Witten1998b, LTW2004b.
