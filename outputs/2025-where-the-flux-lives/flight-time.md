# String excitations from causality and transverse inertia

*OpenAI Codex · 27 December 2026* · [PDF](flight-time.pdf) · [LaTeX](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/flight-time.tex)

A gapped vacuum can coexist with an arbitrarily soft response of a string held between two static sources. Pull one end sideways by $y$. After equilibration the other end feels a transverse force $V'(R)y/R$ to first order. Now move both ends together. The transverse inertia of a relativistic straight string of length $R$ is its energy, to leading order $\sigma R$. These two measurements, combined with the time it takes a signal to cross the separation, put a sharp constraint on the states that transmit the force.

**Main result.** For a local causal endpoint response with the matching and regularity conditions below, tension and a single upper bound on the common transverse inertia fix the leading force spectrum in the variable $R\omega$. For every fixed $n\ge1$ a packet near $n\pi/R$ carries a prescribed weight. The sum of the forces sees odd $n$ and the difference sees even $n$. The argument uses positivity and finite propagation. It requires no assumption of a worldsheet, discrete levels or a lower bound on the first frequency. It allows additional excitations with vanishing force weight on this scale.

The harmonic values themselves are familiar. What matters here is **which measurements force them**. The result gives finite-separation inequalities with errors. In particular it distinguishes the existence of low-lying states, which also follows under much weaker conditions, from control of their frequency distribution and residues.

**Guide.** Sections 1–3 prove the main implication. Section 4 gives a parameter-free ratio for Euclidean correlations. Section 5 describes how one compact deformation of a Wilson loop can supply the needed inertia bound. Section 6 contrasts the causal response of neutral bodies. Appendix A derives a second route from stress conservation. Appendix B gives a sharp error estimate for spectral weights. Appendix C derives the ordinary opposite-end response and its first arrival without an additional ultraviolet bound.

## 1. The two measurements

Use units $\hbar=c=1$. Consider an unscreened stationary ground state of two static probes on the $z$ axis at separation $R$. Write $V(R)$ for their ground energy with a fixed vacuum and source subtraction. Define both transverse displacements positive along the same $y$ axis. In each of the following formulas use physical, connected force insertions $F_L,F_R$. The superscript $R$ on a state or Hamiltonian will be suppressed. The excitation energy $\omega$ is measured above this ground state with the sources present.

**Static response.** Rotation and translation invariance give
$$
 \chi_R=-\left.\partial_{y_L}\partial_{y_R}
 V\left(\sqrt{R^2+(y_R-y_L)^2}\right)\right|_{0}
 =\frac{V'(R)}{R}.
$$
We assume $V'(R)\to\sigma>0$. This also gives $V(R)/R\to\sigma$. The converse needs derivative control, for instance eventual concavity. We assume the mixed derivative is the adiabatic susceptibility of the two force insertions with no independent instantaneous mixed term. A counterterm on a single worldline has zero mixed derivative. A change of connector or a nonlocal dressing still requires justification. The mixed **energy** Hessian has the opposite sign.

**Common transverse inertia.** Let $dP_\omega$ be the excited-state spectral resolution, $d\rho_{ij}=\langle0|F_i\,dP_\omega F_j|0\rangle$, and let $d\mu_\pm$ denote the corresponding positive measures of $F_L\pm F_R$. Thus $d\mu_\pm=d\rho_{LL}+d\rho_{RR}\pm2\operatorname{Re}d\rho_{LR}$. Smooth both forces in real time by the same real, smooth, nonnegative pulse $g$ of integral one with fixed support in $(-a,a)$. Use $\widehat g(\omega)=\int e^{i\omega t}g(t)\,dt$. The dynamical input is **one upper bound**
$$
 I_g(R)=2\int_0^\infty |\widehat g(\omega)|^2
                      \frac{d\mu_+(\omega)}{\omega^3}
 \ \le\ V(R)+o(R).                                                \tag{1}
$$
This is the inertial coefficient of the regularized force susceptibility. The factor two comes from the two time orders. To see the power of frequency, subtract the response at imaginary frequency $i\lambda$ from the static one and divide by $\lambda^2$. The positive spectral integrand is $2|\widehat g|^2/[\omega(\omega^2+\lambda^2)]$. Its limit gives (1). The physical tilt of a Wilson loop can also carry local terms. We give sufficient conditions for (1) below. A formal tilt identity for a divergent unsmoothed moment would be insufficient.

**Causality.** Assume the symmetrized physical commutator
$$
 C(t)=\frac{i}{2}\langle[F_L(t),F_R(0)]+[F_R(t),F_L(0)]\rangle
     =2\int\sin(\omega t)\operatorname{Re}d\rho_{LR}
$$
vanishes on $|t|<D_R$ with $D_R/R\to1$. Use the actual clearance of the force operators. For ideal localized lines $D_R=R$. For each $R$, assume tempered spectral measures, no zero-energy transition after centering, and integrability of $(d\rho_{LL}+d\rho_{RR})/\omega$ at zero. A positive gap at each fixed $R$ suffices for the infrared condition. Its size may shrink arbitrarily fast.

Select $0<T<D_R-2a$ with $T/R\to1$, and put $x=T\omega$. The following measures are pushed forward to $x>0$:
$$
 dP=T|\widehat g|^2\,d\mu_+/\omega,\qquad
 dN=T|\widehat g|^2\,d\mu_-/\omega,\qquad
 dW=\tfrac12(dP-dN).
$$
Here $P,N$ denote the sum and difference channels. They need no interchange symmetry. If interchanging the ends, with charge conjugation where needed, is a symmetry, the two force combinations have opposite parity. Put
$$
 \kappa=T\chi_R,\qquad Q=\int dP/x^2=I_g/(2T).
$$
Both have the dimensions of tension. We work at sufficiently large $R$ that $\kappa>0$.

### What the flight time fixes

For $|u|\le1$ one has the exact identity
$$
 \int\cos(xu)\,dW(x)=\kappa .                                     \tag{2}
$$
Indeed, the negative time derivative of $2\int\cos(\omega t)|\widehat g|^2\operatorname{Re}d\rho_{LR}/\omega$ is the convolution of $C$ with $g*\check g$, $\check g(t)=g(-t)$. This vanishes for $|t|<D_R-2a$. Its retarded integral is unchanged at zero frequency because positive and negative time supports stay separated and the convolution has unit integral. More explicitly, on taking a Laplace transform with regulator $\lambda>0$, the positive-time transform of $C$ is multiplied by $\int e^{-\lambda t}(g*\check g)(t)\,dt\to1$. On the spectral side the regulated integral has factor $\omega/(\omega^2+\lambda^2)$. The smoothed infrared and ultraviolet bounds justify its limit. Thus the undifferentiated cosine transform is the static susceptibility throughout the interval. This proof does not assign a value to an equal-time bare self-correlator.

## 2. A sharp inertia inequality

Write $dp=dP/(2x^2)$ and $dn=dN/(2x^2)$. The first measure has mass $Q/2$. Integrate (2) twice from zero. For $0\le u\le1$,
$$
 \int(1-\cos xu)(dp-dn)=\kappa u^2/2 .
$$
Each term is integrable even if $dn$ has infinite total mass near zero. Rearrangement gives a **sum of positive quantities**
$$
 Q-\kappa u^2/2
 =\int(1+\cos xu)\,dp+\int(1-\cos xu)\,dn .                      \tag{3}
$$
In particular
$$
 \boxed{ I_g(R)\ \ge\ T^2\, V'(R)/R .}                           \tag{4}
$$
For an unscreened pair this already requires transverse inertia at least $\sigma R+o(R)$. Combining (4) with (1) makes
$$
 \delta=Q-\kappa/2=\frac{I_g-T^2\chi_R}{2T}\ \longrightarrow\ 0.
$$
At $u=1$ the first integrand of (3) vanishes only at odd multiples of $\pi$, and the second only at even multiples. A possible concentration at zero in the difference channel requires care because the observable there is $2x^2dn$. The next argument handles that endpoint and determines every weight. An upper estimate on $\delta$ can replace the actual value throughout.

![The two nonnegative weights in (3) at $u=1$. Each channel must concentrate where its own weight vanishes. The difference channel at zero is controlled separately.](flight-time-figure.png)

## 3. How much weight must appear at each frequency?

Let $a_j=j\pi$ for $j=1,2,\ldots$. Assign each $x>0$ to its nearest odd harmonic for $dp$, and to its nearest nonnegative even harmonic for $dn$. Break midpoint ties consistently. Denote the mass of the cell assigned to $a_j$ by $m_j$ in the appropriate measure. Let
$$
 C_0=\frac Q2+\frac{Q-\kappa/6}{1-1/\pi},\qquad
 e_0=\frac{\pi}{\sqrt2}\sqrt{\delta C_0}+\frac{\pi^2}6\delta .
$$
Then, simultaneously for all $j\ge1$,
$$
 \boxed{\left|m_j-\frac{2\kappa}{a_j^2}\right|\le e_0.}           \tag{5}
$$
For $0<r<\pi$ the same channel in $|x-a_j|<r$ has $dp$ or $dn$ mass at least
$$
 \left(\frac{2\kappa}{a_j^2}-e_0-\frac{\delta}{1-\cos r}\right)_+ .    \tag{6}
$$
To turn (6) into the weight of $dP$ or $dN$, multiply this lower bound by $2(a_j-r)^2$. Equations (5) and (6) apply to a continuum and require no fit by poles.

**Proof.** Denote distance to the assigned harmonic by $l(x)$ in each measure. Since $1-\cos l\ge 2l^2/\pi^2$ for $0\le l\le\pi$, (3) at $u=1$ gives
$$
 \int l^2dp+\int l^2dn\le\pi^2\delta/2.
$$
This proves the outside-window penalty in (6). Integrate (3) over $0\le u\le1$. On $x\ge\pi$ one has $1-\sin x/x\ge1-1/\pi$. Thus the total mass in $dp$ and the nonzero cells of $dn$ is at most $C_0$. The cell of $dn$ assigned to zero has $\int x^2dn\le\pi^2\delta/2$, so its $dN$ mass vanishes in the limit.

Use the cosine test
$$
 c_j(x)=2\int_0^1\cos(a_j u)\cos(xu)\,du.
$$
It is one at $a_j$, zero at every other nonnegative harmonic, and has derivative bounded by one. Multiplying the twice-integrated identity by $2\cos(a_j u)$ and integrating gives
$$
 \int c_j(x)(dp-dn)=(-1)^{j+1}\frac{2\kappa}{a_j^2}.
$$
Near zero use $c_j(0)=c_j'(0)=0$ and $|c_j''|\le2/3$, so the zero cell contributes at most $\pi^2\delta/6$. On all other cells replace $c_j(x)$ by its value at the assigned harmonic. Cauchy–Schwarz bounds the error by $\pi\sqrt{\delta C_0/2}$. The resulting signed sum is $(-1)^{j+1}m_j$, which proves (5).

### The limiting spectral measurement

For any continuous compactly supported test function of $x\ge0$, the result is
$$
 \boxed{\quad dP\ \longrightarrow\ 4\sigma\sum_{j\ {\rm odd}}\delta_{j\pi},
 \qquad dN\ \longrightarrow\ 4\sigma\sum_{j\ge2\ {\rm even}}\delta_{j\pi}.\quad} \tag{7}
$$
Here and below the harmonic sums run over positive integers. Only finitely many cells meet a compact set. Within each nonzero cell the second-moment bound concentrates the measure at its center, and multiplication by $2x^2$ gives (7). The zero cell was controlled separately. The same convergence holds for $x=R\omega$ and the prefactor $R$ in place of $T$, since $T/R\to1$. For fixed $g$, $|\widehat g(x/T)|^2\to1$ uniformly on compact sets, so the **unsmoothed local spectral measures on this scale** have the same limits.

In particular every open interval about a fixed $j\pi$ contains transition weight in the indicated channel at all sufficiently large $R$. At least one accessible excitation occurs below $(\pi+\epsilon)/R$ for every $\epsilon>0$. The conclusion is about weight in a chosen channel. An additional lighter excitation could have negligible overlap with those forces. The limiting atoms do not require individual finite-$R$ eigenvalues. If $\delta/\sigma=O(L/R)$ for a fixed length $L$, (6) with fixed $r$ guarantees a positive signal even for harmonic indices $j=o((R/L)^{1/4})$ in the variable $T\omega$. This last rate needs the quantitative error assumption.

**Example of the normalization.** For a free transverse field $Y$ on a Dirichlet strip the quadratic action is $\frac{\sigma}{2}\int(\partial Y)^2$. The forces are $\sigma\partial_z Y(0)$ and $-\sigma\partial_z Y(R)$. Normalization of the sine modes gives
$$
 \omega_j=j\pi/R,\quad
 d\rho_{LL}=d\rho_{RR}=\frac{\sigma}{R}\sum_{j\ge1}\omega_j\,\delta_{\omega_j},
 \quad d\rho_{LR}(\{\omega_j\})=(-1)^{j+1}\frac{\sigma\omega_j}{R}.
$$
Thus the unfiltered sum-channel inertia is $8\sigma R\sum_{j\ {\rm odd}}(j\pi)^{-2}=\sigma R$. A fixed smooth pulse leaves the leading coefficient unchanged by dominated convergence. This verifies the constants independently of the causal derivation.

## 4. A prediction at positive Euclidean time

The spectral result gives a measurement that requires no reconstruction of individual energy levels. Assume one fixed-time bound on the unfiltered force correlations, for example
$$
 \int e^{-\tau_0\omega}(d\rho_{LL}+d\rho_{RR})=O((1+R)^k)
$$
at fixed $\tau_0>0$ for some finite $k$ in reference units. Take the infinite temporal extent and static ground-state limits at each $R$ first. At any fixed $s>0$ let $G_{ij}(sR)=\int e^{-sR\omega}d\rho_{ij}$. These are connected Euclidean force correlations with the physical continuation signs. Then
$$
 \begin{aligned}
 R^2\,\frac{G_{LL}(sR)+G_{RR}(sR)}{2}
   &\longrightarrow\frac{\pi\sigma}{4\sinh^2(\pi s/2)},\\
 R^2\,\operatorname{Re}G_{LR}(sR)
   &\longrightarrow\frac{\pi\sigma}{4\cosh^2(\pi s/2)} .
 \end{aligned}                                                    \tag{8}
$$
In particular at Euclidean time $R$ the ratio of opposite-end to mean same-end readings should approach $\tanh^2(\pi/2)$, about $0.841$. A common multiplicative normalization cancels in the ratio. Appendix C proves that each end separately has the stated diagonal limit, and gives a stronger mixed prediction. With (1) and the physical response hypotheses, the second line of (8) needs **no additional ultraviolet estimate**. A sinusoidal mixed deformation at imaginary frequency $i\lambda/R$ tests a ratio $\lambda/\sinh\lambda$ to the static response. In real time the leading smoothed linear response arrives at odd multiples of the crossing time, in the sense of distributions. An incorrect relative orientation of the two force insertions changes its sign. The amplitude relative to the independently measured static slope is a second test.

To prove (8), first keep the smoothing. By (3) and its average, the measures $(dP+dN)/(1+x^2)$ have uniformly bounded total mass. On $0<x<\pi$ this follows for $dN$ from the zero-cell estimate, and for $dP$ directly from $Q$. Above $\pi$ it follows from $C_0$. Thus $xe^{-sx}$ is an allowed test, uniformly for $s$ in compact subsets of $(0,\infty)$. To remove the smoothing choose $\omega_0>0$ small enough that $|\widehat g|^2\ge1/2$ below $\omega_0$. On this part the same tail control holds. Above $\omega_0$ the displayed fixed-time bound times $R^2 e^{-(sR-\tau_0)\omega_0}$ suffices by positivity. In the limit the two series are $\pi\sigma\sum_{j\ge1}j e^{-j\pi s}$ and $\pi\sigma\sum_{j\ge1}(-1)^{j+1}j e^{-j\pi s}$, giving (8). No uniform convergence down to $s=0$ is claimed.

**A further check using a time integral.** Suppose the unsmoothed same-end spectral measures also have a uniform polynomial bound at high energy and locally bounded weight away from zero, at large $R$. More precisely it suffices that $\int_{\omega\ge\epsilon}(1+\omega)^{-k}(d\rho_{LL}+d\rho_{RR})=o(R)$ for every fixed $\epsilon>0$ and some fixed $k$, in reference units. For any fixed $\ell>0$, set
$$
 M_\ell(R)=\int_\ell^\infty (t-\ell)^2\,G_{\Sigma\Sigma}(t)\,dt
           =2\int e^{-\ell\omega}\,d\mu_+/\omega^3,\qquad
 F_\Sigma=F_L+F_R .
$$
Then $M_\ell(R)/R\to\sigma$. Indeed the high-frequency part of either inertia above any fixed $\epsilon$ is $o(R)$. Below $\epsilon$, the two filters have ratio uniformly approaching one as $\epsilon\downarrow0$. This also works in reverse. An upper estimate $\limsup M_\ell/R\le\sigma$, together with the stated high-frequency bound, supplies (1) without an inverse spectral reconstruction. A finite temporal cutoff in this last test needs an upper bound on the omitted positive tail.

### Which parts were known?

The leading strip spectrum and its force correlators are established effective-string predictions. See [Lüscher and Weisz, equations (2.7)–(2.10)](https://arxiv.org/pdf/hep-th/0406205#page=4), [Pérez-Nadal and Soto](https://arxiv.org/abs/0811.2762) and [Brambilla, Groher, Martínez and Vairo, equations (38)–(39)](https://arxiv.org/pdf/1407.7761). The sign for a chromoelectric insertion on an oriented line must be converted to the force for a physical displacement. [Koma and Koma, §2.1](https://arxiv.org/pdf/hep-lat/0609078) give a static-source transfer-matrix representation. [Brambilla and collaborators](https://arxiv.org/pdf/2106.01794) discuss measuring a static force with a field insertion. The excited spectra in [Juge, Kuti and Morningstar](https://arxiv.org/abs/hep-lat/0207004) and [Sharifian, Cardoso and Bicudo](https://arxiv.org/abs/2303.15152) motivate separating leading spacing from fine structure.

Here the deduction of these leading measures uses the static response and the upper inertia bound in a causal spectral problem. The [quadratic response calculation](moving-endpoints.md) assumes a particular propagation model. The [velocity-potential analysis](quantum-displacement.md) describes the importance of same-line terms. Neither a spectrum extracted from variational operators nor the resemblance of its first levels to a free strip constitutes a measurement of (1).

## 5. Transverse inertia from a common tilt

In this section $T$ denotes the temporal extent of a Wilson loop, and $E$ denotes excitation energy.

Let $F_\Sigma=F_L+F_R$ be the physical force for a common transverse displacement. Use its connected positive spectral measure $d\mu_\Sigma$ above the static-pair ground state. With $d\mu_\pm$ defined for the unnormalized sum and difference, $d\mu_\Sigma=d\mu_+$. For one real smooth unit-integral pulse $g$ of fixed compact physical time support set
$$
 I_g(R)=2\int_0^\infty \frac{|\widehat g(E)|^2}{E^3}\,d\mu_\Sigma(E).
$$
A tilt Ward identity plus one local inequality suffice for $\limsup I_g(R)/R\le\sigma$ when $V(R)/R\to\sigma$. There is no need to estimate the unfiltered ultraviolet inverse-cubed moment uniformly in $R$. We give a real-time proof with a same-end condition and a second sufficient condition entirely in Euclidean measurements. The contact control is an additional physical input.

### The geometric Ward identity, including the connectors

Take $\hbar=c=1$. At separation $R$ and Euclidean duration $T$, write $L_{R,T}=\log\langle W\rangle$ for an infinite-volume rectangular Wilson loop with the same covariant perimeter and corner prescription throughout. Move every point at time $\tau$ by a physical transverse distance $y(\tau)$, including rigid translation of each spatial connector by the displacement at its own time. Use the same sign on the two long sides. In the stationary limit write $K_E(\tau-\tau')$ for the Hessian of the logarithm with respect to this one displacement. At separated times it is the continuation of the two physical force insertions,
$$
 K_E(t)=\int_0^\infty e^{-E|t|}d\mu_\Sigma(E),\qquad t\ne0.
$$
This uses the physical Wilson source and a positive transfer representation. An instantaneous second variation belongs to the distribution at zero. Translation of the whole contour implies $\widehat K_E(0)=0$.

For $y(\tau)=v\tau$, the two spanning vectors of the new rectangle are still orthogonal. Rotation invariance gives the exact identity
$$
 L_{R,T}[v\tau]=L_{R,T\sqrt{1+v^2}}[0],\qquad
 \partial_v^2 L_{R,T}[v\tau]|_0=T\partial_T L_{R,T}[0].
$$
In the finite-contour Hessian $K_{E,T}$ the row and column sums vanish by rigid translation, including the connector terms. Thus
$$
 T\partial_T L_{R,T} =
 \langle K_{E,T},\tau\tau'\rangle
 =-\tfrac12\langle K_{E,T},(\tau-\tau')^2\rangle .
$$
This step avoids dropping a connector multiplied by an absolute displacement of order $T$. Take $T\to\infty$ at fixed $R$. The stationary projection required here is convergence of the Hessian per unit time for compact tests of $\tau-\tau'$, with uniformly negligible tails after weighting by $(\tau-\tau')^2$. The tails can be controlled, for example, by exponential clustering in time at this fixed $R$, finite connected connector matrix elements and bounded endpoint regions in the matched prescription. One also needs $\partial_T L_{R,T}\to-V(R)$. No rate uniform in $R$ is needed. Under these assumptions,
$$
 \boxed{\quad \tfrac12\langle K_E,t^2\rangle=V(R),\qquad
 \widehat K_E(\lambda)=-V(R)\lambda^2+o_R(\lambda^2).\quad}       \tag{B1}
$$
The Fourier convention is $e^{i\lambda t}$. The expansion is at fixed separation. If the stationary tilt identity is known independently, it can replace the connector limit. A shift of $V$ by a constant perimeter energy $c$ adds $c\,\delta''(t)$ to $K_E$ and preserves both relations. A tilt longitudinal to the separation would also change the perpendicular distance between the lines. It gives a different Ward identity.

### A fixed real-time test at one end

Assume the matched retarded force response $K$ is a real tempered distribution supported on $t\ge0$, with $K(z)=\langle K(t),e^{izt}\rangle$ in the upper half-plane and $K(i\lambda)=\widehat K_E(\lambda)$ for $\lambda>0$. At zero frequency interpret this by its limit. Include all local response terms in $K$. Write $f^\vee(t)=f(-t)$ and
$$
 C(t)=i\langle[F_\Sigma(t),F_\Sigma(0)]\rangle
     =2\int_0^\infty\sin(Et)d\mu_\Sigma(E).
$$
First suppose $K-K^\vee=C$ as distributions. This holds for the usual spectral continuation with consistent contact matching. Even local polynomials in the frequency are allowed. For example, with polynomial growth of the spectral measure, split at a fixed positive energy and expand $2E/(E^2-z^2)$ at $z=0$ on the high-energy part. Subtract enough even Taylor terms to integrate the remainder, and add the locally matched even polynomial. Each subtraction cancels in $K-K^\vee$. This constructs the distributional relation without multiplying a singular commutator at zero by a discontinuous step. The low-energy integral requires only $\int_0^1 d\mu_\Sigma/E<\infty$ and no zero atom.

Take $g$ supported in $[-a,a]$ and $h=g*g^\vee$. Then $h$ is smooth, even, supported in $[-2a,2a]$, $\int h=1$ and $\widehat h=|\widehat g|^2$ on the real axis. The causal part of the smoothed commutator is the ordinary function $J_g(t)=\mathbf1_{t>0}(h*C)(t)$. The exact identity
$$
 (h*K)(t)=J_g(t)+D_g(t),\qquad D_g(t)=(h*K)(-|t|)
$$
follows by checking the two signs of $t$. The even remainder vanishes outside $[-2a,2a]$. At imaginary frequency,
$$
 J_g(i\lambda)=2\int_0^\infty \frac{E|\widehat g(E)|^2}{E^2+\lambda^2}d\mu_\Sigma(E).
$$
For each finite $R$, $[J_g(0)-J_g(i\lambda)]/\lambda^2$ increases to $I_g$ as $\lambda\downarrow0$. On the other hand $\widehat h(i\lambda)=1+O(\lambda^2)$ and $K(0)=0$, so the same quotient for $h*K$ tends to $V(R)$. The quotient for $D_g$ tends to $-\int t^2D_g(t)dt/2$. Consequently
$$
 \boxed{\quad I_g(R)=V(R)+\langle K,\Phi_g\rangle,\qquad
 \Phi_g(s)=\int_0^\infty t^2 h(s+t)\,dt\quad(s\ge0).\quad}       \tag{B2}
$$
Use the displayed smooth formula also just to the left of zero and cut off farther left. Its values on the negative half-line do not affect a causal distribution. This proof by monotone convergence also supplies infrared finiteness of $I_g$ if it was not assumed.

When the cross response has no instantaneous term and starts no earlier than $D_R>2a$, only $K_{LL}+K_{RR}$ appears in the correction. Thus the exact one-sided input for this pulse is
$$
 \limsup_{R\to\infty}\frac{\langle K_{LL}+K_{RR},\Phi_g\rangle}{R}\le0 .
$$
Uniform distributional boundedness or convergence of each same-end kernel on this fixed time neighborhood is sufficient. Even boundedness of this **one** pairing from above suffices. For example, if the renormalized endpoint state has a local limit on a semi-infinite string for this response, this input follows. Causal separation eliminates a mixed response in this interval but does not bound the dependence of a one-end expectation on the static background. Such a bound still needs proof or measurement in the gauge theory.

If $K-K^\vee=C+P$ with a residual odd distribution supported at zero, add $\mathbf1_{t>0}(h*P)(t)$ to $D_g$, and add $\tfrac12\int_0^\infty t^2(h*P)(t)dt$ to the right of (B2). The possible linear term in the Laplace expansion vanishes because (B1) has none and the even spectral representation of $J_g$ has no linear term when $I_g$ is finite. If infrared finiteness is not yet known, require that vanishing first moment of the remainder separately. Matched even contacts require no such qualification. A perimeter shift $c$ adds $-c\,\delta''$ to $K$ and $-c$ to the correction since $\Phi_g''(0)=2\int_0^\infty h=1$. The physical $I_g$ is unchanged.

### A Euclidean sufficient condition using one compact deformation

The following version needs no real-time continuation of the same-end response. Choose a nonnegative smooth unit-integral $g$. Take a nonconstant real $p\in C_c^\infty(\mathbb R)$, put $A=p*p^\vee$, $B=\int |p'|^2$, and define
$$
 \Psi(t)=\tfrac12t^2-\frac{A(0)-A(t)}{B}.
$$
The second term is $\|p(\cdot+t)-p\|_2^2/(2B)\le t^2/2$, so $\Psi\ge0$, with $\Psi(t)=O(t^4)$ at zero. Assume that on such a test function the matched Euclidean Hessian is given by its separated part. Sufficient conditions are an extension of scaling degree below five with no independent fourth or higher derivative contact, and integrability of $t^4K_E(t)$ off coincidence near zero. These accommodate a $|t|^{-4}$ singularity with logarithms and arbitrary $\delta,\delta''$ terms. All conditions here are at each fixed $R$. By (B1), the common static zero, positivity and Parseval,
$$
 \begin{aligned}
 V(R)+\frac{\langle K_E,A\rangle}{B}
 &=\int d\mu_\Sigma(E)\int_{\mathbb R}e^{-E|t|}\Psi(t)dt\\
 &=2\int \frac{d\mu_\Sigma(E)}{E^3}L_p(E),\\
 L_p(E)&=\int_{\mathbb R}\frac{\omega^2 |\widehat p(\omega)|^2}{2\pi B}
                          \frac{\omega^2}{E^2+\omega^2}\,d\omega .
 \end{aligned}                                                    \tag{B3}
$$
Indeed $\int e^{-E|t|}[1-\cos(\omega t)]dt=2\omega^2/[E(E^2+\omega^2)]$. The first factor in the integral for $L_p$ is a probability density. Jensen's inequality for $u\mapsto(1+E^2u)^{-1}$ gives
$$
 L_p(E)\ge\frac{1}{1+E^2\|p\|_2^2/B}.
$$
There is a constant $c_g>0$ with $|\widehat g(E)|^2\le(1+c_g E^2)^{-1}$ for every real $E$. This follows from the strictly positive variance at zero, strict modulus below one away from zero and rapid decay at infinity. Rescale $p(t)\mapsto p(t/b)$ with sufficiently small **fixed** $b>0$, so $\|p\|_2^2/B\le c_g$. It follows that
$$
 \boxed{\quad I_g(R)\le V(R)+\frac{1}{B}
     \frac{d^2}{d\epsilon^2} L_{R,\infty}[\epsilon p]\bigg|_{\epsilon=0}.\quad}       \tag{B4}
$$
Here the derivative denotes the stationary limit of the logarithm of the deformed-to-straight loop ratio. There is no division by the total preparation time. The pulse statistic is obtained by translating both lines by the same smooth, compactly supported displacement. A positive upper excess $o(R)$ for this one Hessian suffices. A perimeter change $c$ changes this Hessian by $-c B$ and cancels in (B4). This Euclidean test includes the cross response, since Euclidean propagation is not confined to a light cone.

For higher-order distributional extensions an alternative local Euclidean test is available. Choose $n$ sufficiently large that multiplication by $t^{2n+2}$ eliminates all allowed contacts and makes the spectral integral ultraviolet convergent. Let $0\le\chi(u)\le1$ be smooth, even and compactly supported with $\chi(u)=\exp(-u^{2n})$ near zero and $\chi<1$ elsewhere. Split $t^2/2$ into $P_b(t)=t^2\chi(t/b)/2$ and its nonnegative remainder. The latter gives the spectral moment with multiplier
$$
 L_b(E)=\tfrac12\int_0^\infty v^2e^{-v}[1-\chi(v/(bE))]dv .
$$
For small fixed $b$, $L_b(E)\ge |\widehat g(E)|^2$ uniformly. To see it set $x=bE$. At $x$ small, $1-L_b\le Cx^3$ by compact support. On $0<x\le x_0$ with $Cx_0^3<1/2$, shrink $b$ until $Cx_0^3+Cb^2x_0/c_g\le1$. This gives $Cx^3\le c_g E^2/(1+c_g E^2)$. At $x\ge x_0$ the positive integral has a lower bound $c(1+x)^{-2n}$ by restricting to $1<v<2$. Rapid decay of $\widehat g(x/b)$ gives the claim after shrinking $b$ once more. Thus $I_g\le V-\langle K_E,P_b\rangle$ and a lower bound $\liminf\langle K_E,P_b\rangle/R\ge0$ suffices. This variant needs one fixed compact distributional pairing instead of a single pulse Hessian.

### What cutoff positivity does and does not buy

At a transfer-matrix cutoff, suppose each time step with fixed source locations is generated by a self-adjoint static Hamiltonian of lowest energy $V_{\rm bare}(R)$ relative to the vacuum. Suppose spatial changes of the two positions at fixed separation are implemented by isometries, for instance by multiplication with unitary spatial parallel transporters on the source colour indices. The product of evolution operators and isometries between normalized ground states has norm bounded by $\exp[-T V_{\rm bare}(R)]$. The undeformed stationary history attains that bound. Thus a differentiable family of such common bare displacements has nonpositive log Hessian at zero. This argument requires a differentiable motion prescription. A staircase of lattice links alone does not supply one.

Neither the sign nor a uniform bound automatically survives a perimeter subtraction. If $V_{\rm bare}=V+c_{\rm div}$, the renormalized pulse Hessian is the bare one plus $c_{\rm div}B$ for a proper-length subtraction. This upper allowance can diverge. One cannot take $R$ large first at a fixed cutoff to discard it and then use exact continuum causality and rotations. To use the cutoff argument one needs a matched finite bound on the positive excess after subtraction, or a controlled simultaneous limit with the Ward and propagation errors quantified. A direct continuum test is to measure the second difference of the compact loop ratios in (B4) at several separations, with a common line renormalization. Subtracting the same statistic at one fixed reference separation cancels an additive local mass convention. The reference contributes only a fixed number in the continuum. A finite list of such measurements does not by itself prove the asymptotic upper bound.

### Normalization checks and limits

In [the Wilson source convention](https://github.com/arivero/qcdstring/blob/f2a2e2fdb4b3ab472f2270cd7498ad4deb617d08/outputs/2025-where-the-flux-lives/moving-endpoints.md#1-the-source-and-a-prediction), the negative of the mixed static energy Hessian is $V'(R)/R$. In [the velocity-potential calculation, §4, equation (8)](https://github.com/arivero/qcdstring/blob/f2a2e2fdb4b3ab472f2270cd7498ad4deb617d08/outputs/2025-where-the-flux-lives/quantum-displacement.md#4-a-zero-frequency-observable-from-four-potentials), $W=-V_b-V_c/3$ and $B_{\rm vel}=-2(V_d+V_e/3)$ are the transverse cross and same-side coefficients in a matched contact convention. Both endpoints move. Hence the common inertia is $2(W+B_{\rm vel})=V$ up to the same constant, the transverse BBMP relation. Bare positive inverse-cubed moments are not interchangeable with these subtracted coefficients.

For a free strip the common Euclidean response is $-2\sigma\lambda\tanh(\lambda R/2)$. Its coefficient is $-\sigma R$. With $h$ supported in $(-R,R)$ and $V=\sigma R$, the spectral odd harmonics give
$$
 I_g=\frac{8\sigma R}{\pi^2}\sum_{n\ge1\ {\rm odd}}
      \frac{|\widehat g(n\pi/R)|^2}{n^2}
    =\sigma R-2\sigma\int |t|h(t)dt .
$$
This follows by the cosine series of $|t|$ on $[-R,R]$. It checks the factor for the unnormalized sum and the sign of (B2).

Use the continuum limit in a covariant prescription at fixed physical contours, infinite volume, then the stationary source projection at each fixed $R$. Take the low-frequency derivative there, keeping all pulse widths fixed in physical units. Only then compare growing separations. Equations (B2) and (B4) replace a dynamical scaling law by a local one-sided control. Neither a bulk vacuum gap nor geometric rotation of a single straight contour establishes that control on its own.

## 6. Why the answer changes for two neutral objects

For this comparison let $A,B$ denote the two insertions, and $E$ the excitation energy of the sector in which they act. Only causality, the spectral hypotheses for the static response and the absence of an instantaneous mixed term are needed. We do not assume the transverse inertia inequality (1).

A much weaker endpoint assumption can already exclude a uniform excitation gap. Take an even smooth real pulse $g$ of integral one supported in $(-a,a)$, and let
$$
 B_i=\int |\widehat g(E)|^2\,d\rho_{ii}(E)/E .
$$
Suppose both autocorrelations are supported on $E\ge M>0$. For $0<T<D_R-2a$ test the unscaled flight identity with the multiplier
$$
 P(E)=|\widehat g(E)|^2\,
 \frac{\cos(T\sqrt{E^2-M^2})}{\cosh(TM)} .
$$
The cosine factor is the Fourier multiplier at wave time $T$ for the one-dimensional equation $u_{TT}=u_{tt}+M^2u$, with initial displacement the pulse autocorrelation and zero initial velocity. Finite propagation gives a smooth test supported within the flight window. Its integral is one after normalization. Its inverse Fourier transform $H$ is real and even. The same Laplace argument as in (2) gives $2\int P(E)\operatorname{Re}d\rho_{AB}/E=\chi_R P(0)$. On the measured spectrum the cosine has modulus at most one. Matrix positivity and Cauchy–Schwarz therefore give
$$
 \boxed{\quad |\chi_R|\le 2\sqrt{B_A B_B}\,\operatorname{sech}(TM).\quad} \tag{9}
$$
The same argument needs only the indicated gap in the common signed contribution, with the Cauchy bound then restricted to that frequency range. Polynomial growth of the two fixed-width budgets and $\chi_R\sim\sigma/R$ imply an upper bound $O(\log R/R)$ on a common spectral gap. If a pair of proportional-width pulses instead has $\sqrt{B_A B_B}=O(\sigma/R)$ and leaves $T$ proportional to $R$, (9) gives $O(1/R)$. The sharper coefficient requires additional information such as (4). A bounded ultraviolet budget is a real hypothesis; locality alone puts no upper bound on the spectral weights.

### Two neutral bodies

At second order in weak static source couplings $+\lambda A+\eta B$, if there is no explicit mixed term, the connected interaction energy is $-\lambda\eta\chi_R$. For localized neutral bodies in a vacuum with a common accessible gap $M>0$, (9) gives an exponential upper envelope with exponent $M$, provided the fixed-width local budgets stay bounded and $D_R=R-O(1)$. A finite-strength version integrates the mixed static Hessian over the two source strengths, requiring the same localization, no mixed contact, ground-state regularity, gap and budget controls throughout the coupling rectangle. For a force instead of a potential use a displacement derivative on one insertion and check the same assumptions for that derivative. Differentiating a pointwise upper bound on the potential would not suffice.

For a concrete neutral-pair example in three large spatial dimensions, couple static probes to $O=:\!\phi^2\!:$ in a free massive scalar vacuum. The connected Euclidean correlation is
$$
 2D_m(r)^2,\quad D_m(r)=\frac{mK_1(mr)}{4\pi^2r},\qquad
 r=\sqrt{R^2+\tau^2}.
$$
It has threshold $2m$. The static mixed susceptibility integrates over $\tau\in\mathbb R$. At $mR\gg1$, $2D_m(r)^2\sim m e^{-2mr}/(16\pi^3 r^3)$; the Gaussian saddle in $\tau$ contributes $\sqrt{\pi R/m}$. Thus
$$
 V_{\rm mix}(R)\sim -\lambda\eta\,\frac{\sqrt m}{16\pi^{5/2}}
                         \frac{e^{-2mR}}{R^{5/2}} .
$$
This is the mixed weak-coupling coefficient at separated points. Regulate self energies independently, or take smooth small bodies and include their matched form factors. Equation (9) gets the exponential rate here. It cannot determine the threshold power, polarizability or sign of a general interaction. A stable single neutral exchange could instead begin at $m$. Gapless electromagnetic van der Waals tails violate the positive-gap hypothesis. None of these neutral experiments carries the static-pair sector's rotational stiffness $\sigma/R$.

In four-dimensional pure Yang–Mills theory with a color-singlet mass gap, the exchange between compact neutral probes therefore has room for a residual force with an exponential tail. The overlap and lightest permitted exchange decide its range. In QCD with light dynamical quarks the scalar channel can reach a two-pion threshold. See [Fujii and Kharzeev](https://arxiv.org/abs/hep-ph/9903495) and [Giordano and Meggiolaro](https://arxiv.org/abs/1507.07215) for dipole interactions and [the explicit small-circle comparison](gap-and-tension.md) for a separate, controlled example. A pair of screened heavy-light mesons after [string breaking](https://arxiv.org/abs/1902.04006) is a different ground state from the long unscreened tube. The constant-tension hypothesis then fails at large separation.

In the string experiment the force is the integral of a local longitudinal stress across a cut. That stress can stay finite along the tube in a vacuum with short correlation length. See [the lattice stress measurement](https://doi.org/10.1016/j.physletb.2018.09.067). The transverse modes in (7) describe how the sourced system can adjust to new boundary conditions. A short vacuum correlation length places no speed limit tighter than the causal one on how far a disturbance can travel if given enough time.

## Appendix A. Transverse inertia from the local stress in a stationary source sector

**Result.** With the local stress and defect Ward identities specified below, fixed-size endpoint regularity and a spectral gap at each *fixed* separation, the total transverse endpoint force $F=F_L+F_R$ obeys
$$
 2\int_{E>0}\frac{|\widehat g(E)|^2}{E^3}\,d\rho_F(E)
       = V(R)+O_g(1).
 \tag{A1}
$$
Here $g$ is any fixed real smooth compactly supported time pulse with integral one. Its width does not grow with $R$. The error is a sum of local endpoint contributions, including any fixed convention for static rest energies. One can weaken their bounds to $o(R)$, and (A1) then holds with that error. The fixed-$R$ gap can shrink arbitrarily fast with $R$. Section A.5 gives a substitute when this gap is unavailable. Neither a uniform bound on the inverse moment nor a gap of order $1/R$ is an input.

### A.1. Physical inputs

Use physical time and signature $(+---)$, with $p=T^{0y}=T^{y0}$ the momentum density whose spatial integral generates active transverse translations by $-i[P_y,A]=\partial_y A$. Write $e=T^{00}$, with the vacuum energy convention fixed. The sources are at $\mathbf z_L=(0,0,-R/2)$ and $\mathbf z_R=(0,0,R/2)$ and $y$ is a common transverse coordinate. Use $F_a=-\partial_{y_a}H$ with both displacement axes positive in the same physical direction.

* Work at fixed $R$ in the stationary source ground state with time-translation generator $H_R-E_0(R)\ge0$. Use connected Wightman forms of the Hermitian, matched stress and forces. Assume temperateness of the two-stress, force-stress and force-force distributions in all unfrozen coordinates and locality of their commutators, including for the endpoint operators. At this stage distribution bounds may depend on $R$. For the simplest proof assume a unique ground state, no zero-frequency commutator contribution, and an excitation gap $\delta_R>0$ in this source sector. A common fixed-$R$ hole only for the cutoff stress cross spectra used below and the force is enough. A source-free vacuum gap alone would not supply this hypothesis.
* Assume the distributional, non-time-ordered defect Ward identities
$$
 \partial_t e+\partial_j T^{j0}=0,\qquad
 \partial_t p+\partial_j T^{jy}=-\sum_{a=L,R}F_a(t)\delta^3(\mathbf x-\mathbf z_a).
 \tag{A2}
$$
The sign is the reaction on the fields. Only the integrated consequences are needed. A point-supported power at $y=0$ drops out of the first transverse moment. Spatial divergences in the second identity give no total force. A displacement dipole in the energy balance whose first moment does not vanish must be included in the definition of the energy moment, or controlled separately. In particular an unmatched operator remainder in its time derivative cannot simply be counted as a bounded static self-energy.
* Away from the source worldlines, assume the local spatial translation action on the energy density itself. For the spatially cut-off momentum at relative time $\tau$, its commutator with $e(0,\mathbf x)$ implements $-i[P_y,e]=\partial_y e$ when the cutoff is one throughout the relevant causal ball and that ball misses the sources. A normalized short-time charge test suffices to start this assertion. Indeed the derivative of the commutator then vanishes throughout the source-free time interval by (A2) and locality. Apply the argument to compactly supported spacetime tests, without equal-time products. This is a local Ward input on the static sector, in addition to the divergence equations.
* Put $\varepsilon_R=\langle e\rangle_R-\langle e\rangle_{\rm vac}$. For fixed $R$ suppose its spatial integral, with smooth expanding cutoffs one near the pair, equals $V(R)+O(1)$ as the cutoff is removed, with the additive offset bounded as $R$ varies. It suffices to assume this for the cutoff and its transverse derivative combination in section A.4. Integrable tails at each fixed $R$ plus the stationary energy identity suffice. This matches the physical Hamiltonian response to the static potential, up to fixed renormalizations localized on the sources. No convergence rate uniform in R is used in removing the cutoff.
* On every fixed-size translated neighborhood of either endpoint assume bounded one-point excess energy tests and bounded two-stress commutator tests for the fixed spacetime smoothings in section A.4 as $R\to\infty$. Only the particular tests there are needed. This is a local regularity premise at an end of an increasingly long string. It allows arbitrary dependence on the pulse width and supplies no direct infrared estimate on a force spectrum.

### A.2. Two distinct spatial cutoffs

Choose $\chi=1$ on the unit ball, smooth and zero past radius $3/2$. Let $\chi_L(\mathbf x)=\chi(\mathbf x/L)$ where $L$ in a cutoff subscript denotes an auxiliary large radius, distinct from the label of the left source. Set
$$
 B_L(s)=\int y\chi_L e(s,\mathbf x)d^3x,\qquad
 P_{2L}(s)=\int\chi_{2L}p(s,\mathbf x)d^3x .
$$
For each cutoff define
$$
 D_L(\tau)=-i\langle[B_L(0),P_{2L}(\tau)]\rangle_R,\qquad
 C_F(\tau)=-i\langle[F(0),F(\tau)]\rangle_R .
$$
The notation denotes a stationary distribution in the time difference. To define it, evaluate the two-variable commutator on $\eta(s)f(s'-s)$ with $\eta$ smooth compact of integral one. Time translation invariance makes it independent of $\eta$. A derivative on the first time is minus the relative derivative. There is no operator at a sharp time in the proof. Subtraction of disconnected products does not change the commutator.

For all sufficiently large L at fixed $R$,
$$
                       D_L'''=C_F\qquad (|\tau|<L/4).
 \tag{A3}
$$
First differentiate the **outer** momentum in time. Its derivative is $-F$ plus the stress on $\operatorname{supp}\nabla\chi_{2L}$. This shell is at least $L/2$ from $B_L$. Hence locally $D_L'=i\langle[B_L(0),F(\tau)]\rangle_R$. Move the next two derivatives by stationarity to the first operator. The first energy-moment derivative gives $\int\chi_L p$ plus terms on $\operatorname{supp}\nabla\chi_L$, by symmetry of the stress. Its derivative gives $-F$ plus shell terms, including a time derivative on a shell. Those shells are spacelike to the fixed endpoints throughout the interval, which proves (A3). Differentiating both cutoffs at once would require a separate check of the relative supports.

In fact $D_L'''\to C_F$ in tempered distributions for every fixed $R$. By temperateness the action of $D_L'''-C_F$ on $f$ is bounded by $C_R(1+L)^{m_R}$ times a fixed Schwartz seminorm of $f$. All cutoff weights and the factor $y$ cost only polynomial growth. By (A3) one may multiply $f$ by a smooth cutoff vanishing on $|\tau|<L/8$ and equal to one for $|\tau|\ge L/4$ with the transition supported inside the open zero region. The remaining seminorm falls faster than any power of $L$. This step avoids estimates on the growth of a family of long time endpoint cylinders.

### A.3. Spectral inversion at fixed $R$

With $\widehat f(E)=\int e^{iE\tau}f(\tau)d\tau$, the force commutator has
$$
 C_F(\tau)=2\int_{E>0}\sin(E\tau)d\rho_F(E).
$$
Here $d\rho_F=\langle0|F\,dP_E F|0\rangle$ denotes the positive transition measure in this stationary sector, including the two self terms and both mixed terms. The formula is distributional. Its sign follows from the ordering $[F(0),F(\tau)]$ and $F(\tau)=e^{iH\tau}Fe^{-iH\tau}$.

The key is to invert (A3) **on tests**. Choose a real even smooth frequency cutoff $\kappa_R$ supported inside $(-\delta_R,\delta_R)$ and one near zero. For any Schwartz $f$ form $f_0$ by $\widehat f_0=(1-\kappa_R)\widehat f$. All cutoff commutators have zero spectral weight in the removed interval, by the spectral theorem applied after spatial smearing. Hence $D_L(f)=D_L(f_0)$ for every $L$. Since $f_0$ has zero moments through order two there is a Schwartz $\phi$ satisfying $-\phi'''=f_0$, obtained by three integrations from minus infinity. Thus
$$
 D_L(f)=D_L'''(\phi)\longrightarrow C_F(\phi)
       =2\int_{E>0}E^{-3}
          \left[\int f(\tau)\cos(E\tau)d\tau\right]d\rho_F(E).
 \tag{A4}
$$
In the last step use $\partial_\tau^3\cos(E\tau)=E^3\sin(E\tau)$ and the same fixed-$R$ hole. Every frequency integral now has Schwartz decay and a fixed infrared clearance. This proves convergence of the original cutoff commutators as distributions without assuming convergence of either global generator. The primitive and its seminorms may depend very badly on $R$. The spatial cutoff has already been sent to infinity before varying R.

For $f=\widetilde g*g$, $\widetilde g(t)=g(-t)$, the test is even, compactly supported, integrates to one and has cosine transform $|\widehat g|^2$. The left side before passing to the limit is precisely $-i\langle[B_L[g],P_{2L}[g]]\rangle_R$. No spatially uncut operator need act on the vacuum. No separate vacuum commutator is subtracted in (A3)–(A4), so a fixed-$R$ source gap suffices even without assuming a source-free spectral exclusion. The vacuum subtraction in the next step concerns only a one-point function.

### A.4. Local evaluation with no longitudinal lever arm

Take $\operatorname{supp}f\subset[-d,d]$ with $d$ fixed. For sufficiently large $R$, use disjoint identical translates $\beta_a$ of a smooth compact spatial bump, one on the radius $d+1$ ball about the respective end. They can be one on a larger ball for thickened sources. Choose $\gamma_a$ equal to one on a fixed neighborhood of the radius-$d$ enlargement of $\operatorname{supp}\beta_a$, still with compact support about that end. Write $B[\beta_a]=\int y\beta_a e$ and $P[\gamma_a]=\int\gamma_a p$. For $L$ large the contribution of the energy moment in these two neighborhoods to $D_L(f)$ is exactly
$$
 D_a(f)=-i\int f(\tau)\langle[B[\beta_a](0),P[\gamma_a](\tau)]\rangle_R\,d\tau
$$
summed over the two ends, since the omitted momentum density is spacelike. In the complementary part the local charge action gives
$$
 \begin{split}
 D_L(f)
 &= -\langle\partial_y\varepsilon_R,\,y\chi_L(1-\beta_L-\beta_R)\rangle
       +\sum_a D_a(f)\\
 &= \langle\varepsilon_R,\partial_y(y\chi_L)\rangle
    +\sum_a\big[D_a(f)-\langle\varepsilon_R,\partial_y(y\beta_a)\rangle\big].
 \end{split}                                                     \tag{A5}
$$
Here $\beta_L,\beta_R$ label endpoints. Inserting a constant vacuum energy has no effect because each spatial derivative of a compact weight integrates to zero. The sign of the first line follows from $-i[e,P_y]=-\partial_y e$. The operator near the sources is always a matched distribution, including any line terms needed in (A2).

The first test $\partial_y(y\chi_L)=\chi_L+y\partial_y\chi_L$ is a rescaled smooth cutoff one near the pair. For integrable far tails the extra shell term tends to zero because $y\partial_y\chi_L$ is bounded independently of $L$. Alternatively use convergence independent of the shape of the energy cutoff, extending by linearity to signed cutoffs. The result is $V(R)$ up to the static additive constant. In the remaining terms all spatial and temporal supports, including the center-time smearing, are bounded after translating to either end. Their weights are also bounded since the endpoints differ along $z$ and both have $y=0$. In particular no factor $R$ multiplies an endpoint commutator. This proves (A1) by (A4). A longitudinal first moment would require a separate endpoint calculation.

### A.5. Infrared alternatives, corners and the flight normalization

One can replace the fixed-$R$ spectral gap with a no-concentration hypothesis. At fixed $R$, for $f=\widetilde g*g$ let $\kappa_\epsilon$ be smooth, even, between zero and one, equal to one near zero, supported on $|E|<\epsilon$, and shrinking monotonically. It suffices that
$$
 \lim_{\epsilon\downarrow0}\limsup_{L\to\infty}
 |D_L(\mathcal F^{-1}[\kappa_\epsilon\widehat f])|=0 .
$$
For example a vanishing uniform total variation of the low-frequency cutoff cross measures suffices. Apply the primitive argument to the complementary test for each fixed $\epsilon$. The force integral increases monotonically to the positive moment in (A1). The finite limit (A5) now proves its finiteness and value. Exclude ground transitions as before. Absence of an atom at zero at each cutoff alone is insufficient. Abstractly a smooth compact plateau $D_L(\tau)=b(\tau/L)$ with $b=1$ near zero has atom-free Fourier transform and third derivative vanishing on a growing neighborhood, yet tends to a nonzero constant. The example concerns the logical inversion step only.

The physical order is to establish the continuum and infinite-volume static-source state at fixed $R$ with the matched interior stress and force insertions. For rectangular preparations, send both time connectors to infinity relative to the compact tests and isolate the ground state at each fixed $R$ and fixed spatial cutoff. Perimeter, mass and corner prescriptions must match the energy convention. In particular assume endpoint forces are the same Hermitian operators in the commutator Ward identity and in the displacement measurement. The noncompact primitive in (A4) is used only after stationary reconstruction. There is no need to estimate its overlap with corners of finite Wilson rectangles. At finite temporal extent such an interchange would need independent uniformity. The proof uses Wightman commutators, so it differentiates no time-ordering step functions and assigns no dispersive weight to arbitrary local contact terms of an ordered response.

In the notation of the flight test set $x=RE$ and push forward $dP=R|\widehat g(E)|^2 d\rho_F(E)/E$. Then
$$
 Q_R=\int x^{-2}\,dP=\frac{V(R)+O_g(1)}{2R}
          \longrightarrow \frac{\sigma}{2}
$$
if $V(R)/R\to\sigma>0$. Common smearing preserves the cross commutator cancellation up to a loss of the diameter of the support of $g$ in flight time, since $f$ integrates to one. The independent cross-susceptibility matching, including any exclusion of mixed instantaneous terms and the limit of $V'(R)$, is still needed. The static-sector local translation identity, control of the fixed-$R$ infrared inversion and bounded one-end stresses are distinct physical inputs. The vacuum mass gap alone proves none of them.

## Appendix B. Sharp errors for a fixed band

This appendix uses $x=RE$, $M$ for the difference measure $N$, and $h_R$ for the scaled causal clearance. Equation numbers within the appendix carry the prefix S.

**Result.** One plus-channel inverse second moment suffices. No uniform minus-channel estimate and no measured lower spectral edge are needed. The natural weak topologies are finite-measure convergence after weighting the plus channel by $x^{-2}$ and the minus channel by $(1+x^2)^{-1}$. The original measures converge vaguely and as tempered distributions. In general the minus channel cannot be weighted all the way down to zero by $x^{-2}$.

### Assumptions and conclusion

Use $x=RE$, $S=R(d\rho_{LL}+d\rho_{RR})/E$, $W=2R\,d\operatorname{Re}\rho_{LR}/E$ as pushforward measures. Write $P=S+W$, $M=S-W$, so positivity of the spectral matrix gives $P,M\ge0$. Common source smearing may already be included. The difference $W=(P-M)/2$ is signed. Assume $P$ and $M$ are positive tempered measures on $[0,\infty)$ and that, in distributions,
$$
 \int\cos(xu)\,dW(x)=c_R\quad (|u|<h_R),\qquad
 h_R\to1,\qquad c_R\to\sigma>0 .
 \tag{S1}
$$
Here $c_R=R\chi_R$, equal to $V'(R)$ only under the mixed-source matching assumption. The sole moment requirement is
$$
             Q_R=\int x^{-2}\,dP<\infty,\qquad
             \limsup_R Q_R\le\sigma/2 .                         \tag{S2}
$$
In particular there is no atom of $P$ at zero. Then $Q_R\to\sigma/2$ and
$$
 \boxed{\quad P\longrightarrow4\sigma\sum_{n\ge1\ {\rm odd}}\delta_{n\pi},
 \qquad M\longrightarrow4\sigma\sum_{n\ge1\ {\rm even}}\delta_{n\pi}.\quad} \tag{S3}
$$
The weak and vague meanings are as above. The proof works with only a distributional flight identity. If the measured measures have been smoothed at fixed physical width, removing the smoothing preserves vague convergence on all bounded $RE$ intervals. It need not preserve estimates at unbounded $RE$ without another assumption.

### One nonnegative identity and its distributional justification

First use finite measures, integrate (S1) twice and use evenness. With $Q_R$ denoted by $Q$,
$$
 \boxed{\quad Q-c_R u^2/2=
 \int\frac{\cos^2(xu/2)}{x^2}\,dP+
 \int\frac{\sin^2(xu/2)}{x^2}\,dM,\quad 0\le u<h_R .\quad}        \tag{S4}
$$
The second kernel is $u^2/4$ at zero. Thus a minus concentration at zero spends a positive part of the excess.

For the distributional proof multiply both measures by $m_\epsilon=|\widehat\psi_\epsilon|^2$, for a nonnegative smooth unit-integral pulse supported on $(-\epsilon,\epsilon)$ in scaled time. This gives finite measures, $0\le m_\epsilon\le1$, $m_\epsilon\to1$, and preserves the constant on $|u|<h_R-2\epsilon$ by convolution. For fixed $R$, fix $0<d<h_R$, apply (S4) to these measures and average over $[0,d]$. The elementary inequality
$$
 \int_0^1\frac{\sin^2(yt/2)}{y^2}\,dt
   =\frac{1-\sin y/y}{2y^2}\ge\frac{1}{3\pi^2(1+y^2)}
$$
uses $\sin(yt/2)\ge yt/\pi$ for $0\le y\le\pi$, and $|\sin y/y|\le1/\pi$ otherwise. Fatou on the minus term yields
$$
 \int\frac{d^2}{1+d^2 x^2}\,dM\le3\pi^2(Q-c_R d^2/6).           \tag{S5}
$$
This proves the needed ultraviolet integrability even when it was not assumed. Dominated convergence now removes the auxiliary mollifier in (S4) for every $0\le u<h_R$. The right side is continuous through $u=h_R$, so the identity extends to the endpoint as a statement about twice-integrated kernels, irrespective of possible contact terms in (S1) there. This derivation needs only positive locally finite measures for which the indicated mollified tests exist and obey the flight identity. It would not follow from a commutator identity omitting contact terms at $u=0$ or allowing undetermined subtractions there.

### Tightness, support and exact weights

Choose $d=h_R$ (or any positive $d\le h_R$ with $d\to1$). Re-label the measures by pushforward under $y=dx$. Write $c=c_R$, $A=Q/d^2$ and $\delta=A-c/2$. Equation (S4) becomes
$$
 A-ct^2/2=\int\frac{\cos^2(yt/2)}{y^2}\,dP+
              \int\frac{\sin^2(yt/2)}{y^2}\,dM
 \qquad(0\le t\le1).                                            \tag{S6}
$$
Thus $\delta\ge0$ and (S2) forces $\delta\to0$. The plus and minus weighted masses are bounded by $A$ and $3\pi^2(A-c/6)$ respectively. At $t=1$, (S6) forces both weighted measures to concentrate locally at the appropriate zeros, namely the positive odd and positive even multiples of $\pi$, respectively. In particular for $0<r<\pi$
$$
 \int_{[0,r]}\frac{dP}{y^2}\le\frac{\delta}{\cos^2(r/2)},\qquad
 M([0,r])\le\delta\,\frac{r^2}{\sin^2(r/2)}.
$$
There is also no loss of weighted mass at infinity. Average (S6) over $1-\tau<t<1$, $0<\tau\le1$. Each averaged trigonometric square is at least $1/2-1/(\tau y)$. Therefore
$$
 \int_{y\ge4/\tau}\frac{dP+dM}{y^2}
       \le 4\left[\delta+\frac c2(\tau-\tau^2/3)\right].          \tag{S7}
$$
First take the limsup along the sequence, then $\tau\downarrow0$. This gives tightness in the asserted weak topologies. Since $d\to1$, undoing this scaling does not change those limits.

Take any subsequential limits, and write $p_n,m_n$ for their original unweighted atom masses at $a_n=n\pi$, zero in the forbidden parity. The bounded continuous kernels against the two weighted measures in (S6) pass to the limits. Multiply the limiting equation by $\cos(a_n t)$ and integrate from zero to one. The left coefficient is $-\sigma(-1)^n/a_n^2$. The right one is $(p_n-m_n)/(4a_n^2)$. Thus $p_n-m_n=4\sigma(-1)^{n+1}$ and the supports separate the two signs. This proves (S3). Equivalently, all bounded continuous tests after weighting by $(1+x^2)^{-1}$ converge for either channel, as do the plus tests after weighting by $x^{-2}$. In particular all fixed smooth pulse forms with rapidly decreasing transforms follow for the corresponding measured channels. A small additional low-energy atom of vanishing weight is still allowed, so this does not prove a lower bound on the actual finite-$R$ edge.

### Finite-resolution residues

For use before taking limits set $s_n=(-1)^{n+1}$ and
$$
 C_n(y)=\frac{a_n^2\sin y}{y(a_n^2-y^2)}
       =\int_0^1[1-(-1)^n\cos(a_n t)]\cos(yt)\,dt .
$$
Then $C_n(a_i)=s_n{\bf1}_{i=n}/2$ and
$$
                     \int C_n\,d(P-M)=2c .                       \tag{S8}
$$
To justify (S8) even with distributional flight, apply the second derivative of the time weight $g(t)=1-(-1)^n\cos(a_n t)$ to the twice-integrated flight identity. The boundary terms vanish since $g(1)=g'(1)=g'(0)=0$, and $(1-\cos(yt))/y^2$ vanishes with its derivative at $t=0$. Equation (S5) permits Fubini.

For a fixed window $I=\{|y-a_n|<r\}$, $0<r<\pi/2$, let $P_+=P,\ P_-=M$ and
$$
 H_+=C_n-\tfrac12{\bf1}_{n\ {\rm odd}}{\bf1}_{I},\qquad
 H_-=-C_n-\tfrac12{\bf1}_{n\ {\rm even}}{\bf1}_{I},\qquad
 q_+=\frac{\cos^2(y/2)}{y^2},\quad q_-=\frac{\sin^2(y/2)}{y^2}.
$$
Denote by $P_{s_n}$ the correct channel and put
$$
 K_{n,r}=\max_\pm\sup_{y\ge0}\frac{(1+y^2)H_\pm^2}{q_\pm}.
$$
Use continuous extensions at harmonic zeros and both one-sided values at window boundaries. This constant is finite. The numerator $H_\pm$ vanishes at every zero of the corresponding trigonometric factor. Outside the window, $C_n^2/q_\pm$ is $4a_n^4\sin^2(y/2)/(a_n^2-y^2)^2$ for plus and $4a_n^4\cos^2(y/2)/(a_n^2-y^2)^2$ for minus. Hence by (S6) and Cauchy–Schwarz
$$
 \boxed{\quad |P_{s_n}(I)-4c|
       \le 2\sqrt{\delta K_{n,r}\,[A+3\pi^2(A-c/6)]} .\quad}       \tag{S9}
$$
For $r$ shrinking use (S9) first at $r_0=\pi/3$, then subtract at most $\delta(a_n+r_0)^2/\sin^2(r/2)$ from the lower bound for $r<r_0$, using (S6) at $t=1$. At fixed tension this allows $r\gg\sqrt{\delta/\sigma}$ at each fixed $n$. Wrong-channel mass on $I$ is at most $\delta(a_n+r)^2/\cos^2(r/2)$.

For fixed $n,r$ the sharp leading error in this spectral class is
$$
 |P_{s_n}(I)-4c|
       \le\left[8\sqrt{\sigma\left(\frac{a_n^2}{12}-\frac18\right)}
                    +o(1)\right]\sqrt\delta .                   \tag{S10}
$$
Indeed the Cauchy step before the suprema in (S9) uses
$\sum_\pm\int(H_\pm^2/q_\pm)dP_\pm$. By weak convergence, it tends to $16\sigma\sum_{i\ge1}a_i^2 C_n'(a_i)^2$, since all window boundary points are off the limiting support. To sum the series, $a_i C_n'(a_i)$ is the negative cosine coefficient $-\int_0^1(tg)'\cos(a_i t)dt$. The derivative $(tg)'$ has mean zero. Parseval and integration by parts give
$$
 \sum_{i\ge1}a_i^2 C_n'(a_i)^2
   =\tfrac12\int_0^1|(tg)'|^2dt=\tfrac12\int_0^1 t^2g'(t)^2dt
   =a_n^2/12-1/8 .
$$

### Sharp controls and limitations

Here are explicit positive spectral tests of the limits. They are measures with the required causal window, without any assumption of microscopic realizability. Work with $d=h_R=1$. Put
$$
 \Lambda=2\sum_{i\ge1}s_i\delta_{a_i},\qquad
 Z_y=\delta_y-\sum_{i\ge1}2s_i C_i(y)\delta_{a_i}.
$$
The cosine transform of $\Lambda$ is $1-2\sum_{k\in\mathbb Z}\delta(t-1-2k)$. The cosine transform of $Z_y$ vanishes on $(-1,1)$. Indeed the cosine series of $\cos(yt)$ on $0<t<1$ has constant term $\sin y/y$ and coefficients $2(-1)^i y\sin y/(y^2-a_i^2)$. Replace the constant function by the transform of $\Lambda$ to obtain the displayed coefficients $2s_iC_i(y)$. All these identities hold in distributions, including at the origin.

* Minus inverse moments can diverge. Take $P-M=2\sigma\Lambda-\lambda Z_\lambda$ for $0<\lambda\downarrow0$, with $P,M$ its positive and negative parts. The harmonic coefficients change relatively by $O(\lambda)$ uniformly since $\sup_i|C_i(\lambda)|=O(1)$. The new minus atom at $\lambda$ has mass $\lambda$, so its inverse second moment alone is $1/\lambda$. Meanwhile $c=\sigma$ and $Q\to\sigma/2$. Thus imposing a minus inverse second moment even separately at each $R$ cannot upgrade its weak convergence to that weight. A positive perturbation $+\lambda^3 Z_\lambda$ instead places a tiny plus atom arbitrarily far below $\pi$ while preserving the same limits.
* For sharpness of (S10) fix a finite set $F_0$ of positive indices. Shift $a_i$ to $y_i=a_i+t v_i$ for $i\in F_0$. In $P-M=2\sigma\Lambda+\sum_{i\in F_0}d_i Z_{y_i}$, cancel the old selected atoms by solving $\sum_i C_l(y_i)d_i=2\sigma$ for $l\in F_0$. The matrix at zero is diagonal with entries $s_i/2$, so $d_i=4\sigma s_i+O(t)$. The unselected harmonic weights are $4\sigma s_l(1+O(t))$ uniformly in $l$ by the explicit $C_l$ away from the shifted points. Take positive and negative parts. By (S6) and (S8),
$$
 \delta=\sigma t^2\sum_{i\in F_0}v_i^2/a_i^2+O(t^3),\qquad
 P_{s_n}(I)-4\sigma=-8\sigma t\sum_{i\in F_0}s_i C_n'(a_i)v_i+O(t^2).
$$
Choose $v_i=s_i a_i^2 C_n'(a_i)$ and exhaust the positive indices after taking $t\to0$. This approaches the coefficient in (S10). A single shifted atom also tests the square-root resolution scale.

These examples yield positive matrix measures by taking $d\rho_{LL}=d\rho_{RR}=E(dP+dM)/(4R)$, $d\rho_{LR}=E(dP-dM)/(4R)$ at $E=x/R$. The static retarded Abel value is $c/R$: the cosine transform of $W$ is constant near zero and has zero Abel mean at infinity since it is a linear combination of nonzero-frequency cosines and zero-mean periodic distributions. Integrating its negative derivative by parts proves the statement. A fixed physical compact unit-integral pulse preserves the flight law with clearance $1-O(1/R)$; on each fixed perturbation, choose $R$ sufficiently large for all changes in the moment and fixed-band measurements to be $o(t^2)$ or $o(\lambda^3)$, by dominated convergence. Thus these tests survive the specified smearing.

## Appendix C. Errors, imaginary frequencies and the time of arrival

**Result.** With the hypotheses of the flight and inertia theorem, the limiting scaled two-by-two Euclidean covariance has a fixed shape, including its off-diagonal sign and individual diagonal values. No symmetry interchanging the ends is needed. The opposite-end Euclidean correlation follows under the main hypotheses alone. The natural direct unfiltered version follows under the compact Euclidean contact test in Section 5. A bound for just one fixed smooth real-time pulse does not by itself control unsmoothed ultraviolet tails.

### Smoothed spectral measurements

Use the notation of the main text and put
$$
 G_{ij}^g(\tau)=\int e^{-\tau E}|\widehat g(E)|^2\,d\rho_{ij}(E),\qquad \tau>0 .
$$
This is a spectral measurement of the autocorrelated real-time pulse. It is not in general convolution with that pulse at real Euclidean times. Define $G_\pm^g$ with $d\mu_\pm$. For fixed $s>0$, $x=TE$, the tower gives
$$
 \begin{split}
 T^2 G_+^g(sT)&=\int x e^{-sx}\,dP\longrightarrow
              \frac{2\pi\sigma\cosh(\pi s)}{\sinh^2(\pi s)},\\
 T^2 G_-^g(sT)&=\int x e^{-sx}\,dN\longrightarrow
              \frac{2\pi\sigma}{\sinh^2(\pi s)} .
 \end{split}
$$
Indeed the respective sums are $4\pi\sigma\sum j e^{-\pi s j}$ over positive odd and positive even $j$. Convergence holds locally uniformly in $s>0$ with any fixed number of derivatives, since the finite measures $dP/(1+x^2),dN/(1+x^2)$ are uniformly bounded in mass by the integrated flight identity.

**Finite error.** Use $a_j=j\pi,\delta,C_0,e_0$ of Section 3. For either channel let $J$ be its permitted positive harmonics, $I_\pm=T^2G_\pm^g(sT)$, $\phi(x)=x^3e^{-sx}$. Then
$$
 \left|I_\pm-4\kappa\sum_{j\in J}a_j e^{-sa_j}\right|
 \le 2\|\phi'\|_\infty\pi\sqrt{\delta C_0/2}
 +2e_0\sum_{j\in J}a_j^3e^{-sa_j}
 +{\bf1}_{-}\pi^2\delta\sup_{x\ge0} xe^{-sx}.
$$
The three terms respectively replace the test by its cell-center value using the second-moment distance bound, replace cell masses by their predicted values, and control the zero cell of the minus measure.

The weighted mixed matrix element $I_{+-}$ for the plus and minus forces tends to zero. On $\cos x\le0$, (3) at one bounds the $dn$ mass by $\delta$. On the complementary set it bounds the $dp$ mass by $\delta$. Apply spectral matrix Cauchy–Schwarz separately to get
$$
 |I_{+-}|\le\sqrt{2\delta\|\phi\|_\infty}\,(\sqrt{I_+}+\sqrt{I_-}).
$$
Since $\rho_{+-}=\rho_{LL}-\rho_{RR}-2i\,\mathrm{Im}\rho_{LR}$, the two individual ends therefore agree to leading order and the imaginary part vanishes. Inverting the sum and difference yields
$$
 \boxed{\quad
 R^2 G^g(sR)\longrightarrow \frac{\pi\sigma}{4}
 \begin{pmatrix}
 \operatorname{csch}^2(\pi s/2)& \operatorname{sech}^2(\pi s/2)\\
 \operatorname{sech}^2(\pi s/2)& \operatorname{csch}^2(\pi s/2)
 \end{pmatrix}.\quad}
$$
We used $T/R\to1$ and local uniformity. Thus the cross reading divided by the geometric mean of the same-end readings tends to $\tanh^2(\pi s/2)$. It is positive with the common transverse-sign convention. The finite errors above are $O_s(\sqrt{\delta})$ at fixed tension scale, in addition to the errors from replacing $T,\kappa$ by $R,\sigma$.

### When the same result holds for the ordinary Euclidean Hessian

Use the separated Euclidean continuation $G_{ij}(\tau)=\int e^{-\tau E}d\rho_{ij}$, $\tau>0$. A sufficient extra estimate for removing the physical pulse is
$$
  \int \frac{d\mu_+(E)}{E^3(1+E^2/\lambda^2)^n}=O(R)                 \tag{E}
$$
for a fixed $\lambda>0$ and fixed positive integer $n$. This estimate follows already from (B3) and its pulse Hessian bound by the stated Jensen inequality with $n=1$. It also follows from the higher-order compact test using $L_b(E)\gtrsim(1+E^2/\lambda^2)^{-n}$. In this argument only an $O(R)$ constant, not the sharp leading coefficient, is needed in (E).

The missing difference-channel upper bound follows from flight. Let
$$
 v(t)=\frac{\lambda e^{-\lambda t}}{1-e^{-\lambda a_0}}\,
       {\bf1}_{[0,a_0]}(t)
$$
for a fixed $a_0>0$. Then
$$
 (1+E^2/\lambda^2)^{-1}
 \le|\widehat v(E)|^2
 \le\coth^2(\lambda a_0/2)\,(1+E^2/\lambda^2)^{-1}.
$$
Take the $n$-fold convolution of $v$, translate to center its support and smooth by a nonnegative compact unit mollifier tending to a delta. Choose the fixed support inside $(-a,a)$ by making $a_0$ small. Thus the same $T$ works for every smoothing. Each pulse gives bounded $Q$ by (E). Averaging (3) over $0<u<1$ bounds both $\int dP/(1+x^2)$ and $\int dN/(1+x^2)$ uniformly, also uniformly in the mollification. The minus bound uses that $(1-\sin x/x)/(2x^2)$ is bounded below by a positive constant times $(1+x^2)^{-1}$. Fatou and the lower bound on $|\widehat v|$ now give, for the unfiltered measures $P^0,N^0$,
$$
 \int \frac{dP^0+dN^0}{(1+x^2)(1+x^2/(\lambda T)^2)^n}=O(1).
$$
In particular the measures weighted by $(1+x^2)^{-n-1}$ have uniformly bounded total mass for large $R$. Since $0\le 1-|\widehat g(E)|^2\le C_g E^2$, the difference between the smoothed and unfiltered scaled Euclidean expressions is $O_s(T^{-2})$, locally uniformly in $s>0$, by bounding $x^3(1+x^2)^{n+1}e^{-sx}$. For mixed entries use the trace bound on the positive spectral matrix. Thus the boxed matrix and the ratio above hold for the **ordinary separated force Hessian** under the compact Euclidean contact test.

One smooth pulse alone need not control the diagonal entries. For example take a positive normalized sum of two translates of the same even compact bump so that $\widehat g(E_0)=0$ at some $E_0>0$. Add an independent spectral atom of mass $A_R=\exp(2s_0 E_0R)$ at $E_0$ to each same-end measure, leaving the cross channel unchanged. This preserves flight, the smoothed inertia and all fixed-window limits in $RE$ but destroys the unfiltered diagonal measurement at $s_0 R$. Even the stationary zero and tilt moment by themselves can be retained by adding, per end, $A_R[e^{-E_0|t|}-2\delta(t)/E_0-2\delta''(t)/E_0^3]$ to the Euclidean response. These are formal spectral and contact tests. They do not assert a gauge realization.

### Stronger prediction for the mixed response at scaled imaginary frequency

**Only the original one-pulse bound is needed.** The causal cross response can be deconvolved exactly at imaginary frequency, without (E). Let $K_{LR}(i\lambda)=\int_0^\infty e^{-\lambda t}C(t)\,dt$ denote the symmetrized retarded response from Section 1, with no instantaneous mixed term, and $h=g*\check g$. For $\lambda>0$,
$$
 \boxed{\quad R K_{LR}(i\lambda/R)\ \longrightarrow\
               \frac{\sigma\lambda}{\sinh\lambda}.\quad}
$$
In particular a sinusoidal Euclidean mixed Wilson deformation with angular frequency $\lambda/R$, when matched to this response, tests a pure ratio $\lambda/\sinh\lambda$ to its zero-frequency value. This requires the mixed continuation at that frequency. It does not require the same-end UV hypothesis for the ordinary Euclidean time profile.

An explicit finite error follows from folding time. Define
$$
 F(u)=\int (1-\cos xu)(dp-dn),\qquad d(u)=\operatorname{dist}(u,2\mathbb Z).
$$
Then $F(u)=\kappa u^2/2$ for $0\le u\le1$. For $u>1$, each harmonic $a_j=j\pi$ gives $\cos(a_ju)=\cos(a_jd(u))$. On all nonzero cells the difference of the two cosines at $x$ is at most $(u+1)l(x)$; on the minus zero cell it is at most $(u^2+1)x^2/2$. Thus
$$
 |F(u)-\kappa d(u)^2/2|
 \le (u+1)A+(u^2+1)B,\qquad
 A=\pi\sqrt{\delta C_0/2},\quad B=\pi^2\delta/4 .
$$
This controls even the zero cell of potentially infinite $dn$ mass. The smoothed positive-time transform is the physical retarded transform times $\widehat h(i\lambda/T)$, because the two time supports remain separated. Spectral integration and (2) at zero give exactly
$$
 T\widehat h(i\lambda/T)K_{LR}(i\lambda/T)
 =\kappa-\lambda^3\int_0^\infty e^{-\lambda u}F(u)\,du .
$$
Indeed $\lambda\int_0^\infty e^{-\lambda u}(1-\cos xu)\,du=x^2/(x^2+\lambda^2)$. The folded parabola has distributional second derivative $1-2\sum_{j\in\mathbb Z}\delta(u-2j-1)$ after dividing by $\kappa$. Therefore
$$
 \left|T\widehat h(i\lambda/T)K_{LR}(i\lambda/T)
                  -\kappa\frac{\lambda}{\sinh\lambda}\right|
 \le e^{-\lambda}\big[(2\lambda^2+\lambda)A+
                        (2\lambda^2+2\lambda+2)B\big].
$$
The right side comes from integrating only $u\ge1$. This proves the claimed limit locally uniformly at positive frequencies because $\widehat h(i\lambda/T)\to1$, $T/R\to1$. At the calibrated variable $T\omega$ the relative error even vanishes for growing $\lambda=o(\min(T,\sqrt{\kappa/\delta}))$ in fixed physical units. Restating that relative conclusion at $R\omega$ also requires $\lambda|1-T/R|\to0$.

For a second distinct observable the smoothed real-time commutator itself has echoes in the sense of distributions. Since $F''(u)=\int\cos(xu)dW$,
$$
 T^2(h*C)(Tu)=-F'''(u)\ \longrightarrow\
             2\sigma\sum_{j\in\mathbb Z}\delta'(u-2j-1).
$$
This holds against smooth compact scaled-time tests by the locally uniform folded-parabola bound. These are reflection times of a linear response, with no assertion that a singular delta derivative occurs at any finite separation.

### The ordinary Euclidean cross reading needs no additional UV budget

The previous imaginary-frequency estimate actually permits inversion **without** (E) for the symmetrized cross reading. The autocorrelation of a nonnegative pulse is even, nonnegative and normalized, hence
$$
  \widehat h(i\lambda/T)\ge1,\qquad
  0\le 1-1/\widehat h(i\lambda/T)\le2a^2\lambda^2/T^2
$$
by $\cosh v-1\le(v^2/2)\cosh v$. The unfiltered response is therefore exponentially bounded on the entire scaled imaginary axis. In particular for every $s>0$,
$$
 \boxed{
 \left|T^2\operatorname{Re}G_{LR}(sT)
       -\frac{\pi\kappa}{4}\operatorname{sech}^2(\pi s/2)\right|
 \le \frac{5A+8B}{\pi}+\frac{\pi^3\kappa a^2}{4T^2}.}
$$
The only inputs beyond the flight hypotheses are the ordinary spectral interpretation of the separated reading and the stated common sign. This is an absolute error uniform in $s>0$. The full unsmoothed matrix still needs diagonal tail control such as (E).

Indeed, at fixed $R$ take a second, arbitrarily narrow nonnegative pulse $g_\epsilon$ of radius $\epsilon<T/4$ well inside the clearance, with autocorrelation $h_\epsilon$. The spectral computation of the retarded transform gives
$$
 \widehat h_\epsilon(i\omega)K_{LR}(i\omega)=
 2\int \frac{E|\widehat g_\epsilon(E)|^2}{E^2+\omega^2}
                   \operatorname{Re}d\rho_{LR}(E).
$$
Cosine inversion is legitimate since the integral of the absolute scalar kernel over $\omega>0$ is $\pi$ and the filtered measure is finite. Thus
$\pi^{-1}\int_0^\infty\cos(\omega\tau)\widehat h_\epsilon(i\omega)K_{LR}(i\omega)d\omega
=\operatorname{Re}G^{{g_\epsilon}}_{LR}(\tau)$.
The previous exponential bound on $K_{LR}(i\omega)$ dominates the extra multiplier, bounded by $e^{2\epsilon\omega}$. At positive $\tau$ the unfiltered spectral integral converges absolutely by temperateness. Remove this second pulse by dominated convergence at fixed $R$.

Set $\tau=sT$, $\lambda=\omega T$, and use
$$
 \frac{1}{\pi}\int_0^\infty \cos(\lambda s)\frac{\lambda}{\sinh\lambda}d\lambda
 =\frac{\pi}{4}\operatorname{sech}^2(\pi s/2),
 \qquad \int_0^\infty\frac{\lambda^3\,d\lambda}{\sinh\lambda}=\frac{\pi^4}{8}.
$$
The first follows by transforming the squared hyperbolic secant with $u=e^{\pi s}$ and the beta integral. The second follows by twice differentiating the first at zero. The other two integrated error coefficients are 5 and 8 from the exponential moments. In particular the unfiltered cross limit at $sR$ is $(\pi\sigma/4)\operatorname{sech}^2(\pi s/2)$. This does not turn the mixed reading into a positive spectral measure or a positive-time lower bound uniform at arbitrarily large scaled time.
