---
title: "String breaking by a staggered Dirac sea at every odd separation"
subtitle: "The tunnelling coefficient, resonance position and Wilson-line weights in an open colour chain"
date: 2 December 2026
---

## Abstract

A static fundamental charge and its conjugate on an open $1+1$ dimensional $SU(3)$ lattice admit both a string state and a pair of individually screened states. We compute their resonant conversion matrix element from the full one-species staggered Hamiltonian. For $R=2k+1$ bonds with one-bond fundamental electric cost $d=4K/3$ and hopping energy $t$, the minimum splitting is $2|t|(|t|/2d)^{2k}/[\sqrt3(k!)^2]$ to leading order at every fixed separation. The squared factorial comes from summing all Pauli-allowed orders of nearest-neighbour hopping with their actual intermediate electric energies. The sum reduces to an integral over independent differences of neighboring hop times. We also obtain the quadratic displacement of the resonance, the Wilson-line spectral weights across it and the scale of Euclidean time needed to resolve it. Direct diagonalizations on one and three bonds and colour resolvents on five and seven bonds test independent parts of the derivation. At three bonds the minimum static splitting is $1.29904\times10^{-6}K$ at $t/K=0.02$, while the lowest source-free excitation in the same box is $5.33320K$. With two degenerate staggered flavours the per-flavour amplitude acquires a factor of $\sqrt2$ in the singlet channel. A triplet invisible to the Wilson line lies between the mixed singlets. Independent two-flavour colour calculations reproduce the quadratic resonance shifts and demonstrate how mass splitting restores the central level’s Wilson weight. We relate these distinct observables to source normalization, mass derivatives and the measurement of string breaking in theories with more than one screening channel.

## 1. Which energy measures string breaking?

Prepare two infinitely heavy colour sources on an interval and ask which configuration of the dynamical fields minimizes their energy. A flux string joining the sources carries one fundamental electric representation across each cut. A quark and a hole from the sea can screen the sources individually. In the first state the energy increases with the length of the interval. In the second the main cost is producing the light screening pair. Where the diagonal energies coincide, hopping mixes the two states. A sharp energy comparison therefore asks for three quantities: the size of the splitting, the parameter value at which the splitting is smallest, and the overlap of a physical source onto the two eigenstates. All three are needed to interpret a Wilson line measured over finite Euclidean time.

There is an established strong-coupling account of this phenomenon. The lattice model of Drummond constructs transfer amplitudes for a string and two static mesons and explains how either component of a Wilson loop can become difficult to see. The parameter for a light-quark path is a Euclidean hopping parameter and the off-diagonal entry involves a path spanning the separation. Kogut and Susskind give a Hamiltonian formulation in which the electric Casimir sets the unperturbed spectrum and matter hops in continuous time. In the latter formulation each permissible ordering of the hops has a distinct intermediate energy denominator. It is the coefficient of this continuous-time expansion, with a specified staggered sea, that we calculate. A numerical equality between a dimensionless transfer-matrix parameter and a Hamiltonian hopping energy would require an explicit temporal-spacing limit. [Drummond, strong-coupling mixing and Wilson amplitudes](https://arxiv.org/abs/hep-lat/9805012) · [Kogut and Susskind, *Hamiltonian formulation of Wilson's lattice gauge theories*](https://doi.org/10.1103/PhysRevD.11.395)

Our physical input is deliberately specific. Space has a left and a right end with zero exterior electric flux. We start with a single species of fermion in the fundamental representation and introduce a second dynamical species in Section 11. The light-quark number is initially that of the filled staggered sea. The heavy sources have prescribed charges at fixed sites. There is no magnetic plaquette in one spatial dimension. Changing the separation changes the number of sites, so for a given separation we tune the staggered mass to follow the local energy minimum. This provides a continuous detuning variable even on a very short chain. The resulting resonance is well defined without fitting a potential or defining the position of a break inside the tube.

In four-dimensional simulations a mass and a lattice action are usually fixed and the physical separation is varied. Spectral analyses in two-flavour QCD and in $2+1$-flavour QCD resolve the mixing of the string with one or more two-hadron levels. They motivate using a source matrix rather than identifying a string by the energy of the ground state alone. They also show that changing the sea content can introduce an additional nearby threshold. The single-flavour coefficient and its two-flavour extension both belong to the finite Hamiltonian specified here. Comparison with those measurements will be made at the level of observables, source sectors and what can be inferred from finite spectra. [Bali et al., two-flavour calculation](https://arxiv.org/abs/hep-lat/0505012) · [Bulava et al., string breaking with light and strange quarks](https://arxiv.org/abs/1902.04006) · [Mass dependence in $2+1$-flavour QCD](https://arxiv.org/abs/2403.00754)

Two features of the calculation are worth explaining at the outset. First, the power of $t$ follows from the integer current that must cross each spatial cut. The coefficient contains more information: the sea is full on alternating sites, so a hop into an initially occupied site can occur only after a hole has been made there. Summing over the compatible orders produces two factors of $k!$ in the denominator. Second, the location of the minimum and its width have different orders in $t$. At three bonds the centre moves quadratically while the width is cubic. At larger separations the distinction becomes even more pronounced. A computation which only diagonalizes at the bare crossing can report the diagonal self-energy difference as the supposed tunnelling signal.

The whole exercise is a finite-dimensional strong-electric expansion. Its comparison with a source-free spectrum uses the *same* local couplings, lattice length and time convention. The physical Gauss constraint changes when the external charges are removed. A mass gap in source-free QCD is an energy above a vacuum in that second Hilbert space. Both experiments can be performed on the finite chain, which makes the difference quantitative.

## 2. Definition of the microscopic experiment

Label the $R+1$ sites by $x=0,\ldots,R$, with $R$ odd. Write $c_{xi},c_{xi}^\dagger$, $1\le i\le3$, for the staggered annihilation and creation operators in a site-major canonical order. Put $n_x=\sum_i c_{xi}^\dagger c_{xi}$ and $q_x^a=c_x^\dagger T^a c_x$ for traceless Hermitian generators normalized by $\operatorname{tr}T^aT^b=\delta^{ab}/2$. On an open chain all spatial links can be gauged to the identity along the unique path from the left boundary. This operation transfers the dependence on gauge charge into the electric term and leaves a single global singlet constraint. An external fundamental generator $Q_0$ acts at site 0 and its conjugate $\bar Q_R$ at site $R$. In axial gauge the Hamiltonian is
$$
 \begin{split}
 H_{\rm stat}={}&K\sum_{j=0}^{R-1}
       \left(Q_0+\sum_{x=0}^{j}q_x\right)^2\\
 &+m\left[\sum_{x\ {\rm even}}(3-n_x)+\sum_{x\ {\rm odd}}n_x\right]\\
 &+t\sum_{x=0}^{R-1}\sum_{i=1}^{3}
       (c^\dagger_{x+1,i}c_{x i}+c^\dagger_{xi}c_{x+1,i}).
 \end{split}                                                    \tag{1}
$$
In each square the eight colour components are summed. The total generator is $Q_0+\bar Q_R+\sum_x q_x$ and annihilates physical states. Setting both heavy generators to zero defines $H_{\rm vac}$ on the corresponding singlet space. We use $K>0$, $d=KC_F=4K/3$ and $b=2m>0$. The total light occupancy at half filling is $3(R+1)/2$. The alternating mass term has been shifted so the undisturbed sea costs zero. On this fixed-number space every particle on an odd site is accompanied by a hole on an even site. Each such pair costs $b$, independently of separation before adding its electric energy. The accepted one-dimensional gauge elimination and alternative physical bases are described by Kadam, Raychowdhury and Stryker. [Gauge-invariant and gauge-fixed $SU(3)$ Hamiltonians](https://arxiv.org/abs/2212.04490)

The partial-charge Casimirs on nested cuts commute. To see the point, write the larger prefix charge as $J+q$ with the smaller one $J$ and with $q$ acting on distinct sites. $J^2$ commutes with every $J^a$ and with $q^a$. Hence it commutes with the larger square. Occupation and all the cut Casimirs form a simultaneous energy labelling at $t=0$. There is no restriction to the fundamental or to a truncated list of representations within the model. The fundamental Casimir is the smallest positive $SU(3)$ Casimir. Consequently any cut carrying a nontrivial representation costs at least $d$.

The sea $|v\rangle$ has all three colours at every even site and none at odd sites. Each filled site is a colour singlet by antisymmetry of the determinant. Before gauge fixing, the source $F$ contains the path-ordered transporter across the interval. In axial gauge its action on a physical vacuum vector and that of the locally screened source $B$ are
$$
 F|\Omega\rangle=3^{-1/2}\sum_i|i,\bar i\rangle|\Omega\rangle,\qquad
 B|\Omega\rangle=3^{-1}\sum_{ij}|i,\bar j\rangle
                      c^\dagger_{Rj}c_{0i}|\Omega\rangle .          \tag{2}
$$
The external indices are in two distinguishable heavy factors. The light field at the left of $B$ removes an occupied quark, creating the antifundamental needed to screen the external fundamental. Its partner at the right creates a light fundamental. The maps preserve total light-quark number. $F$ is isometric on the physical vacuum space. $B|v\rangle$ has unit norm because its nine terms at zero hopping have orthogonal external labels and unit light norm. Away from the bare sea the screened insertion is normalized using its actual norm.

Write $|s\rangle=F|v\rangle$ and $|h\rangle=B|v\rangle$. These have energies $Rd$ and $b$ respectively at $t=0$. At $b=Rd$ the two are precisely the lowest doublet of the static half-filled problem. No-pair occupancy fixes the sea and leaves only the external singlet. For one pair, equality to $b$ requires a trivial representation on every link and hence local screening at both ends. The colour-singlet contraction of each external source with its partner is unique. All other one-pair states have at least one nontrivial cut. With two or more pairs the mass energy is at least $2b$. Thus the rest of the spectrum is separated by at least $d$ at this bare crossing, including at the one-bond endpoint. This lower estimate is useful even though the exact third-level distance in a given small box can be larger.

The bound also quantifies where a perturbation analysis is available. The bare hopping operator divided by $t$ has norm at most $3R$: each single-colour, single-bond hopping plus its adjoint acts with norm one, and summing the norms suffices. Varying $b$ adds the odd-site occupancy operator times the variation, with norm at most $3(R+1)/2$ on the half-filled space. If the sum of these two perturbation norms is below $d/4$, a contour separating the two lowest levels at the bare crossing still separates them from all other eigenvalues. The estimate is conservative and depends on $R$. It is enough to justify analytic perturbation of a two-dimensional spectral projector in a neighbourhood of $(Rd,0)$ without assuming a thermodynamic limit.

## 3. Leading order and the fermion sea

A final state in the screened doublet differs from the string by transport of one unit of quark number across *every* cut. Consider an ordered product of terms of the perturbation, and count the net current they transfer to the right of a particular cut. Diagonal interactions and the unperturbed resolvent preserve each site's occupation. Only the hopping term crossing that cut changes the count. At least one such hop is required for every cut. A sequence of length $R$ must contain exactly one rightward hop on each bond and no leftward hops. At higher order any additional rightward current must be compensated somewhere on the same elementary cut. The length of an admissible sequence is therefore congruent to $R$ modulo two.

It is helpful to describe a path by the subset $I$ of already crossed bonds, numbering them $1,\ldots,R$ from the left. An odd-numbered bond moves a quark from an initially full site to an empty one. An even-numbered bond moves a quark out of a site that initially has none and into a site that is initially full. Both its nearest odd neighbors must already have been crossed. Conversely, these inequalities are sufficient at leading order. One can follow any single initial colour through all successive vacancies of that colour, completing the transfer at the far end. Nothing in this argument permits changing intermediate representation labels by hand. Those labels enter through the resolvent and must be treated before replacing the energies by scalars.

For that purpose look at the cut belonging to a fixed bond $j$. Every hopping operator on a different bond acts on one side of that cut and commutes with its total colour charge and Casimir. Before $j$ is crossed, it still carries the fundamental representation of $|s\rangle$. After its single crossing no subsequent hop can change its representation. The final bra $\langle h|$ requires a trivial representation on every cut. We can commute the corresponding projector backward through the later hops and through the diagonal resolvents, up to the one hop which changes that cut. The projector onto the original fundamental can be advanced in the opposite direction. This operation is performed independently on each commuting cut. It kills components of an intermediate state with the wrong colour, even though a single hop acting on the string generally creates such components. The same replacement would be incorrect for a backtracking path that subsequently changes the representation of that cut again.

Let $n=|I|$ and $p=\#I_{\rm odd}-\#I_{\rm even}$. After the projection there are $R-n$ fundamental cuts and the number of transferred particle–hole pairs is $p$. At $b=Rd$ the intermediate excitation above the doublet is
$$
 \varepsilon(I)=(Rp-n)d.                                          \tag{3}
$$
An admissible nonempty proper prefix always has $p\ge1$. For example, each connected component of crossed bonds starts and ends at an odd bond: crossing an even bond requires both neighbors. Within such a component the number of odd bonds exceeds the number of even bonds by one. The integer $p$ counts the components. Thus $\varepsilon(I)>0$ for every proper nonempty prefix and it vanishes at the complete interval. The resolvent on the complementary space is well defined on all the prefixes that contribute.

The path numerator is independent of the order up to a common phase. At each internal odd site a particle arriving from the left must be the one that leaves to the right, since the site ends empty. At an internal even site the hole created by the outgoing hop must be filled with the same colour, since the site ends full. This fixes a single transported colour throughout a surviving product. The common initial and final contractions leave three choices. The two normalization factors in (2) give $3/(3\sqrt3)=1/\sqrt3$. Relative fermion signs can be checked without choosing a sign convention for every basis vector. Orders of the path partial ordering are connected by adjacent interchanges of incomparable events. Two incomparable hops act on disjoint sites and their even fermion products commute. All contributions have the same sign. The number of intermediate resolvents is even for odd $R$, and a remaining phase of a doublet basis vector drops out of the observable gap.

This explains why the doublet splitting is sensitive to the statistics of the sea even in a model with a simple electric energy. If particles were moved across a chain containing no initially blocked sites, a single monotone path through a one-particle subspace could lead to the same power $t^R$. Here many paths contribute. The count alone has no invariant dynamical meaning until it is weighted by the inverses of (3).

## 4. The integral over the order of the hops

Let $\pi$ denote a linear ordering of all the bonds which respects the occupation restrictions. Write $I_j(\pi)$ for its prefix of length $j$. Up to the colour overlap and $t^R$, the magnitude of the off-diagonal matrix element is the following rational positive number of dimension energy to the power $1-R$:
$$
 {\cal D}_R=\sum_{\pi}\ \prod_{j=1}^{R-1}
                           \varepsilon(I_j(\pi))^{-1}.              \tag{4}
$$
The sum is over linear extensions of a path with alternating inequalities. Counting these extensions gives the familiar alternating-permutation numbers, but (4) includes markedly different weights. At five bonds, for example, performing all three independent first hops before either return hop produces a high-energy intermediate with three particle–hole pairs. A history that connects an adjacent pair of crossed odd bonds immediately after those two hops have occurred can return to a single connected component earlier. The occupation constraint permits both orders and their products of denominators differ.

There is an exact simplification of (4). Attach a real event time $\tau_i$ to each bond. On the cone of admissible times the even events occur after each adjacent odd event. Give each bond a signed energy increment
$$
 e_i=(R-1)d\quad(i\text{ odd}),\qquad e_i=-(R+1)d\quad(i\text{ even}).
$$
Their sum is zero, and their sum on a prefix is precisely (3). In a chamber where the events have order $\pi$, set $s_j=\tau_{\pi(j+1)}-\tau_{\pi(j)}$. Integration of $\exp(\sum_i e_i\tau_i)$ with respect to the $R-1$ nonnegative $s_j$ gives the corresponding term of (4), since
$$
 \sum_i e_i\tau_i=-\sum_{j=1}^{R-1}\varepsilon(I_j(\pi)) s_j .
$$
Coincident event times have measure zero. Summing the chambers permits integration over the entire cone of admissible times modulo its one time translation. This is an ordering integral for the coefficient of an effective Hamiltonian. No physical elapsed observation time appears in it.

Fix $\tau_1=0$. On a path the $R-1$ differences of neighboring times are free coordinates. Starting at the left endpoint their signs alternate: $\tau_2-\tau_1\ge0$, $\tau_3-\tau_2\le0$, and so on. Let $u_j=|\tau_{j+1}-\tau_j|$. Every vector of nonnegative $u_j$ gives one point of the cone, and successive addition reconstructs all event times. The linear map has absolute Jacobian one. One can equivalently use the first event in any chamber as time origin, since differences along a spanning path give a unimodular coordinate basis on the translation quotient. The integrand in these coordinates separates:
$$
 \sum_i e_i\tau_i=-\sum_{j=1}^{R-1} c_j u_j,\qquad
 c_j=\left|\sum_{i=1}^{j}e_i\right|=
 \begin{cases}(R-j)d,&j\ {\rm odd},\\ jd,&j\ {\rm even}.\end{cases}
$$
For $R=2k+1$ the even sequence $2d,4d,\ldots,2kd$ occurs twice, once from each end. The integral therefore yields
$$
 {\cal D}_{2k+1}=\prod_{j=1}^{2k}c_j^{-1}
                  =\frac{1}{(2d)^{2k}(k!)^2}.                    \tag{5}
$$
The result at $k=0$ uses the empty product. The reduction depends on acyclicity of the path of neighboring events and on linearity of the excitation in the crossed bonds. On a loop the time differences satisfy a closure condition. A magnetic term that changes a cut between the elementary hops removes another premise of the factorization.

**Theorem 1 (resonant static splitting).** At fixed $R=2k+1$, tune $b$ to the local minimum $b_*(t)$ approaching $Rd$ as $t\to0$. Then
$$
 \Delta_{\rm stat}(R)=\frac{2|t|}{\sqrt3(k!)^2}
                   \left(\frac{|t|}{2d}\right)^{2k}
             +O_R\!\left(\frac{|t|^{2k+3}}{K^{2k+2}}\right).       \tag{6}
$$
Indeed the off-diagonal entry starts at $t^R {\cal D}_R/\sqrt3$. All shorter paths fail the cut-current test; the first folded contributions through the low space cannot shorten it. An explicit way to see the last statement is to use the Feshbach operator with complementary resolvents. Its dependence on spectral energy and mass detuning is analytic where the doublet is isolated. The substitution of the dressed centre ($Rd+O_R(t^2/K)$ for odd $R\ge3$) changes the leading complementary denominators only at relative order $t^2/K^2$. At $R=1$ the first-order direct matrix element is independent of mass and spectral energy. The normalization of the effective doublet has its first correction from a round trip into the complement, also of order $t^2/K^2$.

For an alternative formulation choose an analytic two-dimensional effective Hamiltonian using the contour projector near the bare crossing and an orthonormal identification with the unperturbed doublet. The squared eigenvalue difference is a smooth function of $b,t$, invariant under the staggered sign change which reverses $t$. At $t=0$ it is $(b-Rd)^2$. The implicit function theorem applied to its first $b$ derivative supplies the unique local minimum and its even expansion. In an effective basis respecting the two bare occupations, a path containing only diagonal mass or electric insertions has even crossing number on every cut. A transition connecting the two different endpoint occupations must have the parity of $R$. Those restrictions and (5) fix the leading minimum gap and the remainder order in (6). The constant hidden in the remainder can grow with the size of the box.

For successive odd separations the leading coefficients obey a useful dimensionful ratio. At the same $K$ and $t$, and with the mass tuned separately for the two boxes, one obtains
$$
 \frac{\Delta_{\rm stat}(2k+3)}{\Delta_{\rm stat}(2k+1)}
   = \frac{t^2}{4d^2(k+1)^2}\,[1+O_k(t^2/K^2)].                \tag{7}
$$
The comparison requires retuning $b$. It is a fixed-$k$ small-hopping test of the coefficient at two lengths. Taking $k$ arbitrarily large at fixed hopping would require a remainder estimate uniform in $k$. The mean separation in lattice units and the physical distance $Ra$ should also be distinguished if the lattice spacing is subsequently changed.

A recurrence avoids both colour projectors and the integration trick once the scalar denominators have been established. Start with the empty subset. For every odd bond still absent, or for an even bond both of whose neighbors are present, insert that bond. Multiply the tail contribution by the reciprocal of the new prefix energy, except at the full set where the terminal factor is one. Sum over the possible next choices and memoize by subset. This counts every admissible order and computes (4) in rational arithmetic. The following checks are in units $d=1$ and the total order count carries no factor of colour or $t$.

| Bonds | Linear orders | Sum of denominator products |
|---:|---:|---:|
| 1 | 1 | $1$ |
| 3 | 2 | $1/4$ |
| 5 | 16 | $1/64$ |
| 7 | 272 | $1/2304$ |
| 9 | 7936 | $1/147456$ |
| 11 | 353792 | $1/14745600$ |
| 13 | 22368256 | $1/2123366400$ |
| 15 | 1903757312 | $1/416179814400$ |

At three bonds both orders have the excess energies $2d,4d$. Their sum is $2/[(2d)(4d)]=1/(4d^2)$. At higher orders the recurrence tests the full family of weighted histories. As an independent test of the projection which made them scalar, Section 7 propagates colour amplitudes and inverts the complete accessible intermediate matrices at five and seven bonds.

## 5. Where to tune the mass

The centre of the doublet supplies a second quantity that can fail a test independently of its minimum gap. For three bonds a bare comparison at $b=3d$ leaves diagonal corrections of order $t^2/K$, whereas the signal sought in (6) is of order $t^3/K^2$. At five bonds knowing the centre only to quadratic order may already be insufficient to resolve the width. We calculate the leading centre shift, then use spectra to tune the minimum more accurately where data are available.

For $R=2k+1\ge3$, put $A=(R-1)d$. Define two inverse-energy coefficients
$$
 \begin{split}
 D_s={}&(k+1)\!\left(\frac{1}{3A}+\frac{8}{3(A+3K)}\right)
       +k\!\left(\frac{1}{Rd}+\frac{2}{A+10K/3}\right),\\
 D_h={}&\frac{3R-2}{(R+1)d}.
 \end{split}                                                     \tag{8}
$$
The predicted centre through second order is
$$
 b_*(R)=Rd+t^2(D_h-D_s)+O_R(t^4/K^3).                           \tag{9}
$$
Here positive $D_s,D_h$ denote magnitudes of downward level shifts. Each term corresponds to an actual local intermediate state.

To derive $D_s$, first consider an odd-numbered bond of the bare string. A quark moves from its even to its odd site, taking one fundamental away from the prefix. The new cut couples an old fundamental to an antifundamental. The singlet and adjoint of $3\otimes\bar3$ have dimensions one and eight, with Casimirs zero and three. The mass term changes by $b$ and the old fundamental bond costs $d$. Thus the excess energies are $A$ and $A+3K$. The norm squared of the hop without its $t$ is three. The heavy colour singlet and the created quark–hole singlet give independent maximally mixed colours when the other indices in the cut are traced. Representation projectors therefore have weights proportional to their dimensions, giving absolute squared norms $1/3,8/3$. The rest of the cuts retain their original representations because this hop is local. Different bond occupations are orthogonal and do not generate cross terms in second-order diagonal perturbation theory.

For an even-numbered bond the allowed initial move is leftward, from the even site on its right to an empty odd site on its left. The cut gains a fundamental and $3\otimes3=\bar3\oplus6$. The Casimirs are $4/3$ and $10/3$, and the absolute squared norms are one and two. The excesses are $Rd$ and $A+10K/3$. There are $k$ even-numbered bonds and $k+1$ odd-numbered ones. This gives the first line of (8). The octet and the sextet play a direct role here. Projecting each hop onto the final screened channel would erase part of the resonance displacement even though it gave the correct off-diagonal coefficient on the minimal-length paths.

On $|h\rangle$ every cut initially carries zero flux. A hop now leaves a single fundamental or conjugate flux and creates one additional particle–hole pair. Its excitation cost is $d+b=(R+1)d$. The leftmost even site holds only two light quarks. At the rightmost odd site one incoming colour is already occupied. The two boundary bonds each have squared hopping norm two, and each of the $R-2$ interior bonds has squared norm three. These are disjoint bonds when $R\ge3$. Their sum is $3R-2$. Inserting these quantities in second-order perturbation theory gives the second line of (8). At this order the avoided-crossing minimum occurs at equality of dressed diagonals. The derivative of the mixing contributes at higher order, since the off-diagonal term and its mass sensitivity each require transfer across the full interval.

At one bond the degenerate singlet intermediate is the other member of the low doublet and the boundary bonds coincide. It must be removed from a complementary resolvent. For the string the octet remains, with squared norm $8/3$ and energy excess $3K$. For the screened pair one additional rightward hop has squared norm $4/3$ and excess $2d$. One obtains this norm by averaging over the two independent external indices: two colours can hop when the indices agree and one when they differ. The reverse hop returns to the active string. The corresponding diagonal shifts are $-(8/9)t^2/K$ and $-(1/2)t^2/K$. Since the first-order direct pairing does not depend on $b$,
$$
 b_*(1)=d-\frac7{18}\frac{t^2}{K}+O(t^4/K^3),\qquad
 \Delta_{\rm stat}(1)=2|t|/\sqrt3+O(|t|^3/K^2).                 \tag{10}
$$

For three bonds one finds $K D_s=181/102$ and $K D_h=21/16$. The difference of these comparatively large coefficients is the observed tuning correction:
$$
 b_*(3)=3d-\frac{377}{816}\frac{t^2}{K}+O(t^4/K^3),\qquad
 \Delta_{\rm stat}(3)=\frac{|t|^3}{2\sqrt3\,d^2}
                      +O(|t|^5/K^4).                              \tag{11}
$$
At five and seven bonds (8) gives $K(D_h-D_s)=-1477/5200$ and $-8627/41888$. These last two expressions are predictions from the diagonal calculation. The longer-chain resolvents reported below check the *transition* coefficient. The position of the finite-$t$ minimum on those larger chains requires either a calculation of the individual self-energies or a spectrally resolved scan at sufficient precision. The distinct checks at one and three bonds already show why predicting both energy scales constrains more of the model than fitting a symmetric pair of levels.

## 6. The physical Wilson line in the doublet

Let $\Omega(b,t)$ be the source-free interacting ground state at the prescribed mass, and form $F|\Omega(b,t)\rangle$. In Euclidean time $T$ its spectral weights in the static sector are the squared overlaps with the eigenstates of (1). The corresponding normalized screened-source vector is $B|\Omega\rangle/\|B|\Omega\rangle\|$. Both use the ground state at *that* mass. The undressed comparison vectors $|s\rangle,|h\rangle$ are convenient for perturbation theory. They need no longer be the measured source vectors at nonzero hopping.

Write $\Delta=\Delta_{\rm stat}(R)$, and examine the scaled mass $b=b_*+x\Delta$ with bounded $x$ while $t/K\to0$. In the effective Hamiltonian the screened energy minus the string energy is $x\Delta+o_R(\Delta)$, since the derivative of their difference at the bare crossing is one. The off-diagonal magnitude is $\Delta/2+o_R(\Delta)$. Subtract their mean energy. Dividing by $\Delta/2$ gives the limiting real symmetric matrix with diagonal $-x,x$ and off-diagonal entries one in a suitable phase convention. Its ground-state spectral projector gives
$$
 \frac{E_1-E_0}{\Delta}\ \longrightarrow\sqrt{1+x^2},\qquad
 w_{F,0}\ \longrightarrow\frac12
                   \left(1+\frac{x}{\sqrt{1+x^2}}\right).           \tag{12}
$$
The normalized screened-source ground weight tends to $1-w_{F,0}$. These limits also require the bare vectors to approximate the prepared ones. At a fixed finite $R$, the source-free ground remains isolated at the positive mass in question, so $\Omega(b,t)\to v$ in norm. The static doublet projector tends to its bare counterpart, and $\|Bv\|=1$. The ignored high-state weight in each normalized source consequently tends to zero. At finite $t$, the two individual weights need not add to exactly one. Source nonorthogonality and weight outside the doublet can both be measured.

These spectral weights have a direct time-domain interpretation. In the ideal resolved two-level space, put $g=E_1-E_0>0$ and $w=w_{F,0}$. After the common vacuum subtraction the diagonal line correlator is proportional to
$$
 C_F(T)=e^{-E_0 T}\{w+(1-w)e^{-gT}\}.
$$
The effective energy in continuous Euclidean time exceeds the lower static energy by
$$
 -\partial_T\log C_F(T)-E_0
    = g\,\frac{(1-w)e^{-gT}}{w+(1-w)e^{-gT}}.                    \tag{13}
$$
When $w$ is small, observing an energy close to $E_0$ can require long time even if higher levels have already decayed. To make the excited-to-ground contribution at most $\epsilon$ one needs
$T\ge g^{-1}\log[(1-w)/(\epsilon w)]$ whenever the logarithm is positive. At the centre $w\to1/2$ and the relevant time unit is $1/\Delta$. The threshold for resolving a *pair of close lines* is different from the time to suppress the distant complement, which is set by the isolation of the doublet.

With both source vectors, the leading Euclidean matrix is itself a rotation of $\mathrm{diag}(e^{-E_0T},e^{-E_1T})$. In a phase convention with real positive transition element, the magnitude of its off-diagonal entry is $\sqrt{w(1-w)}\,|e^{-E_0T}-e^{-E_1T}|$. Subtracting the large common static energy helps avoid exponential loss of precision, but near $T=0$ the difference remains proportional to $gT$. In the exact two-state limit two independent operators can separate the two eigenvalues by a generalized eigenvalue analysis. In an actual matrix, conditioning of the zero-time Gram matrix, leakage to the complement and statistical error govern how accurately they can be separated. These effects explain why the string can appear to persist in a single Wilson correlator after a screened state has become the lower eigenstate.

There is a complementary real-time experiment on the same pair of levels. Preparing the bare-diagonal string direction, the ideal probability of finding the screened direction after physical time $\tau$ is $4|v|^2\sin^2(g\tau/2)/g^2$, where $v$ is the off-diagonal matrix element and $g^2=(E_h-E_s)^2+4|v|^2$. At resonance the first complete transfer occurs at $\pi/\Delta$. This is a unitary oscillation in a small box. An irreversible rate for production of asymptotic hadrons would require a larger spectrum and a limit that removes recurrences. The time-domain formula follows exactly from the two-dimensional exponential and the stated preparation. Its corrections for the full chain come from dressing and higher states. The static and dynamical lattice experiments for one-dimensional non-Abelian theories supply a useful comparison of such preparations. [Sala et al., *Variational study of U(1) and SU(2) lattice gauge theories with Gaussian states in 1+1 dimensions*](https://arxiv.org/abs/1805.05190)

## 7. Numerical tests in the non-Abelian Hilbert space

### Complete static spectra on short intervals

A direct construction starts from binary occupations of all $3(R+1)$ site-colour modes. Each static basis vector also carries a left fundamental index and a right conjugate index. Restrict to half filling and zero total Cartan weight including the probes. This is a linear reduction of the basis before singlet projection. It still includes nonsinglets of zero weight. For partial colour matrix units $E_{ij}$ on a cut, the quadratic operator used for both electric energy and final singlet projection is
$$
 C_2=\tfrac12\sum_{ij}E_{ij}^\dagger E_{ij}
                   -\tfrac16\left(\sum_i E_{ii}\right)^2 .
$$
The second term subtracts the trace generator. Acting on the full interval includes both heavy factors. The kernel of this last Casimir is the global singlet space. Acting on a proper prefix includes just the left heavy factor and the light quarks up to the cut. In a zero-weight basis the raising and lowering generators can take a state out of the selected weight space. Their Gram matrices incorporate these intermediate weights before projecting the result back. Squaring a prematurely truncated step operator would give an incorrect electric Hamiltonian.

The hopping routine acts on a bit string by clearing the occupied donor, setting the empty acceptor and inserting the sign given by the number of occupied modes strictly between them. The full hopping commutes with total colour. In the largest static block used for complete spectra, leakage from the global singlet projector under a unit hop is below $10^{-13}$. Static Cartan dimensions at one and three bonds are 36 and 1,224, reducing to 6 and 114 global singlets. The corresponding source-free, half-filled Cartan spaces have dimensions 8 and 216, reducing to 4 and 50 singlets. These counts give independent qualitative checks on which tensor factors were included.

For fixed $t/K$, the minimum of the two lowest singlet energies in $b$ is located close to the displaced crossing. For a simple eigenvalue the derivative with respect to $b$ is the expectation of the odd-site occupation. Equality of that expectation in the two lowest eigenstates is the stationarity condition for the gap. It avoids taking the difference of two numerically differentiated small gaps. The curvature near the minimum is positive in the doublet regime. The separate vacuum Hamiltonian is diagonalized again at each mass to prepare the sources in (2). The tables are in units $K=1$. The last two columns put the limiting coefficients in (6) and (9) on comparable scales across hopping values.

| $R$ | $t$ | Tuned $b_*$ | Static splitting | $\Delta/t^R$ | $(b_*-Rd)/t^2$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.16 | 1.323417595 | 0.185186299 | 1.15741437 | −0.38733352 |
| 1 | 0.08 | 1.330846892 | 0.092430155 | 1.15537694 | −0.38850642 |
| 1 | 0.04 | 1.332711263 | 0.046194780 | 1.15486951 | −0.38879367 |
| 1 | 0.02 | 1.333177787 | 0.023094855 | 1.15474277 | −0.38886511 |
| 3 | 0.16 | 3.988187754 | 0.000665071 | 0.16237080 | −0.46141585 |
| 3 | 0.08 | 3.997044075 | 0.000083133 | 0.16237816 | −0.46186324 |
| 3 | 0.04 | 3.999260843 | 0.000010392 | 0.16237940 | −0.46197328 |
| 3 | 0.02 | 3.999815200 | 0.000001299 | 0.16237968 | −0.46200068 |

Quadratic extrapolation in $t^2$ of the three smallest hopping values gives 1.15470054 and 0.16237976 for $\Delta/t^R$ and $-0.38888889,-0.46200980$ for the scaled displacements. The first pair can be compared with $2/\sqrt3$ and $1/(2\sqrt3\,d^2)$ rather than with parameters fitted from the same spectra. The second pair can be compared with (10) and (11). The signs of the shifts indicate which way to change the light mass when the kinetic term is turned on. At three bonds the distance between the bare centre and the measured centre at $t=0.02$ is about 142 minimum widths. This illustrates why visual inspection of a coarse energy scan at the unperturbed mass is unreliable. [Complete spectra, derivative and source implementation](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/code/staggered_string.py) · [Tabulated outputs](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/results/staggered-string.json)

### Weights at displacements of one minimum gap

For the three-bond scan with $t/K=0.02$ the ground-state fractions at offsets $x=-1,0,1$ are shown below. The screened-source column is computed directly from the screened insertion on the interacting vacuum. The ideal weights at $x=\pm1$ are $(1\pm1/\sqrt2)/2$. The splitting ratios at the two off-centre points are nearly equal within this narrow interval.

| $x$ | $(E_1-E_0)/\Delta$ | Wilson-line ground weight | Screened-source ground weight |
|---:|---:|---:|---:|
| −1 | 1.41417628 | 0.14645445 | 0.85354381 |
| 0 | 1 | 0.49999452 | 0.49999963 |
| +1 | 1.41417629 | 0.85353443 | 0.14645567 |

![The three-bond minimum at $t/K=0.02$. Curves are Eq. (12). Points use the full colour Hamiltonian and a Wilson line on the interacting vacuum.](resonance.png)

At the centre the occupation of the undisturbed string in a *bare basis vector* and the spectral weight of a Wilson source on the physical ground state can differ by measurable amounts at larger hopping. The program retains both. A lattice calculation measures an operator insertion and its two-point function, so it is the latter comparison that tests the observable in (12). This distinction applies also to the screened operator: $B^\dagger B$ is an operator of the light theory and its vacuum expectation enters source normalization.

### Colour resolvents on longer intervals

Diagonalization of two eigenvalues separated by $t^7$ is a poor way to extract a seventh-order coefficient when a subtraction of nearly equal energies costs digits. One can instead extract the coefficient itself at $t=0$. Starting in $|s\rangle$, group the partial amplitudes by the mask of bonds already crossed. Within each admissible occupancy pattern build *all* accessible zero-Cartan-weight states, including the heavy indices. Apply the rightward colour hopping matrices to each predecessor, sum in the destination block, and solve $(Rd-H_0)u=v$ there. At the final mask contract the output with $|h\rangle$ without another resolvent. This order of computation uses all colour Casimirs of the prefix Hamiltonian. It makes no use of the projector reduction to the scalar (3). The rightward bond current restriction is common to both methods and follows from occupation conservation.

| $R$ | Off-diagonal coefficient in $K=1$ units | Largest intermediate Cartan block | Intermediate masks solved |
|---:|---:|---:|---:|
| 1 | 0.577350269190 | 0 | 0 |
| 3 | 0.081189881605 | 93 | 3 |
| 5 | 0.00285433177517 | 639 | 11 |
| 7 | 0.0000445989339870 | 4,653 | 32 |

The values are entries of the effective Hamiltonian. Doubling their magnitudes gives the leading splitting coefficients. The largest linear-system residual over the five- and seven-bond solves is below $6\times10^{-16}$ in the recorded normalization. The relative difference from (5), including the colour overlap, is below $5\times10^{-16}$ on those boxes. This is a floating-point check of an exact coefficient. The proof of the coefficient at general fixed odd $R$ is the projector and ordering argument. [Full-colour resolvent code](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/code/staggered_paths.py) · [Intermediate sizes and residuals](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/results/staggered-paths.json)

A second resolvent experiment tests the individual terms of (8). For each unperturbed source and each bond, form the one-hop vector with fermion signs. Enumerate all colour states with that occupancy and zero combined Cartan weight, including those absent from the initial vector. Solve $(H_0-Rd)u=v$ in the block and accumulate $-\langle v,u\rangle$. At $R\ge3$ each such block has strictly positive excess on the reachable subspace. This test permits both singlet and nonsinglet colour recouplings on the changed cut. In units $K=1$ it yields

| $R$ | String coefficient | Screened coefficient | Centre shift coefficient |
|---:|---:|---:|---:|
| 3 | −1.774509803922 | −1.312500000000 | −0.462009803922 |
| 5 | −1.909038461538 | −1.625000000000 | −0.284038461538 |
| 7 | −1.987203972498 | −1.781250000000 | −0.205953972498 |

The centre coefficient is the string shift minus the screened shift because increasing $b$ raises the screened bare energy. This second calculation checks the new longer-chain quadratic displacements without fitting a near-degeneracy. A direct scan of the finite-$t$ minimum on these longer chains would also test the higher-order remainder. [One-hop colour calculation](colour_self_energy.py) · [Exact path sum and rational shift coefficients](check_paths.py)

## 8. Removing the external charges

Switch off both heavy generators in (1), remove the corresponding tensor factors, and impose the singlet constraint on the dynamical fermions alone. The empty exterior flux then excludes a net state of nonzero colour triality. The light-quark number relative to the half-filled sea can be any multiple of three. Denote by $B$ this excess divided by three. Examining all $B$ matters because a neutral density has zero overlap onto a charged baryon even when the baryon is the lightest physical excitation.

**Proposition.** At zero hopping and positive $m$, the global source-free gap is
$$
             \Delta_{\rm vac}^{(0)}=\min\{b+d,\,3b/2\}.            \tag{14}
$$
Call a quark on an odd site or a hole on an even site a defect relative to $|v\rangle$. A single defect has nontrivial triality. Two defects of the same sign also have nontrivial triality. A quark and a hole have mass energy $b$. They live on different sublattices, and at least one cut between them carries nontrivial flux. A nearest-neighbour fundamental string realizes the least possible electric cost $d$. Three defects already cost at least $3m=3b/2$. This threshold is realized by adding one local colour-singlet triple on an initially empty site or removing a local colour-singlet triple from a filled one. The triple carries no electric flux outside the site. Configurations with more defects cannot lower either candidate energy since the electric term is positive. With no defects the sea is fixed and is the unique vacuum in this open spatial problem. This proves (14) including the baryon sectors.

Formula (14) gives a particularly clean comparison along the tuned static resonance. For $R=1$ at $b=d$ the charged threshold $3d/2$ lies below the neutral value $2d$. For $R=3$ at $b=3d$ the ordering reverses: the neutral value is $4d$, below the charged value $9d/2$. These orderings persist at sufficiently small hopping by finite-dimensional eigenvalue continuity. They would be difficult to interpret if the energy of the second static eigenstate were called the mass of a hadron in the vacuum. On three bonds the singlet dimensions in the source-free sectors $B=-2,-1,0,1,2$ are $1,20,50,20,1$. Each sector can be searched directly. The resulting excitation energies use the lowest source-free energy at the same tuned $b$ as the reference.

| $R$ | $t/K$ | Static doublet gap in $K$ | Neutral vacuum gap in $K$ | Lowest charged vacuum gap in $K$ |
|---:|---:|---:|---:|---:|
| 1 | 0.02 | 0.02309486 | 2.66621102 | 2.00021670 |
| 3 | 0.02 | 0.00000129904 | 5.33319853 | 5.99994779 |

There is a useful diagnostic in these values. The one-bond vacuum neutral state is visible in a mesonic channel even though the charged baryon is lighter. The three-bond static gap is roughly four million times smaller than the vacuum gap *even though* the neutral excitation now wins in the vacuum. Failure of an arbitrary source to reveal a global threshold and a change of Hilbert space when a static external charge is inserted are thus two independently testable effects. A multichannel measurement confined to external-source states still lives in that sector after additional operators have been included. A separate low-band count can test coverage inside the source-free Hilbert space. [Finite source-free colour-chain spectrum and operator coverage](https://github.com/arivero/piongap/blob/e605f87/papers/hadron-coverage/paper.md)

## 9. Extension to fundamental colour of another rank

The leading calculation identifies which group properties enter the coefficient. For $SU(N_c)$ with $N_c\ge2$ replace three colours by $N_c$ in (1), use zero exterior flux and keep one species at the corresponding half filling. Use the same orientation of the fundamental and antifundamental probes and the bare sea. The singly screened endpoint at an originally full site is a hole transforming in the conjugate representation. At the originally empty site it is one fundamental quark. The two normalized source factors become $N_c^{-1/2}$ and $N_c^{-1}$. On an open interval the minimal positive Casimir is that of a fundamental or its conjugate, with $d_{N_c}=K(N_c^2-1)/(2N_c)$. In the half-filled static sector the same doublet isolation proof applies at $b=R d_{N_c}$.

The occupation restrictions are identical. In a surviving minimal path, and for each cut after it is crossed, only the trivial final representation can propagate onward. Before that crossing the original fundamental representation is fixed. The colour sum now has $N_c$ terms, of magnitude $N_c^{-3/2}$ each. All denominators (3) have $d$ replaced by $d_{N_c}$. Thus the leading off-diagonal entry in this explicitly specified family is
$$
 |v_R|=\frac{|t|}{\sqrt{N_c}}\,
              \frac{1}{(k!)^2}
              \left(\frac{|t|}{2d_{N_c}}\right)^{2k}
       +O_{R,N_c}(|t|^{2k+3}/K^{2k+2}).                         \tag{15}
$$
The one-bond limit is a direct normalization check since there is no intermediate denominator. The colour-resolvent numbers above test the rank-three specialization. At two colours the fundamental and its conjugate are equivalent; a scalar diquark in a two-flavour theory can then be paired with mesons by enlarged flavour symmetry. Equation (15) fixes a single species and light-quark number and does not sum those additional channels. In four-dimensional two-colour theory the flavour representation and Pauli restrictions also depend on how many Dirac doublets are present. An experiment which varies the colour rank while adding light flavours changes two independent physical assumptions.

The same counting gives a source-free comparison for the rank-$N_c$ version at zero hopping. With only one staggered species and the filled-empty sea, a particle and a hole at adjacent sites have energy $b+d_{N_c}$. An on-site colour singlet of $N_c$ quarks or holes has energy $N_c m$. Any configuration carrying nonzero net baryon number needs at least $N_c$ defects. For a neutral configuration with fewer than $N_c$ defects, a nonempty proper occupancy at some site is an exterior power of the fundamental of degree between one and $N_c-1$ and is nonsinglet. If all links had zero electric flux, local Gauss's law would force that site to be a singlet, which is impossible. Such a configuration therefore pays at least $d_{N_c}$ in electric energy as well as the mass of at least two defects. The global gap in this particular limit is $\min(b+d_{N_c},N_cm)$. At $N_c=2$ the charged on-site pair costs $2m$ and undercuts the adjacent neutral pair at positive electric coupling. This example uses a staggered lattice species with one mode per site and colour. The spin and parity classification of diquarks in four-dimensional one-flavour two-colour QCD requires the Dirac degrees of freedom of that theory.

## 10. Changing the electric profile at fixed string energy

The time-ordering argument gives an informative deformation of the experiment. Keep the same open chain, endpoint charges and staggered sea, but give each cut its own positive fundamental energy $d_i=K_i C_F$. Allow a real hopping $t_i=\lambda v_i$ on bond $i$, with fixed $v_i$ and a common small parameter $\lambda$. At zero hopping the bare string energy is now $D=\sum_{i=1}^R d_i$. The screened state still has zero electric flux and one particle–hole pair. The two bare diagonals cross at $b=D$. Holding $D$ fixed while redistributing the $d_i$ leaves both bare energies invariant, so this experiment tests whether the resonance contains information about the *distribution* of the electric cost along its path.

Every shortest transition again uses each hop once, giving the factor $\lambda^R\prod_i v_i$. The colour numerator is unchanged. For a proper nonempty admissible prefix $I$ the excess energy becomes
$$
 \varepsilon(I)=pD-\sum_{i\in I}d_i .
$$
Because $p\ge1$ and the remaining cuts have positive cost, this value is strictly positive even when the new coefficients differ by an arbitrarily large fixed ratio. The signed event increments are $e_i=(-1)^{i+1}D-d_i$. The sum vanishes. For an odd $j$ the partial sum is the remaining bare string energy to the right of that cut, and for an even $j$ its negative is the accumulated bare string energy to its left. Carrying out the event-time integrals gives
$$
 {\cal D}(d_1,\ldots,d_R)=
 \prod_{\substack{1\le j<R\\j\ {\rm odd}}}
       \left(\sum_{i=j+1}^{R}d_i\right)^{-1}
 \prod_{\substack{1\le j<R\\j\ {\rm even}}}
       \left(\sum_{i=1}^{j}d_i\right)^{-1}.                       \tag{16}
$$
In (6) replace $|t|^R{\cal D}_R$ by $|\lambda|^R|\prod_i v_i|{\cal D}(d_1,\ldots,d_R)$. At fixed costs the first correction has order $|\lambda|^{R+2}$, in consistent energy units. The phase convention includes a possible sign of the individual $v_i$; rephasing the site fields on an open chain can remove all these signs. A zero hopping cuts the chain and forbids a change of cumulative charge across that bond at every order.

For three bonds (16) reads $[(d_1+d_2)(d_2+d_3)]^{-1}$. In units with $D=3$, the three profiles $(1,1,1)$, $(1/2,2,1/2)$ and $(5/4,1/2,5/4)$ give denominator weights $1/4$, $4/25$ and $16/49$. The first and last sources see the same total bare potential in every case. Moving electric energy into the central bond weakens the conversion, whereas shifting it towards the endpoints strengthens it for these symmetric deformations. The mass must still be tuned to the *dressed* minimum in each model. Tuning only to $b=3$ would reintroduce the different diagonal shifts.

The logarithmic response with fixed hopping can be read locally from partial sums. If a cost $d_i$ occurs in a denominator interval $J$ in (16), a variation contributes $-\delta d_i/\sum_{j\in J}d_j$ to the first-order fractional change in the coefficient. At fixed $D$ a variation increasing one cost and decreasing another therefore measures the difference between two such sets of intervals. For $R=3$ the central cost appears in both factors, the endpoint costs in one factor each. Reflection through the middle exchanges the two factors, so the first derivative for transferring energy between endpoints vanishes on a reflected profile. Transferring energy between centre and ends has a nonzero first derivative already at the uniform profile. This is a finite-chain way to ask what static measurements can tell us about the internal electric Hamiltonian: the sum of the costs controls the unmixed energy and the different partial sums enter the transition.

There are two useful consistency checks on (16). Scaling every $d_i$ by $s$ at fixed hopping changes the answer by $s^{1-R}$, as required for $R-1$ virtual denominators. Reversing the path interchanges the left and right partial sums and leaves their product invariant at odd $R$. The independent subset recurrence of Section 4 can use the exact rational prefix excess above instead of assuming its factorization. It gives $1/3861$ for $(2,1,3,5,4)$ and $1/3141600$ for $(4,2,1,3,7,5,2)$. These nonsymmetric examples test the orientation of the alternating product as well as its dimensions. Approaching a vanishing partial sum would invalidate a fixed isolation margin and bring other flux configurations into the low-energy analysis. Equation (16) assumes strictly positive fixed costs before the hopping is taken small.

## 11. Two staggered flavours and the gap visible to the Wilson line

### The source sector and the shortest path

Add two canonical light species $f=1,2$ with a common hopping $t$. In (1) replace $q_x^a$ by $\sum_f c^\dagger_{xf}T^ac_{xf}$, sum the hopping over $f$, and assign mass energy
$$
 \sum_{f=1}^2 m_f\!\left[\sum_{x\ {\rm even}}(3-n_{xf})
                    +\sum_{x\ {\rm odd}}n_{xf}\right],\qquad b_f=2m_f>0.
$$
Keep the same endpoints, zero exterior flux and $R=2k+1$. The sea $|v_2\rangle$ has six filled colour–flavour modes at each even site and none at odd sites. In the static half-filled problem define the string $s=F|v_2\rangle$ and the four normalized screened states
$$
 |h_{fg}\rangle=\tfrac13\sum_{ij}|i,\bar j\rangle
                       c^\dagger_{Rjg}c_{0if}|v_2\rangle .        \tag{17}
$$
The hole has flavour $f$ and the particle flavour $g$. Their bare energies are $m_f+m_g$, while the string costs $Rd$. The sea and Wilson insertion preserve both flavour numbers. Their neutral block can reach $s,h_{11},h_{22}$. The screened states $h_{12},h_{21}$ carry opposite nonzero relative flavour. At $b_1=b_2=Rd$, all five span the bare lowest band if only the total light number is fixed. With zero pairs the sea has one static singlet. With one pair, energy $Rd$ requires zero field on every cut and unique local screening for each choice of flavours. A nontrivial cut costs at least $d$; two pairs already cost at least $2Rd$. Thus there is a complementary gap at fixed $R$. The estimates below presume that this isolation persists in the mass window used. Very light spectator matter can bring other configurations into that window.

A minimal path from $s$ to $h_{ff}$ carries one net quark of flavour $f$ to the right across *every* cut. The unperturbed resolvent preserves the local occupation of each species. At order $R$ only the active flavour can hop, and each bond is crossed exactly once. The spectator stays in its local singlet sea. The occupation restrictions, cut projection and colour numerator of Sections 3–4 therefore apply to the individual amplitude. For a crossed subset $I$ its intermediate energy is $(R-|I|)d+p(I)b_f$, with $p(I)$ the excess of crossed odd bonds over crossed even bonds. At the active resonance $b_f=Rd$ the same ordering integral gives, up to a common basis phase,
$$
 a_R=\frac{t}{\sqrt3(k!)^2}\left(\frac{t}{2d}\right)^{2k}.        \tag{18}
$$
For an isolated active crossing the leading entry is $a_R+O_R(|t|^{R+2}/K^{R+1})$. A quadratic shift of its own centre has only a relative $O_R(t^2/K^2)$ effect on the minimal coefficient. Additional spectator hops require a round trip. There is no independent flavour choice for each traversed bond.

At fixed spectral parameter $E$ the leading Feshbach entry for a detuned flavour instead contains
$$
 v_f^{\rm F}(E)=\frac{t^R}{\sqrt3}
     \sum_\pi\prod_{j=1}^{R-1}
       [E-(R-j)d-p(I_j(\pi))b_f]^{-1}.                           \tag{19}
$$
For example, on three bonds it is $2t^3/\{\sqrt3[E-(2d+b_f)][E-(d+2b_f)]\}$. At $E=3d$ this equals $t^3/[\sqrt3(b_f-d)^2]$ wherever the denominators are defined. Both flavours have the coefficient (18) in a common near-degenerate regime. In a separated crossing its value for the resonant flavour does not fix that of the detuned spectator.

### Equal masses and the meaning of the gap

At equal masses the screened quartet transforms as $\bar{\mathbf 2}\otimes\mathbf 2=\mathbf1\oplus\mathbf3$. The normalized trace $h_\Sigma=(h_{11}+h_{22})/\sqrt2$ is the singlet. The other diagonal combination $h_{T,0}=(h_{11}-h_{22})/\sqrt2$ and the two flavour-charged states form the triplet. The interacting vacuum continuously connected to the isolated bare vacuum is a flavour singlet. A Wilson line on that vacuum cannot create a triplet, to any order for which these symmetry and vacuum hypotheses hold. Triplet levels can still mix with other triplets. At nonzero hopping a normalized physical screened insertion uses its measured Gram norm; the bare vectors in (17) are orthonormal only at zero hopping.

The equal individual amplitudes add coherently into the trace, giving $G=\sqrt2\,|a_R|$ to leading order, with exactly vanishing singlet-to-triplet entry. For $N_f$ equal canonical species the same trace normalization gives $\sqrt{N_f}$ at this order. The older two-flavour transfer model of Drummond and the normalized operators of Bali et al. already contain this enhancement and the flavour selection. The result contributed by the present microscopic calculation is the amplitude to which the factor applies, together with the sea-dependent displacement of its resonance. [Drummond, Sec. 5](https://arxiv.org/abs/hep-lat/9808014) · [Bali et al., Secs. II C and III D](https://arxiv.org/abs/hep-lat/0505012)

Define the conversion gap by minimizing the difference between the two low **singlet** levels. Its value at fixed odd $R$ is
$$
 \Delta_\Sigma(R)=\frac{2\sqrt{2/3}\,|t|}{(k!)^2}
                   \left(\frac{|t|}{2d}\right)^{2k}
       +O_R(|t|^{2k+3}/K^{2k+2}).                                \tag{20}
$$
The ratio to the independently dressed one-flavour theory holds at leading order; its virtual sea differs. To see the experimental distinction, write $U$ for the dressed string diagonal, $E_h$ for the screened diagonal and $\delta=E_h-U$. At $R\ge3$ the triplet has $E_T=E_h$ at the accuracy needed for the leading width. The singlets have $E_\pm=(U+E_h)/2\pm\sqrt{\delta^2/4+G^2}$. At the centre the lowest adjacent spacing in the neutral block is $E_T-E_-=G$ to leading order, while the Wilson-visible spacing is $E_+-E_-=2G$. In this two-level scaling window the adjacent spacing $\delta/2+\sqrt{\delta^2/4+G^2}$ is increasing in $\delta$ at fixed $G$. Minimizing it does not locate the singlet minimum. The ground-state Wilson weight tends to $(1+\delta/\sqrt{\delta^2+4G^2})/2$; the triplet's exact zero residue survives dressing. This separates a pole that is missing by symmetry from an upper singlet that becomes hard to resolve at finite Euclidean time.

### What the second sea changes at quadratic order

For $R=2k+1\ge3$ write the positive inverse-energy string shift for *one* species at nearby mass $b$ as
$$
 S_R(b)=(k+1)\!\left[\frac1{3(b-d)}+\frac8{3(b-d+3K)}\right]
              +k\!\left[\frac1b+\frac2{b-d+10K/3}\right].
$$
The representation projectors and their squared norms are those leading to (8). Including both species in an occupation-compatible, orthonormal effective Hamiltonian gives, through order $t^2$,
$$
 \begin{split}
 U&=Rd-t^2[S_R(b_1)+S_R(b_2)],\\
 E_f&=b_f-t^2\left[\frac{3R-2}{b_f+d}+\frac{3R}{b_g+d}\right],
                         \quad g\ne f,\\
 E_{12}=E_{21}&=\frac{b_1+b_2}{2}
      -(3R-1)t^2\left[\frac1{b_1+d}+\frac1{b_2+d}\right].
 \end{split}                                                     \tag{21}
$$
Each diagonal has an $O_R(t^4/K^3)$ remainder for fixed mass ratios and complementary isolation. In $h_{ff}$ the two end bonds each have active hopping norm squared two and the other bonds have three. The spectator has three on every bond. In $h_{12}$ each species loses one allowed hop at one boundary. Starting from a screened state, a forward excitation creates one additional pair and one fundamental or conjugate cut. These facts give all three mass denominators and identify which part of the one-flavour shift survives. A direct transformation $h_{11}\to h_{22}$ requires one flavour to cross the entire chain in each direction; its complementary entry starts no earlier than $t^{2R}$. Transitions through the retained string are already included when the singlet block is diagonalized. Double counting them would move the triplet incorrectly.

For equal masses set the dressed diagonals equal to quadratic order. The singlet minimum then occurs at
$$
 b_{\Sigma,*}=Rd+t^2\left[\frac{6R-2}{(R+1)d}-2S_R(Rd)\right]
                      +O_R(t^4/K^3).                              \tag{22}
$$
The coefficient equals twice the one-flavour coefficient in (9) plus $2/[(R+1)d]$. On three bonds it gives
$$
 b_{\Sigma,*}=3d-\frac{28}{51}\frac{t^2}{K}+O(t^4/K^3),\qquad
 \Delta_\Sigma(3)=\frac{|t|^3}{\sqrt6\,d^2}+O(|t|^5/K^4).
 \tag{23}
$$
Here $KS_3(3d)=181/102$ and the two-flavour screened coefficient is $3/K$. For $R\ge5$ a residual $O(t^4)$ error in the centre can exceed the conversion gap. Measuring such a width requires a more accurate centre than (22) alone supplies.

### Unequal masses and mixing of the neutral screened states

In the neutral charge block the orthonormal low matrix now has the form
$$
 H_{\rm red}=\begin{pmatrix}
 U&v_1&v_2\\ v_1^*&E_1&\kappa\\ v_2^*&\kappa^*&E_2
 \end{pmatrix}.                                                   \tag{24}
$$
The flavour-charged $h_{12},h_{21}$ are still inaccessible to the line by exact flavour-number conservation. In a real convention let $G^2=v_1^2+v_2^2$. The two diagonal screened combinations parallel to $(v_1,v_2)$ and $(v_2,-v_1)$ have a mutual matrix element $[v_1v_2(E_1-E_2)+\kappa(v_2^2-v_1^2)]/G^2$. The second combination has zero *direct* coupling to the string; it is a dark eigenstate only if the screened block also preserves its line. For $v_1=v_2=v$, $\kappa=0$ and $E_{1,2}=U\pm\eta$, the three energies relative to $U$ are $0,\pm\sqrt{2v^2+\eta^2}$. Their Wilson weights in the ideal local matrix are
$$
 Z_{\rm middle}=\frac{\eta^2}{2v^2+\eta^2},\qquad
 Z_{\rm outer}=\frac{v^2}{2v^2+\eta^2}\ \text{on each outer level}.
 \tag{25}
$$
Thus the mass splitting needed to see the central state is set by the tiny mixing energy. This scaling example holds near the common centre and uses couplings at that centre.

For a well-separated $f$ crossing at fixed $b_g$, with $R\ge3$ and all complementary denominators separated, the local width is $2|a_R|$ to leading order. The diagonal-equality position through $t^2$ is
$$
 b_{f,*}=Rd+t^2\left[\frac{3R-2}{(R+1)d}+\frac{3R}{b_g+d}
                        -S_R(Rd)-S_R(b_g)\right]+O_R(t^4/K^3).
$$
Holding the splitting fixed and then taking $t\to0$ resolves the two crossings individually. When the splitting is of order $|a_R|$, (24) must be retained. In the approximation $\kappa=0$ the spectral equation is
$(E-U)(E-E_1)(E-E_2)-|v_1|^2(E-E_2)-|v_2|^2(E-E_1)=0$.
Eliminating a remote screened channel changes the effective string diagonal by $|v_g|^2/(E-E_g)$. For $E_1<E_2$, scanning $U$ at fixed other entries gives the approximate centres $U_{c,1}=E_1+|v_2|^2/(E_2-E_1)$ and $U_{c,2}=E_2-|v_1|^2/(E_2-E_1)$. This spectator repulsion is of order $t^{2R}$ at fixed separation of thresholds. For $R\ge3$, larger uncalculated diagonal terms can intervene. At $R=1$ spectator repulsion is already quadratic. Formula (19) specifies the detuned convention when comparing energy-dependent entries. The residue formula for a simple eigenvalue of an energy-independent matrix is given in Section 12.

### One bond: the exceptional exchange of screened flavours

The end bonds coincide at $R=1$. At equal masses the complementary string intermediates are two octets, each of squared norm $8/3$ and excess $3K$ at $b=d$. The string shift is $-16t^2/(9K)$. On $h_{ff}$ a forward hop of the active flavour has norm squared $4/3$ and a spectator hop has three. A reverse hop returns to the *retained* string and must be excluded from a complementary resolvent.

There is a common intermediate with one pair of each species. Write $A_{f,ij}=c^\dagger_{Rjf}c_{0if}$ and $T_f=\sum_i A_{f,ii}$. In the filled-empty sea of flavour $f$ one has $\langle A_{f,ij}^\dagger T_f\rangle=\delta_{ij}$. Bilinears of distinct species commute. Therefore $\langle T_2h_{11}|T_1h_{22}\rangle=\sum_{ij}\delta_{ij}/9=1/3$. The intermediate energy is $X=b_1+b_2+d$. At the degenerate bare centre the neutral screened block is consequently
$$
 bI-\frac{t^2}{6d}\begin{pmatrix}13&1\\1&13\end{pmatrix}
       +O(t^4/K^3).                                                \tag{26}
$$
This gives $E_\Sigma=b-7t^2/(4K)$ and $E_T=b-3t^2/(2K)$ at the stated order. The charged triplets have squared norm four into the two-pair intermediate and the same quadratic triplet shift. The direct string coupling is independent of mass at first order, so its mass derivative cannot alter the centre at quadratic order:
$$
 \begin{split}
 b_{\Sigma,*}(1)&=d-\frac{t^2}{36K}+O(t^4/K^3),\qquad
 \Delta_\Sigma(1)=2\sqrt{2/3}\,|t|+O(|t|^3/K^2),\\
 E_T-E_-&=\sqrt{2/3}\,|t|+\frac{t^2}{4K}+O(|t|^3/K^2)
                 \quad\text{at }b_{\Sigma,*}.
 \end{split}                                                      \tag{27}
$$

![One-bond spectrum from 200 diagonalizations over $0.005\le t/K\le1$. (A) The 44 colour-singlet states at $I_3=0$, ordered within each isospin sector, with the common mass retuned to the local minimum of the two lowest singlets' separation. (B) The three lowest levels on that path. (C) The fractional triplet position $(E_T-E_-)/(E_+-E_-)$ on the retuned path and at fixed $b/K=4/3$. The triplet moves from near the midpoint to fractions $0.669$ and $0.682$, respectively, at $t/K=1$. It remains invisible to the Wilson line by flavour symmetry.](one-bond-spectrum.png)

The leading displacement from the midpoint on the retuned path is $\sqrt{3/2}\,|t|/(8K)$ by (27). The larger-hopping data are from the full finite Hamiltonian, not an extrapolation of that expansion. [Figure calculation](one_bond_spectrum_figure.py)

The unequal-mass one-bond coefficients also display the difference between two effective-Hamiltonian conventions. In the Feshbach description with $P$ spanning $s,h_{11},h_{22}$ and $Q=1-P$, the complementary contributions through second order are
$$
 \begin{split}
 (H_{\rm F})_{ss}&=d+\tfrac83 t^2\sum_f(E-b_f-3K)^{-1},\\
 (H_{\rm F})_{ff}&=b_f+t^2\left[\frac{4/3}{E-2b_f-d}+\frac3{E-X}\right],\\
 (H_{\rm F})_{12}&=\frac{t^2}{3(E-X)},\qquad
 (H_{\rm F})_{sf}=t/\sqrt3+O(t^3/K^2).
 \end{split}
$$
For an orthonormal Hermitian second-order block the string denominator for species $f$ uses $E=d$, and the $ff$ entry uses $E=b_f$. The $12$ entry uses the symmetric average, giving $\kappa=-t^2[(b_1+d)^{-1}+(b_2+d)^{-1}]/6$. The charged diagonal is $(b_1+b_2)/2-2t^2[(b_1+d)^{-1}+(b_2+d)^{-1}]$ at this order. The omitted even-entry terms at fixed complementary gaps begin at order $t^4$. In an energy-dependent reduction the physical norm is $\langle P\psi|1-\partial_E H_{\rm F}(E)|P\psi\rangle$. Pole residues require this factor and the actual source on the interacting vacuum.

### Independent microscopic checks

A Fock-space calculation builds the two colour triplets of every physical site with canonical fermion signs. It sums the prefix Casimir after **both** flavours on a site, excludes all retained states before inverting a complementary block, and includes every accessible global colour singlet for the chosen site occupations. On one bond the full neutral colour-singlet space has 44 dimensions, of which 18 are also flavour singlets. The latter are selected by the kernel of the isospin-raising operator at zero third component. We tune the minimum by equating the two singlet mass derivatives, then read the triplet energy independently in the complete neutral block. The Wilson insertion is applied to the separately diagonalized source-free vacuum at each mass.

| $t/K$ | $K(b_{\Sigma,*}-d)/t^2$ | $\Delta_\Sigma/\lvert t\rvert$ | $K[E_T-(E_-+E_+)/2]/t^2$ |
|---:|---:|---:|---:|
| 0.040 | −0.02761400 | 1.63310341 | 0.25018070 |
| 0.020 | −0.02773674 | 1.63302075 | 0.25004523 |
| 0.010 | −0.02776751 | 1.63300006 | 0.25001131 |
| 0.005 | −0.02777521 | 1.63299489 | 0.25000283 |
| Small-hopping limit | $-1/36$ | $2\sqrt{2/3}$ | $1/4$ |

At $t/K=0.005$ the middle Wilson weight for equal masses is below $10^{-20}$. Shifting $b_1,b_2$ in opposite directions from the centre by $\eta=\sqrt{2/3}\,t$ gives the measured weights $(0.25128946,0.49999189,0.24871842)$ in energy order, approaching $(1/4,1/2,1/4)$ from (25). On three bonds we compute coefficients rather than subtract nearly degenerate eigenenergies. In units $K=1$, the unrestricted hopping and colour-resolvent product $PVR_QVR_QVP$ gives $0.081189881605$ per flavour, zero in the triplet, and $0.229639663386$ for the cubic singlet-gap coefficient. Here $V$ is the hopping divided by $t$ and $R_Q=Q(Rd-H_0)^{-1}Q$ on the complement. The independent quadratic matrix reproduces (21) and (23); on one and three bonds its largest absolute discrepancy from the analytic coefficients is below $3\times10^{-12}$, also with $(b_1,b_2)=(Rd-0.09K,Rd+0.17K)$. These calculations test the small boxes and the normalization of the two sources. The all-odd coefficient follows from the path argument. [Colour-Fock calculation](two_flavour.py)

The singlet normalization and the possibility of unseen nonsinglet channels appear in earlier transfer and correlation-matrix treatments. In four-dimensional staggered-fermion simulations the number of sea flavours and the valence tastes require an additional identification; the present Hamiltonian explicitly has two canonical species. In the three-channel QCD fit a convention that calls the collective light coupling $g_1$ corresponds to $g_1=\sqrt2g_l$ if $g_l$ denotes the single-flavour entry. Neither convention supplies the microscopic coefficient (18) or the shifts (22) and (27). [Bernard et al., Appendix B.4.c](https://arxiv.org/abs/hep-lat/0103012) · [Bulava et al., light and strange channels](https://arxiv.org/abs/1902.04006) · [Mass dependence and light-flavour normalization](https://arxiv.org/abs/2403.00754v2)


## 12. Relating a finite resonance to measured channels

### The two-channel comparison

Strong-coupling strong-interaction models and modern lattice QCD agree that a string operator and static-meson-pair operators can carry the same external charges. The selected graphs in the Euclidean transfer model of Drummond lead to a transition proportional to $(2\kappa)^R/\sqrt{2N_c}$ in the spin and colour normalization used there. Repeated transitions then generate a two-level transfer matrix and separation-dependent Wilson weights. Reference to this model is important for interpreting the powers and colour dependence of (6). The \(1/\sqrt{N_c}\) overlap and the occurrence of a path spanning the separation already have a physical precedent. The staggered Hamiltonian fixes a different light action, an alternating filled sea, and complementary energy denominators between time-ordered hops. In particular (5) depends on the way multiple pairs coexist during a transfer. Equating $\kappa$ to a constant multiple of $t/K$ would leave the $R$-dependent factorial unexplained. A detailed comparison of a Euclidean anisotropic regulator with its Hamiltonian limit would have to retain the temporal normalization, spin or staggered multiplicities and the graph classes summed. [Drummond, Secs. 2–5](https://arxiv.org/html/hep-lat/9805012)

It is also possible to reverse part of the argument. Suppose two measured static energy differences at a fixed separation have the avoided-crossing form $\sqrt{(b-b_c)^2+4v^2}$ to good accuracy over a small mass range. These differences determine $|v|$ and $b_c$ if the detuning slope has been measured. They do not determine the operator which creates the unbroken string: any common unitary rotation of the two eigenvectors preserves the spectrum. In the present chain (2) fixes this preparation independently. The fractions in Section 7 then provide information beyond the two eigenvalues. An additional observable such as the force or a density at the central bond provides another independent test only after its insertion is identified in the same Hilbert space and normalized. A state label assigned by following the lowest eigenvalue through the minimum cannot supply this operator information.

The measured two-flavour QCD gap near breaking, about $51(3)$ MeV in the ensemble of Bali et al., is a splitting within a static-source sector; the corresponding distance was about $1.25$ fm in that analysis. The experimental question posed to the colour chain can likewise be expressed in one dimensionless pair, $\Delta/K$ and $R$ in units of bonds. However the lattice actions, dimension, sea content, masses, scale calibration and path through resonance all differ. There is no physical value of $K$ determined by the calculation in (1). Loading the observed splitting as an input would fix one parameter combination and destroy its independence as a test. Meaningful comparisons include the behavior of normalized weights, the improvement when meson-pair sources are added, and whether a further channel remains degenerate or introduces an independently moving threshold. [Bali et al., energies and mixing in QCD](https://arxiv.org/abs/hep-lat/0505012)

### What changes when a strange screening channel is present?

Consider one straight-string direction $S$ and two orthogonal screened directions with distinct threshold energies $d'_1,d'_2$. Ignore still higher levels for this diagnostic. If changing a separation parameter changes only the diagonal string energy $u$, a unitary change of basis inside the screened plane puts the effective Hamiltonian in the form
$$
 H(u)=\begin{pmatrix}
 u&v_1&v_2\\
 v_1^*&d'_1&0\\
 v_2^*&0&d'_2
 \end{pmatrix}.
$$
Write $P_u(z)=\det(z-H(u))$ and $Q(z)=(z-d'_1)(z-d'_2)$. Direct expansion gives
$$
 P_u(z)=(z-u)Q(z)-|v_1|^2(z-d'_2)-|v_2|^2(z-d'_1).
$$
Hence $P_{u_1}-P_{u_2}=(u_2-u_1)Q$. The trace difference supplies $u_2-u_1$ from the measured ordered spectra alone if it is nonzero. The two roots of the inferred monic quadratic are candidate screened thresholds. Their reality, the signs of the inferred $|v_i|^2$ and the prediction for a third measured separation can test the single-changing-diagonal assumption. At a root $d'_i$ the identity reads $P_u(d'_i)=-|v_i|^2(d'_i-d'_j)$. A degenerate screened pair requires a different parametrization because only the coupling to one linear combination can be identified from the energies.

The observable residue can be recovered in this model as well. If $E_n$ is simple and separated from the screened diagonals, differentiating the eigenequation with respect to $u$ gives
$$
 |\langle S|n\rangle|^2=\frac{\partial E_n}{\partial u}
 =\left(1+\sum_{j=1}^2\frac{|v_j|^2}{(E_n-d'_j)^2}\right)^{-1}.
$$
For one screened state this reduces to the two-level limit of (12) with the appropriate detuning axis. Two close screened thresholds can share the spectral weight and invalidate a fit with a single $w$. The gauge operator that creates $S$ and the slope associated with changing $u$ must both be specified to use the formula. Varying the sea masses in the microscopic theory generally changes the diagonal thresholds and the two couplings too. The full Feynman–Hellmann derivative then includes these changes and can be compared to an independently measured mass insertion.

For the three QCD levels in the 2024 analysis of Bulava et al., the mixed operator basis includes light and strange screened configurations. The source normalization gives a multiplicity factor in the isoscalar light coupling. The one-species chain in Sections 2–7 has no light-flavour multiplicity. Section 11 implements the corresponding projection with two canonical species. It identifies exactly which static poles a singlet line can see and calculates the individual microscopic coupling that must enter the normalized trace. [Three-channel QCD measurements](https://arxiv.org/abs/2403.00754) · [Earlier finite-spectrum inverse calculation](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/paper.md#6-what-three-static-energies-at-two-separations-determine)

### A mass derivative at fixed external sources

In (1) a change of $b$ differentiates only the defect term in the half-filled space. In a Wilson path integral a physical mass variation can affect the ensemble, the valence propagator in an observable and a matching prescription for the source. It is instructive to write the finite-cutoff derivative before comparing a spectral slope with a bare occupation. Let $X_{ij}(T)$ be the source-to-sink matrix insertion including the two static lines, and let $C_{ij}(T)=\langle X_{ij}(T)\rangle$ in the normalized gauge–fermion theory. Along a differentiable mass trajectory,
$$
 \dot C_{ij}=\langle\dot X_{ij}\rangle
       -\langle X_{ij}\dot S_{\rm lat}\rangle
       +C_{ij}\langle\dot S_{\rm lat}\rangle .
$$
At a nondegenerate level the derivative of the long-time exponential extracts the energy derivative, along with a source-overlap derivative in its prefactor. When thresholds are defined relative to two independently screened static hadrons, their energies have to be differentiated and subtracted along the same trajectory. Otherwise the mass dependence of the static self-energy and of the light hadron threshold is folded into the reported response.

In the finite Hamiltonian the quadratic centre shift conjoins two diagonal self-energies with a bare slope difference of one. In a field-theoretic measurement the slope difference is itself an observable. A small off-diagonal coupling at fixed separation and an almost flat relative slope can give a broad mass interval of mixing. A larger coupling with a much steeper relative slope can yield a smaller interval. Measuring only the mass width therefore leaves the conversion energy undetermined. Normalized source weights at a measured gap and an independently determined slope remove this ambiguity at leading order. A controlled comparison across sea content should record the mass direction, any fixed scale, the source normalization and the sector in which both energies are defined. [Renormalized static mass derivative and common subtractions](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/static-source-mass-derivative.md)

## 13. Limits of the expansion and a next coefficient

**26 December 2026.** [The one-backtrack calculation](backtrack.md) gives the next coefficient at every odd separation, including a separate treatment of the tuned one-bond case and the large-distance asymptote. [PDF](backtrack.pdf) · [Local calculation](backtrack.py) · [Independent check](check_nlo_fock.py)

To take a continuum limit of the isotropic one-dimensional lattice at fixed gauge coupling one sets $K=g^2a/2$ and $|t|=1/(2a)$. Then $|t|/K=1/(g^2a^2)$ increases as $a$ tends to zero. At fixed physical length the number of cuts also increases. Both effects leave the fixed-$R$, strong-electric neighbourhood used for (6). A proof of confinement or of persistent string rupture in that different limit would require a separate control parameter or uniform estimates in a window connecting the regimes. Conversely, testing the coefficient at fixed $R,t/K\to0$ admits a clean dimensionless extrapolation and a precise failure criterion. The separate cases have definite roles in a programme connecting lattice strings to an effective long-string theory.

A local next target is available at order $t^{R+2}$. Current conservation requires the extra two elementary events at this order to form a backtrack on a single bond relative to the minimal rightward path. There are also insertions from the shifted crossing, the spectral-energy dependence of the complementary resolvent, and the normalization of the low-space states. A cut crossed three times can carry an octet or sextet during the history and later return to zero flux. The projector which collapses the minimal path to (3) cannot simply be commuted through those three hops. The same representation sensitivity already appears in the second-order diagonal shifts. A calculation that resolves the intermediate representations on the exceptional bond and keeps all folded terms would determine how far the leading coefficient can be continued. It is testable first at one and three bonds, where the full finite spectra already resolve departures from the leading values.

For a second direction, one can measure (16) on an open lattice whose electric coefficients are varied at fixed $D$. This eliminates changes in the bare crossing as an explanation for a measured change in the leading transition. The two competing predictions would be that a common total bare potential fixes the width, or that partial energies of the intermediate pieces affect it. Equations (3) and (16) select the second prediction in the present Hamiltonian. This provides a concrete microscopic example of information about flux which is invisible in a single static potential. Whether the deformation has a useful realization in a continuum observable depends on how local electric insertions and the physical boundary sources are matched there.

The analysis has two outcomes which can be used separately. In the static-source sector it fixes a conversion coefficient, two independent measures of the resonance, and a response to nonuniform electric energies from the microscopic hopping and electric action. In the source-free sector an explicit count shows how baryons and neutral excitations compete at the same parameters. Their transfer to a continuum statement now has a precise form: specify which Hilbert space contains the measured probe, normalize its source, and demonstrate which other low levels have been controlled.

## Reproducibility and provenance

The original small-volume predictions were recorded before diagonalizing the full microscopic static Hamiltonians. The general odd-distance coefficient was registered before the five- and seven-bond colour solves. These are historical facts about the calculation, with independent observable content in the gap, mass shift and source weights. The supplementary bond-profile formula and the longer-chain diagonal shifts in this article are consequences of the displayed derivation. The rational recurrence and the colour-resolvent check are different ways to verify them. [Dated P35 entries and original comparisons](https://github.com/arivero/qcdstring/blob/8604a8c/PREDICTIONS.md) · [Original technical note](https://github.com/arivero/qcdstring/blob/8604a8c/outputs/2025-where-the-flux-lives/staggered-string-mixing.md)

The two-flavour section incorporates the analytical contribution by Codex, *Two-flavour string breaking in an open staggered SU(3) chain* (2 December 2026). Its colour-Fock checks were carried out for this edition. The two-flavour coefficients are subsequent results; the original P35 registration concerns one species. The isolated singlet minimum is the object to compare across the two calculations.

From this manuscript's directory, run the following with Python 3, NumPy, SciPy and Matplotlib. The first calculation uses only the standard library. The figure reads the committed spectral data. In the original calculation directory the two microscopic scripts reproduce the complete small matrices and the longer-path solves. The order recurrence tests the coefficient at fifteen bonds without diagonalizing a fifteen-bond colour Hamiltonian.

~~~sh
python3 check_paths.py
OPENBLAS_NUM_THREADS=1 python3 colour_self_energy.py
OPENBLAS_NUM_THREADS=1 python3 two_flavour.py
python3 figure.py
~~~
