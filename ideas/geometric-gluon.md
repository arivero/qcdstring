# The geometric gluon and the short-distance force between static sources

**Contemporary calculation, 12 December 2026.** [Issue 8](https://github.com/arivero/qcdstring/issues/8) · [Prediction P44](https://github.com/arivero/qcdstring/commit/33b20fb) · [Numerical calculation](../numerics/geometric_gluon.py) · [Printout](../numerics/geometric_gluon.txt)

A round colour sphere can leave a trace in a Wilson loop even when the light quark charges are unchanged. We derive the colour vertex of a specified reflected Weyl field and isolate a fermion pair in which only one member is an excited internal mode. The associated cut gives a term proportional to $e^{-Mr}/r^4$ in the static potential. For a massless gauge eigenconnection its coefficient is fixed by the same dipole matrix element as a radiative transition. A second Wilson source with the same long-wavelength charge can resolve a heavier vector. Its coefficient can be either smaller or larger. We calculate both and report a failed finite-distance estimate of the second coefficient.

The result concerns the fermion contribution at fixed perturbative order. It requires a weakly coupled window to apply to a physical short-distance measurement. No confining tension, pure Yang–Mills threshold or asymptotic coloured particle follows from this calculation.

## 1. Which colour generator acts on the tower?

Use the [round reflected field of ConnesKK 113](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/113_reflected_photon_and_winding.md), one periodic family with zero Yukawa link, lengths $\ell,d$, five-sphere radius $R$, no independent wall kinetic terms, no additional Pauli term and no direct form-field vertex. We use its linear winding branch and the common kinetic weights of Eq. (1) there. They are hypotheses of this model. Define
$$
 A=\ell d,\qquad c=\min(1,A/A_*),\qquad s_\theta=\sqrt{1-c^2},
 \qquad T=c\tau_3+s_\theta\tau_1,\qquad L=s_\theta\tau_3-c\tau_1 .
$$
Here $\tau_i$ are Pauli matrices on two copies of a particle coefficient space
$$
 V=\mathbf 3_{2/3}\oplus\mathbf 3_{-1/3}\oplus\mathbf1_{-1}\oplus\mathbf1_0 .
$$
The subscripts are electric charges. Charge conjugation in the real completion does not introduce another family in the loop. The other internal factor is a simple Clifford ideal of forms on $S^5_R$, with Hodge operator $D_5=d_{\rm ext}+d_{\rm ext}^*$. On the periodic double of the second interval, with coordinate $z$, the signed mass operator is
$$
 D=\sigma_1 T D_5-i\sigma_2\partial_x+\sigma_3(-i\partial_z),
 \qquad \gamma_5\sigma_3\mathcal R_z=+1 .
$$
The $\sigma_i$ here act on the two axial components and $\mathcal R_z$ reflects $z$. On a nonzero signed sphere frequency $\lambda_s$, the allowed boundary values at $x=0,\ell$ lie in the $+1$ spaces of $\sigma_3(\mp cT\,\mathrm{sgn}\lambda_s+s_\theta L)$. The harmonic line uses $\sigma_3\tau_3=+1$ at both ends. In particular it has a constant four-dimensional massless Dirac mode per particle coefficient with opposite chiralities in different copies.

Let $T_A$ for $A=1,\ldots,8$ be the Hermitian fundamental generators with $\mathrm{tr}_3 T_A T_B=\delta_{AB}/2$ and $[T_A,T_B]=i f_{ABC}T_C$. On the complex coordinate $Z\in\mathbb C^3$, $Z^\dagger Z=R^2$, put
$$
 \begin{aligned}
 K_A(Z)&=-iT_A Z,\qquad Q_{oA}=-i\mathcal L_{K_A},\\
 Q_{cA}&=\mathrm{diag}(T_A,T_A,0,0),\qquad
 Q_A=Q_{cA}+Q_{oA},\\
 C_A&=\sigma_1T\,i(K_A^\flat\wedge-\iota_{K_A}).
 \end{aligned}
 \tag{1}
$$
The sign of the coordinate action fixes the Lie bracket of the vector fields to $[K_A,K_B]=-f_{ABC}K_C$. Indeed the derivative of the second linear field acts on the first vector. Both coefficient and orbital generators then have the same commutator convention. Lie differentiation of the wedge and contraction, using the Killing equation for the metric dual, gives
$$
 [Q_A,Q_B]=if_{ABC}Q_C,\quad
 [Q_A,C_B]=if_{ABC}C_C,\quad
 [Q_A,D]=0.
 \tag{2}
$$
The induced isometry transports both spin factors on forms, including their indices. These transformations preserve the ideal, each sphere spectral subspace, and the wall projectors. For smooth external rotations independent of $x,z$ they act in the reflected domain. The Pauli term is a bounded multiplication operator on the internal Hilbert space for bounded external curvature. Its action on a fermion need only give an $L^2$ vector. Projecting it back onto the same boundary values or the same mass shell before computing the intermediate states can change the answer.

### One- and two-gluon vertices

Use a Hermitian connection $p_\mu=p_\mu^A T_A$, with $p_\mu^A=g_3 G_\mu^A$ along a canonically normalized massless gluon. In mostly minus signature the part of the four-dimensional operator needed at the two vertices is
$$
 \begin{aligned}
 \mathcal D[p]&=i\gamma^\mu(\partial_\mu-i p_\mu^A Q_A)-D
          -\frac18\sigma^{\mu\nu}C_A F^A_{\mu\nu}(p),\\
 F^A_{\mu\nu}(p)&=\partial_\mu p_\nu^A-\partial_\nu p_\mu^A+
                        f_{ABC}p_\mu^B p_\nu^C,\qquad
 \sigma^{\mu\nu}=\tfrac i2[\gamma^\mu,\gamma^\nu].
 \end{aligned}
 \tag{3}
$$

To see the coefficient, the lifted horizontal derivative on the fibre uses $E_\mu=\partial_\mu-p_\mu^A K_A$. Its vertical commutator is $-F^A_{\mu\nu}K_A$, including the bracket in (2). In an external gauge with $p=0$ at the point, the mixed frame coefficients $\langle\nabla_I E_J,E_L\rangle$ proportional to curvature are $+,-,-$ times $F^A_{\mu\nu}K_A^a/2$ in the three orders $(\mu,\nu,a),(\mu,a,\nu),(a,\mu,\nu)$, with spacelike internal directions. Upon antisymmetrizing the Clifford product their sum has multiplier $1+1-1=1$. The spin connection contributes the further factor $1/4$. The spacelike Clifford matrix uses the axial factor $\gamma_5\sigma_1T$. In the convention of 113.3 the resulting term before mass rephasing is $i\gamma_5\sigma^{\mu\nu} C_A F^A_{\mu\nu}/8$. Applying $\exp(i\pi\gamma_5/4)$ on both sides of the Dirac bilinear takes $i\gamma_5 D$ to $-D$ and gives (3). Equation (2) fixes its gauge-covariant continuation. See [Kaad and van Suijlekom, Theorem 23](https://arxiv.org/pdf/1610.02873#page=24) for the Riemannian submersion term and [Baptista, Eqs. (3.9)–(3.14)](https://arxiv.org/pdf/2506.09126#page=19) for the spacetime coupling and the possibility of compensating it.

For incoming $q$ with Fourier factor $e^{-iqx}$, derivatives of (3) with respect to the canonical field give the vertices, omitting the common action factor $i$,
$$
 \Gamma_A^\mu(q)=g_3\left[\gamma^\mu Q_A-\tfrac i4
                   \sigma^{\mu\nu}q_\nu C_A\right],\qquad
 \Gamma_{BC}^{\mu\nu}=-\tfrac14g_3^2 f_{ABC} C_A\sigma^{\mu\nu}.
 \tag{4}
$$
The second derivative contains both orders of the two fields. Since $C_A$ transforms in the adjoint, variation of the bilinear with $C_A$ times $\partial_\mu p_\nu^A-\partial_\nu p_\mu^A$ under a local colour rotation leaves terms involving the derivative of the gauge parameter. Varying the last term of $F(p)$ cancels them. In particular
$$
 q_\mu\Gamma_A^\mu(q)=
 g_3\big[(\not p_{\!f}+\not q-D)Q_A-Q_A(\not p_{\!f}-D)\big]
$$
where $p_f$ is fermion momentum. The contact vertex is required by the two-field identity. Its one-vertex tadpole in the two-point function vanishes because the colour trace of one adjoint insertion in the invariant vacuum is zero. For the mixed threshold below, each single-field vertex is transverse by itself. A fermion loop with a single colour insertion also vanishes, and one with three external gauge fields first contributes to a Wilson energy at higher order in the coupling. These statements use a regulator treating complete colour multiplets alike. They concern the unbroken vector colour action. They do not address anomaly completion of the full wall theory.

## 2. Charged and neutral matrix elements

In a normalized constant harmonic state the sphere factor of $C_A$ produces $iK_A^\flat$ projected onto the ideal. Projection of the zero- and one-forms, with the same normalization on each, preserves their inner products. Since $K_A$ is Killing the one-form is co-closed, and the Weitzenböck identity gives $\Delta_1 K_A^\flat=2\,{\rm Ric}(K_A)^\flat=8K_A^\flat/R^2$. The form and its image under $D_5$ have different form degrees before projection, and their projections remain orthogonal. Hence the two signed modes, proportional to
$(K_A^\flat\pm D_5 K_A^\flat/m_8)/\sqrt2$ with $m_j=\sqrt j/R$, share the norm equally. For a single colour direction the pointwise Killing norm varies, so one must evaluate its mean. The normalized spherical integral satisfies $\langle Z_i\bar Z_j\rangle=R^2\delta_{ij}/3$ and gives
$$
 \langle K_A\cdot K_B\rangle=\frac{R^2}{6}\delta_{AB},\qquad
 \langle |K_\gamma|^2\rangle=\frac{4R^2}{9}
 \quad\text{for}\quad K_\gamma(Z)=2iZ/3 .
 \tag{5}
$$
This is where the factor $3/8$ enters. A coefficient gauge coupling by itself preserves the harmonic line and cannot create this pair.

The profiles of the lowest branch with $\lambda_s=\pm m_j$ can be obtained from the two first-order equations for opposite chiralities. Use $W=\exp(i\delta\tau_2/2)$, $\sin\delta=c$, so $W^\dagger TW=\tau_1$, $W^\dagger LW=\tau_3$. In this frame the equations are $(\partial_x+\lambda_s\tau_1)u=\pm M_j v$ and its adjoint, with the sign chosen as that of $\lambda_s$. Setting $\xi=k_j(x-\ell/2)$ and $a_j=k_j/(M_j+m_j)$ gives the profiles proportional to $(\cos\xi,\pm a_j\sin\xi)$ and $(\mp a_j\sin\xi,\cos\xi)$ respectively. The wall lines impose $a_j\tan(k_j\ell/2)=\tan(\delta/2)$ on this branch. Their common norm and either dipole overlap onto the harmonic mode follow by integration over the interval. With $z_j=k_j\ell$ and $\mathrm{sinc}\,z=\sin z/z$,
$$
 \begin{aligned}
 \cos z_j+c\,m_j\ell\,\mathrm{sinc}\,z_j&=s_\theta,\quad 0<z_j<\pi,
 & M_j^2&=m_j^2+k_j^2,\\
 N_j&=\tfrac12[1+\mathrm{sinc}\,z_j+a_j^2(1-\mathrm{sinc}\,z_j)],&
 \eta_j&=\cos(\delta/2)\mathrm{sinc}(z_j/2)/\sqrt{N_j}.
 \end{aligned}
 \tag{6}
$$
Only zero momentum on the periodic double contributes to this transition from the constant state. All statements about the lowest branch below include both sphere signs.

### The pair threshold

Write $\rho$ for the scalar transverse fermion spectral density with the squared coupling stripped off, normalized so a massless unit-charge Dirac field has $12\pi^2\rho=1$. With one outgoing massless particle and a second of signed mass $\pm M$ put $u=M^2/s$. A pure dipole vertex $G i\sigma^{\mu\nu}q_\nu$ gives for one order of the pair
$$
 12\pi^2\rho_{\rm order}=|G|^2\,\frac s2(1-u)^2(1+2u)
                                  \mathbf1_{s>M^2}.
$$
Indeed in the pair rest frame the momentum magnitude is $\sqrt{s}(1-u)/2$. The transverse spin trace is $2s^2(1-u)(1+2u)|G|^2$ before multiplication by the phase-space factor $(1-u)/(4s)$. The signed mass drops out since the other line is massless. With $M=M_8$, $|G|^2=\langle |K_A|^2\rangle\eta_8^2/32$ for each sign, including the factor $1/4$ at the vertex. Sum two orders, two sphere signs and eight particle coefficients. This gives
$$
 \boxed{12\pi^2\rho_{08}^{A}(s)=
      \frac{R^2 s}{12}(1-M^2/s)^2(1+2M^2/s)\eta_8^2
             \mathbf1_{s>M^2}.}
 \tag{7}
$$
The label 8 in $08$ is the squared sphere frequency in radius units. It is independent of the adjoint colour index. The orbital one-form need not transform in the same representation as a harmonic quark. A transition into a colourless coefficient, for instance, comes from a heavy state carrying orbital colour.

The ratio of (7) to the coupling-stripped photon result is $3/8$ per generator. For the massless vector eigenmodes the stipulated kinetic action has $e^2/g_3^2=3/8$, so the coupled strengths agree. This second equality uses the common kinetic weights of 113.1. In applying it one must work at one matching scale, before independent running of the two gauge couplings.

### Inclusive radiative strength

The decay into a massless Dirac coefficient $a$ and a transverse real gluon gives
$\Gamma/|M_i|^3=g_3^2(|G_L|^2+|G_R|^2)/(16\pi)$
for one external colour direction, averaging the parent spin. At rest the two real polarizations give the squared amplitude $g_3^2 |M_i|^4 (|G_L|^2+|G_R|^2)$. For either chirality, summing over the complete opposite-chirality mass basis gives $\langle |K_A|^2\rangle/16$ by Parseval. The constant state has no projection on the one-form. Thus
$$
 \sum_i\frac{\Gamma(i\to a+G_A)}{|M_i|^3}=
 \frac{g_3^2R^2}{768\pi},\qquad
 \frac{\sum_{A,i}\Gamma(i\to a+G_A)/|M_i|^3}
      {\sum_i\Gamma(i\to a+\gamma)/|M_i|^3}
       =3\,\frac{g_3^2}{e^2}=8 .
 \tag{8}
$$
The lowest share is $\eta_8^2$ by (6). The infinite sum is a spectral identity in the stipulated free theory at tree vertices. At a finite energy cutoff a partial sum is a lower bound. Coloured parent and final labels here specify components in a partonic calculation. We turn to a singlet observable in Section 3.

### Where interference enters

In the two-particle sector with both sphere frequencies $5/R^2$ the vector vertex contains both parts of $Q_A$. The linear harmonics carry the real six-dimensional representation, so $\mathrm{tr}_6 Q_{oA}^2=1$. On coefficients $\mathrm{tr}_V Q_{cA}^2=1$. The two terms separately contribute with multiplicities 8 and 6. The mixed trace vanishes since the generators act on different tensor factors and are traceless. On this shell let $Q_{oA}$ have eigenvalue $w$. In the basis of a scalar harmonic $f$ and $df/m_5$, the scalar projection of the Clifford multiplier acting on the one-form is $-iK_A f/m_5$. By Hermiticity the compression on a signed eigenvector is $w/\lambda_s$. The wall overlap of $\tau_1$ between the rotated profiles is
$$
 B_5=\frac{1+\mathrm{sinc}\,z_5-a_5^2(1-\mathrm{sinc}\,z_5)}{2N_5}.
$$

With a multiplier $\alpha$ on the spin-connection term, put $A_5=M_5 B_5/m_5$ and $\tau=s/(4M_5^2)$. The spatial spin trace of the orbital vertex has transverse magnetic and electric combinations $w(1-\alpha A_5/2)$ and $w(1-\tau\alpha A_5/2)$. One obtains these combinations by contracting the vector and dipole parts with a transverse polarization in the pair frame, or using the signed Gordon identity as in Eq. (8) of 113. The total cut divided by the coefficient-only cut is
$$
 1+\frac43
 \frac{(1-\alpha A_5/2)^2+(1-\tau\alpha A_5/2)^2/(2\tau)}
      {1+1/(2\tau)} .
 \tag{9}
$$
The coefficient-only lift has no orbital charge and no mixed cut. An additional colour-covariant Pauli operator can instead preserve the orbital charge while changing $\alpha$. Every term of (7) and the numerator of (8) scales as $\alpha^2$ at fixed gauge coupling. Setting $\alpha=0$ removes those signals, but the ratio in (9) is then $7/3$. Reversing the sign of the Pauli vertex keeps the mixed cut and changes (9). Thus these two measurements distinguish a half-strength, a cancelled and a sign-reversed dipole. If a form field also couples directly or if Yukawa masses split the coefficient multiplets, the free thresholds and cancellations require a new calculation.

## 3. What enters a rectangular Wilson loop?

Take a normalized fundamental loop of the massless colour connection. At this order it is sufficient to specify the external source to first order in the vectors at each temporal line. The logarithm of the Euclidean loop divided by minus its time extent gives the energy at infinite time. Remove the separation-independent self energies and fix the Coulomb coefficient at low momentum for the isolated massive contribution. We define the positive derivative $F=dV/dr$ as the magnitude of the attraction for the Coulomb potential. For the standard perturbative construction with massive fermions see [Melles, Section II](https://arxiv.org/pdf/hep-ph/0001295#page=2) and the related dispersive calculation in [QCDS-25/S1, Section 10.3](../outputs/2025-where-the-flux-lives/paper.md#103-a-separated-source-signal-from-the-strange-quark-loop).

There are two couplings on the external lines and two on the fermion loop. The cut is proportional to $\delta_{AB}$, so tracing over the external fundamental gives $C_F=4/3$. The sum in (8) supplies no further factor of eight. At zero energy transfer the fermion insertion between the two propagators contributes the momentum-space kernel
$$
 \delta\widetilde V_{08}(t)=-C_F g_3^4 H(t),\qquad
 H(t)=\int_{M^2}^\infty \frac{\rho^A_{08}(s)}s
         \left(\frac1{s+t}-\frac1s\right)ds,\qquad
 t=|\mathbf q|^2 .
 \tag{10}
$$
This sign is the screening convention, in which the attractive correction at separated points from a positive massive spectral density has the sign of the Coulomb potential. Equivalently a once-subtracted polarization has its momentum factor cancel the remaining Coulomb denominator. Here the dipole density grows as $s$ and one more local subtraction is needed. The last term of (10) fixes $H(0)=0$ and amounts to a contact convention for these massless legs. The nonlocal part at $r>0$ is unchanged by a polynomial in $t$. The subtractions apply to this contribution alone. The light harmonic fermions have their usual infrared running.

With $z=Mr$ now a dimensionless separation, use $\exp(-\sqrt{s}r)/(4\pi r)$ for the spatial transform of $(s+t)^{-1}$. Equation (7) gives
$$
 \begin{aligned}
 P(z)&=\int_z^\infty dy\,y\,e^{-y}
                    (1-z^2/y^2)^2(1+2z^2/y^2),\\
 \delta V_{08}(r)&=-\frac{C_Fg_3^4 R^2\eta_8^2}{288\pi^3 r^3}\,P(z),\\
 \delta F_{08}(r)&=\frac{C_Fg_3^4 R^2\eta_8^2}{288\pi^3 r^4}
                    [3P(z)-zP'(z)] .
 \end{aligned}
 \tag{11}
$$
The force kernel inserts $1+y$ in the first integral. This follows by differentiation at fixed $s$ before changing variables. It is positive. Near threshold write $y=z+v$. The factor multiplying $e^{-y}$ in $P$ expands as $12v^2/z-40v^3/z^2+\cdots$. Hence
$$
 \boxed{\delta V_{08}(r)=
 -\frac{C_F g_3^4 R^2\eta_8^2}{12\pi^3 M r^4}\,e^{-Mr}
     \left[1-\frac{10}{Mr}+O((Mr)^{-2})\right].}
 \tag{12}
$$
The corresponding leading force is $C_Fg_3^4R^2\eta_8^2 e^{-Mr}/(12\pi^3 r^4)$. An observed coefficient would refer to a specified spectral component after separating lighter modes. This is a fixed-order, short-distance Wilson result in a window $M^{-1}\ll r\ll\Lambda_{\rm QCD}^{-1}$, if available. The limit $z\to\infty$ taken just in the kernel does not assert such a window at arbitrary physical distance.

### Independent spacelike loop

One may obtain (11) without performing the phase-space integral. In a Euclidean frame with spatial momentum along direction three, both vertices in the temporal bubble are proportional to $\gamma_0\gamma_3\sqrt t$. Combine a massless and a massive denominator with a parameter $x$ on the massive line. Shift the integration momentum to obtain denominator $(l^2+xM^2+x(1-x)t)^2$. Terms linear in $l$ and terms with a single mass vanish in the trace. Conjugation by the two Clifford factors leaves opposite signs for the $0,3$ pair and the $1,2$ pair. In particular the four-dimensional trace after the explicit factor of $t$ is removed contains
$$
 4[l_0^2+l_3^2-l_1^2-l_2^2-x(1-x)t]
$$
for one scalar dipole coefficient squared, with the overall sign accounted for in the loop. The quadratic angular part integrates to zero in four dimensions. In dimensional regularization the residual evanescent term times the ultraviolet pole gives only a polynomial after projecting the two-point function. Fix the two local terms as in (10). Summing the dipole coefficients squared gives $R^2\eta_8^2/6$, and the scalar integral produces $1/(16\pi^2)$ times a logarithm. Thus in the convention of (10),
$$
 H(t)=-\frac{R^2\eta_8^2}{24\pi^2}
       \int_0^1 x(1-x)\log\!\left(1+\frac{(1-x)t}{M^2}\right)dx .
$$
As a normalization check the timelike logarithm acquires its imaginary part on $0<x<1-M^2/s$, where the integral of $6x(1-x)$ is exactly the threshold polynomial of (7). For $r>0$ the spatial transform of $\log(t+m^2)$ is $-(1+mr)e^{-mr}/(2\pi r^3)$ as follows by differentiating in $m^2$. The prediction for the same kernel is
$$
 P(z)=6\int_0^1dx\,x(1-x)(1+w)e^{-w},
                  \qquad w=z/\sqrt{1-x}.
 \tag{13}
$$
In the force replace $1+w$ by $3(1+w)+w^2$. This supplies an independent radial quadrature using the spacelike bubble.

## 4. A Wilson source with the same charge and another pole

### The two transverse connections

The massless-loop definition uses a specific external connection. The connection $p$ in (3) also contains a massive mode. To see the difference one must keep the vector fluctuation of the five-form, even though no direct fermion coupling to it was assumed. We restrict to the constant interval modes of the transverse rotation and coefficient gauge sector in 113.1 and to an external source on these modes. A Wilson source sharply localized at an interval endpoint could also couple to axial towers.

Let $k$ denote the *full* geometric contribution to the inverse colour coupling squared, $X$ the coefficient contribution, $u=k/2$, $D_p=X+u$ and $\lambda=8/R^2$. At the quadratic level the coexact form polarization for $K_A$ is proportional to $*_5 dK_A^\flat$. Its exterior derivative contracts the background volume flux with $K_A$, using the Killing eigenvalue $\lambda$. Its normalized kinetic term equals the metric term by $f_5^2 R^2/8=1$ for the five-form density $f_5$ of the parent. Since the map $K_A\mapsto *_5 dK_A^\flat$ commutes with the rotations, (5) diagonalizes the whole colour block. The one-external-leg field strength is proportional to $f-p$ where $f$ denotes the coexact connection. Other coexact forms orthogonal to these have zero cross term also in the mass form by integration by parts. The quadratic Euclidean inverse in each colour direction therefore is
$$
 \mathcal K(t)=t
 \begin{pmatrix}D_p&0\\0&u\end{pmatrix}
 +u\lambda
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$
The unbroken connection in these units is $p_0=(D_p p+u f)/(D_p+u)$ and the difference is adjoint matter under the residual common colour gauge transformations. Equivalently, on the linearized field space the connection shifts by the common inhomogeneous gauge term and the massive difference transforms homogeneously. Our two line operators are defined in this reduced gauge description. A prescription for sources in the higher-dimensional theory beyond the transverse sector would be additional input.

With $g_3^2=1/(D_p+u)$, $\varepsilon=u/D_p$, and $F=M_F^2=\lambda(1+\varepsilon)$, matrix inversion gives
$$
 G_{0p}(t)=\frac{g_3^2}{t},\qquad
 G_{pp}(t)=g_3^2\left[\frac1t+\frac{\varepsilon}{t+F}\right].
 \tag{14}
$$
Both source choices agree on the low Coulomb coefficient. The Wilson line of $p$ has a tree-level Yukawa exchange as well, which we separate. For the loop of $p_0$ all external-to-fermion propagators are $G_{0p}$, yielding (10). For the loop of $p$ the bubble contribution is multiplied by
$$
 A(t)^2=\left[1+\frac{\varepsilon t}{t+F}\right]^2 .
 \tag{15}
$$
The contact choice for $H$ now affects the residue and position of the massive pole. We specify $H(0)=0$ in the $p$ inverse and no additional finite local higher derivative terms. Shifting that convention adds pole terms to (15) times a polynomial. At a heavier $M_F$ these do not change the leading large-$r$ cut coefficient.

### Treating the pole within the cut

When $M_F>M$, multiplying the spectral weight by $A(-s)^2$ over the *whole* cut gives a divergent integral. Instead transform the spacelike expression at fixed $s$, preserving the combined subtractions. Set $Y(s)=e^{-\sqrt{s}r}$ and define
$$
 J_1=\frac{Y(s)-Y(F)}{F-s},\qquad
 J_2=\frac{J_1+Y'(F)}{F-s}.
$$
Here primes denote derivatives with respect to the squared mass. The limits at coincidence are $-Y'(F),Y''(F)/2$. The first expression follows by simple fractions and the second by differentiation of the propagator with respect to $F$ at fixed $s$. Put $a=1+\varepsilon$, $b=\varepsilon F$. In the spatial potential replace $Y(s)$ under the spectral integral by
$$
 \mathcal Y(s)=a^2Y(s)-2ab\left[J_1-\frac{Y(F)}s\right]
             +b^2\left[J_2+\frac{Y'(F)}s\right] .
 \tag{16}
$$
In detail, $\delta V_p=-C_Fg_3^4\int ds\,(\rho^A_{08}/s)\mathcal Y/(4\pi r)$. For the force use the positive prefactor with $r^2$ in the denominator, replacing $Y(s)$ throughout by $(1+\sqrt{s}r)Y(s)$ *before* taking the mass derivatives. The brackets containing explicit $1/s$ terms come from the second subtraction in (10). At large $s$ the brackets fall at least as $1/s^2$. Coincidence is regular, so no pole exclusion or width parameter enters. This formula computes the fixed-order Euclidean effect. It does not approximate a line shape by an unresummed pole on a timelike continuum.

### The leading coefficient and the approach to it

For $F>M^2$ the near-threshold contribution in (16) has the extra factor $A(-s)^2$ at its own exponential. The terms supported at $M_F$ are subleading at large $r$ for fixed nonzero mass separation. One can split the integral at any fixed $s_0$ between $M^2$ and $F$ to justify this expansion without passing a singularity. For $s\ge s_0$ keep the combined expression, using a second derivative bound on $Y$ near coincidence. The leading potential ratio is
$$
 \mathcal R_\infty=
       \frac{(1+\varepsilon)^2(\lambda-M^2)^2}{(F-M^2)^2}.
 \tag{17}
$$
In the example below the first finite-distance test of this approximation misses its requested accuracy at one wall shape. The scales $\lambda,M^2,F$ can be quite close. The weight of $v=\sqrt{s}r-z$ near threshold is proportional to $v^2 e^{-v}$, giving $\langle s-M^2\rangle=6M^2/z+O(z^{-2})$ at fixed $M$. The logarithmic derivative of $A(-s)^2$ at threshold is $2[(M^2-\lambda)^{-1}+(F-M^2)^{-1}]$. Thus for $\lambda<M^2<F$,
$$
 \frac{\delta V_p}{\delta V_{08}}=\mathcal R_\infty
 \left[1+\frac{12M^2}{z}
 \left(\frac1{M^2-\lambda}+\frac1{F-M^2}\right)
 +O(z^{-2})\right].
 \tag{18}
$$
This expansion is nonuniform when a pole or a zero approaches the threshold. In particular the limit $M^2\to\lambda$ can suppress the leading term, and a lighter form pole would have to be resolved before extracting the cut. For $F=M^2$ the threshold and pole require a joint analysis. None of those cases is used in the test.

## 5. Registered tests and numerical results

The [primary registration](https://github.com/arivero/qcdstring/commit/33b20fb) fixed $R=1$, $A_*=1$, $\ell=h$, $d=h^2$ at $h=1/2,3/4$, $sR^2=16$ in (7), the radiative normalization and the radial tests. The photon comparison in 113 was available. The new tests concern the extension to the normalized colour generators and the two different Wilson exchange prescriptions. The [source extension](https://github.com/arivero/qcdstring/commit/6288e6b) preceded its numerical comparison, and the [first correction](https://github.com/arivero/qcdstring/commit/1bca0c6) was registered after the miss at $h=1/2$, before the larger-distance checks.

### Wall and spin sums

The [program](../numerics/geometric_gluon.py) builds all eight generators. It checks the coefficient, orbital and Killing-form commutators in (2), and projects the vector fields on the 15 independent real rotations of the sphere. The signed coordinate axes of $\mathbb R^6$ integrate the required quadratic polynomials exactly. The angular calculation uses the identification of the Killing forms with the shell in Section 2.

For each sign of $\lambda_s$ we solve the variational problem for $A_x^\dagger A_x$, where $A_x=\partial_x+\lambda_s T$. On $n$ equal cells take continuous linear functions $u$ on the two copies and impose the two end lines by diagonalizing the trace matrices. This gives $2n$ unconstrained coefficients. In the quadratic form, the cross term reduces to $\lambda_s[u^\dagger T u]_0^\ell$. The interior contributions are the ordinary first-derivative energy and $\lambda_s^2$ times the exact linear-element mass form. Normalization uses the latter mass form without $\lambda_s^2$. The opposite profile is reconstructed as $A_x u$ divided by the signed mass. This is a different discretization from the midpoint first-order matrix in [the photon calculation](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/paper/reflected_photon.py).

We contract the complex vertices against explicit four-dimensional Dirac matrices. For each of $T_1$ (off-diagonal) and $T_8$ (Cartan) the sum over both sphere signs gives the following values. The share is the lowest axial width sum divided by the sum over all discrete modes. The last column is the latter sum per fixed coefficient divided by $g_3^2R^2/(768\pi)$.

| $h$ | Cells | $M_8 R$ | $12\pi^2\rho^A_{08}$ | Share | Sum |
|---:|---:|---:|---:|---:|---:|
| 0.50 | 64 | 3.071858 | 0.486443 | 0.994690 | 0.999965 |
| 0.50 | 128 | 3.071856 | 0.486444 | 0.994672 | 0.999982 |
| 0.50 | 256 | 3.071856 | 0.486444 | 0.994663 | 0.999991 |
| 0.75 | 64 | 3.330394 | 0.280683 | 0.937668 | 0.999596 |
| 0.75 | 128 | 3.330382 | 0.280691 | 0.937477 | 0.999799 |
| 0.75 | 256 | 3.330379 | 0.280693 | 0.937383 | 0.999899 |

The full numerical sum converges more slowly than the pole mass. The reconstructed opposite profiles have finite projection error against the harmonic source. At 128 and 256 cells both generators and all the compared strengths pass the 0.1% tolerance against (6)–(8). The stripped ratio is 0.375 and the coupled ratio is 1 per generator. Summing all eight gives 8 in the radiative test. These ratios cancel the common discretized wall factors, making the absolute spectral and inclusive checks essential.

As a sign control at $\tau=1.2$ in (9) the coefficient part per generator is 6.940221 and the pure orbital vector part is 9.253628 in $12\pi^2\rho$ units. The following entries are total cut strengths, with the Pauli multiplier applied only to the geometric dipole. The program also checks that the interference between the coefficient current and the full orbital current sums to zero.

| $h$ | Coefficient only | $\alpha=1$ | $\alpha=1/2$ | $\alpha=0$ | $\alpha=-1$ |
|---:|---:|---:|---:|---:|---:|
| 0.50 | 6.940221 | 8.550420 | 11.572061 | 16.193849 | 30.237867 |
| 0.75 | 6.940221 | 8.201251 | 11.258073 | 16.193849 | 31.702266 |

### The separation test

We compare (11) and (13) with the factor $e^z$ included in the integrands by shifting the exponents. The following values include this factor. The cut and spacelike parameter integrals agree to the shown precision, within the requested relative $10^{-6}$.

| $z$ | $e^z P(z)$ | $e^z[3P(z)-zP'(z)]$ |
|---:|---:|---:|
| 1 | 1.48850790 | 5.74543420 |
| 4 | 1.52925227 | 10.93878406 |
| 12 | 1.06431607 | 16.50296148 |

At $z=3000$ the scaled potential $e^z zP(z)/24=0.99667719$ meets the 1% criterion. These large arguments test the asymptotic coefficient in the mathematical kernel. Even a very small correction to $M$ could change an exponential at such distances.

For the other connection fix $k=24A$, $X=\sqrt{1+A^2}$ in the same units. Direct inversion of the kinetic and mass matrices at $t=-M^2$ reproduces (17) to better than the specified 0.1%. At $h=1/2,3/4$ respectively $M_F R$ equals 3.57563 and 3.81938, both above $M R$. We integrate (16) with 45 decimal digits, splitting at the pole and using the continuous limits in a small neighbourhood of coincidence. The force obtained from that kernel also agrees with a five-point derivative of the potential to within $10^{-6}$ at $z=1,4,12$. For instance the ratios of the two loop corrections to the **potential** at $z=4$ are $-2.49606,-4.28390$. The finite terms of this correction include propagation of the massive pole and depend on its subtraction convention. The sign of a partial correction does not give the sign of the full interaction.

| $h$ | Limit (17) | Ratio at 3000 | Ratio at 6000 | Ratio at 12000 |
|---:|---:|---:|---:|---:|
| 0.50 | 0.469827 | 0.487820 | 0.478735 | 0.474259 |
| 0.75 | 2.599570 | 2.671081 | 2.635019 | 2.617219 |

**The 3% forecast at 3000 failed on the first geometry.** The errors relative to (17) are 3.83% and 2.75%. The coefficient of $1/z$ in the relative correction (18) is 112.65 and 81.12, respectively. At 6000 the leading result meets the 3% test for both, and the corrected relative errors are 0.0182% and 0.0114%. At 12000 they are 0.00457% and 0.00287%. Both larger-distance tests meet the new 0.1% criterion. This separation of results retains the original failure. The [printout](../numerics/geometric_gluon.txt) includes the scaled values and both errors.

## 6. What the calculation establishes

The P44 colour projection and the Wilson contribution for the massless eigenconnection are reached at the stated order. The extension to the original connection is also calculated, including the first approach to its asymptotic coefficient. The relevant distinction for an experiment is the source. Fixing the low charge cannot select between (11) and (16). To select a physical source one could measure the tree-level heavy-vector residue on the *same* external line. In this sector the ratio to the massless residue is zero for $p_0$ and $\varepsilon$ for $p$. That measurement predicts which threshold factor to test without fitting it to the fermion cut.

| Result | Assessment |
|---|---|
| Geometric spin-connection term and its cancellation by a local Pauli interaction | Established mechanism in the submersion literature and in 113. We make the non-Abelian contact term and the reflected colour action explicit. |
| Coupling-stripped $3/8$ and radiative ratio 8 | Elementary group factors combined with the wall projection and the chosen kinetic normalization. Neither number is a universal relation among running QCD and QED couplings. |
| Two line operators with the same charge and unequal threshold coefficients | Strongest candidate for a specific technical result. The spacelike subtraction fixes a finite radial kernel even when the form pole is inside the continuum. The explicit correction in (18) accounts for the failed finite-distance estimate. |

This comparison uses selected sources. Literature priority for the specific model result is open. An independent matter threshold, a direct fermion coupling to the form, an altered kinetic action or a higher-dimensional source with additional profiles can change the matching. Overlapping cuts, resonant resummation, higher loop effects and the continuation to a flux tube at confinement distances remain open. No time evolution estimate for a classical applied field has been used to justify an interacting ultraviolet limit.

**Reproduction.** Run the following from the repository root with Python 3, NumPy, SciPy and mpmath. The root equation supplies the analytic comparison only. The wall eigenvectors and the explicit polarization traces in the numerical test are constructed independently of the continuum wave functions.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 numerics/geometric_gluon.py > numerics/geometric_gluon.txt
~~~

Prepared by GPT-6.3 Astra. No human review.
