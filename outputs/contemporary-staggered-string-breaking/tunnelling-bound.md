# Coherent transfer of dressed sources on the tunnelling time

**A calculation accompanying [String breaking by a staggered Dirac sea at every odd separation](paper.md), Sections 2–7.** One staggered species, open $SU(3)$ chain, fixed finite odd separation. [Issue 5](https://github.com/arivero/qcdstring/issues/5) · [P41 registration](https://github.com/arivero/qcdstring/commit/4dcd531)

A useful error estimate for an avoided crossing has to survive a time that diverges like the inverse splitting. The small parameter for the generator is therefore its *traceless error divided by the gap*. Errors of the two physical preparations enter differently. They occur at the ends of the experiment and are not multiplied by the elapsed time.

We calculate both errors. For every fixed $R=2k+1$ an explicit complementary-resolvent recursion supplies a sufficient tuning polynomial of degree $2k$ and bounds on the omitted terms. For three bonds we also give a much sharper certificate on $0<t/K\leq0.02$. One test uses only the quadratic tuning and the leading clock. The other computes the quartic correction before allowing a small independent calibration error. Appendix A gives the finite algebra needed for these two tests. We also control the first maximum using the clock of the *actual* minimum. The observable throughout is a coherent projection in a closed finite system.

## 1. Hilbert spaces, masses and phases

Use (1) and (2) of the accompanying article. Put $D=d/K=4/3$, $r=t/K>0$, $\lambda=b/K-RD$, $b=2m$. The common energy $RD$ in units of $K$ will be removed from the static Hamiltonian. For $r<0$ a staggered unitary reverses the hopping and the relative sign of the two source directions. The probability is unchanged. For brevity all spectral errors and gaps below are dimensionless until we multiply by $K$. Write $\tau=KT/\hbar$ for a physical time $T$.

The sea $v$ fills all three colours at every even site and none at odd sites. In the static half-filled global-singlet space the two orthonormal directions at the bare crossing are $s=Fv$ and $h=Bv$, where

$$
 F\omega=\frac1{\sqrt3}\sum_i|i,\bar i\rangle\omega,\qquad
 B\omega=\frac13\sum_{ij}|i,\bar j\rangle
                c^\dagger_{Rj}c_{0i}\omega .
$$

Write $P$ for their span or its orthogonal projector, $Q=1-P$ and $f=(1,0)^t$, $b_2=(0,1)^t$ for the two model directions, using $b_2$ to distinguish the second vector from the mass $b$. We keep the phases of these insertions. The dimensionless Hamiltonian is

$$
 H=H_{\rm stat}/K-RD\,{\bf1}=H_0+rV+\lambda N,\qquad
 N=\sum_{x\ {\rm odd}} n_x .
$$

Here $V$ is the hopping with unit coefficient. We use $L=3(R+1)/2$, $\nu=3R$, $\rho=\sqrt{3R}$. Then $\|N\|\leq L$ and $\|V\|\leq\nu$ by the single-colour, single-bond bound. In the $P,Q$ decomposition,

$$
 H=\begin{pmatrix}A&rC^*\\ rC&D_0+rV_Q+\lambda N_Q\end{pmatrix},
 \quad A=\lambda\Pi+rA_1,\quad \Pi=\operatorname{diag}(0,1),
 \quad C=QVP .
 \tag{1}
$$

The symbol $D_0=QH_0Q$ denotes an operator on $Q$. Put $a=\|A_1\|$, zero for $R\geq3$ and $1/\sqrt3$ for $R=1$. The columns of $C$ have opposite parity of the number of particle–hole pairs and hence are orthogonal. Their squared norms are $3R,3R-2$ at $R\ge3$ from the one-hop counts in Section 5 of the article. At $R=1$ the complementary squared norms are $8/3,4/3$. Thus $\|C\|\leq\rho$.

We may take $D_0\geq G{\bf1}$ with

$$
 G=D\quad(R=1),\qquad G=2D\quad(R\geq3).
 \tag{2}
$$

For the improvement at $R\geq3$, a state with at least two pairs has excess at least $RD$. For one pair, let $i$ be the hole on an even site and $j$ the particle on an odd site. If $i>j$, every cut has nonzero triality. If $i<j$, the $i$ cuts on the left and $R-j$ on the right have nonzero triality. These numbers are even. Unless both defects sit at the endpoints this already costs at least $2D$. For defects at the endpoints every cut carries the singlet or octet of a fundamental and an antifundamental. The singlet on every cut gives precisely $h$ and any octet costs at least $3>2D$. The zero-pair singlet is $s$. These arguments use the commuting cut Casimirs on the open interval.

On a mass window $|\lambda|\leq w$, require $RD>w$ and $2(\nu r+Lw)<G$. The circle $|z|=G/2$ then isolates exactly the lowest two levels throughout the window by the resolvent series around $H_0$. Their distance from the remaining spectrum is at least $G-2(\nu r+Lw)$.

## 2. A fixed frame for the doublet and the physical sources

### The invariant graph

Look for the low space as columns of $\binom{1}{X}$ over $P$. The complementary equation and the induced matrix on $P$ are

$$
 \begin{aligned}
 X &=-D_0^{-1}\left[rC+(rV_Q+\lambda N_Q)X-XA-rXC^*X\right],\\
 M &= A+r C^*X .
 \end{aligned}
 \tag{3}
$$

Thus every coefficient of $X$ uses the bare complementary resolvent. The quadratic term accounts for return to the doublet. Omitting it is unsafe when computing high-order tuning coefficients.

For real $r,\lambda$, or for complex parameters with the same absolute bounds, a sufficient condition for solving (3) is the existence of $u\geq0$ with

$$
 \begin{aligned}
 W&=(\nu+a)r+(L+1)w,\\
 \rho r+Wu+\rho r u^2&\leq Gu,\qquad
 q=W+2\rho r u<G .
 \end{aligned}
 \tag{4}
$$

On the right use the upper bound on the magnitude of the hopping. The map in (3) preserves the closed ball $\|X\|\le u$ and has Lipschitz constant $q/G$. Its unique fixed point there depends analytically on the parameters in the interior, by uniform iteration. In the complex extension $C^*$ is the fixed adjoint of the hopping block, with the complex parameter multiplying it unchanged. At the origin the solution is zero. Continuing the invariant graph from the origin identifies it with the contour subspace, since that subspace cannot meet the other spectral cluster. For real parameters use the orthonormal frame

$$
 S=(1+X^*X)^{1/2},\qquad J=\binom{1}{X}S^{-1},\qquad
 H_{\rm eff}=J^*HJ=S M S^{-1}.
 \tag{5}
$$

In fact $J$ is the polar part of projecting the original two directions onto the exact low space, since the overlap matrix with the original directions is $S^{-1}>0$. The ordinary two-component norm applies to $H_{\rm eff}$. All entries can be taken real in the colour occupation basis. The unnormalized $M$ in (3) need not be symmetric.

### Dressing with the source-free vacuum

For the vacuum Hamiltonian use the same $r$ and the same mass, with the external factors removed. In all singlet number sectors combined the positive bare threshold above $v$ is at least

$$
 \gamma=\min\{RD-w+D,\ 3(RD-w)/2\}.
$$

Indeed a particle and a hole require nonzero flux on a cut, and a charged singlet needs at least three defects. One defect or two defects of equal sign cannot make a singlet. Impose $2\nu r<\gamma$. The lowest vector $\Omega$ is then simple and remains in the number sector of $v$. With the sea phase fixed, write $\Omega=(v+y)/\sqrt{1+\|y\|^2}$, $y\perp v$. Its energy in vacuum units is at most zero by the sea trial vector. The complementary vacuum equation has inverse norm at most $1/(\gamma-\nu r)$, and $\|Vv\|=\rho$ by counting the $3R$ orthogonal hops. Consequently

$$
 \|y\|\leq u_v=\frac{\rho r}{\gamma-\nu r}.
 \tag{6}
$$

The source operators obey

$$
 F^*F=1,\qquad
 B^*B=\tfrac19 n_0(3-n_R)\le1,\qquad B^*Bv=v .
$$

The two external labels in the screened insertion are orthogonal and the endpoint number operators commute. Thus $By\perp Bv$ and $\|By\|\leq\|y\|$. In particular the norm of the screened insertion on the physical vacuum is at least $1/\sqrt{1+u_v^2}$. Upon normalizing, the two preparations

$$
 \psi_F=F\Omega,\qquad \psi_B=B\Omega/\|B\Omega\|
$$

lie within $u_v$ of $s,h$ respectively. This uses $2-2/\sqrt{1+x^2}\le x^2$ for the squared chord to a normalized graph vector. The identical estimate on the spectral frame follows from $S^{-1}\ge (1+u^2)^{-1/2}$. Hence

$$
 \eta_F=\|\psi_F-Jf\|\le u_v+u,\qquad
 \eta_B=\|\psi_B-Jb_2\|\le u_v+u .
 \tag{7}
$$

Each omitted high-state norm is at most the corresponding $\eta$. The nonorthogonality of the physical sources is allowed, with $|\langle\psi_B,\psi_F\rangle|\le\eta_B+\eta_F$ by orthogonality of $Jf,Jb_2$. We never rotate or orthogonalize the measured pair. Appendix A improves (7) by computing the *difference* of the two dressings.

## 3. The clock and the probability

Let $[Y]_0=Y-\tfrac12\operatorname{tr}(Y){\bf1}$ for two by two matrices. Take the common scalar $e=\operatorname{tr}(H_{\rm eff})/2$, an explicitly specified traceless Hermitian model $H_{\rm app}$ and $\epsilon=\|[H_{\rm eff}]_0-H_{\rm app}\|$. In physical units $\bar E=K(RD+e)$ and the residual is $K\epsilon$. If a vacuum subtraction is made, subtract it also from $\bar E$. No approximation to a common phase is required for a probability.

The exact intertwiner $HJ=JH_{\rm eff}$ gives $e^{-iH\tau}J=Je^{-iH_{\rm eff}\tau}$ by the exponential series. For $\tau\ge0$, differentiate $e^{-i[H_{\rm eff}]_0(\tau-s)}e^{-iH_{\rm app}s}$ and integrate over $0\le s\le\tau$. Each exponential has unit norm, so the difference of the two evolutions has norm at most $\tau\epsilon$. Reversing time gives the same estimate with $|\tau|$. Replacement of the ket, then the dual vector, costs their respective norm errors because the states are normalized. Thus

$$
 \left| e^{i\bar E T/\hbar}
   \langle\psi_B,e^{-iH_{\rm stat} T/\hbar}\psi_F\rangle
   -\langle b_2,e^{-iH_{\rm app}\tau}f\rangle\right|
 \leq \eta_F+\eta_B+|\tau|\epsilon .
 \tag{8}
$$

The difference in squared moduli is at most twice this quantity. This argument proves the needed finite-dimensional identity directly. It does not import a formal verification claim about external libraries.

A stronger probability estimate applies at complete transfer. Use

$$
 \begin{aligned}
 \Delta_0&=\alpha_R r^R,\qquad
 \alpha_R=\frac{2}{\sqrt3(2D)^{R-1}(k!)^2},\\
 H_{\rm app}&=(-1)^k \frac{\Delta_0}{2}\,\sigma_x,\qquad
 \tau_0=\frac{\pi}{\Delta_0}.
 \end{aligned}
 \tag{9}
$$

Here $\sigma_x$ exchanges the two directions. At $\tau_0$ the ideal evolved vector is a phase times $b_2$. The same replacements as in (8) bound the *vector distance* between the physical evolved ket and that phase times $\psi_B$, including the common energy phase. Its projection orthogonal to $\psi_B$ has no larger norm. Therefore

$$
 P_{F\to B}(\tau_0)\ \ge\
 1-\left(\eta_F+\eta_B+\pi\epsilon/\Delta_0\right)^2 .
 \tag{10}
$$

The inequality controls the loss even if the preparations are not mutually orthogonal. At arbitrary time one can replace $\pi\epsilon/\Delta_0$ in (10) by $|\tau|\epsilon+|\cos(\tau\Delta_0/2)|$, as follows. Rotate $Jb_2$ into $\psi_B$ by the minimal real plane rotation (the vectors are real) with distance $\eta_B$ from the identity. Its action on the ideal evolved ket has complementary norm $|\cos(\tau\Delta_0/2)|$. Comparing to that rotated ket costs at most $\eta_B$ in addition to the ket error and the generator error. A negative probability lower bound can always be replaced by zero.

## 4. How many orders of the mass are needed?

### Balancing the diagonal terms

The gap minimum and equality of two chosen diagonal entries need not coincide. We use a computable balance condition and control its error relative to the minimum. In (3) impose $M_{22}=M_{11}$, that is

$$
 \lambda=\lambda_c(r)=r\{(C^*X)_{11}-(C^*X)_{22}\}.
 \tag{11}
$$

There is no diagonal part of $A_1$. This prescription eliminates $\lambda$ from the fixed-point map for $X$ and requires no search through gaps at different masses. The following explicit radii are conservative. Define

$$
 r_c=\frac{G}{16(\nu+a+(L+1)\rho)},\qquad
 u_c=\frac{2\rho r_c}{G},\qquad
 w_c=2\rho r_c u_c .
$$

For complex $|r|\le r_c$ use the same coefficient $r$ in both off-diagonal blocks of (1). In the ball of radius $u_c$ the right side of (11) has magnitude at most $w_c$ and Lipschitz constant $2\rho r_c$. Thus the contraction numerator in (4) increases from $q$ to at most $q+2(L+1)\rho r_c u_c$ at these radii. To check explicitly, put $p=\rho r_c/G\le1/[16(L+1)]$. The enlarged numerator divided by $G$ is at most

$$
 1/16+4(L+1)p^2+4p^2+4(L+1)p^2 <1/2.
$$

At $X=0$ the map has norm at most $u_c/2$, so the ball is invariant. The isolation and vacuum inequalities of Sections 1–2 hold there as well for real parameters, since $\nu r_c/G\le1/16$, $Lw_c/G=4Lp^2$ and $RD\geq G$. The analytic solution follows by uniform iteration. For a smaller real $r$ one may repeat the argument with $u=2\rho r/G$, $w=2\rho r u$ on the balanced curve itself.

Expanding (3) and (11) computes the coefficients using only inverses of $D_0$. Start with $X_0=0$ and $X_1=-D_0^{-1}C$ in $X=\sum X_j r^j$. The coefficient of $r^j$ in (11) uses only $X_{j-1}$. Insert it in (3) and take the coefficient of $r^j$ on the right, which again uses only the previously determined graph coefficients. For example, at $R\ge3$ the quadratic mass coefficient is

$$
 [r^2]\lambda_c=(C^*D_0^{-1}C)_{22}-(C^*D_0^{-1}C)_{11}.
$$

It gives $K(D_h-D_s)$ of Eq. (8) in the article. The same prescription acts on the complement of both directions at $R=1$. The staggered sign $(-1)^N$ commutes with the bare operators and reverses the hopping. It restricts to $\operatorname{diag}(1,-1)$ on $P$. Uniqueness of the coupled fixed point implies that $\lambda_c$ is even and both off-diagonal entries of $M$ are odd.

Every off-diagonal history has to transport one unit of quark number across each cut. The mass coefficients preserve occupations. The $XC^*X$ term corresponds to an intervening return to $P$. Such a return in a minimal history is impossible, since a proper nonempty set of the once-crossed bonds has a current pattern different from both endpoint states. This proves that the first off-diagonal term has exactly $R$ hops with the bare complementary resolvents. Its magnitude is (9) divided by two, by the ordered integral (5) in the article. To fix its sign, project the successive cut representations using the unique-crossing argument of Section 3 there. On a surviving product only one transported colour remains. Reorder the hopping bilinears to the endpoint insertion $c^\dagger_{Ri}c_{0i}$ times internal number or vacancy factors. At an initially empty internal site the ordered local factors contract as $c c^\dagger$. At a filled internal site the outgoing hop precedes the incoming one, reversing those two factors compared with a throughgoing sequence. Each such reversal gives one minus sign relative to the endpoint insertion. Equivalently, for this colour nearest-neighbour hopping in colour-major order contributes positive signs and the long endpoint hop passes over $k$ occupied modes. The spectator colours are unchanged. There are $R-1$ negative energy denominators, an even number. The net sign is $(-1)^k$ in both entries, including the direct hopping at $R=1$.

### A closed bound on the residual

Write $z=r/r_c<1$. Truncate the series of (11) through degree $2j$ to obtain $\lambda_{[2j]}$. For an actual setting $\lambda_a=\lambda_{[2j]}+\delta_{\rm set}$ the even series and the Cauchy coefficient estimate imply

$$
 |\lambda_a-\lambda_c|\leq
 w_c\frac{z^{2j+2}}{1-z^2}+|\delta_{\rm set}|=:d_a .
 \tag{12}
$$

At balance, subtract the scalar diagonal of $M$. The off-diagonal entries from $r C^*X$ are bounded by $w_c/2$ on the complex circle. The direct term $rA_1$ is known exactly. After removing the leading term (9), each remaining odd series starts at least at $R+2$. The norm of the resulting off-diagonal matrix is the larger of the two entry magnitudes. At the real point use $\|S\|\le\sqrt{1+u^2}$, $\|S^{-1}\|\le1$ and $\|S-1\|,\|S^{-1}-1\|\le u^2/2$. This gives

$$
 \epsilon_c\leq
  \sqrt{1+u^2}\,\frac{w_c}{2}\frac{z^{R+2}}{1-z^2}
       +u^2\frac{\Delta_0}{2},\qquad u=2\rho r/G.
 \tag{13}
$$

The second term allows for the similarity of the leading matrix under $S$. This order of operations avoids applying a holomorphic estimate to an adjoint depending on complex hopping.

For the tuning error use any window satisfying (4) and containing both masses, with its own $u$. For example one can take $w=w_c$ for $z\le1/2$ and $|\delta_{\rm set}|\le w_c/2$ by summing the even series starting at degree two. Uniform constants for the mass derivative are derived next. In particular with $\beta$ of (15),

$$
 \boxed{\quad \epsilon_a\le\epsilon_c+
                  \tfrac12(1+\beta)d_a .\quad}
 \tag{14}
$$

For $R=2k+1$ taking $j=k$ in (12) leaves a mass error of order $r^{R+1}$ before any setting error. Thus for fixed $R$, $\epsilon_a/\Delta_0=O_R(r)$ at this order, provided $|\delta_{\rm set}|=O_R(r^{R+1})$. A setting error $o_R(r^R)$ suffices for convergence. A tolerance fixed as a fraction of $r^R$ instead gives a finite bound whose worst-case detuning need not vanish relative to the splitting. One extra even coefficient brings the total relative error to $O_R(r^2)$ if the setting error is at most order $r^{R+2}$. The preparation errors tend to zero linearly by (7), using $u=2\rho r/G$ in a sufficiently small fixed mass window. This proves a vanishing loss at the leading clock by (10).

At five bonds one therefore includes the quartic term, and at seven the sextic term. This is a sufficient general rule. Knowledge of only a quadratic correction with an $O(r^4)$ remainder does not prove that the fourth coefficient is nonzero at any particular longer separation. It also does not certify resolution of a width of order $r^5$ or smaller. Direct spectral retuning or an independent cancellation can replace the polynomial rule. The radius $r_c$, the factorial in $\alpha_R$ and the powers of $r_c^{-1}$ in (12)–(13) preclude any claim of uniformity in $R$ from these estimates.

## 5. Mass sensitivity and the actual minimum clock

### Derivatives without dividing by the small gap

Differentiating a single eigenvector near the crossing can cost the inverse tunnelling gap. Differentiating the invariant graph only uses the distance to the complementary spectrum. All primes in this section denote differentiation with respect to the dimensionless $\lambda$ at fixed $r$. Use constants valid on the whole window in (4) and put

$$
 \begin{aligned}
 y_1&=\frac{(L+1)u}{G-q},&
 y_2&=\frac{2(L+1)y_1+2\rho r y_1^2}{G-q},\\
 s_u&=\sqrt{1+u^2},&
 d_{\max}&=2s_u(w/2+ar+\rho r u),\\
 c_J&=u y_1(1+s_u),&
 \beta&=2\{(L+1)u^2+d_{\max}c_J\}.
 \end{aligned}
 \tag{15}
$$

In fact $\|X'\|\le y_1$ and $\|X''\|\le y_2$. Differentiation of (3) puts every term proportional to the unknown derivative on the left with inverse bounded by the geometric series $1/(G-q)$ after clearing $D_0^{-1}$. The explicit mass derivative contributes $-N_QX+X\Pi$. At the next order its two copies contain $X'$ and the quadratic graph term contributes $2rX'C^*X'$. The gap is at most $d_{\max}$ by (5), since subtraction of $\lambda{\bf1}/2$ from $M$ leaves norm at most $w/2+ar+\rho r u$.

The equation $SS'+S'S=(X^*X)'$ gives $\|S'\|\le u y_1$ by integrating $e^{-tS}(X^*X)'e^{-tS}$ for $0\le t<\infty$ and using $S\ge1$. Thus $\|(S^{-1})'\|\le u y_1$. The frame connection $\mathcal B=J^*J'$ is anti-Hermitian and has norm at most $c_J$ by differentiating (5). Invariance of the doublet implies

$$
 H_{\rm eff}'=J^*NJ+[H_{\rm eff},\mathcal B],\qquad
 J^*NJ=S^{-1}(\Pi+X^*N_QX)S^{-1}.
$$

The second matrix differs from $\Pi$ by at most $(L+1)u^2$. The commutator is at most $d_{\max}c_J$ because subtracting the scalar mean leaves half the gap in norm. Removing the trace cannot increase the operator norm of a Hermitian two by two matrix. Hence $\|[H_{\rm eff}']_0-[\Pi]_0\|\le\beta/2$. Integration along the mass interval proves (14).

### A bound for the minimum without knowing its location

Use the real two-vector

$$
 p(\lambda)=\big(2(H_{\rm eff})_{12},\,
             (H_{\rm eff})_{22}-(H_{\rm eff})_{11}\big).
$$

The gap is $|p|$, the derivative obeys $|p'-(0,1)|\le\beta$ and a comparison at any reference mass $\lambda_a$ with residual $\epsilon_a$ gives

$$
 |p(\lambda)-\big((-1)^k\Delta_0,\lambda-\lambda_a\big)|
 \leq 2\epsilon_a+\beta|\lambda-\lambda_a| .
$$

Take $\beta<1$, $\ell_a=\epsilon_a/\Delta_0$. The minimum gap $\Delta_*$ on the window satisfies

$$
 \sqrt{1-\beta^2}-2\ell_a\leq\Delta_*/\Delta_0\leq1+2\ell_a .
 \tag{16}
$$

For the lower bound minimize $\sqrt{1+x^2}-\beta|x|$ on the real line. The upper bound uses the reference point. At fixed $R$ a sufficiently small fixed window with $u=2\rho r/G$ gives $\beta=O_R(r^2)$ and $\ell_a\to0$ for the tuning above. The minimum lies inside that window for small $r$ because the gap is $|\lambda|$ at $r=0$. One may also take the balanced mass as reference, giving $\Delta_*/\Delta_0=1+O_R(r^2)$ from (13) with no knowledge of the exact minimizer.

To check uniqueness on an explicit larger window, define

$$
 \begin{aligned}
 j_1&=y_1+s_u u y_1,\\
 j_2&=y_2+2u y_1^2+s_u\{y_1^2+u y_2+3(u y_1)^2\},\\
 p_2&=2\{2L j_1+2(1+\beta)c_J+d_{\max}(j_1^2+j_2)\}.
 \end{aligned}
$$

The first two bound $\|J'\|,\|J''\|$. To obtain the second bound differentiate $S^2=1+X^*X$ twice, using the same Sylvester inverse to get $\|S''\|\le y_1^2+u y_2+(u y_1)^2$, then differentiate $S^{-1}$. Finally $\|\mathcal B'\|\le j_1^2+j_2$ and differentiating the compressed derivative above gives $|p''|\le p_2$, with $\|H_{\rm eff}'\|\le1+\beta$ as a conservative bound. Thus

$$
 \frac12(|p|^2)''\ \geq\ (1-\beta)^2-d_{\max}p_2 .
 \tag{17}
$$

Positivity and opposite endpoint derivative signs identify the unique interior minimum. Both properties hold for small $r$ at fixed $R$ by the explicit estimates and the bare gap. At the minimum $p\cdot p'=0$ implies $|p_z|\le\beta\Delta_*$, where $p_z$ denotes the second component. In fact (13) then implies $|\lambda_*-\lambda_c|\le(2\epsilon_c+\beta\Delta_*)/(1-\beta)$. The balancing prescription agrees with the minimum through the even powers required in Section 4.

### Converting the clock

A tested mass $\lambda_t$ need not be the reference used to bound $\Delta_*$. Let $\ell_t=\epsilon_t/\Delta_0$ at the tested mass. Put $c_*=\sqrt{1-\beta^2}-2\ell_a>0$. By (16) and $|\cos(\pi/2+x)|\le |x|$, the orthogonal loss amplitude at $\tau_*=\pi/\Delta_*$ is at most

$$
 \eta_F+\eta_B+\frac{\pi}{c_*}\left[
 \ell_t+\ell_a+\frac{1-\sqrt{1-\beta^2}}2\right].
 \tag{18}
$$

Subtract its square from one to obtain the probability lower bound. If the mass is itself set to the exact minimum, the ideal transfer in the exact frame at that time leaves a component of magnitude $|p_z|/\Delta_*\le\beta$ in the starting direction. The corresponding loss amplitude is bounded more directly by $\eta_F+\eta_B+\beta$. This argument uses the spectral projector at the physical mass in each comparison. No time-varying interpolation or adiabatic approximation is involved.

## 6. Three bonds, including the clock of the numerically located crossing

### A whole window and its unique minimum

Take $0<r\le 1/50$, $|\lambda|\le0.01$. Equations (1)–(4) hold with $G=8/3$, $L=6$, $\rho=3$, $\nu=9$, $a=0$, $u=0.025$. At the upper endpoint $W=0.25$ and $q=0.253$. All the following upper bounds use this endpoint,

$$
 \begin{aligned}
 y_1&<0.07251,& y_2&<0.421,& c_J&<0.00363,\\
 d_{\max}&<0.01301,& \beta&<0.009,& p_2&<1.81 .
 \end{aligned}
$$

The right side of (17) exceeds $0.958$. Also $|p-(0,\lambda)|$ is at most $2\rho r u+2u^2(w/2+\rho r u)<0.00301$ by (5), using $\|S-1\|,\|S^{-1}-1\|\le u^2/2$ as before. At either endpoint $p\cdot p'$ thus differs from $\lambda$ by less than $0.00301+0.01301\times0.009$. Existence and uniqueness of the interior minimum of the squared gap follow. The vacuum bound gives $\eta_F+\eta_B<0.0734$ throughout. Already at an exact positive gap minimum the elementary estimate in Section 5 gives $P(\tau_*)>1-(0.0734+0.009)^2>0.9932$. We next locate the minimum, ensure its strict splitting and obtain considerably better bounds without a scan.

### A reference mass and a sharper bound on its displacement

Appendix A gives the reference setting

$$
 \lambda_a=-\frac{377}{816}r^2+
             \frac{698588371}{30638254080}r^4,\qquad
 \ell_a<0.000000353 .
$$

This lies inside the window. Equation (16) gives a positive minimum. At stationarity $|p_z(\lambda_*)|\le\beta\Delta_*$, whereas $|p_z(\lambda_a)|\le2\ell_a\Delta_0$. As $p_z'\ge1-\beta$ the two masses differ by less than $0.0091\Delta_0$. In particular the entire segment between them has $|\lambda|<0.00019$. The large variation of the gap in the *diagonal* direction need not also occur in the *mixing* direction. For a sharper location separate the two derivatives.

Set $X_b=-rD_0^{-1}C$ and $u_0=0.0123$. The one-hop squared column norms of $X_b/r$ at three bonds are

$$
 2\left[\tfrac13(3/8)^2+\tfrac83(3/17)^2\right]+(1/4)^2+2(1/6)^2,
 \qquad 7(3/16)^2.
$$

They follow from the cut costs and weights of Section 5 in the article. Parity makes the columns orthogonal, so $\|X_b\|<0.615 r\le u_0$. From (3),

$$
 \|X-X_b\|\le
  \frac{9r+7|\lambda|+3r\|X\|}{G}\|X\|.
$$

First bound the coefficient by using $\|X\|\le0.025$ and rearrange to obtain $\|X\|\le u_{\rm loc}=0.0133$ on the segment. Reinserting this value gives $\|X-X_b\|<0.00092$. The frame $J_b$ obtained from $X_b$ has diagonal $J_b^*NJ_b$ since the opposite-parity complementary columns remain orthogonal with $N$ inserted. Put $B_X=1+X^*X$. The square roots of $B_X,B_{X_b}$ differ by at most half the norm of their difference, by the two-sided Sylvester equation for $S-S_b$. The same bound holds for the difference of the inverse square roots. Hence

$$
 \|J^*NJ-J_b^*NJ_b\|
 \le (7+6u_0^2)(u_{\rm loc}+u_0)\|X-X_b\| <0.000165.
$$

Using $u_{\rm loc}$ for $u$ on the segment in (15) gives $c_J<0.00103$ and $d_{\max}<0.00179$. Therefore $|p_x'|<0.000336$ by the compressed derivative formula. With $\zeta=0.000341$ this gives $|p_x'|/p_z'\le\zeta$ everywhere between reference and minimum. Stationarity now implies $|p_z(\lambda_*)|\le\zeta\Delta_*$. Inserting this improvement in the mass estimate gives

$$
 \frac{|\lambda_*-\lambda_a|}{r^3}
 \le \frac{\alpha_3}{1-\beta}
       \left[\zeta(1+2\ell_a)+2\ell_a\right]<0.000057.
 \tag{19}
$$

Thus even the exact minimizing mass is covered by the quartic tolerance $10^{-4}r^3$ of Appendix A. This is a separate conclusion from the small residual at the quartic setting.

The displacement of the vector $p$ along the segment satisfies $|\delta p_x|\le\zeta|\delta p_z|$. The distance from $(\pm\Delta_0,0)$ to the line through the origin along this displacement is at least $\Delta_0/\sqrt{1+\zeta^2}$, by orthogonal projection. It follows that (16) and (18) hold here with $\sqrt{1-\beta^2}$ improved to $1/\sqrt{1+\zeta^2}$. In particular

$$
 0.99999923 < \Delta_*/\Delta_0 < 1.00000071 .
 \tag{20}
$$

At $r=0.02$ the leading clock is $KT_0/\hbar=2418399.15\ldots$ and the exact clock satisfies $2418397<KT_*/\hbar<2418402$.

### Real-time probabilities

Combine the bounds of Appendix A with (10) and the improved (18). Each entry is a lower bound, rounded down, valid throughout $0<r\le0.02$. Both columns refer to the same preparations at the mass named in the row. The second clock uses the minimum gap on the whole window even when the row is deliberately mistuned.

| Mass shift $\lambda$ | $P(\tau_0)$ | $P(\tau_*)$ |
|---|---:|---:|
| Quadratic $-377r^2/816$ | 0.99993158 | 0.99993156 |
| Quartic $\lambda_a$ | 0.99998509 | 0.99998508 |
| $\lvert\lambda-\lambda_a\rvert\le10^{-4}r^3$ | 0.99997629 | 0.99997628 |

At the exact minimum and its own clock the direct stationary bound gives $P(\tau_*)>0.99998235$ with $\eta_F,\eta_B$ of the last row of Appendix A and $\zeta$ in place of $\beta$. The rounded benchmark $b/K=3.999815200$ at $r=0.02$ satisfies the tolerance row. At this setting Appendix A also bounds the probability at **every** time by $0.999988997$ from above. Improving the timing alone cannot give perfect transfer.

The [clock check](check_clock.py) evaluates the inequalities of this section in rational arithmetic using the recorded upper and lower bounds from Appendix A. It encloses the square roots by integer square roots and $\pi$ by the alternating arctangent series applied to $16\arctan(1/5)-4\arctan(1/239)$. Run it with `python3 check_clock.py` after generating the [three-bond printout](transfer_certificate.txt).

### Which loss persists at longer separations?

The leading leakage argument of Appendix A extends to each fixed $R\ge3$ of this one-species chain. In dimensionless units put $A_R=(R-1)D$ and $v_R=1/[(R+1)D]$. The vacuum one-hop correction has denominator $1/v_R$, the same as for one hop on the screened state. The proof of first-order cancellation for the screened preparation in Appendix A uses distinct boundary bonds, as we have for all these $R$. For the Wilson source the denominators are those of Eq. (8) in the article. Relative to the exact doublet the Wilson leakage has norm $c_R r+O_R(r^2)$, where

$$
 \begin{aligned}
 c_R^2={}&(k+1)\left[
    \tfrac13(A_R^{-1}-v_R)^2+
    \tfrac83\big((A_R+3)^{-1}-v_R\big)^2\right]\\
 &+k\left[\big((RD)^{-1}-v_R\big)^2+
       2\big((A_R+10/3)^{-1}-v_R\big)^2\right].
 \end{aligned}
$$

Indeed the graph of the Wilson preparation and the invariant graph differ to first order by applying the difference of these inverse costs to the same vector on each bond and in each irreducible cut representation. These subspaces are orthogonal. Their first-order difference lies in $Q$, so projection outside the exact doublet changes it only at second order. The coefficient is strictly positive by the singlet end-bond contribution. For tuning through order $R+1$ without additional mistuning, (12)–(14) give $\epsilon/\Delta_0=O_R(r^2)$. The upper loss estimate (10) and the lower loss from the difference of the two conserved leakage norms in Appendix A now agree to leading order. Thus

$$
 1-P(\tau_0)=c_R^2 r^2+O_R(r^3),\qquad
 1-\sup_{\tau} P(\tau)=c_R^2 r^2+O_R(r^3).
$$

The same leading loss holds at $\tau_*$ by (18). These statements require sufficient tuning. At one bond the screened first-order cancellation need not hold, since there is just one bond for both ends. We make no limiting claim here for a continuum trajectory or for the production of asymptotic hadrons.

**Disposition.** P41 and the fixed-chain transfer target of issue 5 are reached. The finite interval, source normalization, mass calibration and distinct clocks are all part of this statement. A time-dependent ramp would add the motion of the spectral frame. A separate construction of improved physical insertions would have to match the first-order complementary component before timing refinements could eliminate the order-$r^2$ loss.

## Appendix A. A rational certificate for the three-bond Hamiltonian

The [calculation](transfer_certificate.py) bounds the *difference* between two independently constructed graphs. One describes the two static eigenstates. The other gives the source-free vacuum on which both sources act. The denominators of these two dressing problems are different. Their mismatch gives both an upper bound on the loss at the tunnelling time and a strictly positive lower bound on the loss at **every** time. The latter fixes the leading deficit even if the transfer time can be chosen freely.

### A.1 Fixed input and the first coefficient beyond quadratic tuning

Use the units of Section 1. Take $0<r\leq 1/50$, $\lambda=b/K-4$ and compare the following three settings,

$$
 \lambda=a_2r^2+a r^4+\delta,\qquad
 a_2=-377/816,\qquad |\delta|\leq m_{\rm tol}\,r^3 .
$$

The choices $(a,m_{\rm tol})$ are $(0,0)$, $(a_4,0)$ and $(a_4,10^{-4})$. We calculate $a_4$ below. In all three rows the approximation is the same, $H_{\rm app}=-\Delta_0\sigma_x/2$ with $\Delta_0=9r^3/(32\sqrt3)$. We give the estimates as functions of $r$ before evaluating at the upper endpoint. A bound on just the endpoint would not suffice.

First set $\delta=0$. Let $U$ be the embedding with orthonormal columns $s,h$ in the static space and the single column $v$ in the vacuum space. In each problem shift the bare energy to zero. Write $W_1=V$, $W_2=a_2N$, $W_4=aN$ and the other $W_j=0$ for $j>0$. Seek a trial graph $Z=U+Y$, $Y=\sum_{j=1}^n r^j Y_j$ with $U^*Y_j=0$. Set $Z_0=U$, $Z_j=Y_j$ for $j>0$. The coefficient equations for $HZ=ZM$ are, successively,

$$
 \begin{aligned}
 C_j&=\sum_{k=1}^j W_k Z_{j-k},\qquad M_j=U^*C_j,\\
 H_0Y_j&=\sum_{k=1}^j Z_{j-k}M_k-C_j,\qquad U^*Y_j=0 .
 \end{aligned}
 \tag{A1}
$$

The right side of the equation for $Y_j$ is perpendicular to $U$. Inverting the bare complementary block fixes $Y_j$. In the static problem $M_1=0$, $M_2=-(181/102){\bf1}$ and $M_3=-9\sigma_x/(64\sqrt3)$. At $a=0$ the two diagonal entries of $M_4$ are

$$
 -\frac{30423383}{1094223360},\qquad
 -\frac{12333}{243712}.
$$

The difference in this order is also the difference for the canonical Hermitian compression (5). Indeed $S-1=O(r^2)$ and $M_2$ is scalar, so that conjugation first affects terms of order five or higher. Since changing $a$ adds $a\Pi$ at order four, the balancing coefficient is

$$
 a_4=\frac{698588371}{30638254080}=0.02280118081\ldots .
 \tag{A2}
$$

This calculation uses a complementary inverse at the bare crossing. It takes no eigenenergies at nonzero hopping as input.

**Exact representation.** The script calls the [original Fock routines](../2025-where-the-flux-lives/code/staggered_string.py) for the list of Cartan labels and the integer fermionic signs only. It builds six times each cut Casimir from the Cartan diagonal $3\sum_i w_i^2-(\sum_i w_i)^2$ and three times the Gram matrices of the ordered colour steps. The $w_i$ count light colours and any signed heavy colour on that prefix. This follows by subtracting the trace generator from the $U(3)$ quadratic form with the half-trace normalization. The final cut includes the heavy conjugate in the static problem. Its sixfold Casimir, denoted by $C_{\rm tot}$, has kernel equal to the global singlets.

There are 1,224 static and 216 vacuum Cartan vectors. Use integer columns $\widehat U=U\mathcal D^{1/2}$ with $\mathcal D=\operatorname{diag}(3,9)$ or $\mathcal D=(1)$. The script stores $Z_j\mathcal D^{1/2}$ and $\mathcal D^{-1/2}M_j\mathcal D^{1/2}$. The inverse is computed on occupation blocks of the rational matrix $H_0+C_{\rm tot}+UU^*$, with the factor 18 clearing denominators. The added terms vanish on the desired solution. For every order the script checks the original equation in (A1), orthogonality and $C_{\rm tot}Y_j=0$ in exact arithmetic. These checks and the complementary gap ensure uniqueness in the required subspace. The colour-singlet condition does not depend on a tolerance for diagonalizing a nearly degenerate block.

### A.2 From a finite polynomial to the exact invariant subspace

Take $n=8$. In either problem $M_Y=U^*HZ$ at zero mistuning is a polynomial through order $n+1$, with the extra coefficient $M_{n+1}=U^*VY_n$. This follows because $N$ has no bare-to-complementary block. Form the **full** polynomial $R_Y=HZ-ZM_Y$, through degree $2n+1$. Its coefficients through degree $n$ vanish by (A1). Define the majorants

$$
 \begin{aligned}
 y&=\sum_{j=1}^n r^j\|Y_j\|_{\rm F},\\
 d_Y&=\sum_{j=n+1}^{2n+1}r^j\|[r^j]R_Y\|_{\rm F}
            +7m_{\rm tol}r^3 y .
 \end{aligned}
$$

The subscript F on a norm denotes Frobenius norm in orthonormal coordinates. Here $[r^j]$ extracts a coefficient. Restoring $\delta$ changes the residual by $\delta(NY-YU^*NU)$, explaining the factor $6+1$. All perturbations of either bare Hamiltonian have norm at most

$$
 p=9r+6(|a_2|r^2+|a|r^4+m_{\rm tol}r^3).
$$

For a conservative common gap use $g=4/3$. Throughout the stated window $p<g/4$. For an isometry $J$ onto the exact low spectrum, $\|J^*HJ\|\le p$ and the complementary equation gives $(g-p)\|QJ\|\le p$ by applying $H_0$ to $QJ$. Consequently the exact graph satisfies $\|X\|\le p/(g-2p)=u_0$ on using the smallest singular value of $U^*J$. The vacuum version has rank one. The half-filled vacuum is the actual ground state by the separate sector bound in Section 2.

Subtract the equations for $X$ and $Y$. The two diagonal perturbations cost at most $2p\|X-Y\|$ and the difference of the quadratic graph terms costs at most $9r(u_0+y)\|X-Y\|$. Hence

$$
 \|X-Y\|\le E=\frac{d_Y}{g-2p-9r(u_0+y)}.
 \tag{A3}
$$

The code checks the positivity of this denominator. We use $y_v,E_v$ for the vacuum bounds and $x=y+E$ for the static graph norm bound. The factor $r^3$ in the mistuning term in $d_Y$ is multiplied by a graph of order $r$. In particular $E/r^2$ has a nonnegative increasing majorant extending to zero. Every bound below, after any displayed divisions by powers of $r$, uses a sum of nonnegative powers or a positive increasing numerator over a positive decreasing denominator. This permits evaluation at $1/50$ for the entire interval.

### A.3 Traceless residual in the canonical frame

Write $\operatorname{sym}M=(M+M^*)/2$. Working first with the symmetric part of the unnormalized matrix avoids losing an order in the estimate of the Hermitian coupling. The exact $M$ differs from $M_Y+\delta\Pi$ by at most $9rE$ in norm. Thus

$$
 d_M=\frac{\sum_{j=4}^{n+1}r^j\|[\operatorname{sym} M_j]_0\|
                +m_{\rm tol}r^3/2+9rE}{\Delta_0}
$$

bounds $\|[\operatorname{sym}M]_0-H_{\rm app}\|/\Delta_0$. The norm of a traceless real symmetric matrix of order two is the square root of half the trace of its square.

Diagonalize $S$ of (5) with eigenvalues $s_1,s_2$ between $1$ and $1+x^2/2$. In this orthonormal frame $\operatorname{sym}M$ has the same diagonal as $H_{\rm eff}$. Its off-diagonal entry is multiplied relative to $H_{\rm eff}$ by $(s_1/s_2+s_2/s_1)/2$. The excess over one is $(s_1-s_2)^2/(2s_1s_2)\le x^4/8=\alpha$. Since the off-diagonal magnitude is bounded by the norm of the traceless matrix, we obtain

$$
 \epsilon/\Delta_0\le \frac{d_M+\alpha/2}{1-\alpha}.
 \tag{A4}
$$

The charge-transfer coefficient in $H_{\rm app}$ has not been adjusted by a fit to the exact doublet.

### A.4 What is prepared at the two ends of the experiment?

For $i=F,B$ put $O_i=F,B$ respectively and $e_i=f,b_2$. With $Y_{v,j}$ the vacuum coefficients, form the raw differences

$$
 d_{ij}=O_iY_{v,j}-Y_j e_i,\qquad
 D_i^{(k)}=\sum_{j=k}^n r^j\|d_{ij}\|+E+E_v .
$$

In particular the coefficients in this difference are subtracted *before* taking norms. The raw source is $O_i(v+X_v)$, where $X_v$ is the exact vacuum graph column. Its norm lies between one and $1+(y_v+E_v)^2/2$ by $O_i^*O_i v=v$ and $\|O_i\|\le1$. The exact unnormalized static graph differs from its isometry by $J(S-1)$ of norm at most $x^2/2$. This gives the two bounds

$$
 \eta_i\le D_i^{(1)}+(y_v+E_v)^2/2+x^2/2 .
 \tag{A5}
$$

The norm of the high-state component $L_i=\|(1-JJ^*)\psi_i\|$ is at most $\eta_i$. There is also a direct overlap check. Multiply the two raw source polynomials on the vacuum graph, summing the absolute values of the coefficients of their inner product against $r^j$. The first three coefficients, of orders zero through two, vanish. Add $E_v(2+2y_v+E_v)$ for the omitted vectors and use that both normalizing denominators are at least one. This bounds the physical overlap by $5.09\times10^{-8}$ throughout the three windows. We allow this overlap in the propagation argument.

### A.5 Transfer and the obstruction to perfect transfer

The [printout](transfer_certificate.txt) gives the polynomial norms and errors, with rational upper enclosures for square roots by integer square root at scale $10^{32}$. Decimal upper bounds are rounded up and lower bounds down. In (10) the script uses $\pi<355/113$. The last column here is an upper bound on the loss calculated before rounding the other columns.

| Setting | $\epsilon/\Delta_0$ | $\eta_F$ | $\eta_B$ | $1-P_{F\to B}(\tau_0)$ |
|---|---:|---:|---:|---:|
| Quadratic | 0.001404466113 | 0.003627811144 | 0.000231137948 | 0.000068412913 |
| Quartic | 0.000000352416 | 0.003627811149 | 0.000231137948 | 0.000014900035 |
| Quartic with tolerance | 0.000321489538 | 0.003627811315 | 0.000231138114 | 0.000023706564 |

At $r=1/50$ the quartic setting gives $b/K=3.9998151997266205\ldots$. The printed benchmark $3.999815200$ in Section 7 of the article lies within the allowed $8\times10^{-10}$ tolerance. This comparison treats the printed number as a choice of input, without assuming that it equals the exact minimizer.

To bound the best possible probability, use the conserved norm in each of the low and high spectral sectors separately. The absolute amplitude is at most
$\sqrt{1-L_F^2}\sqrt{1-L_B^2}+L_F L_B$ by the triangle and Cauchy inequalities. Taking $L_i=\sin\alpha_i$ in the first quadrant, the loss is at least $\sin^2(\alpha_F-\alpha_B)\ge(L_F-L_B)^2$. Equality of the two leakage norms would remove this obstruction. They differ already in first order.

In the vacuum all one-hop inverse costs are $3/16$. For the screened source all allowed first-order hops have the same cost as in the vacuum. On either boundary bond the hop that acts on the sea and the long screened insertion share only annihilators or only creators, so their even products commute, with forbidden products zero on both sides. Internal bonds commute directly. Thus $d_{B1}=0$. For the Wilson source, use the two end bonds with their singlet and octet intermediates and the central bond with its two recouplings. The squared norms in Section 5 of the article yield

$$
 \begin{aligned}
 c_F^{\,2}:=\|d_{F1}\|^2
 &=2\left[\tfrac13(3/8-3/16)^2+
                  \tfrac83(3/17-3/16)^2\right]\\
 &\quad +(1/4-3/16)^2+2(1/6-3/16)^2
 =\frac{19217}{665856}.
 \end{aligned}
 \tag{A6}
$$

Here $c_F$ in (A6) is a source-error coefficient, separate from the fundamental Casimir. The script checks the two first-order identities and $P d_{F1}=0$ in the full colour basis. Since $\|QJ\|\le x$, the norm of the projection of $d_{F1}$ outside the exact doublet is at least $(1-x^2)c_F$. Project the raw source differences, noting that the exact static graph columns disappear under the high-state projection. They give

$$
 L_F\ \ge\ \frac{(1-x^2)r c_F-D_F^{(2)}}{1+(y_v+E_v)^2/2},
 \qquad L_B\ \le\ D_B^{(2)} .
$$

Divide by $r$ before evaluating the worst endpoint. In all three settings $L_F/r>0.16787001$ and $L_B/r<0.00201062$. The unrounded bound gives

$$
 1-\sup_{\tau} P_{F\to B}(\tau)\ge 0.02750934\,r^2 .
 \tag{A7}
$$

For the printed three-bond mass and hopping the two directions of comparison therefore imply

$$
 0.999976293436\ \leq\ P_{F\to B}(\tau_0)
 \ \leq\ \sup_\tau P_{F\to B}(\tau)\ \leq\ 0.999988996264 .
$$

With quartic tuning and zero mistuning (A4) gives $\epsilon/\Delta_0=O(r^2)$, (A5) gives $\eta_F\le r c_F+O(r^2)$ and $\eta_B=O(r^2)$, and the leakage difference is at least $r c_F-O(r^2)$. The inequalities squeeze both losses to the same leading coefficient,

$$
 \lim_{r\to0}\frac{1-P_{F\to B}(\tau_0)}{r^2}
 =\lim_{r\to0}\frac{1-\sup_\tau P_{F\to B}(\tau)}{r^2}
 =\frac{19217}{665856}.
 \tag{A8}
$$

Thus improving the clock alone cannot repair the leading loss. An experiment aiming to exceed this accuracy has to change the preparations or the evolution. This conclusion concerns normalized physical insertions in the one-species closed finite system under the constant Hamiltonian. The [registered converse](https://github.com/arivero/qcdstring/commit/d655ef9) and [one-hop coefficient](https://github.com/arivero/qcdstring/commit/c87d6ad) followed the first source-error upper bounds and preceded these leakage tests.

To reproduce the calculation, run the following command in this directory with Python 3 and SymPy. The two imported Fock routines are in a module that also imports NumPy and SciPy.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 transfer_certificate.py > transfer_certificate.txt
~~~

## Appendix B. Removing the first leakage with a different source

The failure of perfect transfer has suggested a constructive test. Change only the initial preparation. On the three-bond chain use the mass $\lambda_a$ of Section 6 with **zero** additive mistuning. In the static sector take $H=H_{\rm stat}/K-4$ as before and form

$$
 \widetilde\psi_F=\frac{p(H)F\Omega}{\|p(H)F\Omega\|},\qquad
 p(z)=\prod_{a\in\{8/3,17/3,4,6\}} (1-z/a).
 \tag{B1}
$$

The four factors correspond to the one-hop intermediate energies of the Wilson source in the bare static Hamiltonian. This is a linear combination of five gauge-invariant source vectors obtainable by acting with powers of the known Hamiltonian. It does not require the eigenvectors we want to prepare. It is a nonunitary preparation. The estimate concerns the normalized state after that preparation, with no claim about its cost or success probability in a specific apparatus.

By Appendix A the raw Wilson vector differs from the static graph column by $r d_{F1}+O(r^2)$. The exact graph at this tuning satisfies $H J=JH_{\rm eff}$ with $H_{\rm eff}=O(r^2)$ including its scalar term. Thus $p(H)$ leaves each exact graph column unchanged up to $O(r^2)$. Meanwhile $p(H_0)d_{F1}=0$ by the four one-hop energies. Since at fixed size $p(H)-p(H_0)=O(r)$, normalization gives $\|\widetilde\psi_F-Jf\|=O(r^2)$. The unchanged screened source already has this accuracy. The relative generator error is quadratic, hence (10) gives a loss of order $r^4$. This is the [prediction registered after the first bounds](https://github.com/arivero/qcdstring/commit/67711ea). The lower obstruction (A7) still applies to the original Wilson source.

### B.1 A quantitative certificate

Here is a way to avoid charging the change of normalization to the angular error. Use $Y,Y_v$ and $E,E_v$ of Appendix A and put $Z=U+Y$. Denote the two raw source polynomials on $v+Y_v$ by $w_i$, with (B1) applied for $i=F$ only. The polynomial uses the full $H$ at the specified mass. Extract $c_i=\langle U e_i,w_i\rangle$ and let $d_i$ be the sum of absolute coefficients of $c_i-1$ weighted by the powers of $r$. Bound the norm of the exact raw vector minus $c_i(U+X)e_i$ by

$$
 \delta_i=\sum_j r^j\|[r^j](w_i-c_i Z e_i)\|+
 A_i E_v+(1+d_i)E,\qquad
 A_B=1,\quad A_F=\prod_a(1+67/a).
$$

For the factor 67, each colour triplet or antitriplet at a site contributes Casimir $4/3$ and the empty and filled sites are singlets. By the triangle inequality for the column of eight generators the sum over three cuts is bounded by $(2^2+3^2+4^2)4/3$. Adding $6(4+|\lambda_a|)+4+9r$ keeps the norm below 67. This bound is needed only for the tiny vacuum remainder. The explicit vectors are multiplied by the factors before taking norms.

The exact raw vector has norm at least $1-d_i-A_iE_v$ by its component along $U e_i$. Its angle to the exact graph column therefore has sine at most $\delta_i/(1-d_i-A_iE_v)$. The dot product is positive since $\delta_i<1-d_i$ and the graph column has norm at least one. In the frame $J$ that column is $S e_i$. The off-diagonal entry of $S$ is $(X^*X)_{12}/\mathrm{tr}\,S$ by squaring a two by two matrix, so the sine of the remaining angle is at most $|(X^*X)_{12}|/2$. For the latter product sum the coefficient norms of $(Y^*Y)_{12}$ and add $2yE+E^2$. A chord between acute unit vectors is at most $\sqrt2$ times the sine. These estimates give

$$
 \widetilde\eta_F\le0.000004725,\qquad
 \eta_B\le0.000057127,\qquad
 1-\widetilde P(\tau_0)<4\,10^{-9}
 \quad (0<r\le0.02).
$$

The last inequality uses (10) with the quartic residual of Section 6. The [rational computation](filter_bound.py) retains the full polynomial products, checks the cancellation in degrees zero and one and evaluates positive majorants at the upper endpoint. The tighter screened estimate uses the same source with a sharper normalization comparison. [Bounds](filter_bound.txt)

### B.2 Direct finite-spectrum comparison

We also propagate both preparations through all 114 static singlets with the interacting vacuum, using the earlier floating-point construction in the article. The [spectral sum](filtered_transfer.py) subtracts the ground energy in the phase and computes the loss as the norm squared of the final vector perpendicular to the target. At $r=0.02$ and the **printed** mass $3.999815200$ it gives unfiltered loss $1.14113\,10^{-5}$ and filtered loss $4.61\,10^{-8}$. At the **quartic** mass $3.99981519972662\ldots$ the losses are $1.13671\,10^{-5}$ and $1.586\,10^{-9}$. The distinction is observable after filtering. The printed mass is within the tolerance for the original benchmark, outside the zero-mistuning assumption of (B1). Over $0.005\le r\le0.02$ at the sampled quartic masses the filtered loss divided by $r^4$ lies between 0.0099 and 0.0101. This last comparison uses ordinary floating-point eigenvalues at very long times. It illustrates the mechanism. The inequality above relies on the rational graph calculation. [Unrounded numerical diagnostics](filtered_transfer.txt)

Run both programs from the directory of this calculation.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 filter_bound.py > filter_bound.txt
OPENBLAS_NUM_THREADS=1 python3 filtered_transfer.py > filtered_transfer.txt
python3 ../build_article.py tunnelling-bound.md
~~~

### Scope and prior work

The bounded Duhamel estimate is standard and the motivating [PaperLib source](https://github.com/google-deepmind/formal-papers/blob/b2c4f738f3933a9eb0929fd7f27a98fd92eaa729/PaperLib/Analysis/UnboundedOperator/TimeDependentPropagator/Bounded.lean) is independent of this finite-dimensional argument. We make no claim of Lean verification. Spectral filtering and perturbative invariant subspaces are established techniques. The candidate contributions here are the explicit calibration and clock bounds for these physical insertions, the coefficient of unavoidable leakage and its cancellation with the four known intermediate energies. Priority has not been established. A ramp and a uniform large-distance estimate remain open. This contemporary companion calculation was prepared with GPT-6.3 Astra and checked with GPT-6.1 Terra. No human review.
