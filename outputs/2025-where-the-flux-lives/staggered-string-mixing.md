---
title: "How a staggered Dirac sea breaks a three-colour string"
subtitle: "A finite Hamiltonian result for prediction P35"
date: 1 December 2026
---

A static quark and antiquark separated by $R=2k+1$ bonds can screen by transferring one dynamical quark from one endpoint to the other. In an open one-dimensional $SU(3)$ gauge theory with a staggered Dirac sea, the resulting minimum splitting between the string and the two screened hadrons is
$$
\boxed{\displaystyle
\Delta_{\rm stat}(R)=\frac{2t}{\sqrt3\,(k!)^2}
               \left(\frac{t}{2d}\right)^{2k}
      +O_R\!\left(\frac{t^{2k+3}}{K^{2k+2}}\right).}
$$
Here $K=g^2a/2$ multiplies the electric Casimir, $d=4K/3$ is the energy of one bond of fundamental flux, and $t>0$ is the hopping energy. The mass is tuned to the minimum at each fixed $R$. At three bonds the independent shift of this mass and the Wilson-line spectral weights can both be computed. At $t/K=0.02$ the static splitting is $1.29904\times10^{-6}K$, while the lowest source-free excitation across *all* allowed baryon numbers is $5.33320K$ in the same box. We derive these statements below.

## Hamiltonian and physical source sectors

Number the sites $0,\ldots,R$, with $R$ odd. Impose zero exterior electric flux at both ends. Use a single species of staggered fermion with three colours. In axial gauge each link can be set to the identity on this interval. Gauss's law determines the electric field on a cut from all charges to its left. Let $q_x^a=c_x^\dagger T^a c_x$, where $\operatorname{tr}T^aT^b=\delta^{ab}/2$. Include a fixed fundamental source $Q_0$ on site 0 and its conjugate $\bar Q_R$ on site $R$. The Hamiltonian, with the energy of the bare Dirac sea subtracted from the mass term, is
$$
 H=K\sum_{j=0}^{R-1}\left(Q_0+\sum_{x=0}^j q_x\right)^2
 +m\left[\sum_{x\ {\rm even}}(3-n_x)+\sum_{x\ {\rm odd}}n_x\right]
 +t\sum_{x=0}^{R-1}(c^\dagger_{x+1}c_x+c_x^\dagger c_{x+1}).
$$
The square sums the eight colour components. Impose the remaining global singlet constraint $(Q_0+\bar Q_R+\sum_xq_x)|\psi\rangle=0$. Omitting both external generators gives the vacuum Hamiltonian. This construction keeps every electric representation permitted by Gauss's law. It assumes neither a flux cutoff nor a variational truncation. For the standard isotropic discretization $t=1/(2a)$ up to a site phase. We vary $t/K$ in the strong-electric regime at fixed number of sites. The gauge elimination is established for open one-dimensional $SU(3)$ systems. String breaking with static charges and dynamical staggered matter has also been studied directly for $SU(2)$. [Kadam, Raychowdhury and Stryker, gauge-fixed SU(3) comparison](https://arxiv.org/abs/2212.04490) · [Sala et al., Eqs. (1)–(8) and Sec. IV](https://arxiv.org/abs/1805.05190)

At half filling the $t=0$ sea $|v\rangle$ has three fermions on each even site and none on each odd site. An excitation obtained by moving a quark from an even to an odd site costs $b=2m$. In axial gauge the straight Wilson-line source and the locally screened source map an arbitrary vacuum vector $|\Omega\rangle$ into the physical static sector as
$$
 F|\Omega\rangle=\frac1{\sqrt3}\sum_i |i,\bar i\rangle |\Omega\rangle,\qquad
 B|\Omega\rangle=\frac13\sum_{ij}|i,\bar j\rangle
                c^\dagger_{Rj}c_{0i}|\Omega\rangle .
$$
Before gauge fixing, $F$ includes the path-ordered transporter; in $B$ each external index contracts locally with its light field. In the static sector $|s\rangle=F|v\rangle$ and $|h\rangle=B|v\rangle$ have unit norm, with bare energies $Rd$ and $b$. On $|h\rangle$ the hole at 0 screens the quark and the light quark at $R$ screens the antiquark. All links have zero electric energy.

At $b=Rd$ these are the only lowest states. With no particle–hole pair the sea is fixed and only one external singlet survives. With one pair, equality to $b$ requires zero field on every link, hence local colour singlets on every site and precisely the two endpoint screenings. Two or more pairs already cost at least $2b$. The finite gap to the remaining singlet states makes degenerate perturbation theory applicable. The splitting is evaluated at the local minimizer $b_*(t)$ tending to $Rd$. The squared difference of the two eigenvalues is analytic near the isolated doublet, with positive second $b$-derivative at $(Rd,0)$, so this minimum is locally unique for small $t$.

## All odd separations

To go from $|s\rangle$ to $|h\rangle$ requires net transfer of one quark to the right across every bond. The lowest order is at least $R$. At order $R$ there is exactly one rightward hop on each bond. Index the corresponding times by $\tau_j$, $j=1,\ldots,R$, with bond 1 connecting sites 0 and 1. Hops on odd-numbered bonds move from an initially full site to an empty one. Each even-numbered bond can be crossed only after both neighbouring odd bonds have been crossed: its initial site needs a particle and its target needs a hole. All orders compatible with these inequalities contribute.

The flux on any untraversed cut remains fundamental. Each hop other than the one crossing that cut commutes with its electric Casimir; the partial-charge Casimirs commute among themselves. After the unique hop on a cut, its flux must be zero to have any overlap with $|h\rangle$. This selects an exact scalar denominator at each intermediate step, even though hopping creates superpositions of colour representations. If $n$ bonds have been crossed and $p$ is the number of crossed odd bonds minus the number of crossed even bonds, the intermediate energy exceeds $Rd$ by $(Rp-n)d$ at resonance. Every nonempty proper admissible prefix has $p\geq1$ and hence positive excess. The projectors selecting the final zero fluxes can be commuted through all subsequent hops and absorbed by the final bra. The numerator becomes a simple ordered hopping product.

The quark crossing a bond must have the same colour as that crossing its neighbour, since the intervening site must return to its original Fock state. The initial external singlet and the final two local singlets give $3/(3\sqrt3)=1/\sqrt3$ after the colour sum. The orders have the same fermionic sign: incomparable hops have disjoint support and commute, and adjacent exchanges of such hops connect the linear orders. Equivalently the identical-colour endpoint transfer is a scalar under colour rotations and its diagonal entries have the same phase. The overall phase drops out of the energy splitting.

The sum of energy denominators has a convenient evaluation. Put $e_j=(R-1)d$ for odd $j$, $e_j=-(R+1)d$ for even $j$. Their sum is zero. For any admissible ordering of the times, integrate $\exp(\sum_j e_j\tau_j)$ over its $R-1$ positive consecutive time intervals, fixing the overall time translation. The integral is the product of the reciprocals of the positive prefix energies. Summing over the orders is therefore integration over the cone $\tau_{\rm even}\geq\tau_{\rm adjacent\,odd}$. Because the graph of neighbouring bonds is a path, its $R-1$ edge differences are independent coordinates of unit Jacobian on the translation quotient. In particular one may fix $\tau_1=0$ instead of the earliest time in each chamber. Set $u_j=|\tau_{j+1}-\tau_j|$; each $u_j$ ranges independently over $[0,\infty)$. Partial summation gives
$$
 \sum_{j=1}^R e_j\tau_j=-\sum_{j=1}^{R-1}
 \left|\sum_{i=1}^{j}e_i\right|u_j,\qquad
 \left|\sum_{i=1}^j e_i\right|=
 \begin{cases}(R-j)d&j\ {\rm odd},\\ jd&j\ {\rm even}.\end{cases}
$$
For $R=2k+1$ the numbers $2d,4d,\ldots,2kd$ each occur twice. The sum of the ordered denominator products is exactly $1/[(2^k k!)^2d^{2k}]$, including the empty product for $R=1$. Multiplication by $t^R/\sqrt3$ gives the leading off-diagonal amplitude. The leading minimum gap is twice its magnitude. The even-site rephasing which reverses the sign of $t$ makes the diagonal shifts even; the endpoint occupancy requires the off-diagonal corrections to have the parity of $R$. Analytic perturbation of the isolated doublet thus gives the error quoted above at each fixed $R$. The remainder bound is allowed to depend on $R$; no interchange with an infinite-volume limit is used.

For three bonds the first and third hops can occur in either order, then the middle hop fills the remaining vacancy. The intervening energy excesses are $2d$ and $4d$. For five bonds 16 orders contribute. The integral evaluates their sum without treating every term as having the same denominator.

## A second energy prediction on three bonds

The gap formula requires following the resonance as the light mass changes. At three bonds the diagonal self-energies shift the bare crossing by order $t^2/K$, parametrically larger than the minimum gap. The following table gives the squared norms of colour projections of a single hop **without** its factor of $t$. All denominators are at $b=3d$.

| Starting state and bond | Intermediate representation on that bond | Squared norm | Energy excess |
|---|---|---:|---:|
| String, either outer bond | singlet | $1/3$ | $2d$ |
| String, either outer bond | octet | $8/3$ | $2d+3K$ |
| String, middle bond | $\bar{\mathbf3}$ | $1$ | $3d$ |
| String, middle bond | $\mathbf6$ | $2$ | $2d+10K/3$ |
| Screened pair, either outer bond | fundamental or conjugate | $2$ | $4d$ |
| Screened pair, middle bond | fundamental or conjugate | $3$ | $4d$ |

On the string, a hop on an outer bond combines the original flux with a conjugate; the middle hop combines it with another fundamental. Tracing the original external singlet and the newly created local particle–hole singlet gives the maximally mixed colour pair on the cut. The total hop norm squared is 3, so multiplying by each representation dimension divided by 9 gives the entries. On the screened pair Pauli exclusion leaves two allowed colours at each outer bond, with all three allowed on the middle bond. The initial zero flux selects the fundamental Casimir $4/3$ after one hop. Thus the string shift is $-(181/102)t^2/K$ and the screened-pair shift is $-(21/16)t^2/K$. Equality of the dressed diagonal entries fixes the minimum to this order:
$$
 b_*(3)=3d-\frac{377}{816}\frac{t^2}{K}+O(t^4/K^3),
 \qquad
 \Delta_{\rm stat}(3)=\frac{t^3}{2\sqrt3\,d^2}+O(t^5/K^4).
$$
For one bond the degenerate singlet intermediate is already in the active doublet. The string can also hop into the octet, with squared norm $8/3$ and excess $3K$. Starting in the screened pair, a further rightward hop has squared norm $4/3$ and excess $2d$; the reverse hop returns to the active string. To see the former weight, average over the independently summed endpoint colours $i,j$: a rightward hop has two available colours if $i=j$ and one if $i\ne j$. The diagonal shifts are $-(8/9)t^2/K$ and $-(1/2)t^2/K$. The first-order mixing is independent of $b$, giving
$$
 b_*(1)=d-\frac7{18}\frac{t^2}{K}+O(t^4/K^3),\qquad
 \Delta_{\rm stat}(1)=2t/\sqrt3+O(t^3/K^2).
$$

## Diagonalization, Wilson-line overlaps and a vacuum comparison

The calculation constructs the site-major colour Fock basis, retains zero total Cartan weight including the probes, then projects onto the kernel of the full colour Casimir. For partial colour matrix units $E_{ij}$ the Casimir is $\frac12\sum_{ij}E_{ij}^\dagger E_{ij}-\frac16(\sum_i E_{ii})^2$. The numerical hopping uses canonical fermion signs. Projection onto global singlets and application of the hopping commute within $10^{-13}$ in the largest static block used for the complete spectrum. Diagonalization gives the following direct checks ($K=1$). The limiting coefficients are quadratic extrapolations in $t^2$ from $t=0.08,0.04,0.02$.

| Bonds | Static Cartan / singlet dimension | Vacuum half-filled Cartan / singlet | $\Delta_{\rm stat}/t^R$, extrapolated | $(b_*-Rd)/t^2$, extrapolated |
|---:|---:|---:|---:|---:|
| 1 | 36 / 6 | 8 / 4 | 1.15470054 | $-0.38888889$ |
| 3 | 1,224 / 114 | 216 / 50 | 0.16237976 | $-0.46200980$ |

A second computation propagates the actual colour amplitudes and solves the intermediate resolvents $(Rd-H_0)^{-1}$ in the full accessible Cartan blocks. It uses no singlet-only intermediate energy denominators. At five bonds the off-diagonal coefficient is $0.00285433177517$, with a largest intermediate block of 639 states. At seven bonds it is $0.0000445989339870$, with a largest block of 4,653. Both agree with the closed formula to relative error below $5\times10^{-16}$. [Spectra and source weights](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/results/staggered-string.json) · [Resolvent calculations](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/results/staggered-paths.json)

The straight Wilson source prepares $F|\Omega(b,t)\rangle$ on the interacting vacuum at **each** mass. In the two-level limit its normalized ground-state weight for $b=b_*+x\Delta_{\min}$ tends to $(1+x/\sqrt{1+x^2})/2$, and the energy splitting divided by $\Delta_{\min}$ tends to $\sqrt{1+x^2}$. These limits follow by diagonalizing the dressed two-level matrix, since the mass-slope difference tends to one and $F|\Omega\rangle\to|s\rangle$. The numerical check uses this physical insertion and separately normalizes $B|\Omega\rangle$. At three bonds and $t/K=0.02$ the tuned value is $b_*/K=3.99981520$:

| $x$ | Gap divided by minimum | Ground-state Wilson weight | Ground-state screened-source weight |
|---:|---:|---:|---:|
| $-1$ | 1.41417628 | 0.14645445 | 0.85354381 |
| $0$ | 1 | 0.49999452 | 0.49999963 |
| $+1$ | 1.41417629 | 0.85353443 | 0.14645567 |

Finally, with the probes removed, the source-free singlet gap at $t=0$ over **all** quark-number sectors is $\min(b+d,3b/2)$. A neutral pair costs $b$ and needs at least one bond of fundamental flux. A local colour-singlet triple of particles or holes costs $3b/2$ and has zero flux. A single defect and two equal-sign defects have nonzero triality; configurations with at least three defects cost at least $3b/2$. Both candidate lower bounds are attained. Near the one-bond resonance the baryon or antibaryon is lighter, while at three bonds the neutral pair is lighter for sufficiently small hopping. Direct enumeration at the smallest hopping gives:

| Bonds | $t/K$ | Static gap / $K$ | Neutral vacuum gap / $K$ | Lightest charged vacuum gap / $K$ |
|---:|---:|---:|---:|---:|
| 1 | 0.02 | 0.02309486 | 2.66621102 | 2.00021670 |
| 3 | 0.02 | 0.00000129904 | 5.33319853 | 5.99994779 |

For three bonds the vacuum singlet dimensions at baryon numbers $-2,-1,0,1,2$ are $1,20,50,20,1$. The tiny static gap describes the time required to resolve the two levels *with* the external probes. The lightest source-free spectral threshold belongs to a different transfer sector. The pion-gap programme tests four-dimensional charged local words and the exhaustion of the low-energy Hilbert space; this finite single-species example exhibits precisely which sector an extended Wilson-line source measures. It has no flavour-off-diagonal pion. [Wilson charged-sector result](https://github.com/arivero/piongap/blob/main/wilson-charged-sectors.md)

**P35 is reached for this finite Hamiltonian.** The previous two-row strip uses an ordered-line variational space and scalar screening matter. Here the alternating fermionic sea, colour recoupling and full residual Gauss constraint fix the amplitude and the independent resonance shift. Transverse links, plaquette dynamics, multidimensional propagation and the matter content of four-dimensional QCD require their own calculation. The physical distance in P12 and the physical QCD avoided-crossing width stay open. [Earlier strip calculation](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/paper.md#9-moving-the-sources-through-a-confining-su3-strip)

From this note’s directory, reproduce the spectra and the higher-order colour resolvents with NumPy and SciPy:

~~~sh
OPENBLAS_NUM_THREADS=1 python3 code/staggered_string.py
OPENBLAS_NUM_THREADS=1 python3 code/staggered_paths.py
~~~
