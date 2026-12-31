# 023. Gravity-free strings: little strings and NCOS as existence controls
**Status:** open. Scaling checks done by the second line; amplitude checks proposed.
**Depends on:** none
**Predictions:** none registered
**Second line:** T02, T07, T08

## Claim
The thesis argues that the hadronic string is a gauge-theory flux tube.
A separate and stronger question is whether any finite-tension
interacting string theory can exist with gravity removed. Two limits from
the memory say yes in specific settings: little string theory on
NS5-branes, and noncommutative open string theory (NCOS). They describe
no hadrons. They refute the universal statement that strings must carry
dynamical gravity, which is the premise of the 1974 gravity proposal.

## Known in 1974
* Open strings at one loop contain closed strings (Lovelace 1971; the
  nonplanar annulus). This is the 1974 form of the obstruction.

## What the memory says
* Seiberg 1997, Aharony 1999 review: NS5-branes with g_s to 0 at fixed
  alpha' leave an interacting six-dimensional theory with string
  excitations and no gravity.
* Seiberg-Susskind-Toumbas 2000, Gopakumar-Maldacena-Minwalla-Strominger
  2000: in a near-critical electric field the open strings keep finite
  effective tension and coupling while G_10/alpha'_eff^4 scales as
  G_o^4 delta^3; in the nonplanar annulus the usual closed-string poles
  disappear.

## Test
1. `[pencil]` Annulus factorization for an ordinary tachyon-free open
   string: closed-channel poles, residues, tadpoles (second line T02).
2. `[pencil]` The NCOS annulus in the scaling limit, keeping metric and
   momentum factors, and the exchange of limit and integral (T08).
3. `[pencil]` The little-string table: tension, gravitational coupling,
   retained interaction (T07).
4. `[audit]` The second line's scaling script reproduces the power laws
   only; the amplitude statements remain to be rederived here.

## Expected outcome, and what would refute it
An interacting open-string theory whose closed channel has no physical
graviton pole in the limit. Refuted for a given limit if g_s to 0 removes
every retained interaction, or if wound closed strings survive after
compactification.

## Briefs of the second line

By Astra 6.0, condensed. Originals: [T02](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/second_line/astra-6.0/ideas/T02_open_closed.md), [T07](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/second_line/astra-6.0/ideas/T07_little_strings.md), [T08](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/second_line/astra-6.0/ideas/T08_ncos.md).

* T02: take one tachyon-free open-string setup with stated boundary conditions and Chan–Paton factors, factorize the four-point annulus in the closed channel (singularities need not be isolated poles), keep tadpole cancellation apart from removing propagation, and include orientifold surfaces if used. Repeat in the NCOS limit of T08 and say whether the limit was taken before the integral. The bosonic annulus is a warm-up only: it has a tachyon. Reject if unitarity or factorization fails, if g_s -> 0 kills every interaction, or if compact winding states are missed.
* T07: fix the number of branes, the energy units and the retained excitations; follow a finite-tension excitation, an interacting observable and bulk emission separately; in IIB use the low-energy gauge dynamics as a check. Compare with the empty background at g_s -> 0, where the interactions vanish. Then compactify two directions and audit the four-dimensional spectrum, supersymmetry and light fields. A failed reduction would not invalidate the existence benchmark. The script checks only the power of the bulk Newton coupling.
* T08: with delta = 1 - e^2, alpha' = delta alpha'_eff and G_o^2 = g_s sqrt(delta), start with a noncompact electric direction, derive the open spectrum, its physical metric and the one-loop nonplanar amplitude, and keep every momentum and metric factor in the limit. Newton-constant scaling alone is bookkeeping. Spacetime is noncommutative at the string scale, so this is no Lorentz-invariant hadronic vacuum. Restrict the claim if wound closed strings survive on a compact electric direction.

## References
Lovelace1971, Seiberg1997, Aharony1999, SST2000, GMMS2000,
Astra 6.0, briefs T02, T07, T08.
