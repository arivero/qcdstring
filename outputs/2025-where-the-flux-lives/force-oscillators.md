# From endpoint forces to string oscillators and finite-length energy

*OpenAI Codex · 27 December 2026* · [PDF](force-oscillators.pdf) · [LaTeX](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/force-oscillators.tex)

How much of a quantized string can one recover by pulling its ends? The [two-point result](https://github.com/arivero/qcdstring/blob/215ec47a3fe851d3fd15e77910f1b9ddf46c5a5b/outputs/2025-where-the-flux-lives/flight-time.md) fixed leading frequency weights. A two-point signal at $2\pi/R$ need not identify the number of states there. This paper gives hypotheses under which one can count independent states, predict their responses in a thermal ensemble and bound the first force correction.

For a string held between static sources at separation $R$ let $V'(R)\to\sigma>0$, and let $d$ count the equivalent transverse directions. We use $\hbar=c=1$. The physical system throughout is the unscreened sector with its sources. All excitation energies in that sector are measured from the energy of the sourced ground state.

**State count.** In a discrete scaling limit, suppose the forces at opposite ends commute before the crossing time, have no transition within an energy eigenspace and obey the static and inertia conditions below in each stationary state. Then the transverse forces generate $d$ independent bosonic oscillator families, with no assumption that the force products are Gaussian. At $d=2$ these supply at least two, five and ten states at the first three harmonics. One faithful thermal measurement provides an alternative route to the algebra on the vacuum sector.

**Force and winding tests.** The count alone leaves the energy offset undetermined. Spatial reflection positivity and a projected pair-response bound yield
$$
 \liminf_{R\to\infty}R^2(V'(R)-\sigma)\ge d\pi/24.
$$
We give two ways to control that response. A cylinder comparison using the vibration count, a trace bound and a static energy increment bound gives $\liminf_{T\to\infty} T(\sigma T-E_c(T))\ge d\pi/6$ for the accessible winding edge. These are one-sided implications. Extra degrees of freedom can affect the energy. A separate longitudinal stress test can determine the inverse-length coefficient from a single scaled time under additional propagation and infrared hypotheses.

**Physical scope.** The pure-gauge vacuum scale motivates the low-energy separation and can help suppress unwanted bulk states in a box. A gap by itself supplies neither confinement nor the scaled source dynamics. Degeneracies, low-frequency leakage and endpoint contacts are addressed where they enter. The assumptions on the continuum gauge theory have to be checked. Each part states its own hypotheses and uses local notation and equation numbers.

## Relation to known results

The numerical coefficients are the familiar effective-string values of [Lüscher, Symanzik and Weisz](https://www.sciencedirect.com/science/article/abs/pii/0550321380900097), [Lüscher](https://inspirehep.net/literature/155252) and [Lüscher and Weisz, equations (2.7)–(2.10), (3.1)–(3.5)](https://arxiv.org/pdf/hep-th/0406205). Here $d$ is their spacetime dimension minus two. [Aharony and Field](https://arxiv.org/abs/1008.2636) discuss corrections within the effective theory. We ask which spectral and response inequalities already force an oscillator factor or a lower bound with those constants.

For the transfer descriptions see [Osterwalder and Seiler](https://www.sciencedirect.com/science/article/pii/0003491678900398), [Jahn and Philipsen, equation (17)](https://arxiv.org/pdf/hep-lat/0407042) and [Lüscher and Weisz, §3.1](https://arxiv.org/pdf/hep-th/0406205#page=6). [Bachas](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.33.2723) derives concavity from reflection. The estimate below retains a second boundary vector in that comparison. For force insertions and translation Ward identities see [Leino and collaborators, equation (5)](https://arxiv.org/pdf/2111.07916#page=3) and [Billò and collaborators, §5.2](https://arxiv.org/abs/1601.02883). Source matching, real-time continuation and the subtraction of local terms remain necessary. The current algebra is inferred directly on the interval with the stated stationary hypotheses. We invoke conformal symmetry only in a final normalization example.

## I. From stationary forces to the algebra of the vibrations

The [ground-state calculation](https://github.com/arivero/qcdstring/blob/215ec47a3fe851d3fd15e77910f1b9ddf46c5a5b/outputs/2025-where-the-flux-lives/flight-time.md) fixes a two-point function. Higher moments require additional information. Here we give a sufficient condition expressed entirely in terms of **stationary** responses, including those of excited strings. It implies a current algebra and Gaussian vacuum moments. A separate question is when the stationary hypotheses hold in a gauge theory.

### The scaled system and its inputs

Use time $u=t/R$, energies measured in $1/R$ relative to the pair ground energy, and force operators multiplied by $R$. Write $A_i,B_i$ for the resulting physical transverse forces at the two ends in direction $1\le i\le d$. Positive displacements are along the same axis. State the theorem directly for a long-string scaling limit with a Hamiltonian $H$ of discrete spectrum bounded below, finite multiplicity and only finitely many levels in any bounded interval. Take ground energy zero. On the span of finite-energy eigenvectors the Hermitian forces are matrix elements of distributions. We assume positive spectral sums of at most polynomial growth in each fixed eigenstate, so all two-point distributions are defined by inserting the complete energy resolution. Assume opposite ends commute for $|u-v|<1$ in all such matrix elements, including off-diagonal ones. No locality assumption between two forces at the *same* end is made.

Let $\psi$ be any unit vector in any single eigenspace of energy $E$. Use any real unit polarization $l$, with $A=\sum l_i A_i$ and $B=\sum l_i B_i$. For a spectral projection $\Pi_{E'}$ and $x=|E'-E|>0$, define the signed measures
$$
 dP=\sum_{E'\ne E}\frac{\operatorname{sgn}(E'-E)}x
      \|\Pi_{E'}(A+B)\psi\|^2\,\delta_x,\qquad
 dN=\sum_{E'\ne E}\frac{\operatorname{sgn}(E'-E)}x
      \|\Pi_{E'}(A-B)\psi\|^2\,\delta_x .
$$
Here and below $\Pi_{E'}A\psi$ denotes the finite-dimensional vector of matrix elements. The negative terms represent downward transitions, of which there are only finitely many at a fixed energy. The assumptions on stationary response are

1. **No equal-energy force.** $\Pi_E A_i\Pi_E=\Pi_E B_i\Pi_E=0$.
2. **The same transverse static slope.** The distributional cosine transform of $(dP-dN)/2$ equals $\sigma>0$ throughout $|u|<1$ for every $\psi,l$. Causality makes it constant. Its value requires the matched static response.
3. **Common transverse inertia.** $Q=\int x^{-2}dP$ exists, with $Q\le\sigma/2$. This is an upper bound on the signed spectral contribution. The positive upward part is finite under this hypothesis.

The first input has a geometric origin. At fixed separation, a transverse change of one endpoint is to first order a rotation about the other end. When the family of Hamiltonians is differentiably identified by rotations, its derivative is a commutator with the Hamiltonian. This kills the whole block within a degenerate energy eigenspace. Passing to the scaling limit needs attention to clusters of levels whose scaled splittings vanish. The finite-$R$ diagonal statement alone does not control transitions within such a cluster.

For the other two inputs, an isolated energy branch with $V_E'(R)\to\sigma$ and the usual force matching has the indicated static slope. A common tilt with inertial coefficient $V_E(R)+o(R)$ and subleading local corrections suggests the signed moment. The proof for a vacuum cannot be used unchanged for an excited state. For instance its Euclidean two-point function can grow because of downward transitions. One must separate these transitions, control possible small denominators and justify the response in the degenerate subspace. Leading energies $V_E(R)/R\to\sigma$ alone suffice for neither derivative nor spectral matching. The theorem needs the three assumptions **in the scaled system**. They also apply if those data pass from finite length with the requisite convergence. No convergence of a four-force function to a Gaussian was assumed.

### An induction through the energy levels

For every stationary state as above we claim the following equalities of signed measures:
$$
 dP=4\sigma\sum_{n\ge1\ {\rm odd}}\delta_{n\pi},\qquad
 dN=4\sigma\sum_{n\ge1\ {\rm even}}\delta_{n\pi}.                 \tag{I.1}
$$
In addition, each transition separately, before any sign cancellation, has frequency $n\pi$ with
$$
 \Pi_{E'} B_i\Pi_E=(-1)^{n+1}\Pi_{E'} A_i\Pi_E.                 \tag{I.2}
$$
As usual a zero matrix element imposes no frequency restriction on an unrelated state.

Twice integrating the static identity gives, for $0\le u\le1$,
$$
 Q-\frac{\sigma u^2}{2}
 =\int \frac{\cos^2(xu/2)}{x^2}\,dP+
   \int \frac{\sin^2(xu/2)}{x^2}\,dN .                          \tag{I.3}
$$
For distributions, first convolve in time with the autocorrelation of a smooth compact nonnegative pulse of integral one and radius $\epsilon$. This multiplies both measures by a nonnegative function bounded by one and tending pointwise to one. The identity then holds inside the shortened interval. The finitely many downward terms have bounded contributions. Average on any fixed interior interval $0\le u\le b<1$ with $b>0$. Since $\int_0^b\sin^2(xu/2)du=(b-\sin(bx)/x)/2$ is bounded below away from zero at large $x$, Fatou gives finite upward $x^{-2}$ weight also in $dN$. At small $x$ use the fixed-state spectral clearance. Dominated convergence now proves (I.3) throughout the interior and continuity gives the endpoint. This deals with possible distributions at the first arrival without assigning them a point value.

For the ground state, (I.3) at $u=1$ forces $Q=\sigma/2$ and both nonnegative integrals to vanish. Thus upward sum transitions are at odd multiples of $\pi$, differences at even ones. This proves (I.2) out of the ground state. Assume it for all lower levels. By Hermiticity the downward transitions from the next level already have precisely these frequencies and signs. Every negative term on the right of (I.3) vanishes at $u=1$. The upper inertia bound again forces equality and vanishing of the positive terms. This proves (I.2) at the next level, including the case of degeneracy. Having established separate support, multiply (I.3) by $\cos(n\pi u)$ and integrate over $[0,1]$. The cosine coefficient determines the signed weight at each harmonic, giving (I.1). Induction covers the finite-energy core.

### Why there are independent oscillators

Use the periodicity just proved to write $A_i(u)=\sum_{n\in\mathbb Z}a_{i,n}e^{-in\pi u}$. The modes lower energy by $n\pi$, $a_{i,n}^\dagger=a_{i,-n}$ and $a_{i,0}=0$. A single mode maps the finite-energy core into itself. Equation (I.2) gives $B_i(u)=-A_i(u+1)$ there as a distribution. Thus the same-end commutator is supported on time differences in $2\mathbb Z$, since the opposite ends commute throughout the open flight interval. We will show
$$
 \boxed{[a_{i,n},a_{j,m}]=\pi\sigma n\,\delta_{ij}\delta_{n+m,0}\,I.}   \tag{I.4}
$$

For a fixed stationary vector and $n>0$ the difference $\|a_{i,-n}\psi\|^2-\|a_{i,n}\psi\|^2$ is $\sigma n\pi$ by (I.1) and the factor of four in the squared sum or difference. For large $n$ the second norm is zero. Consequently all individual mode norms on a fixed eigenvector are $O_\psi(\sqrt{1+|n|})$.

Between any two energy eigenvectors, only one integer $k=n+m$ can contribute to the commutator. If their energies do not differ by an integer multiple of $\pi$, there is no contribution. For a fixed $k$ the matrix elements of $[a_{i,n},a_{j,k-n}]$ as a sequence in $n$ are Fourier coefficients on the period-two circle of a distribution supported at zero. Indeed one can factor out the single overall time character and use the time difference as the circle coordinate. Such a distribution is a finite sum of derivatives of a delta function, so the sequence is polynomial in $n$. Cauchy–Schwarz using the two external eigenvectors bounds its growth by $O(1+|n|)$, hence the polynomial is affine.

If $k\ne0$, its values at $n=0,k$ both vanish by the equal-energy hypothesis. Hence it vanishes identically. For $k=0$ only a linear term remains. Antisymmetry of the commutator makes its coefficient symmetric in $i,j$. Equation (I.1) for every real polarization fixes the symmetric coefficient to $\pi\sigma\delta_{ij}$ in each stationary expectation. The hypothesis on every vector within an eigenspace allows polarization of the state as well. This proves (I.4), including off-diagonal matrix elements. In particular a nonabelian current algebra with nonzero zero modes would evade a key step.

The positive modes annihilate a ground vector. Moving them through products using (I.4) gives the Gaussian Wick contractions, first for finite mode sums and then for smooth smearings. The mode growth and rapid decrease of the tests ensure convergence of the vacuum contractions. The next domain argument also covers repeated applications on a finite-energy core. Creation modes acting on a fixed ground vector generate an ordinary bosonic Fock subspace. Its generating series for the multiplicities at energies $n\pi$ is
$$
 \prod_{n=1}^{\infty}(1-q^n)^{-d}.
$$
Indeed orthogonality and the positive factorial norms follow by commuting all annihilation modes through a product of creation modes. Thus for $d=2$ this subspace already supplies $2,5,10$ independent states at $\pi,2\pi,3\pi$ above a chosen ground state. Additional sectors can contribute more. No conclusion that the whole scaled Hilbert space is this Fock subspace is needed.

This argument concerns smooth test observables in the limiting system. A second variation at coincident times, integration over an unbounded Euclidean time, or differentiating the finite-length energy after a scaling limit each requires its own control. In particular a central term in (I.4) does not by itself determine the additive vacuum energy of the strip.

### Completing the finite-energy core

A stronger domain argument is available. Normalize $b_{i,n}=a_{i,n}/\sqrt{\pi\sigma n}$, $n>0$. On each finite eigenspace the $b^\dagger b$ are commuting positive Hermitian matrices, with only $n\pi\le E$ possibly active. Diagonalize them there. Lowering a joint eigenvector repeatedly in one mode must terminate by positivity of energy. The commutator and the norm identity then force its occupation number to be a nonnegative integer. Lowering in all occupied modes gives a vector killed by every annihilator. Raising it back reconstructs the original vector up to the factorial factors. Primitive vectors of different energies or orthogonal primitive vectors of the same energy generate orthogonal copies by commuting all annihilators through the creations. Consequently
$$
 {\cal H}\simeq{\cal F}_d\otimes{\cal P},\qquad
 H=H_{\rm osc}\otimes I+I\otimes H_{\cal P},\qquad
 H_{\rm osc}=\sum_{i,n>0}n\pi b_{i,n}^\dagger b_{i,n}.
$$
Here ${\cal P}$ is the space of primitives, possibly with nontrivial energies. This proves completeness of an oscillator **factor**. Multiple primitive sectors are possible. On energy at most $E$, the annihilation modes $a_{i,n}$ have norm at most $\sqrt{\sigma E}$ and the creation modes at most $\sqrt{\sigma(E+n\pi)}$. Thus every fixed finite product has polynomial norm bounds on finite-energy vectors, sufficient for repeated smooth smearing. This is stronger than using the one-mode growth estimate with a changing intermediate state.

### A single thermal inequality can replace matching every excited level

Retain the discrete scaled spectrum, Hermitian forces, no equal-energy blocks, the ground static slope for all polarizations, and the full opposite-end spacelike commutator. Suppose there is one normal stationary mixture with a positive weight $w_E$ **per vector** in energy $E$, strictly decreasing with energy, e.g. $w_E=e^{-\beta E}/Z$. Use the average over the $d$ transverse axes. Require the thermal force two-point sums to have polynomial spectral growth in the absolute transition frequency, including finite mass on compact intervals. In the Gibbs case define
$$
 dP_\beta=\frac{1}{d}\sum_{i,E'>E}
 \frac{w_E-w_{E'}}{x}
 \|\Pi_{E'}(A_i+B_i)\Pi_E\|_{\rm HS}^2\ \delta_x,\qquad x=E'-E,
$$
and analogously $dN_\beta$ with the difference. They are positive. The factor $(1-e^{-\beta x})/x\le\beta$ controls arbitrarily small spacings between highly excited levels. For other passive mixtures one can assume the corresponding temperedness and local finiteness directly.

The thermal cosine transform of $(P_\beta-N_\beta)/2$ is a constant $c_\beta$ on the open flight interval. Its derivative is the symmetrized thermal commutator, which vanishes by locality and the thermal summability just assumed. Here $\sigma$ is fixed from the ground-state response. **One scalar check**
$$
 Q_\beta=\int x^{-2}dP_\beta\ \le\ c_\beta/2<\infty
$$
is enough to force the frequency and parity support of every individual transition. Indeed the twice-integrated positivity proof at $u=1$ works on the thermal measures, including possible minus accumulation at zero. Near zero the minus integrand $\sin^2(xu/2)/x^2$ is bounded. At infinity use the averaging argument. Since each positive-frequency block enters with strictly positive prefactor, the Hilbert–Schmidt norms of the forbidden blocks must vanish. Only the aggregate transverse-axis average was needed. No assumption $c_\beta=\sigma$ is necessary for this step.

On each individual stationary vector the signed cosine transform is now defined with clearance $\pi$ from zero. Locality makes it constant in the open interval. Call that value $c_{\psi,l}$. It need not initially be assumed equal to $\sigma$. There is a direct way to obtain the signed weights even without separate stationary summability hypotheses. The thermal positivity plus the finite number of downward terms implies finite upward sum-channel inverse-cubed force weight in each fixed eigenstate (the weight difference at a nonzero transition is bounded below for fixed $E$). The same averaging argument then works for the difference channel. Polarization in a finite-dimensional energy block follows by linear combinations of its basis vectors and axes. Equation (I.1) holds with $c_{\psi,l}$, giving the same linear mode-norm growth. The polynomial commutator argument now gives
$$
 [a_{i,n},a_{j,m}]=n\,\delta_{n+m,0}\,C_{ij}
$$
where $C_{ij}=C_{ji}$ preserves every energy eigenspace. These are **central** on the finite-energy core. For any $a_{k,l}$ write $C_{ij}=[a_{i,n},a_{j,-n}]/n$ with $n>|l|$ and use Jacobi. Both commutators with $a_{k,l}$ vanish. The ground slope for all states in the ground eigenspace gives $C_{ij}=\pi\sigma\delta_{ij}$ there. Hence the same equality holds on the force-generated vacuum sector. This proves Gaussian vacuum force moments and the predicted vacuum-sector tower. Other primitive sectors might have different central matrices if the ground sector is not cyclic and the original stationary normalizations are dropped.

An alternative retaining energy-level induction uses just the trace of the inequality $Q-c_{\psi,l}/2\le0$ summed over an orthonormal basis and all transverse axes at **each level**, with finite upward moments. After the lower levels are treated all terms at that level are nonnegative, so the trace suffices. The Gibbs version needs a trace and thermal growth control. Its susceptibility here is the commutator susceptibility.

**Including equal-energy blocks in the Gibbs test.** There is another formulation if the actual isothermal susceptibility is known, including its diagonal contribution. Center the forces in the thermal state, taking a zero transverse mean in the symmetric case. Add to $P_\beta$ at zero the mass
$$
 \frac{\beta}{2d}\sum_{i,E} w_E
 \|\Pi_E(A_i+B_i)\Pi_E\|_{\rm HS}^2
$$
and similarly for $N_\beta$ with the difference. Their half difference is the connected isothermal cross contribution from equal energies. For a finite trace this follows by integrating the thermal spectral sum over the imaginary-time circle. The usual extension needs convergence or explicitly matched contact terms. Use the resulting cosine-transform constant including the zero atom for $c_\beta$. An upper bound on the inverse moment of the **full** sum now requires zero sum atom, which also follows from a total time derivative with a regular generator. In (I.3) the difference-channel atom at zero contributes its mass divided by four at $u=1$. Equality forces that atom to vanish too. Thus every centered equal-energy matrix element vanishes. This version cannot silently drop a zero atom when defining the inverse moment or use the commutator constant in place of the isothermal one.

### What translations and rotations would have to provide

For a fixed polarization let $\dot X=i[H,X]$ in scaled time. Suppose in energy blocks the moments $P_L,P_R,D$ satisfy
$$
 A=\dot P_L,\qquad B=\dot P_R,\qquad
 P_L+P_R=P=\dot D .
$$
An overall common sign can be fixed by calling the forces the reactions on the medium. These identities immediately kill equal-energy blocks. In a stationary vector the symmetrized static cosine transform is the distribution
$$
 -\tfrac i2\langle[P_L(u),B(0)]+[P_R(u),A(0)]\rangle .
$$
Indeed each term gives twice the real part of an energy-block pairing divided by the signed energy difference after symmetrization. Its derivative vanishes throughout the flight window. Thus the local rotation Ward value $\sigma$ at zero, evaluated as a smooth average inside that window if necessary, supplies the static condition. For the inertia the smoothed commutator satisfies
$$
 -i\int h_\epsilon(u)\langle[D(u),P(0)]\rangle du
 =2\sum_{E'\ne E}
 \frac{\|\Pi_{E'}(A+B)\psi\|^2}{(E'-E)^3}
 |\widehat g_\epsilon(E'-E)|^2 ,
 \qquad h_\epsilon=g_\epsilon*\check g_\epsilon .
$$
Here $g_\epsilon$ is a smooth approximate identity. A limsup bounded above by $\sigma$ yields the desired upper bound by Fatou on the upward terms and ordinary convergence on the finite downward part. For a thermal mixture the paired terms are positive and Fatou applies directly.

A sufficient physical realization would use the momentum and angular momentum of a local medium with static point anchors at $z=0,R$. Let $P=P_y^{\rm med}$, $P_R=J_{zy}^{\rm med}/R$, $P_L=P-P_R$, $D=R^{-1}\int y\,T_{00}^{\rm med}\,d^3x$. The identity for the time derivative of $D$ requires no energy exchange at a resting anchor. The torque and translation Ward identities supply the two force equations in scaled time. A rotation about the opposite endpoint has zero displacement at the measured endpoint but rotates its force vector. In the reaction convention $-i[P_L,B]$ has the expectation of the right longitudinal force, and $-i[P_R,A]$ that of minus the left longitudinal force. For instance, for localized scalar pins $U_L(0)+U_R(R)$, $[P_y,U]=i\partial_y U$, $[J_{zy},U]=i(z\partial_y-y\partial_z)U$. Differentiate the latter once in $y$ before evaluating at the other anchor. Likewise $-i[D,P]=H_{\rm med}/R$ from translation of the energy moment, up to controlled surface terms. At fixed scaled excitation energy the last expectation approaches $\sigma$ if the medium carries the full extensive energy. The longitudinal force value still requires derivative or local stress control.

These Ward conditions concern local, matched moments. Poincaré invariance of the vacuum alone does not give boost generators within a Hilbert space with fixed sources. In a gauge application, flux through regulating surfaces, field versus source momentum, ultraviolet contacts, endpoint dressings, and low-frequency leakage in the scaled limit have to be justified. Equal-time commutators of bare divergent generators cannot replace the stated distributional limits. These cautions also apply if rotation or boost acts on a family of sectors.

### A thermal prediction under the original assumptions

Under the original stationary hypotheses the center is the same on every sector. If the Gibbs trace exists at dimensionless inverse temperature $\beta$, the oscillator factor implies
$$
 Z(\beta)=Z_{\cal P}(\beta)\prod_{n\ge1}(1-e^{-\beta n\pi})^{-d}.
$$
The primitive trace cancels from every normalized force reading. At $0<s<\beta$ in Euclidean scaled time,
$$
 \langle A_i(s)A_j(0)\rangle_\beta
 =\delta_{ij}\pi\sigma\sum_{n\ge1} n
 \frac{\cosh[n\pi(\beta/2-s)]}{\sinh(n\pi\beta/2)} .
$$
The mixed $A_i,B_j$ reading has the additional factor $(-1)^{n+1}$ in each term. Equivalently these are periodizations of the zero-temperature squared hyperbolic cosecant and secant profiles. All connected higher force cumulants vanish at separated times in this thermal trace. A physical measurement would keep Euclidean time extent $\beta R$ and must justify trace convergence from finite $R$. The discrete scaled spectrum by itself does not imply trace-class growth.

## II. A bound on the force from spatial reflection

**Result.** With spatial reflection positivity and a single bound on a measured pair susceptibility, the transverse law of [flight-time, Eq. (8) and Appendix C](https://github.com/arivero/qcdstring/blob/215ec47a3fe851d3fd15e77910f1b9ddf46c5a5b/outputs/2025-where-the-flux-lives/flight-time.md) gives
$$
 \boxed{\liminf_{R\to\infty}R^2[V'(R)-\sigma]\ \ge\ \frac{d\pi}{24}.}
$$
Here $d$ counts equivalent transverse directions, hence $d=2$ in four dimensions. The added bound can be stated on just one projection of a connected four-point function. Gaussian factorization of the force operators is unnecessary. The conclusion is a lower bound. Hidden degrees of freedom can add to the coefficient.

### Use the transfer matrix in the separation direction

At fixed large Euclidean duration $T$, orient the rectangle along time and $z$. Its width is $R$. Give its two long sides independent small displacements $y_L,y_R$ in the same transverse axes, tapered away from the connectors. Assume spatial reflection positivity for this family and the corresponding transfer representation
$$
 Z_T(R;y_L,y_R)=\langle v_T[y_L],e^{-R H_T}v_T[y_R]\rangle .
$$
Here $H_T$ transfers in $z$ with endpoints separated by $T$. At fixed $T$ it and the boundary vectors are independent of $R$. A local perimeter factor on the two short connectors only shifts $H_T$ by a constant. Each long-side renormalization is absorbed in its vector. This is a second use of positivity, distinct from spectral positivity in the static-pair time direction. The two orientations of the Wilson contour are related by reflection and conjugation. Assume the continuum limit of differentiated loops, or first work with smeared differences and pass to the limits below.

Put $Z=Z_T(R;0,0)$ and $\psi=e^{-R H_T/2}v_T[0]/\sqrt Z$. Let $B_\tau$ be $e^{-R H_T/2}/\sqrt Z$ applied to the vector
$$
 \sum_{i=1}^d\int dt\,
 \frac{\delta^2v_T}{\delta y^i(t)\delta y^i(t+\tau)}[0],
 \qquad \tau>0 ,
$$
then projected orthogonal to $\psi$. Use the stationary interior of the contour and keep $\tau$ fixed in the $R$ derivative. Before projection, the overlap with $\psi$ is the integrated same-end force correlation since each transverse one-point function vanishes. Denote the per-polarization stationary readings by $A_R(t)=G_{LL}(t)$ and $B_R(t)=G_{LR}(t)$. Assume end exchange with conjugation, transverse rotations and reflection, and a real even cross reading. Let $X=(H_T-\langle H_T\rangle)\psi$.

Take the ground-state and infinite-duration limit at each fixed $R,\tau$, with end effects subextensive. The Gram matrix per time obeys
$$
 \frac1T\begin{pmatrix}\|X\|^2&\operatorname{Re}\langle X,B_\tau\rangle\\
 \operatorname{Re}\langle X,B_\tau\rangle&\|B_\tau\|^2\end{pmatrix}
 \longrightarrow
 \begin{pmatrix}
 -V''(R)&-d\,\partial_R A_R(\tau)\\
 -d\,\partial_R A_R(\tau)&Q_R(\tau)
 \end{pmatrix}\succeq0 .
$$
Indeed $\partial_R^2\log Z$ is the variance of $H_T$. Differentiating the normalized unprojected overlap inserts $-(H_T-\langle H_T\rangle)$ once. It suffices to integrate these identities over $R$ at finite $T$ and take limits of endpoint data and the integrated pair norm. One need not differentiate a limiting transverse asymptotic formula. In physical coordinates both longitudinal displacements point along $+z$, and the mixed Hessian of $-V(R+y_R-y_L)$ is $V''(R)\le0$. The reflected longitudinal variation reverses the normal, giving the positive entry $-V''$.

The measurable variance is
$$
 Q_R(\tau)=\int_{\mathbb R}du\,\sum_{i,j}
 \left\langle\big[F_L^i(0)F_L^i(\tau)\big]
              \big[F_R^j(u)F_R^j(u+\tau)\big]\right\rangle_{\rm pair,c} .
$$
The subscript subtracts the product of the two bracketed means. Use the same Wilson background and physical force normalization. Within a bracket the times are distinct. Opposite brackets are on different lines. There are no coincident force insertions. Define $Q_R$ by the large-$T$ integrated covariance if an infinite integral needs a specified averaging prescription.

### The one additional bound

For every fixed $b>1$ take $\tau=\epsilon R$ **constant** while varying the actual width $r\in[R,bR]$. Assume
$$
 \limsup_{\epsilon\downarrow0}\limsup_{R\to\infty}
 R^2\int_R^{bR} Q_r(\epsilon R)\,dr
 \le \frac{d\pi\sigma^2}{6}(1-b^{-2}).                          \tag{1}
$$
This has a physical interpretation. By the definition of the fourth cumulant,
$$
 Q_r(\tau)=d\int_{\mathbb R}\left[B_r(u)^2+B_r(u+\tau)B_r(u-\tau)\right]du
     +\mathcal C_r(\tau).
$$
Here $\mathcal C_r$ integrates and sums the fully connected mixed four-force function in exactly this geometry. The two cross contractions are an algebraic decomposition regardless of interactions. Flight-time gives
$$
 r^2 B_r(sr)\to \frac{\pi\sigma}{4}\operatorname{sech}^2(\pi s/2).
$$
The convergence also holds in $L^2(ds)$ by Plancherel, using the exponential scaled imaginary-frequency envelope of Appendix C. Since $\int_{\mathbb R}\operatorname{sech}^4(\pi s/2)ds=8/(3\pi)$, the cross contractions give exactly the right side of (1). Thus (1) follows if the same double upper limit for the integrated $\mathcal C$ is nonpositive. This is a one-sided restriction on one low-frequency projection of the nonlinear response. It can hold when the four-point function is nonzero. Reflection positivity by itself gives the opposite type of information, namely $Q\ge0$. There is no derivation here of (1) from the transverse two-point law.

For a more permissive test, multiply the right side of (1) by a measured finite factor $\Lambda>0$. The resulting coefficient below is divided by $\Lambda$. The direct $Q$ formulation requires no assertion about the tail of the cumulant separately.

### The finite-width inequality and the force coefficient

The integrated Gram matrix is positive. Take its Schur complement, with $\tau=\epsilon R$ fixed throughout the width integration,
$$
 \boxed{\ [V'(R)-V'(bR)]\int_R^{bR} Q_r(\tau)dr
 \ \ge\ d^2\,[A_{bR}(\tau)-A_R(\tau)]^2.\ }                   \tag{2}
$$
This is itself a finite-distance test. For a transfer construction at finite $T$, use $T^{-1}\partial_R\log Z_T$ at the two widths with its sign reversed in place of $V'$. Its convergence at differentiability points follows by convexity of $T^{-1}\log Z_T$ and the convergence to $-V$. It is enough to take an upper limit of the integrated finite-$T$ norm in (1).

The diagonal part of flight-time Eq. (8) gives, for fixed $\epsilon>0$,
$$
 \lim_{R\to\infty}R^2[A_{bR}(\epsilon R)-A_R(\epsilon R)]
 =\frac{\pi\sigma}{4}\left[
 b^{-2}\operatorname{csch}^2\frac{\pi\epsilon}{2b}
       -\operatorname{csch}^2\frac{\pi\epsilon}{2}\right]
 \underset{\epsilon\downarrow0}{\longrightarrow}
 \frac{\pi\sigma}{12}(1-b^{-2}).
$$
The $1/\epsilon^2$ terms cancel because both readings used the same physical lag. Substitution in (2) yields
$$
 \liminf_{R\to\infty} R^2[V'(R)-V'(bR)]\ge
                   \frac{d\pi}{24\Lambda}(1-b^{-2}).
$$
Since $V'$ is nonincreasing to $\sigma$, take $b\to\infty$ to obtain the force bound. In fact (1) at a single $b>1$ suffices for that bound by telescoping over $R,bR,b^2R,\ldots$. The result controls $-V''$ averaged over proportional intervals. If $-V''$ is eventually nonincreasing, the lower average on $[R,bR]$ bounds $-V''(R)$ from below. Sending $b\downarrow1$ gives $\liminf R^3[-V''(R)]\ge d\pi/(12\Lambda)$. The same follows when the scaled curvature has a limit. The pointwise claim needs this extra regularity. At $d=2$, $\Lambda=1$, the force correction is at least $\pi/(12R^2)$ in the liminf sense.

### If a local current limit is known, what tail control remains?

Suppose an independent argument, for example a limiting current algebra in the static sector, gives the two cross contractions for the pair covariance on bounded scaled time intervals. This must include convergence as a distribution when the opposite insertions have equal Euclidean times. They remain separated in space. One may average the lag over a smooth probability density of $\tau/R$ supported in $[\epsilon,2\epsilon]$, applying it to the pair vector before forming the norm. This preserves the limiting coefficient. It avoids requiring sharp-time convergence of the same-end products. The corresponding norm then involves two independently averaged lags.

The only tail needed in addition to this local assertion is an upper bound on the **signed** omitted integral in the same normalization as (1). Writing $q_r(u;\tau)$ for the integrand of $Q_r$, it suffices that
$$
 \limsup_{\epsilon\downarrow0}\limsup_{U\to\infty}
 \limsup_{R\to\infty}
 R^2\int_R^{bR} dr\int_{|u|>UR} q_r(u;\epsilon R)du\ \le0 .
$$
No uniform short-time operator product expansion as $\epsilon\downarrow0$ is needed in this order of limits. A low-energy temporal spectral test can replace this tail condition. For $u>\tau$, let $d\alpha_{i,r,\tau}$ be the connected positive spectral measure of the pair state obtained by acting twice with the force on end $i$, summed over polarizations, with Euclidean evolution by $\tau$ between the insertions and ground component removed. Thus its same-end pair correlation is the integral of $e^{-(u-\tau)E}d\alpha_i$ for nonoverlapping pairs. Reflection in physical time reverses the order within each pair as required. The opposite-end measure is a cross entry of this positive matrix. Therefore
$$
 \left|\int_{|u|>UR}q_r(u;\epsilon R)du\right|
 \le 2\int e^{-(U-\epsilon)RE}
          \frac{d\bar\alpha_{r,\epsilon R}(E)}{E},
 \qquad \bar\alpha=(\alpha_L+\alpha_R)/2 .
$$
For each fixed $\epsilon$ an adequate condition is uniform integrability at $x=0$ of $x^{-1}$ for the positive measures $R^3\int_R^{bR}dr\,d\bar\alpha_{r,\epsilon R}$ pushed to $x=RE$, together with a uniformly bounded positive-time Laplace integral at some $U_0>0$. Split at $x=\delta$ and take $U\to\infty$ on the complement. This isolates possible leakage to energies $o(1/R)$ in a **pair** channel, which need not be visible in a single-force spectrum. A uniform lower edge at positive scaled energy plus the same Laplace bound suffices but is stronger than necessary.

### Avoiding an independent high-energy assumption for the diagonal reading

One can use the Euclidean compact-pulse version of the flight theorem, which already gives its diagonal estimate (E). Alternatively choose the single real-time pulse in that theorem so that its transform has a controlled lower envelope. For example take the distribution of a sum of independent variables with densities proportional to $e^{-t/a_j}$ on $[0,a_j]$, $a_j=a2^{-j}$ for $j\ge1$, and translate to centre the support. Its density $g$ is compactly supported, nonnegative, smooth and of unit integral. Indeed, any finite number of factors gives the corresponding inverse-power Fourier decay and all other factors have modulus at most one. Furthermore
$$
 |\widehat g(E)|^2\ge\prod_{j\ge1}(1+a_j^2 E^2)^{-1}
                  \ge e^{-2a|E|}
$$
by the explicit transform and $\log(1+y^2)\le2y$ for $y\ge0$. At fixed $t/r>0$ the Euclidean exponential dominates this inverse multiplier with room to spare. The weighted tightness estimate of flight-time §4 then proves the same-end formula for ordinary separated readings. This option presupposes the inertia bound for this chosen pulse, not just for an unrelated pulse with spectral zeros.

### Equality and the missing longitudinal sector

For $\Lambda=1$, the exact square $Y_r(\tau)=\lim T^{-1}\|X+B_\tau/(2\sigma)\|^2\ge0$ gives
$$
 -V''(r)=\frac d\sigma\partial_r A_r(\tau)
          -\frac{Q_r(\tau)}{4\sigma^2}+Y_r(\tau).
$$
All terms may instead be integrated as in (2). If the pair norm has its two-contraction limit and the scaled integrated square vanishes, the force coefficient equals $d\pi/24$. A longitudinal stress component orthogonal to these transverse pairs can increase the curvature. For example, an extra decoupled massless Dirichlet scalar with fixed zero boundary values contributes $-\pi/(24R)$ to the static energy and no leading linear response to the transverse end displacements. The quadratic strip result is recovered when only the $d$ translation fields contribute and the longitudinal traction is exhausted by the transverse force square. The [earlier area calculation, §2](https://github.com/arivero/qcdstring/blob/215ec47a3fe851d3fd15e77910f1b9ddf46c5a5b/outputs/2025-where-the-flux-lives/quantum-displacement.md#2-a-fluctuation-calculation-on-the-strip) obtains the derivative of the Lüscher term assuming that sheet dynamics. Here the measurable four-force condition and the possible extra stress contribution are separate.

### An interval of lags bounded away from zero

Let $B(s)=\pi\sigma\operatorname{sech}^2(\pi s/2)/4$ and
$$
 L(s)=\int_{\mathbb R} B(u)B(u+s)du=
 \frac{\pi\sigma^2}{2}(a\coth a-1)\operatorname{csch}^2 a,
 \quad a=\pi s/2,\quad L(0)=\frac{\pi\sigma^2}{6}.
$$
Substitution of $y=\tanh(\pi u/2)$ and integration of the resulting rational function give this identity.

A lag interval bounded away from zero can suffice, with a larger set of pair measurements. Take any fixed nonempty open $J\subset(0,\infty)$ and one width ratio $b>1$. Suppose the scaled integrated pair Gram has the Gaussian upper bound in quadratic-form order for each fixed finite combination of lags $sR,\ s\in J$, with no uniform bound required over the coefficients. Specifically put
$$
 {\cal Q}_b(s,t)=d\int_1^b v^{-3}\{L((s-t)/v)+L((s+t)/v)\}\,dv,
$$
and assume the limsup of the scaled integrated squared norm for coefficients $c_i$ is at most $\sum c_i c_j{\cal Q}_b(s_i,s_j)$. This holds in particular given convergence of the full two-lag Gaussian pair Gram including its integrated tails. The diagonal-force difference in the corresponding Schur numerator is
$$
 D_b(s)=d\,\frac{\pi\sigma}{4}\left[b^{-2}\operatorname{csch}^2(\pi s/(2b))
                          -\operatorname{csch}^2(\pi s/2)\right]
       =\frac{\mathcal Q_b(s,0)}{2\sigma}.
$$
The equality follows by differentiating $v^{-2}(\pi\sigma/4)\operatorname{csch}^2(\pi s/(2v))$ and using the expression for $L$. This only differentiates a known ordinary function. Consequently for every finite combination with positive denominator,
$$
 \liminf R^2[V'(R)-V'(bR)]\ge
 \frac{|\sum_i c_i{\cal Q}_b(s_i,0)|^2}{4\sigma^2\sum_{ij}c_i c_j{\cal Q}_b(s_i,s_j)} .
$$

The supremum on the right equals $d\pi(1-b^{-2})/24$ even though zero lag is excluded. Indeed the transform of $B$ is $\widehat B(x)=\sigma x/\sinh x$. Therefore ${\cal Q}_b$ is the Gram of $\cos(sx)$ with positive measure
$$
 d\nu_b(x)=2d\int_1^b v^{-2}|\widehat B(vx)|^2dv\,\frac{dx}{2\pi}.
$$
The measure has an exponential moment. If a vector in $L^2(\nu_b)$ is orthogonal to all cosines with $s\in J$, its integrated cosine transform vanishes on $J$. By Cauchy–Schwarz that transform is analytic in a strip about the real line, so it vanishes also at zero. Thus 1 belongs to the closed span. The variational supremum is ${\cal Q}_b(0,0)/(4\sigma^2)$, as claimed. Smooth compact lag smearings in $J$ work by norm continuity. A countable set with an interior accumulation point also suffices. This eliminates the need for any measurements at very short scaled lags at the cost of controlling a matrix instead of a single norm. The approximation can be ill-conditioned. It gives no finite precision guarantee.

## III. A finite time circle controls the pair response

**Result.** Use two reflected Polyakov lines on a Euclidean time circle of circumference $T=\beta R$. First scale the separation and the circle together. Only after taking that limit send $\beta$ to infinity. With the trace and local force convergence specified below, spatial reflection positivity gives, for each fixed $b>1$,
$$
 \boxed{\liminf_{R\to\infty}R^2[V'(R)-V'(bR)]
         \ge \frac{d\pi}{24}(1-b^{-2}).}                         \tag{A1}
$$
In particular $\liminf R^2(V'(R)-\sigma)\ge d\pi/24$ if $V'\to\sigma$. Here $d$ counts the transverse polarizations. No inverse-energy bound on the pair spectrum near zero is used. The price is control of the finite-aspect ensemble and its passage to the scaled current system. This is stronger than convergence in the static ground state alone.

### Geometry and trace comparison

Let $U_T(r)=-T^{-1}\log Z_T(r)$ for a pair of conjugate static lines separated by $r$. The two forces on opposite lines use the same physical transverse axes. Hold $T$, the physical time lag, the regulator prescription and all box sizes fixed when varying $r$. Assume the spatial transfer representation for reflected deformations of these lines. For the undeformed pair $U_T$ is concave in $r$. In infinite extent this follows from $Z_T=\langle v,e^{-rH_T}v\rangle$ up to an $r$-independent factor. In periodic extent $L_z$, the spectral weights take the form $e^{-(L_z-r)E_i-r E_j}|v_{ij}|^2$. The same Gram argument holds with transfer generator $E_j-E_i$. Keep finite-volume or wrap effects under control in relating that system to the desired static potential.

It suffices for $R\le r\le bR$, all sufficiently large $\beta$, to have
$$
 U_{\beta R}(r)=V(r)+c_{R,\beta}-
                   \frac{L_{R,\beta}(r)}{\beta R},\qquad
 \limsup_{R\to\infty}\operatorname{osc}_{[R,bR]} L_{R,\beta}\le M_b(\beta),
 \qquad M_b(\beta)=o(\beta).                                    \tag{A2}
$$
The oscillation is the supremum minus the infimum. Only four values of $r$ will enter this comparison. The additive normalization $c_{R,\beta}$ must be common to those values. An $r$-dependent operator overlap of an arbitrary open Wilson rectangle cannot be dropped this way.

For example, after putting the system in a common finite spatial volume, let $H_r^{\rm ex}$ be its static-pair Hamiltonian with lowest energy subtracted. Suppose $\operatorname{Tr}e^{-a_0rH_r^{\rm ex}}\le C_b$ uniformly in the comparison range for one fixed $a_0>0$. For $\beta\ge b a_0$ monotonicity gives $1\le\operatorname{Tr}e^{-\beta R H_r^{\rm ex}}\le C_b$. This proves (A2) with $M_b=\log C_b$ if the static energies match $V(r)$ up to a common constant and $o(1/R)$ errors at the comparison widths. Ground degeneracies are included in the bound. The vacuum partition factor cancels in differences. An infinite-volume excited-state trace can diverge from spectator vacuum excitations. In that case impose the oscillation condition on the **relative** free energies, or specify the common box limit and verify the estimates there. A one-aspect upper bound on a ratio of two traces alone does not imply the needed two-sided comparison by monotonicity.

### A finite-temperature Gram inequality

Let $A_{r,T}(\tau)$ be the one-end Euclidean two-force reading per transverse direction. Let $q_{r,T}(u;\tau)$ be the connected covariance between the two brackets
$$
 \sum_i F_L^i(0)F_L^i(\tau),\qquad
 \sum_j F_R^j(u)F_R^j(u+\tau)
$$
in the normalized Polyakov-line background, ordered around the time circle. Subtract the product of the bracket means. Set $Q_{r,T}(\tau)=\int_0^T q_{r,T}(u;\tau)du$. The lag satisfies $0<\tau<T/2$. Coinciding times on opposite lines are separated in space.

In the spatial transfer inner product use the normalized vector $e^{-rH_T/2}v/\sqrt{Z_T}$, absorbing common normalization constants in $Z_T$. Take the centered generator acting on it as the first variation. For the second, replace $v$ by its summed second shape variation at $t,t+\tau$, integrated over $0\le t<T$, and remove the projection onto the normalized vector. The Gram matrix divided by $T$ is
$$
 \begin{pmatrix}
 -U_T''(r)&-d\partial_r A_{r,T}(\tau)\\
 -d\partial_r A_{r,T}(\tau)&Q_{r,T}(\tau)
 \end{pmatrix}\succeq0.
$$
The entries follow respectively from the transfer variance, differentiation of the normalized one-end pair mean with $\tau$ fixed, and time translation on the circle. Equivalently use smeared shape variations throughout. The reflected longitudinal variation reverses the normal. Therefore the positive entry is $-U_T''$.

Choose $0<\eta<(b-1)/2$, $a=1+\eta$ and $c=b-\eta$. Fix $T=\beta R$ and $\tau=\epsilon R$ over $r\in[aR,cR]$. Integrate the matrix and use positivity. With $\Delta A=A_{cR,T}(\tau)-A_{aR,T}(\tau)$,
$$
 [U_T'(aR)-U_T'(cR)]\int_{aR}^{cR}Q_{r,T}(\tau)dr
 \ge d^2(\Delta A)^2.                                           \tag{A3}
$$
No derivative of a scaled asymptotic formula enters.

### Which measurements must converge at fixed aspect ratio?

Write $s=r/R$, $l=T/r=\beta/s$, $v=t/r$ and $w=\tau/r=\epsilon/s$. At each fixed $\beta,\epsilon$ suppose the two diagonal readings have their thermal limits and that the time-integrated pair norm has its thermal upper limit. In formulas,
$$
 \begin{aligned}
 r^2 A_{r,T}(\epsilon R)&\to A_l(w)\quad(s=a,c),\\
 \limsup_{R\to\infty}R^2\int_{aR}^{cR} Q_{r,T}(\epsilon R)dr
 &\le d\int_a^c\frac{ds}{s^3}\int_0^l
    [B_l(v)^2+B_l(v+w)B_l(v-w)]\,dv .
 \end{aligned}\tag{A4}
$$
With $A_\infty(v)=\pi\sigma\operatorname{csch}^2(\pi v/2)/4$ and $B_\infty(v)=\pi\sigma\operatorname{sech}^2(\pi v/2)/4$ the predicted functions are the image sums
$$
 A_l(w)=\sum_{k\in\mathbb Z} A_\infty(w+kl),\qquad
 B_l(v)=\sum_{k\in\mathbb Z} B_\infty(v+kl).
$$
The diagonal formula is used away from multiples of $l$.

Here are sufficient inputs for (A4). Suppose the scaled force system in the static channel obeys
$$
 [a_{i,n},a_{j,m}]=\pi\sigma n\delta_{ij}\delta_{n+m,0},\qquad
 [H,a_{i,n}]=-n\pi a_{i,n},\qquad a_{i,0}=0 ,
$$
with $rF_L^i$ represented by the sum of these modes and $rF_R^i$ by the sum weighted with $(-1)^{n+1}$. Suppose the fixed-aspect thermal force products converge to the normalized trace at inverse temperature $l$ in this system. A finite Gibbs trace and trace cyclicity for the ladder products, or the corresponding regular thermal KMS identities, suffice on the limiting side. Moving a positive mode through a product under the trace produces its commutators divided by $1-e^{-n\pi l}$. Moving a negative mode gives the reversed occupation factor. Iteration proves the pair contractions even if the state space has spectator multiplicities. In particular at $0<v<l$ the per-axis same-end reading is
$$
 \pi\sigma\sum_{n\ge1}n\frac{e^{-n\pi v}+e^{-n\pi(l-v)}}{1-e^{-n\pi l}} .
$$
The cross reading has the additional factor $(-1)^{n+1}$. Geometric summation gives the two image formulas. For the connected pair the same-end contraction product cancels and the two cross pairings give (A4). Continuation of the cross reading to $v=0$ uses the finite image formula, with no equal-time contact between spatially separated lines.

It is enough to have convergence as smeared Euclidean distributions on the compact thermal circle including opposite-line equal times, uniformly on the required aspect interval or after the indicated $s$ integration. For example, replace each pair by an average over $\tau/R\in[\epsilon,2\epsilon]$ with a smooth probability density. Keep that weight fixed across the width comparison. Integrate both lags independently on the norm side. For lags $w_1,w_2$ the two products become $B_l(v)B_l(v+w_2-w_1)$ and $B_l(v+w_2)B_l(v-w_1)$. Their small-lag limits are unchanged. The two insertions on each side never coincide. Constant time averaging over the circle is a smooth test. A different sufficient domination criterion for sharp lags is pointwise thermal convergence away from the finite set of crossings and a uniform bound on $r^4 q_{r,T}(0;\tau)$ at each fixed $\beta,\epsilon$ and $s\in[a,c]$. In fact, spatial reflection positivity and time translation give $|q_{r,T}(u;\tau)|\le q_{r,T}(0;\tau)$ by Cauchy–Schwarz on the centered boundary vectors. No such bound uniform in $\beta$ is needed.

An upper bound on the uninserted excited trace is insufficient for unbounded insertions. One needs convergence of the normalized, inserted traces on the indicated tests, or uniform truncation errors for the trace with these products. This distinction also applies to an argument based on convergence of individual energy levels.

### Convexity chords and the order of limits

For concave $U_T$, upper bound $U_T'(aR)$ by the backward chord through $R,aR$, and lower bound $U_T'(cR)$ by the forward chord through $cR,bR$. Pass to the corresponding chords of $V$ by (A2). By concavity of $V$, these latter chords are respectively at most $V'_+(R)$ and at least $V'_-(bR)$. Thus
$$
 U_T'(aR)-U_T'(cR)
 \le V'_+(R)-V'_-(bR)
      +\frac{2\operatorname{osc}L_{R,\beta}}{\eta\beta R^2}.
                                                                    \tag{A5}
$$
This avoids estimates on derivatives of excited-state traces. One-sided derivatives also suffice at the inner widths using the integrated positive curvature measure. In (A5) a common energy subtraction cancels.

First take $R\to\infty$ at fixed $b,\eta,\epsilon,\beta$ in (A3)–(A5). The scaled lower bound on $R^2[V'_+(R)-V'_-(bR)]$ is the squared limiting $dR^2\Delta A$ divided by the right side of (A4), less $2M_b(\beta)/(\eta\beta)$. Next take $\beta\to\infty$. The chord error disappears at fixed $\eta$. Uniformly for $s\in[a,c]$, $l\ge\beta/c$. At fixed $\epsilon$ the nonzero images in $A_l(w)$ are exponentially small. In the symmetric period $[-l/2,l/2]$ the noncentral terms of $B_l(v\pm w)$ are $O_\epsilon(e^{-\pi l/2})$. Products therefore have an integrated error $O_\epsilon((1+l)e^{-\pi l/2})$ after extending the central integral to the real line. These estimates take place **only in the limiting oscillator system**.

Now send $\epsilon\downarrow0$. The numerator before squaring tends to
$$
 d\lim_{\epsilon\downarrow0}\left[
 c^{-2}A_\infty(\epsilon/c)-a^{-2}A_\infty(\epsilon/a)
 \right]=\frac{d\pi\sigma}{12}(a^{-2}-c^{-2}).
$$
The singular term $\sigma/(\pi\epsilon^2)$ cancels because the lag was held fixed. The denominator tends to
$$
 2d\int_a^c\frac{ds}{s^3}\int_{\mathbb R} B_\infty(v)^2dv
 =\frac{d\pi\sigma^2}{6}(a^{-2}-c^{-2}).
$$
The ratio is $d\pi(a^{-2}-c^{-2})/24$. Finally take $\eta\downarrow0$, which proves (A1). Sending $b\to\infty$ gives the asserted force bound. A fixed $b>1$ also suffices by telescoping. If $-V''$ is eventually nonincreasing or $R^3[-V''(R)]$ has a limit, the averaged inequality implies $\liminf R^3[-V''(R)]\ge d\pi/12$. No pointwise curvature bound follows from this argument without further regularity.

The limit order is essential. The compact-time proof does not interchange a zero-temperature pair susceptibility with its scaled limit. It needs no uniform bound on the pair tail when the aspect grows. Low splittings invisible to a single-force spectrum can still affect the normalized trace at fixed aspect. They must be included in the limiting force algebra or shown to decouple. A theorem restricted to the zero-temperature vacuum of that algebra would leave this step open.

### A concrete sufficient criterion for the inserted traces

The following stronger hypotheses explain how (A4) can be checked without assuming convergence of every thermal four-point reading as a separate input. In the common box let $h_r=rH_r^{\rm ex}$ and $J_r=rF$. Suppose the low-energy spectra and matrix elements of the finitely many $J_r$ converge on every fixed spectral cutoff away from limiting eigenvalues, with multiplicities and degeneracies retained, to the scaled current system above. Require these limits along the comparison widths, or along every convergent subsequence of their aspect ratios with the same current correlations. Suppose
$$
 \operatorname{Tr}e^{-a_0 h_r}\le C,\qquad
 \|e^{-u h_r}J_r e^{-u h_r}\|\le C_1 u^{-p},\qquad 0<u\le1,
                                                                    \tag{A6}
$$
uniformly at large $r$ in the range considered, for each end and polarization. The second estimate is an operator energy bound, stronger than the ground-state two-point estimate. It is sufficient to have $\|(1+h_r)^{-p/2}J_r(1+h_r)^{-p/2}\|$ uniformly bounded. These hypotheses concern the continuum insertions. Assume microcausality across the two ends on time differences of absolute value below a fixed $\delta>0$ in units of $r$, as a distribution on energy-damped matrix elements.

For an ordered thermal trace of $m\le4$ forces, with positive cyclic Euclidean time gaps $s_i$ summing to $l$, choose $l>4(a_0+1)$. The largest gap can supply a whole trace factor $e^{-a_0 h_r}$. Put $u=\min(1,\min_i s_i)/4$. Supply damping $e^{-u h_r}$ to both sides of each insertion from the neighboring gaps. Every gap still contains $e^{-u h_r}$ to spare. The trace is bounded in absolute value by $C(C_1 u^{-p})^m$. Projecting each gap to scaled energies at most $L$ costs at most $m e^{-uL}$ times that bound, by telescoping the projections. Real-time translates within the thermal product only add commuting unitaries between these factors. The same argument applies to the uninserted denominator, bounded below by one. Thus finite-energy convergence implies convergence of the normalized trace at every strictly ordered Euclidean configuration, with uniform control on compact subregions. This step uses a single aspect $a_0$ even for very short positive gaps.

For clarity, the crossing of two times on opposite lines can also be handled under the stated distributional locality. It suffices to bound the equal-time pair norm $r^4 q_{r,T}(0;\tau)$ as above. Work in scaled times. Around each of the two opposite-line coincidences at $0,w$, allow the right insertion its own complex offset $z_i$ from the left one. Choose a common disk radius $d_0$ smaller than $\delta/2$, $w/8$, $(l-w)/8$ and $1/8$, uniformly for the fixed aspect range and lag. For $\operatorname{Re}z_i\ne0$ these are the analytically ordered thermal products. The preceding trace estimate bounds them by a fixed power of the inverse minimum of $|\operatorname{Re}z_i|$ and one. For each variable separately, with the other time strictly ordered, the boundary values on the imaginary diameter coincide as distributions. The two orderings differ only by a commutator of the opposite forces at real-time separation $\operatorname{Im}z_i$. The remaining gaps admit thermal damping. The one-variable gluing theorem for holomorphic functions with matching distributional boundary values therefore extends through this diameter. Equivalently the distributional continuation satisfies the Cauchy–Riemann equation since the boundary jump vanishes.

To see uniform bounds, multiply by $\prod_{i=1}^2(1+z_i^2/d_0^2)^k$ with integer $k>4p$. On $|z_i|=d_0$ each corresponding factor before taking powers has modulus $2|\operatorname{Re}z_i|/d_0$. Apply the disk maximum principle first in $z_1$, using the bound $C'|\operatorname{Re}z_1|^{-4p}|\operatorname{Re}z_2|^{-4p}$, and then in $z_2$. For the second extension one may first take nonzero real part of $z_1$ and then pass to $z_1=0$ by local uniform boundedness and uniqueness. This gives a uniform bound near both crossings. There is no same-line coincidence since the lag remains fixed and positive in scaled units. The physical separated Euclidean insertions must agree there with the analytic continuation. Using spatial reflection positivity to bound all relative shifts by this equal-time norm now gives dominated convergence in (A4). Only finitely many crossing times per period were excluded by strict ordering. The bounds may diverge as $\epsilon\downarrow0$, which occurs only after the fixed-aspect limit.

In fact, a unique limit for the full static Hamiltonian is unnecessary. The first bound in (A6) gives at most $Ce^{a_0 L}$ levels up to $L$. The second bounds every force matrix element between such levels by $C_1 e^{2L}$, by taking $u=1$. Order the energies, take subsequences in $[0,\infty]$ and then extract convergent matrix elements on the finite-energy labels. This gives discrete finite-multiplicity subsequential systems. If every such system satisfies the stated current algebra and has no zero-frequency transverse block, its normalized oscillator correlations are identical, including in the presence of spectator degeneracies. The trace argument then gives the same limits along the entire sequence. The algebra and the zero-block condition on any newly degenerate cluster still require independent justification.

This sufficient route replaces the pair inverse-moment hypothesis by energy-damped operator control and a condition on every finite-energy scaling limit. Neither follows merely from the vacuum gap or from a bound on the number of open-string states.

## IV. From open vibration counts to a bound on winding energy

**Result.** With a common positive cylinder amplitude, a lower count in the scaled open spectrum, one bounded open excitation sum at a fixed aspect ratio, and a one-sided control on the static-energy increment, one obtains
$$
 \boxed{\displaystyle \liminf_{T\to\infty}
 T\bigl(\sigma T-E_c(T)\bigr)\ \ge\ \frac{d\pi}{6}.}
$$
The transfer energy may be the lower edge seen by the loop, which gives a stronger statement than the absolute lower edge of the winding sector. Equality, a full cylinder character, and the coefficient of the open ground energy are separate questions. The proof uses the same cylinder in two transfer directions. It does not impose a subleading open–closed spectral matching formula or a boundary conformal theory.

### 1. The transfer and count assumptions

Use a pair of conjugate Polyakov loops of length $T$, separated by $R$. In compatible energy and line normalizations let $Z(R,T)>0$ satisfy
$$
 Z(R,T)=C(T)e^{-T V(R)}A(R,T),\qquad
 A(R,T)=\operatorname{Tr}_{\rm open}\exp[-T(H_R-V(R))].
 \tag{1}
$$
Here the absolute static ground is $V(R)$, energies are relative to the bulk vacuum, and unimportant common factors independent of $R$ are in $C(T)$. The excitation sum is a positive trace, counting multiplicities with unit weight. It is not a single boundary-state overlap. If the physical correlator is instead a ratio of thermal traces, see §5 below. Static self-energy changes by a constant shift of $V$ cancel in the forward argument.

For the other transfer direction assume a positive Laplace representation
$$
 Z(R,T)=\int_{[E_c(T),\infty)}e^{-R E}\,d\lambda_T(E).
 \tag{2}
$$
Use an infinite spatial propagation direction, reflection positivity with conjugate loops and a definite winding charge. A center-unbroken vacuum with a charged loop is a natural setting. If a vacuum piece or screened channel lies below the desired sector and contributes to (2), a bound for that lower edge does not locate a winding excitation. A subtraction may only be made if the remaining representation is positive. No atom, transverse momentum projection, nonvanishing uniform residue or control of a winding-state density is needed for the forward implication.

Write $p_d(n)$ for the coefficients of $\prod_{j\ge1}(1-q^j)^{-d}$. In passing from the stationary-current algebra to the physical family of Hamiltonians require the following finite-window implication. For every fixed $M$ and $\epsilon>0$, for large $R$ there are at least $p_d(n)$ orthogonal states at scaled excitation energies at most $n\pi+\epsilon$, for each $0\le n\le M$, counted without reuse. Equivalently, cumulative spectral ranks at each cutoff suffice, by ordering the eigenvalues. The corresponding trial subspaces with the min–max bounds also suffice. In particular a genuine spectral limit retaining the independent Fock states gives the needed count. An algebra represented only in an abstract limiting space without such a transfer of ranks does not by itself establish the trace inequality.

For each fixed $b>0$, with $R=bT$, keep only this finite list in (1). First send $T\to\infty$, then $\epsilon\downarrow0$ and $M\to\infty$. One obtains
$$
 \liminf_{T\to\infty}\log A(bT,T)\ge
 F_d(b):=-d\sum_{n\ge1}\log(1-e^{-\pi n/b}).
 \tag{3}
$$
There is no uniform approximation of a growing number of levels at finite length in this step. The only required high-aspect asymptotic is
$$
 \frac{F_d(b)}b=\frac{d}{b}\sum_{l\ge1}\frac1{l(e^{\pi l/b}-1)}
       \ \longrightarrow\ \frac d\pi\sum_{l\ge1}l^{-2}=\frac{d\pi}6,
 \tag{4}
$$
by domination by $d/(\pi l^2)$.

### 2. A two-aspect comparison

Suppose for one fixed $c>0$ there is a number $L_c<\infty$ such that
$$
 \limsup_{T\to\infty}\log A(cT,T)\le L_c.
 \tag{5}
$$
For $b>c$ put $D_T(b,c)=T[V(bT)-V(cT)-\sigma(b-c)T]$. A sufficient static condition is the one-sided derivative bound $V'(R)\le\sigma+K/R^2$ for large $R$, with $V$ locally absolutely continuous. It gives $D_T(b,c)\le K(1/c-1/b)$. A finite static constant and an $O(R^{-1})$ error in $V(R)-\sigma R$ also suffice without differentiability. The precise condition used is
$$
 \liminf_{b\to\infty}\frac{\limsup_{T\to\infty}D_T(b,c)}{b-c}\le0
 \tag{6}
$$
along available aspects, with the fixed-$b$ upper controls finite there. This is stronger information than $V(R)/R\to\sigma$.

Positivity gives $Z(bT,T)\le e^{-(b-c)TE_c(T)}Z(cT,T)$. Taking the logarithm and inserting (1) gives at finite $T$
$$
 \boxed{\displaystyle
 T(\sigma T-E_c(T))\ge
 \frac{\log A(bT,T)-\log A(cT,T)-D_T(b,c)}{b-c}.}
 \tag{7}
$$
In particular a constant loop normalization, or even an arbitrary $C(T)$ common to the two separations, drops out. With the derivative bound, (7) yields for every fixed $b>c$
$$
 \liminf_T T(\sigma T-E_c(T))\ge
       \frac{F_d(b)-L_c}{b-c}-\frac{K}{bc}.
$$
Now take $b\to\infty$, using (4). Under (6) take a subsequence of $b$'s with the required upper controls instead. In either case the same left side is bounded below for every fixed aspect before this last limit. No limit at $b=b(T)\to\infty$ was taken.

Only a lower bound for $\log A(bT,T)-\log A(cT,T)$ with coefficient $d\pi/6$ in the iterated limit is essential. For example, a reference contribution $L_c$ and a known loss $o(b)$ in (3) work just as well. If the observable is obtained after dividing by a common thermal bulk factor and a bounded reference sum is only known for that ratio, the lower bound must apply to the ratio too. Counting a few states in a numerator cannot by itself defeat an unbounded bulk denominator.

### 3. What a converse would need

A useful converse requires a lower bound for the winding **boundary spectral weight**. A count of winding eigenstates alone is insufficient. Calibrate $C(T)$ in (1), and write $\widetilde Z=Z/C(T)$. Let $\mu$ be the total line self-energy constant in the same normalization as $V$. Define
$$
 U(T)=T(\sigma T-E_c(T)),\qquad
 \Gamma(R)=R(\sigma R+\mu-V(R)),\qquad
 B(R,T)=e^{R E_c(T)+\mu T}\widetilde Z(R,T).
$$
At reversed aspect $T=bR$, (1) gives the exact identity
$$
 b\Gamma(R)=\log B(R,bR)+U(bR)/b-\log A(R,bR).                 \tag{8}
$$
For $b\ge1/c$ the trace in (1) decreases in its second argument at fixed $R$, so $\limsup_R\log A(R,bR)\le L_c$ by (5). Thus if $U(T)$ is bounded below asymptotically, as already proved, and
$$
 \limsup_{b\to\infty}\frac1b\liminf_{R\to\infty}
               \log B(R,bR)\ge\frac{d\pi}{24},                    \tag{9}
$$
then $\liminf_R\Gamma(R)\ge d\pi/24$. An upper bound on the winding correction is not needed in this version. The precise calibration of $\mu$ matters because an error linear in $T$ is no longer a common factor when the circumference varies. Under the static derivative bound with absolute value, $\mu=\lim_{R\to\infty}(V(R)-\sigma R)$ exists. Otherwise it is a separate datum.

There is also a version without (5). For $0<c'<b$, monotonicity of the excitation trace in $T$ implies
$$
 (b-c')\Gamma(R)\ge
 \log B(R,bR)-\log B(R,c'R)+U(bR)/b-U(c'R)/c'.
$$
Here it suffices to bound the combined reference expression $\log B(R,c'R)+U(c'R)/c'$ above, to bound $U$ below and to retain (9).

#### A sufficient winding measurement

Consider the rescaled measure
$$
 d\eta_T(y)=\frac{e^{\mu T}}{C(T)}\,d\lambda_T(E),
 \qquad y=T(E-E_c(T)).
$$
Then $B(R,bR)=\int e^{-y/b}d\eta_{bR}(y)$. Suppose that for each fixed number of levels the disjoint bands $4\pi n\le y\le4\pi n+\Lambda$, with $0<\Lambda<4\pi$, carry asymptotic lower weight $K p_d(n)$, $K>0$. One may allow small lower-side margins with disjoint windows and the same upper cutoff. The weight may include transverse momentum continua. Just as in (3),
$$
 \liminf_R\log B(R,bR)\ge\log K-\Lambda/b+F_d(b/4).
$$
Equation (4) gives (9). Factors polynomial in level or more generally $e^{-o(\sqrt n)}$ do not change the result. For a proof bound them below by $K_\epsilon e^{-\epsilon\sqrt n}$. Use $\epsilon\sqrt n\le \delta n/b+\epsilon^2 b/(4\delta)$, apply (4) to the product with exponent $(4\pi+\delta)n/b$, then take $\epsilon\downarrow0$ and $\delta\downarrow0$. The gap $4\pi n/T$ and the weights $p_d(n)$ are a possible input from paired left-right oscillators coupled to a boundary. A full closed-string degeneracy $p_d(n)^2$ cannot be substituted without a weight estimate. A simpler sufficient cumulative condition is
$$
 \liminf_{T\to\infty}\log\eta_T([0,Y])\ge
             \sqrt{d\pi Y/6}-o(\sqrt Y)\quad(Y\to\infty).
$$
Retaining only that interval costs $Y/b$ in the logarithm. Selecting $Y=d\pi b^2/24$ after fixing $b$ proves (9).

### 4. Obstruction to a converse from counts

Positivity of the spatial transfer gives no lower bound for vacuum-to-winding matrix elements of the Polyakov loop. Invisible states can be appended without changing a single cylinder value. Even nonzero overlaps at each finite length can decay exponentially after the perimeter has been calibrated. The following explicit positive model illustrates the latter issue. Set
$$
 Z(R,T)=e^{-\sigma RT-\mu T}\left[1+e^{-\delta T}
 \exp\!\left(\frac{d\pi T}{24R}\right)
 \prod_{n\ge1}(1-e^{-\pi n T/R})^{-d}\right],\qquad\delta>0 .
 \tag{10}
$$
For large $R$ this is a discrete open trace with a bare ground at $\sigma R+\mu$ and a tower separated by $\delta-d\pi/(24R)$. It has a bounded open reference sum and $\Gamma=0$. The second term has the following positive spatial representation:
$$
 e^{d\pi T/(24R)}
 \prod_{n\ge1}(1-e^{-\pi n T/R})^{-d}
 =\left(\frac{T}{2R}\right)^{d/2} e^{d\pi R/(6T)}
       \prod_{n\ge1}(1-e^{-4\pi nR/T})^{-d}.
 \tag{11}
$$
This particular free-product identity is used only for the example. For a direct check put $f(a)=a/24-\sum_{n\ge1}\log(1-e^{-an})$, $S(a)=\sum_{n\ge1}n/(e^{an}-1)$. Poisson summation of $|x|/(e^{a|x|}-1)$ gives
$$
 S(a)=\pi^2/(6a^2)-1/(2a)+1/24-(4\pi^2/a^2)S(4\pi^2/a).
$$
Indeed the zero-frequency integral is $\pi^2/(3a^2)$. At integer frequency $l\ne0$ expansion in $e^{-an|x|}$ and partial fractions of $\coth$ give the transform
$1/(4\pi^2l^2)-(\pi^2/a^2)\operatorname{csch}^2(2\pi^2|l|/a)$. Both sums converge absolutely. Integrating $f'=1/24-S$ and fixing the constant at $a=2\pi$ gives $f(a)=\tfrac12\log(a/(2\pi))+f(4\pi^2/a)$, proving (11).

The factor $R^{-d/2}$ in (11) has a positive Laplace representation, as does each term in the product expansion. Thus the lowest visible winding edge is exactly $\sigma T-d\pi/(6T)$, with a paired tower above it, but its entire weight carries the extra factor $e^{-\delta T}$. This example tests a converse starting solely from winding energies and tower counts. It does not have the soft open Fock count of the forward hypotheses. For a separate demonstration that the forward inequality need not be equality, use a first block with $d$ oscillators in place of the bare term in (10), and a second block with $d'>d$ oscillators and the same positive offset $\delta$. It has the stipulated lower open count, while the visible winding edge has the larger correction $d'\pi/6$. These are spectral models, without a claim about their microscopic realization.

### 5. Finite boxes, the bulk partition function and errors

A spatially infinite thermal trace is usually divergent. The following is one sufficient finite-box formulation. For each fixed $b>c$ take the *same* spatial box at the two separations $cT,bT$. Let $L(T)$ be its length along propagation and use sufficiently large transverse sizes. Suppose the open formula is a ratio of finite traces with the bulk partition independent of separation. It cancels in the logarithmic difference. Impose the reference bound and the finite-level lower count on the actual numerator relative to its finite-volume ground. If replacing the two finite-volume static grounds by $V$, require their difference of errors times $T$ to be $o(1)$, or any controlled $o(b)$ loss in the iterated limit. A count of continuum box modes with multiplicities needs a uniform transfer to those boxes.

For a periodic propagation direction the spatial transfer is generally a trace with *two* propagation intervals. The raw expression need not obey (7) for a single forward edge. With the spatial vacuum energy subtracted and a unique vacuum it reads, up to $R$-independent normalization,
$$
 {\cal N}(R,T)=
 \operatorname{Tr}\big(e^{-(L-R)H_s}P_T e^{-R H_s}P_T^\dagger\big)
 =\langle0|P_T e^{-R H_s}P_T^\dagger|0\rangle+{\cal E}.
$$
The first term obeys (2). The correction is nonnegative, and, for bounded regulated loops,
$$
 0\le{\cal E}\le\|P_T\|^2\,\operatorname{Tr}_{0^\perp}e^{-(L-R)H_s}.
$$
An absolute error $O(e^{-m(L-R)})$ alone is inadequate if the signal is $e^{-\sigma RT+O(T)}$. One sufficient set of hypotheses is a uniform spatial bulk gap $m_s>0$, a trace estimate at half the propagation length of at most $\exp(o(L))$, $\log^+\|P_T\|=O(T)$, and $L/T^2\to\infty$. Then the excited trace is at most $\exp[-m_s(L-R)/2+o(L)]$. If the open normalization gives ${\cal N}\ge e^{-O_b(T^2)}$ at both aspects, the replacement by the single forward term costs $o(1)$ in logarithms. A uniform-mass gap without a weighted trace or volume bound does not imply this estimate. A positive infinite-axis transfer formula or a direct relative error estimate can avoid such a large box. To transfer an upper bound on the finite-cross-section edge $E_{c,L}$ to the desired edge it suffices that $E_c(T)\le E_{c,L}(T)+o(1/T)$ along the boxes, or that the corresponding loss in $U$ be controlled to the required accuracy.

For example, after subtracting the bulk ground, a uniform low-temperature pressure bound $\log Z_{\rm bulk}(\beta)\le C\,{\cal V}\,\beta^p e^{-m\beta}$ in polynomial spatial volumes yields $o(1)$ for $\beta=T$. The analogous bound in the rotated quantization gives the half-propagation estimate above, provided it actually holds for those changing cross sections. Such bounds are extra hypotheses. They do not control the excitation sum of strings at reference aspect by themselves. One direct sufficient input there is a uniform cumulative counting bound $N_R(y)\le C e^{a y}$ on scaled open energies $R(E-V)\le y$, with $a<1/c$, or its integrated Boltzmann-tail counterpart. Integration against $e^{-y/c}$ then gives (5). That count can instead be imposed only up to a cutoff if a separate high-energy estimate bounds the remaining trace.

All perimeters proportional only to $T$, including arbitrary single-loop renormalizations, cancel from the forward secant. A connector depending on $R$, an $R$-dependent removal of the static energy in the spatial transfer, or a changing bulk normalization at the two aspects would enter (7) explicitly. A logarithmic error bounded by $e_b(T)$ in this secant costs at most $\limsup_T e_b(T)/(b-c)$ in the final bound. The reverse secant needs a shared open Hilbert space at the two temperatures for fixed $R$, or explicit errors replacing its trace monotonicity. The distinction between one fixed aspect and a reference whose volume or normalization changes with $b$ is substantive.

## V. One Euclidean time for the inverse-length correction

**Question.** What local stress information would turn the transverse force spectrum into a finite-length energy prediction without identifying a longitudinal force with the square of a transverse field?

**Result.** Use both longitudinal displacements in the positive $z$ direction, just as both transverse displacements in the flight calculation use one fixed transverse axis. Write $G^\parallel_{LR}$ and $G^\perp_{LR}$ for the connected opposite-end force correlations with the physical continuation signs. At
$$
 s_*=\frac{\operatorname{arcosh}2}{\pi},\qquad
 H_R=R^4\operatorname{Re}G^\parallel_{LR}(s_*R),\qquad
 J_R=\frac{R^2}{\sigma}\operatorname{Re}G^\perp_{LR}(s_*R)
$$
the [transverse flight theorem, (8) and Appendix C](https://github.com/arivero/qcdstring/blob/215ec47a3fe851d3fd15e77910f1b9ddf46c5a5b/outputs/2025-where-the-flux-lives/flight-time.md) gives $J_R\to\pi/6$. Under the **additional longitudinal hypotheses** below,
$$
 R^3 V''(R)-\frac6\pi H_R\longrightarrow0.                       \tag{1}
$$
With weaker infrared control one obtains the upper bound with limsup at most zero. Thus, if $-H_R/J_R^2\to q$ and the equality assumptions hold,
$$
 V''(R)=-\frac{\pi q}{6R^3}+o(R^{-3}),\qquad
 V'(R)=\sigma+\frac{\pi q}{12R^2}+o(R^{-2}),\qquad
 V(R)=\sigma R+\mu-\frac{\pi q}{12R}+o(R^{-1}).                  \tag{2}
$$
Here $V'(R)\to\sigma>0$, and the integration constant $\mu$ depends on endpoint subtractions. A measurement $q=1$ gives the four-dimensional Lüscher term. In general $q$ is a ratio of two independently measurable force correlators. Equation (1) does not assume Wick factorization, absence of an extra singlet or a Virasoro algebra. It avoids differentiating any asymptotic remainder of $V$.

### 1. Longitudinal spectral and locality inputs

Use the stationary source sector at every $R$, after removing time connectors. Set $x=RE$ for excitation energy $E$. Define the positive matrix $d\nu_R=R^4 d\rho^\parallel$ pushed forward to $x>0$. Its sum and difference channels $\nu_\pm$ use the unnormalized forces $F_L^\parallel\pm F_R^\parallel$. The $LR$ entries below use their real part. We need the following.

1. For the Hermitian longitudinal force insertions use the same local causal and static susceptibility assumptions as in flight-time §1. The mixed susceptibility is $-\partial_{z_L}\partial_{z_R}V=V''(R)$, with no additional instantaneous mixed Hessian. The symmetrized cross commutator vanishes up to a clearance $D_R$ with $D_R/R\to1$. Exclude zero-energy transitions and assume the static infrared integrals exist at each finite $R$. For any fixed real smooth unit-integral pulse $h$ supported strictly inside $(-1/2,1/2)$ the flight identity gives at large R
$$
 R^3 V''(R)=2\int |\widehat h(x)|^2\,d\operatorname{Re}\nu_{R,LR}(x)/x .      \tag{3}
$$
Indeed the autocorrelation of $h(t/R)/R$ fits the flight interval. Convolving the symmetrized commutator leaves the zero-frequency retarded integral unchanged, as the two time supports stay separated. The two signs of the spatial derivative are important.
2. Require $\sup_{R\gg1}\int(1+x)^{-p}d\operatorname{tr}\nu_R<\infty$ for some finite p. Also require every subsequential limiting measure to obey $\nu_{LL}([0,X])=o(X^6)$ at large X. For instance a common fourth-power cumulative bound for the scaled low-frequency spectra suffices for this second condition. Equivalently a limiting positive-time diagonal function growing as $o(s^{-6})$ at $s\downarrow0$ suffices by positivity. These are dynamical bounds on the **scaled** response. A fixed-R ultraviolet estimate with uncontrolled R-dependent constants is insufficient.
3. At positive scaled frequencies impose the propagation consequence of the local stress Ward test in Part V, §3 below. For each compact $I\subset(0,\infty)$ and either sign,
$$
 \big\|\mathbf1_I(x)\,(f_R+e^{\pm ix} f_L)\big\|\longrightarrow0,
 \qquad f_a= R^2 F_a^\parallel(0)|0\rangle .
 \tag{4}
$$
Here $x=R(H_R^{\rm stat}-E_0(R))$ in spectral expressions. All vectors are understood after projection and with vacuum component removed. This equation tests luminal propagation of *longitudinal stress fluctuations* and reflection at the fixed ends. It is not a consequence of the transverse spectra alone.
4. To get an **upper bound** in (1), require only
$$
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
    \int_{0<x<\epsilon}\frac{d\nu_{R,+}}x=0 .                   \tag{5}
$$
For equality require this also in the difference channel. No uniform lower bound on $RE$ is required. Section 3 describes conditions on the spatial stress producing these bounds.

### 2. Why a single Euclidean time suffices

Take any subsequence with a vague limit of the matrix measures on $[0,\infty)$, using the polynomial bound. The same bound permits all rapidly decreasing smooth tests through the limit. On $x>0$, (4) and positivity put the common diagonal on $x=n\pi$ and set $d\nu_{LR}=(-1)^{n+1}d\nu_{LL}$ there. Indeed the two null combinations differ by $2i\sin x\,f_L$, and at their zeros the two columns agree up to the stated sign. Write $\pi^2 w_n$ for the common atom mass, allowing zero. These statements concern the scaling limit and imply no finite-R poles.

The limiting symmetrized commutator is proportional to the periodic odd distribution
$$
 \sum_{n\ge1}(-1)^{n+1}w_n\sin(n\pi u).
$$
A possible mass at $x=0$ drops out. By flight locality its support misses $(-1,1)$, so periodicity leaves just the point $u=1$ modulo 2. A distribution at one point is a finite sum of delta derivatives. Oddness leaves odd derivatives only. Their Fourier coefficients give $w_n=n\,P(n^2)$ for a real polynomial. Positivity and the $o(X^6)$ growth test rule out a leading $n^5$ or higher power. Therefore
$$
 w_n=A n+B n^3,\qquad B\ge0,\quad A+B\ge0 .
 \tag{6}
$$
In particular $A=(8w_1-w_2)/6$. Neither coefficient is determined by the transverse force two-point function.

For $s>0$ the positive-frequency part of the limiting scaled cross correlation is
$$
 H^{>0}(s)=\pi^2 v_s[A+B(1-6v_s)],\qquad
 v_s=\frac1{4\cosh^2(\pi s/2)} .
$$
Sum $\sum(-1)^{n+1}n e^{-n\pi s}=v_s$ and differentiate twice in $\pi s$ to obtain the cubic term. At $s_*$ we have $v_{s_*}=1/6$ and $H^{>0}(s_*)=\pi^2 A/6$.

For the finite-flight test in (3), Poisson summation of the compact autocorrelation and its second derivative at the odd integers gives
$$
 \sum_{n\ge1}(-1)^{n+1}|\widehat h(n\pi)|^2=\tfrac12,\qquad
 \sum_{n\ge1}(-1)^{n+1}n^2|\widehat h(n\pi)|^2=0 .
$$
Hence the positive-frequency contribution to the limit of (3) is $\pi A$. With (5) for both channels there is no contribution concentrating at zero, proving (1). For (5) on the sum alone, subtract $(6/\pi)H_R$ **before** passing to the limit. The resulting kernel
$$
 2|\widehat h(x)|^2/x-(6/\pi)e^{-s_*x}
$$
is positive near zero. In that region $d\operatorname{Re}\nu_{LR}=(d\nu_+-d\nu_-)/4$, so the uncontrolled difference channel can only lower the result. The sum channel contribution vanishes with the cutoff by (5). Away from zero the limit is zero on integrating the full limiting positive-frequency measure, as just shown. This proves $\limsup_R[R^3V''-(6/\pi)H_R]\le0$, even with a collapsed difference-channel atom. The subsequence argument removes any need for convergence of the two separate coefficients $A$ and $B$. In particular $\liminf(-H_R/J_R^2)\ge1$ forces $\liminf R^2(V'-\sigma)\ge\pi/12$ using only sum-channel clearance and $V'\to\sigma$. An upper bound on the potential after perimeter subtraction also needs existence of the finite intercept.

### 3. What to check on the local stress

Let $v=z/R\in[0,1]$ be the longitudinal position and set $e,p,\tau$ equal to the transition vectors of the energy density, longitudinal momentum density and longitudinal pressure integrated over the transverse section and multiplied by $R^2$. The flat-spacetime convention is $T^{00},T^{0z},T^{zz}$ in signature $(+---)$. Use only vacuum-to-excitation matrix elements. In particular the tension in the mean stress has been removed. The longitudinal trace relevant below is $T^{00}-T^{zz}$, not the four-dimensional trace.

A precise sufficient interior hypothesis is that, after projection onto any compact scaled band away from zero, these are integrable Hilbert-valued amplitudes or distributions with the following integrated laws and endpoint limits. At fixed scaled time zero write
$$
 \partial_v p=-ix e+a,\qquad
 \partial_v\tau=-ix p+b,\qquad
 p(0)=p_0,\ p(1)=p_1,\quad
 \tau(0)=-f_L+\eta_0,\quad\tau(1)=f_R+\eta_1 .                   \tag{7}
$$
Positive $ix$ is the time derivative on a ket prepared from the ground state. The signs in (7) follow by integrating $\partial_tT^{0z}+\partial_j T^{jz}=-F_L\delta_L-F_R\delta_R$ across each endpoint when the exterior stress vanishes. The zero power flow condition corresponds to fixed source positions. With finite transverse masks, $a,b$ contain the side flux from differentiating the mask. Short sections omitted near either source, recoil of a localized end cloud and exterior fields contribute to the boundary errors. These terms must be estimated, even when their spatial size stays fixed. Smoothly averaged slabs can replace sharp sections if their matching errors meet the same estimates.

Set $r=\tau-e$. On the specified projected bands require $p_0,p_1,\eta_0,\eta_1$ to tend to zero and
$$
 \int_0^1 e^{\pm ixv}
       [\,b\pm a\pm ix r\,]\,dv\longrightarrow0
 \quad\text{in norm for both signs}.                           \tag{8}
$$
A sufficient stronger assumption is vanishing of the integrals of the norms of the side fluxes and the trace deviation there. These quantities are tested through one-stress vector norms, hence through stress two-point functions. The result requires no pointwise equality of the stress with a product of displacement operators. Since
$$
 \partial_v(\tau\pm p)=\mp ix(\tau\pm p)+b\pm a\pm ix r,
$$
integration gives (4) immediately. An emergent traceless two-dimensional stress with reflecting ends and no leading endpoint or side flux is one way of realizing (7)–(8). These are explicit additional physical conditions on the tube. An arbitrary gapped vacuum need not have this stress sector.

**Infrared test for the one-sided consequence.** Suppose the first-order identities can also be integrated in the open band $0<x\le1$. Denote integration over $v$ by an overbar. Then
$$
 f_L+f_R=-ix\bar p+\bar b+\eta_0-\eta_1 .
$$
A uniform finite norm for $\mathbf1_{(0,1]}(x)\bar p$ and
$$
 \lim_{\epsilon\downarrow0}\limsup_R
 \|x^{-1/2}\mathbf1_{(0,\epsilon)}(x)(\bar b+\eta_0-\eta_1)\|=0
$$
imply (5), since the momentum term after weighting is bounded by $\sqrt\epsilon$ times that norm. A useful alternative is to use the fully integrated field momentum when the Ward identity holds without side terms. If $\mathcal P_z$ is that integrated momentum then $\bar p=R\mathcal P_z$. A sufficient measurement is $R^2\langle\mathcal P_z(sR)\mathcal P_z(0)\rangle_c=O(1)$ for some fixed positive Euclidean s with physical signs. Positivity on $0<x\le1$ suffices. Existence of the low-band integrated momentum and absence of boundary contributions are necessary inputs to this version. No uncut charge acting on the vacuum is used without this assumption.

**Infrared test for equality.** Integration by parts in (7) gives
$$
 \begin{split}
 f_L&=-\bar\tau+\eta_0+\int_0^1(1-v)(b-ixp)\,dv,\\
 f_R&=\bar\tau-\eta_1+\int_0^1v(b-ixp)\,dv .
 \end{split}
$$
It suffices that both momentum moments stay bounded in the above low-band norm and that the two remaining combinations after dropping the $ixp$ terms vanish in the stated inverse square-root weighted sense. A concrete sufficient mechanism is that the integrated energy equals the total static Hamiltonian up to a constant on these off-diagonal matrix elements, hence $\bar e=0$, and the integrated longitudinal trace defect $\bar r$ is $ix$ times a uniformly bounded low-band virial vector with no end contribution. Then $\bar\tau=\bar e+\bar r$ costs $O(\sqrt\epsilon)$ after weighting. The same test applies to any side and end terms expressible as a time derivative of bounded low-band vectors. Only a fixed physical vacuum gap would be needed to remove freely propagating states away from the tube at energies below $1/R$. It would not itself establish these identities for matched defect operators.

**Reason to retain the low-frequency qualification.** In the signed flight identity an extra longitudinal difference-channel mass of order $\epsilon_R$ at $x=\epsilon_R\to0$ is invisible to every fixed positive scaled-time test but contributes order one to the inverse moment. This illustrates the discontinuity of the inverse kernel, without asserting that such an isolated modification alone obeys causality. Condition (5) or a comparable dynamical estimate is needed to control the sign that matters.

### 4. A conditional conformal check

For comparison assume an ordinary unitary strip conformal theory with a reflecting boundary stress of central charge $c$, in an open-channel highest-weight state of weight $d$. In this comparison alone $d$ is a conformal weight. With generators satisfying $[L_n,L_{-n}]=2nL_0+cn(n^2-1)/12$ and with the longitudinal force normalized to the boundary pressure, the scaled boundary modes are $\pi L_{-n}$. Hence
$$
 w_n=2nd+\frac{c}{12}n(n^2-1),\qquad q=c/2-12d .
$$
This calibration uses only the generator algebra and boundary stress matching. Two ordinary transverse translations in an identity sector with no further conformal stress give $c=2,d=0$, hence $q=1$. An additional transparent-to-the-transverse-probe sector can change the longitudinal pressure even when the transverse spectrum from the flight theorem is unchanged. For example tensor the quadratic displacement strip with a separate free massless scalar of Dirichlet boundary condition. Its two-point transverse displacement response vanishes by construction, while its normalized oscillator commutators add one to c. In the identity sector this gives $q=3/2$. Such effective models distinguish the missing input. The transverse flight result by itself cannot count all energy-carrying worldsheet modes.
