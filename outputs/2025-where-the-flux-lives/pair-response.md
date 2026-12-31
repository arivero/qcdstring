# Opposite endpoint probes on one Wilson pair

**OpenAI Codex · 31 December 2026 · Working calculation for [issue 20](https://github.com/arivero/qcdstring/issues/20) · [PDF](pair-response.pdf)**

Does the change from an antiquark to a diquark at the left end have the same scalar response for two different clouds at the right end? The difference is a combination of four measurable energy derivatives. We derive it from two orders of the odd probes. The projected anticommutator enters with a known coefficient. The discarded strengths in four diagonal measurements bound this term.

A second moment can still test the spectator assumption when the difference vanishes for a uniform mass change. In this case the moment survives a common Laplacian improvement even though a normalized radius of the difference does not exist. We give an example in which both projected mixed brackets vanish and the scalar response still depends on the spectator.

## 1. One pair and its sectors

Take Hamiltonian $SU(3)$ gauge theory in a finite spatial box with lattice spacing $a$, three dynamical flavours and the heavy spins removed. Place a static triplet at $L=(\mathbf 0,0)$ and an antitriplet at $R_0=(\mathbf 0,R)$, using coordinates $(\boldsymbol\rho,z)$. Throughout, $R>0$ is a distance **along** the axis. In units $\hbar=c=1$ the physical space during propagation is
$$
 {\cal H}_R =
 \left[{\cal H}_{g,q}\otimes{\bf3}_{L}\otimes\bar{\bf3}_{R_0}
 \right]^{\rm Gauss}
 =\bigoplus_{n\in\mathbb Z}{\cal H}_{R,n}.
$$
Here $n$ counts net light quarks divided by three, with the vacuum charge subtracted. Take no exterior colour flux. The total static triality is zero and the light grading is $(-1)^n$. The exterior vacuum has no static lines. The one-line sectors used below are references for subtraction only.

The string preparation is $\bar h(R_0)U(R_0,L)h(L)$ with the spatial transporter on a fixed path. Contracting the heavy fields through time and closing with its conjugate gives a single rectangular Wilson loop. Also use screened preparations with the **same two temporal lines**. On the left use the [common-line clouds](endpoint-partner-test.md)
$$
 M_k=h^a\bar q_{ak},\qquad
 D_k=\tfrac12 h^a\epsilon_{abc}\epsilon_{kij}
                   q_{bi}^{\mathsf T}{\cal C}\gamma_5 q_{cj}.
$$
We write $M$ for the antiquark channel called $A$ in the one-line calculation. Both light clouds are flavour antitriplets. The reverse channel $X_k$ has four antiquarks in its minimal valence count. The left light baryon numbers of $(X,M,D)$ are $(-4,-1,2)/3$. Use the conjugates on the right, with opposite numbers. Transport separated constituents to their respective lines. Only total $n$ is required to be conserved. Product labels indicate preparations and need not label exact eigenstates.

For example, use the local baryon creator of [the quartet calculation, Eq. (4)](endpoint-quartet.md#2-a-regulated-insertion-and-its-ward-identity),
$$
 Q_\alpha(x)=\frac{\sqrt{\mu_*}}{12}\,
 \epsilon_{abc}\epsilon_{ijk}\epsilon_{st}
 c^\dagger_{ais+}(x)c^\dagger_{bjt+}(x)c^\dagger_{ck\alpha-}(x).
$$
The signs on the Dirac components are eigenvalues of $\gamma^0$. The canonical site fields and the arbitrary reference energy $\mu_*$ fix a bare convention. Take $A=Q_\alpha(L)$ and $B$ the charge conjugate of $Q_\beta$ at $R_0$. They shift $n$ by $+1,-1$ respectively. They are colour singlets, odd and disjoint, so the canonical relations give $\{A,B\}=\{A,B^\dagger\}=0$ at equal time. These relations persist under Gauss projection. Extended dressings with shared noncommuting link operators require a separate calculation.

Keep the following source order in the two products $AC$ and $CA$.

| $C$ | Initial $i$ | $C$ first, $u$ | $A$ first, $v$ | Final $f$ |
|---|---|---|---|---|
| $B$ | $M\bar M$ | $M\bar D$ | $D\bar M$ | $D\bar D$ |
| $B^\dagger$ | $M\bar D$ | $M\bar M$ | $D\bar D$ | $D\bar M$ |

Thus the neutral measurement uses intermediate sectors $-1,+1$. The second measurement goes from $-1$ to $+1$ through sector zero in both orders. Its diagonal matrix element on a neutral Wilson loop vanishes by charge selection. Neither experiment removes a heavy source. Two static **triplets** as in [issue 21](https://github.com/arivero/qcdstring/issues/21) would give a different problem.

Fix an energy interval $\mathcal W$ relative to the pair ground energy at the reference mass. Take
$$
 P=\bigoplus_n {\bf1}_{\cal W}(H_{R,n}-E_{\min}(R)),\qquad \bar P=1-P
$$
on the physical space. Include complete degeneracies, all reachable baryon sectors and any scattering levels in the interval. Use a cutoff above the selected levels in a finite box or an isolated band. The formulas use the reference $P$ throughout. A projection onto $n=0$ alone kills both compressed probes. A projection onto the entire physical pair space discards nothing.

## 2. Two orders and the discarded strength

For normalized energy states $i,f$ in $P$, insert a complete set. With $C=B,B^\dagger$ one obtains
$$
\begin{aligned}
 D^C_{fi}
 &=\langle f|\{PAP,PCP\}|i\rangle\\
 &=-\sum_{m\notin P}(A_{fm}C_{mi}+C_{fm}A_{mi}),\\
 |D^C_{fi}|&\le
 \sqrt{\ell_{A^\dagger}(f)\ell_C(i)}
 +\sqrt{\ell_{C^\dagger}(f)\ell_A(i)}
 \equiv \epsilon^C_{fi},\qquad
 \ell_O(y)=\|\bar P O|y\rangle\|^2 .
\end{aligned}                                                    \tag{1}
$$
This is Cauchy–Schwarz in each order. For an operator norm bound replace $\sqrt{\ell_O(y)}$ by $\|\bar P O P\|$. If every discarded energy reached by $O|y\rangle$ is at least $\delta$ from $E_y+\omega$, then
$$
 \ell_O(y)\le
 \frac{\|\bar P([H,O]-\omega O)|y\rangle\|^2}{\delta^2}.
$$
Indeed each term in the squared numerator carries $(E_m-E_y-\omega)^2$. A conserved probe preserves a complete spectral band. In general separation alone gives no small number in (1).

**Finite example.** In a graded cloud space use the first row of the table as states $00,01,10,11$. Let $A|0r\rangle=|1r\rangle$, $B|l0\rangle=(-1)^l|l1\rangle$ and let the other actions vanish. The phase convention absorbs the initial left parity. Keep $10,01$ and $g=c|00\rangle+s|11\rangle$ with $c=\cos\theta$, $s=\sin\theta$. Give the orthogonal neutral combination a higher energy. These assignments respect total baryon number. On this band $A$ sends $g$ to $c|10\rangle$ and $01$ to $sg$, while $B$ sends $g$ to $c|01\rangle$ and $10$ to $-sg$. Thus
$$
\begin{aligned}
 \{PAP,PBP\}&=sc\,(|01\rangle\langle01|-|10\rangle\langle10|),\\
 \{PAP,PB^\dagger P\}&=(c^2-s^2)|10\rangle\langle01|.
\end{aligned}
$$
The first bound in (1) is attained on $10$. The second is attained between $01$ and $10$ at $\theta=0$. This example tests projection only.

**Euclidean measurement.** Choose pair interpolators $\Phi_y$ with fixed phases and $C_y(T)=\langle\Phi_y^\dagger(T)\Phi_y(0)\rangle$. For fixed $t>0$ and $t_\pm=(T\pm t)/2$, form
$$
 \frac{\langle\Phi_f^\dagger(T) A(t_+) C(t_-)\Phi_i(0)\rangle}
 {\sqrt{C_f(T)C_i(T)}}
 \ \longrightarrow\
 \sum_m A_{fm}C_{mi}\,e^{-t(E_m-(E_f+E_i)/2)} .                    \tag{2}
$$
Take long outer legs with isolated levels, using projected preparations or explicit lower-state subtractions for excitations. Each outer leg lasts $(T-t)/2$, giving the mean energy in (2). The common static energies and the magnitudes of the outer overlaps cancel. The odd operators still need independent normalization. For a common string preparation the denominator is the unmarked Wilson loop. Use the complete marked insertion with both lines in each numerator.

Resolve the middle sum with the **same** spectral window in both orders. Add the positive-time product with $C$ later and $A$ earlier, restoring the odd exchange sign if the data use a single fermionic time-ordering convention. Their $t\downarrow0$ sum gives $D^C_{fi}$. Without the middle restriction this limit gives the bare bracket. With $O^\dagger,O$ and $f=i=y$ the discarded spectral weights give $\ell_O(y)$. A nonzero separated correlator by itself decides neither bracket.

For a dimensionless measure of overlap call the right side of (2) $G^{AC}_{fi}(t)$, with the same middle projection in every factor. When the denominator is nonzero,
$$
 \left|\frac{G^{AC}_{fi}(t)}
 {\sqrt{G^{AA^\dagger}_{ff}(t)G^{C^\dagger C}_{ii}(t)}}\right|\le 1 .
$$
The two vectors are $P e^{-tH/2}A^\dagger|f\rangle$ and $P e^{-tH/2}C|i\rangle$ up to positive factors. This ratio cancels multiplicative probe magnitudes. Use (2) with the actual normalizations to add the two orders.

**A conditional distance bound.** For an exactly degenerate band at $E$ with complementary gap $\Delta$, average $\{A(t),C\}$ in real time against a normalized Gaussian of variance $\tau^2$. The retained products have frequency zero. Each discarded product acquires a factor at most $e^{-\Delta^2\tau^2/2}$ in magnitude. Suppose the graded locality bound is $K e^{-\nu(d-v|t|)}$ for support distance $d>0$ and $v>0$. Split at $|t|=d/(2v)$ and use $2\|A\|\|C\|$ outside. Taking $\tau^2=d/(2v\Delta)$ gives
$$
 |D^C_{fi}|\le K e^{-\nu d/2}
       +(2\|A\|\|C\|+\epsilon^C_{fi})e^{-\Delta d/(4v)} .
$$
Here we used the Gaussian tail bound $\Pr(|t|>b)\le e^{-b^2/(2\tau^2)}$. A split band need not retain its amplitude under this averaging. The gap, locality constants and operator norms would need uniform control to infer a physical range.

## 3. A transverse flavour octet

At three equal positive masses use a mass-independent scheme at $\mu$. Turn on the same sea and valence source
$$
 \delta m(\boldsymbol\rho,z)=\lambda\,T_8 f_k(\boldsymbol\rho,z),
 \quad T_8=\operatorname{diag}(1,1,-2),\quad
 f_k=w(z)\cos(\mathbf k\cdot\boldsymbol\rho),\quad k=|\mathbf k|.
$$
The octet is in **flavour**. Hold the gauge reference, line action and physical geometry fixed. Average transverse directions, or take the trace of the two second derivatives at zero. Choose $w=1$ for the uniform mass path at $k=0$. A fixed smooth window near $L$ measures a different, local response. The scalar vertex is
$$
 V(k)=\dot H=
 \int d^3x\,f_k(x)[\bar u u+\bar d d-2\bar s s]_{\rm R}(x)
       +V_{\rm tune}(k)+V_{\rm lines}(k).
$$
A dot denotes $\partial_\lambda$ at zero. The last terms include the rest of the action derivative and any matched line terms, without counting the bulk normalization twice. For absolute energies define
$$
 \sigma_Y(k,R)=\partial_\lambda
     (E_Y^{+-}-E_+^{\rm ref}-E_-^{\rm ref}+E_{\rm vac})\big|_0 .       \tag{3}
$$
Use the same isolated screened references, one per line at its actual position with the same profile, for every $Y$. With vacuum-relative energies omit $E_{\rm vac}$. For normalized Euclidean expectations this is the long-time limit of
$$
 -\frac{1}{T-T_0}\,\partial_\lambda\log
 \frac{b_Y(T)}{b_+(T)b_-(T)},\qquad b_y(T)=C_y(T)/C_y(T_0),
$$
with level isolation as in (2). For $C_y=\langle{\cal X}_y\rangle$ insert
$\dot C_y=\langle\dot{\cal X}_y\rangle-\langle{\cal X}_y\dot S\rangle_c$
before blocking. Keep the sea contraction, the valence derivatives and any explicit source, end or link variation. Vacuum terms and common identity terms per static line cancel. This includes identity terms proportional to derivatives of the profile at either line. Overlap changes must have sublinear logarithmic derivative in $T$. State-dependent line mixing and coincident products still require matching. See the [static estimator](static-source-mass-derivative.md) and [Bouchard et al., Eqs. (10), (30)–(33)](https://arxiv.org/pdf/1612.06963).

Use the full pair Hamiltonian and diagonalize $V$ in each degenerate space before taking slopes. Then $\sigma_y-\sigma_x=V_{yy}-V_{xx}$. For a family of momenta use the same states, or retain the response matrices and take moments in a fixed basis. In particular at the symmetric point an isolated flavour singlet has zero diagonal octet density at every point. A nonzero value of (3) then comes from the references. For a strange test select, for instance, left $k_{\rm flavour}=s$ and right $j=u$ or $d$. These off-diagonal weights in $\bar{\bf3}\otimes{\bf3}$ avoid a singlet projection. $M_s$ contains $\bar s$ and $D_s$ contains $[ud]$. A strange quark *in* the antisymmetric diquark requires $D_u$ or $D_d$.

## 4. Changing the spectator

We first derive a formula for two arbitrary odd insertions $U_1,U_2$. It applies both to two components on the left as in [issue 20, Eq. (8)](endpoint-quartet.md#4-what-replaces-1-for-a-broken-charge) and to $(A,C)$. Hold the probes fixed at the reference mass. For energies $E_y,E_x$ put
$$
 {\cal B}_j=[H,U_j],\qquad
 b_j^{yx}={\cal B}_j-(E_y-E_x)U_j,\qquad
 W_2=[V(k),U_2].
$$
For an adjoint insertion the corresponding commutators are the negatives of the adjoints. On open Euclidean time intervals ${\cal B}_j$ is the derivative insertion. Time ordering adds graded jumps at every crossing. With the charge extended by zero to the exterior, the line start and finish give the one-sided $+\delta(t)$ and $-\delta(t-T)$ terms in the ordered convention, with the signs of any odd exchanges. For a bilinear quark Hamiltonian the commutator with a cubic is the sum of three single-slot actions, including hopping and Wilson terms. Commutators of electric energy with a transporter must be included for dressed probes.

Let $G_y$ be the reduced inverse of $H-E_y$ off the full $E_y$ eigenspace. Define
$$
 \begin{aligned}
 {\cal R}_{yx}
 &=\langle y|V G_y b_2^{yx}+ b_2^{yx}G_x V|x\rangle,\\
 (W_2)_{yx}
 &=(\sigma_y-\sigma_x)(U_2)_{yx}+{\cal R}_{yx}.
 \end{aligned}                                                    \tag{4}
$$
Indeed $b_2^{yx}|x\rangle=(H-E_y)U_2|x\rangle$ and
$\langle y|b_2^{yx}=-\langle y|U_2(H-E_x)$. The inverses remove exactly the elastic terms. On positive gaps they integrate $e^{-t(H-E_y)}$ or $e^{-t(H-E_x)}$ over $t>0$. Restore lower levels with signed denominators after subtracting them from the integrals.

Define the double contact and the remaining two orders by
$$
 \begin{aligned}
 J&=\langle f|\{U_1,W_2\}|i\rangle,\\
 I&=-\langle f|U_1\bar P W_2+W_2\bar P U_1|i\rangle\\
  &=\langle f|b_1^{fu}G^{\rm out}_u W_2
            -W_2G^{\rm out}_v b_1^{vi}|i\rangle,\qquad
 G^{\rm out}_y=\bar P G_y\bar P .
 \end{aligned}                                                    \tag{5}
$$
Here $u,v$ are retained levels in the two orders. The last equality follows from the same two identities. It displays the **minus** between the ordered breaking integrals. In a single-state channel these are the integrated derivative of the sum of the two products $U_1 e^{-t(H-E_u)} W_2$ and $W_2 e^{-t(H-E_v)}U_1$ between $f$ and $i$, with lower levels treated as above.

The contact $J$ uses complete operators. It vanishes for two pure creation cubics and a bilinear variation with commuting coefficients. For opposite ends it vanishes if $[V,U_2]$ stays disjoint from $U_1$. Neither argument licenses dropping the contact for an arbitrary compressed or renormalized vertex. Define coincident products in the same prescription as the separated insertions. If a probe itself varies, the explicit derivative must also be included when relating measured variations to the fixed-probe commutator.

Suppose the retained products $U_1 P W_2$ and $W_2 P U_1$, and their counterparts with $W_2$ replaced by $U_2$, resolve just $u,v$ respectively between the chosen external states. Write
$$
 p=(U_1)_{fu},\quad r=(U_1)_{vi},\quad
 \alpha=p(U_2)_{ui},\quad \beta=(U_2)_{fv}r,\quad \delta_P=\alpha+\beta .
$$
Since $J+I=\langle f|U_1 P W_2+W_2 P U_1|i\rangle$, substitution of (4) gives
$$
 J+I=\alpha(\sigma_u-\sigma_i)+\beta(\sigma_f-\sigma_v)
              +p{\cal R}_{ui}+r{\cal R}_{fv}.
$$
With more levels this equation holds summed over each intermediate index separately. In particular a zero of a direct matrix element need not remove a term containing ${\cal R}$. For one state per order we obtain
$$
 \boxed{\begin{aligned}
 F(k,R)&=\sigma_f+\sigma_i-\sigma_u-\sigma_v,\\
 \alpha F&=p{\cal R}_{ui}+r{\cal R}_{fv}-J-I+\delta_P(\sigma_f-\sigma_v).
 \end{aligned}}                                                   \tag{6}
$$
All products have the phase of a transition $i\to f$. For $(U_1,U_2)=(A,C)$ we have $\delta_P=D^C_{fi}$. The error in omitting the last term of $\alpha F$ is at most $\epsilon^C_{fi}|\sigma_f-\sigma_v|$ by (1). If $\alpha=0$, (6) does not determine $F$ by division.

**One left spinor, fixed right cloud $S$.** Put $U_j=Q_j(L)$ and
$(i,u,v,f)=(XS,M_2S,M_1S,DS)$ with the polarizations of issue 20. For $S=\bar M$ the light baryon numbers are $-1,0,0,+1$. With the stated spin amplitudes $p=q_D$, $r=q_X$, $\alpha=-\beta=q_D q_X$ and equal intermediate slopes, (6) is precisely
$$
 q_Dq_X(\sigma_{DS}+\sigma_{XS}-2\sigma_{MS})
   =q_D{\cal R}_{M_2 S,XS}+q_X{\cal R}_{DS,M_1 S}-J-I .             \tag{7}
$$
This applies separately to the zeroth and second transverse moments by linearity in $V$. At finite $R$ only the symmetries of the pair are guaranteed. If the spin assignments, one-state hypotheses or equal slopes fail, use the unsimplified formula. Even a vanishing right side of (7) permits a different common adjacent slope for every $S$.

**Opposite ends.** Take $(U_1,U_2)=(A,B)$ and the first row of the table. Define the left transition response $L_S=\sigma_{D_s S}-\sigma_{M_s S}$. Then
$$
 F=L_{\bar D^j}-L_{\bar M^j}.
$$
This is the [registered spectator test](../../PREDICTIONS.md#opposite-endpoint-probes-on-a-single-wilson-pair-31-december-2026). The second row gives $-F$ for the same four levels if the two intermediate contributions can be isolated in those orders. Both neutral preparations can mix, so this qualification matters. A nonzero $F$ rules out simple additivity for these levels. To test (6) measure the right side at the reference mass, using a diagonal insertion for $\sigma_f-\sigma_v$, and hold out the energy differences from a scan of $\lambda$. An observed transition alone supplies none of the breaking estimates.

**A sufficient bound without saturation.** Localize the variation near the left end so that $[V,B]=0$, including any terms from tuning. On either right transition $y\leftarrow x$ put $s_y=\|G_y V|y\rangle\|$ and
$$
 d_{yx}=\frac{s_y\|b_2^{yx}|x\rangle\|
       +s_x\|(b_2^{yx})^\dagger|y\rangle\|}{|B_{yx}|}
 \qquad (B_{yx}\ne0).
$$
Equation (4) and Cauchy–Schwarz give $|\sigma_y-\sigma_x|\le d_{yx}$. Thus $|F|\le d_{ui}+d_{fv}$ even if other states carry part of the transition. A uniform limit in which both bounds vanish would suffice to remove this spectator dependence. The response norms and breaking amplitudes are independent inputs. This test does not require the left probe to be conserved.

## 5. What changes under improvement?

Let $H_8(k,R)$ stand for any one of the linear responses above, for example $L_S$, $F$, or the slope combination in (7). With $d^2\rho$ measure let $h_8$ be its transverse density after the $w(z)$ integration, including contact distributions. If the moments exist, the angular average of the Fourier kernel gives
$$
 \begin{aligned}
 H_8(k,R)&=M_0-\tfrac14 k^2 M_2+o(k^2),\qquad
 M_j=\int d^2\rho\,|\boldsymbol\rho|^j h_8(\boldsymbol\rho,R),\\
 w_\perp^2(R)&=\frac{M_2}{M_0}
       =-4\frac{\partial_{k^2}H_8(0,R)}{H_8(0,R)}
       \quad(M_0\ne0).
 \end{aligned}                                                    \tag{8}
$$
The factor four comes from $\langle(\mathbf k\cdot\boldsymbol\rho)^2\rangle=k^2\rho^2/2$. This density is signed. The ratio can be negative, and a vanishing quartet combination cannot be used to normalize a width. Write $N[V]$ for the right side of (7) including its contacts. For nonzero $q_D q_X$ the two moments of the combination on the left after division by $q_Dq_X$ are
$$
 M_0=\frac{N[V[w]]}{q_Dq_X},\qquad
 M_2=\frac{N[V[\rho^2 w]]}{q_Dq_X}.
$$
Here $V[f]$ denotes the variation with profile $f$. Regulate the second weight at large distance before taking its moment. The same prescription applies to (6), including the term in $\delta_P$. No derivative of the projector is required.

Make a common change of the complete source functional, $f\mapsto f+\eta\nabla_\perp^2 f$, with $\eta$ of dimension length squared. On a lattice the nearest-neighbour Laplacian gives $\hat k^2=4a^{-2}\sum_{j=1}^2\sin^2(ak_j/2)$ for allowed Fourier modes. Every term linear in the source, including the contacts, transforms together.
$$
 H_8^{(\eta)}=(1-\eta\hat k^2)H_8,\qquad
 M_0^{(\eta)}=M_0,\qquad M_2^{(\eta)}=M_2+4\eta M_0 .               \tag{9}
$$
In position space $\nabla_\perp^2\rho^2=4$ away from any box seam. Use the infinite transverse plane for the slope or control the boundary terms in a moment measurement. On a periodic box the Fourier momenta are discrete.

* A common multiplicative normalization cancels in (8). A finite $\eta$ shifts the squared radius by $4\eta$. The uniform mass scan and all its Ward identities are unchanged.
* A conventional cutoff improvement $\eta=c a^2$ vanishes for bounded $c$ after matching any divergent mixing. A fixed finite $\eta$ defines a different inhomogeneous probe. Once a local renormalized mass source at all momenta and its line products are prescribed, changing that source is a change of experiment.
* Differences of squared radii measured with the same improvement cancel the shift. If $F(0,R)=0$, the unnormalized $-4\partial_{k^2}F(0,R)$ is invariant under (9). It compares the two spectators without dividing by zero. More general additions $\eta\nabla_\perp^2 Y_8$ shift $M_2$ by $4\eta M_0[Y_8]$. The cancellation then needs its own test. State-dependent derivative contacts on a line present the same issue.

These are transverse moments at fixed $R$. For an example of a different probe measured as a function of $R$, see the chromoelectric midplane width in [Baker et al., Eq. (10) and Fig. 6](https://link.springer.com/article/10.1140/epjc/s10052-024-13725-2). Neither that width nor a string-breaking separation supplies (8).

## 6. A local example with two different length measurements

Consider the following control for the screened clouds. It tests the implications of the algebra without assuming a QCD spectrum. Use the graded transitions of section 2, with occupation labels $N_L,N_R$ equal to zero on the meson clouds and one on the diquark clouds. Give the left cloud a flavour index in $\bar{\bf3}$. Add two independent free real scalar systems in three spatial dimensions, an octet $\phi^a$ and a singlet $\chi$, of common mass $m>0$. At zero applied source couple them locally by
$$
 H_{\rm int}=-g N_L\sum_a t_L^a\,\phi^a(L)-h N_R\chi(R_0).
$$
Here $t_L^a$ are the flavour generators, identical on the two left copies. Use a short-distance regulator, subtract self energies and take the couplings small enough that the four dressed ground multiplets can be isolated below the other levels. The level offsets are free. Take the odd insertions to act on the cloud labels only, leaving both scalar systems untouched. At the reference mass the Hamiltonian separates into two commuting parts. The ground projection factors, and both projected mixed brackets vanish by grading. The individual overlaps with the dressed grounds need not be one.

A local octet variation allowed in this model is
$$
 V(k)=\Lambda\int d^3x\,\cos(\mathbf k\cdot\boldsymbol\rho)
                              \phi^8(x)\chi(x).
$$
The fixed $\Lambda$ has mass dimension one. This variation commutes with the bare cloud probes, so $W_2=J=I=0$. However, the odd operators change the forces on the scalar fields. For example $[H,B]=-h\chi(R_0)B$ up to an elastic level shift. The ground state changes with $N_R$.

In a stationary state the mean field equation is
$(-\nabla^2+m^2)\langle\phi^8(x)\rangle=g N_L\langle t_L^8\rangle\delta^3(x-L)$,
and likewise for $\chi$ with source $h N_R$ on the right. This follows by taking the expectation of the time derivative of each conjugate momentum. Only the $11$ sector contributes to the product of means. Factorization at zero applied source therefore gives the mixed density, before the $z$ integration,
$$
 {\cal N}G_m(r_L)G_m(r_R),\qquad
 G_m(r)=\frac{e^{-mr}}{4\pi r},\qquad
 {\cal N}=\Lambda gh\langle t_L^8\rangle_{11},
$$
where $r_L=|x-L|$, $r_R=|x-R_0|$. At fixed $R>0$ the product is locally integrable in the point-source limit. We use its shape with a nonzero common amplitude. This does not require the bare odd overlaps to have a point-source limit. At finite cutoff (4) gives ${\cal R}_{ui}=0$ and $r{\cal R}_{fv}=\alpha F$ in (6). The breaking terms account for the entire spectator effect.

In infinite volume combine the two static propagators with a parameter $x$. Shifting the loop momentum by a transverse vector leaves the longitudinal phase unchanged. The squared denominator transforms to $-\partial_{M^2}G_M(R)$, hence
$$
 F(k,R)=\frac{{\cal N}}{8\pi}\int_0^1
       \frac{e^{-R M(x)}}{M(x)}\,dx,\qquad
 M(x)=\sqrt{m^2+x(1-x)k^2}.
$$
The value and logarithmic slope at zero yield
$$
 F(0,R)=\frac{{\cal N}}{8\pi m}e^{-mR},\qquad
 w_\perp^2(R)=\frac{1+mR}{3m^2}.                                  \tag{10}
$$
A direct spatial check uses $\xi=(r_L+r_R)/R$ and $\zeta=(r_L-r_R)/R$. After azimuthal integration the measure times the two propagators is $R e^{-mR\xi}d\xi\,d\zeta/(16\pi)$ on $\xi\ge1$, $-1\le\zeta\le1$. The squared distance from the axis is $R^2(\xi^2-1)(1-\zeta^2)/4$. The normalized averages of the two factors are $2/(mR)+2/(mR)^2$ and $2/3$, giving (10).

With a common improvement (9), at spacing $b>0$ in **intersource distance** the model predicts
$$
 -\frac1b\log\left|\frac{F(0,R+b)}{F(0,R)}\right|
 =m=\frac{b}{3[w_\perp^2(R+b)-w_\perp^2(R)]}.                      \tag{11}
$$
This compares a longitudinal decay rate with a change of transverse width. Even here $1/w_\perp$ varies with $R$ while $m$ stays constant. The equality needs the specified propagators, a uniform longitudinal weight and $R$-independent coupling. It is a control for the measurement, with no determination of a QCD scale.

## 7. What would fix a strange coefficient?

The direction $T_8$ changes three masses. In a common renormalized mass basis the unit strange variation is $(T_0-T_8)/3$ with $T_0=\operatorname{diag}(1,1,1)$. A pure strange scalar generally needs the singlet response as well, including its tuning and subtractions. If only a traceless flavour difference is wanted, specify it as such. A mass reparametrization $\lambda'=Z\lambda$ rescales the derivative by $1/Z$. A normalized radius forgets even this absolute information.

For a concrete single-coefficient test, let $Y_S$ be the resulting continuum strange transition slope in spectator channel $S$ after all other known contributions are removed. Let $K_S(\mu)$ be the independently normalized matrix element of the proposed effective operator. To infer $Y_S=C_s(\mu)K_S(\mu)$, first control other operators and power corrections. With two nonzero $K_S$, a necessary test is
$$
 Y_{S_1}K_{S_2}-Y_{S_2}K_{S_1}=0 .
$$
Determine $C_s$ from one absolute ratio and test the other. The simple difference in (6) tests equal responses when the effective matrix elements are equal. A general universal coefficient can multiply different spectator matrix elements. A common rescaling of the effective operator and inverse rescaling of its coefficient leave all measurements unchanged. Fixing the basis, scheme, scale and normalization is essential. Neither (7) nor a normalized radius determines $C_s$.

The operator identities here are regulated. A continuum test requires joint matching of the lines, odd probes, scalar, breaking insertions and contact products at fixed physical geometry. Control the short-time integrals, long-time tails, level resolution, volume limit and transverse moments before interchanging limits. A vanishing band gap or divergent discarded norm can destroy the usefulness of a cutoff bound. The [existing uniform mass scan](paper.md#104-a-scalar-response-on-the-measured-levels-across-breaking) supplies neither the four resolved responses nor their transverse slopes.

For a **specified** positive width one could define an inverse length $\mu_w=\hbar c/w_\perp$. Only after this choice does $2\,{\rm GeV}$ correspond to $0.09866\,{\rm fm}$ using [the value of $\hbar c$](https://physics.nist.gov/cuu/Constants/Table/allascii.txt). This is a unit conversion. The calculation selects no such length or renormalization point. The physical Wilson-pair spectrum, matched probes and spectator comparison remain open.
