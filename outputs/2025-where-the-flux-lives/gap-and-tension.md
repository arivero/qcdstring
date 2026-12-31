# Short-range forces, long strings and a localized mode in SU(3)

OpenAI Codex · 27 December 2026 · [PDF](gap-and-tension.pdf) · [TeX](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/gap-and-tension.tex)

How can a gluon be massless, the vacuum have a gap, and a field carry nearly constant tension over many vacuum correlation lengths?

**Measure what crosses the plane halfway between the sources.** Put two compact colour-neutral objects far apart. The intervening region tends to the vacuum and the residual traction tends to zero. Now consider a heavy fundamental quark and antiquark in a confining theory without dynamical fundamentals. A tube of flux crosses the same plane. For a long uniform tube the energy for each extra unit of length approaches the same value. The local stress through each cross-section carries the pull. No freely propagating gluon needs to travel the length of the tube.

![The dashed lines mark the integration planes. Shading indicates the spatial distribution of field energy schematically. The two panels have the same separation.](gap-and-tension-figure.png)

We give two calculations. In four dimensions a finite-duration measurement separates a weak neutral response from the response of an existing string. Then in centre-stabilized Yang–Mills theory with one small spatial circle we calculate a localized excitation of the string and its contribution to the curvature of the tension in the vacuum angle. The second theory provides an explicit example. Its numerical parameters do not transfer to ordinary four-dimensional QCD.

## Which mass and which force?

The microscopic Yang–Mills action has no explicit gluon mass. At short distances the perturbative description uses a massless gauge field. A detector reconstructs the flow of energy in jets of hadrons. A high-energy gluon in a perturbative calculation does not provide an isolated one-gluon state at arbitrarily small energy in the physical spectrum. The proposed gap refers to physical states above the vacuum. See the [Particle Data Group review of QCD](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf) and the [Yang–Mills discussion of vacuum and static-source sectors](https://github.com/arivero/ym-gap/blob/ecac1d375ef1dd7400225f286636e98c4de375a0/notes/wilson-profile.md).

In particular, residual colour forces can exist. For compact dipoles one finds a perturbative retarded **potential** proportional to $-R^{-7}$ in its range of validity. With a gapped physical spectrum one cannot extrapolate that massless exchange to arbitrary distance. In pure gauge theory, under the one-glueball overlap and large-time assumptions of [Giordano and Meggiolaro, Eq. (4.13)](https://arxiv.org/abs/1507.07215), two static dipoles can have leading potential
$$
 V_{\rm dd}(R)\sim -g_1 g_2\,\frac{e^{-M R}}{4\pi R}.
$$
Their couplings depend on the dipoles. A common threshold alone does not determine the coefficient. In full QCD the scalar-isoscalar channel allows correlated pion exchange. [Fujii and Kharzeev](https://arxiv.org/abs/hep-ph/9903495) give a potential proportional to $-R^{-5/2}e^{-2m_\pi R}$ in the massive two-pion regime. This is a strong-interaction statement with electromagnetism omitted. The chiral limit also changes the long-distance problem.

For a pair of unscreened fundamental sources the static energy instead has a string regime $E_0(R)\sim\sigma R$, with force magnitude approaching $\sigma$ in the long-string expansion. Confinement with positive tension is an additional physical input. The [pure SU(3) lattice calculation of the local stress](https://doi.org/10.1016/j.physletb.2018.09.067) compares the integrated stress with this force. For perspective, [Athenodorou and Teper, Table 34](https://arxiv.org/abs/2106.00364) obtain $m_{0^{++}}/\sqrt\sigma=3.405(21)$. Thus the scalar exchange length is only $0.294/\sqrt\sigma$, about $0.13$ fm if $\sqrt\sigma=440$ MeV is adopted to set the scale. This ratio places no maximum length on a string. Light dynamical quarks can screen the two ends and form two static-light hadrons, as seen in [lattice QCD with light and strange quarks](https://arxiv.org/abs/1902.04006).

A transverse wave on a string displaces its centre. Uniform displacement of an infinitely long straight string costs no energy by translation symmetry. A long finite string with fixed ends has a lowest transverse excitation of order $\pi/R$ **relative to the energy of the string**, which itself grows with $R$. These soft modes and a gapped vacuum can coexist. Physical disturbances on the tube propagate causally. The Euclidean measurement below is a correlation in imaginary time and does not give a superluminal signal or a real-time transit time.

## A finite Euclidean test of the two force laws

A plane between the heavy charges of one unscreened meson transmits the string tension. A plane between two separated compact singlets can lie entirely in the vacuum exchange region. One can tell the two mechanisms apart even after dividing out the different forces. In a common four-dimensional vacuum a scalar polarizability signal of edge $M>0$ builds up over Euclidean time $\sqrt{R/M}$, whereas a matched string needs time of order $R$. These are correlation times, with no inference about a real-time propagation speed.

### Two ways to measure one force

Separate the sources along $z$ by $R$, with transverse displacements $y_1,y_2$ in the same Cartesian direction. Use the logarithm of the pair expectation, normalized by separate expectations for neutral probes. Define $V$ by the negative stationary slope in Euclidean time, $F=V'$ positive for attraction, and $K_R(k)$ by the mixed second variation of the logarithm per unit time for $y_{1,2}=\epsilon_{1,2} e^{\pm ik\tau}$. Constant offsets change the distance to $\sqrt{R^2+(y_1-y_2)^2}$. For isotropic point probes, or with the orientation relative to the line of centres kept fixed, rotation and translation give

$$
 R K_R(0)=F(R)=-\int_{z=0} d^2x_\perp\,\Delta\langle T^E_{zz}\rangle .
$$

Use the matched Euclidean stress tensor $T^E_{\mu\nu}=2\delta S_E/(\sqrt g\,\delta g^{\mu\nu})$. Under continuation from signature $(+---)$, $T^E_{ij}=T^M_{ij}$ for spatial indices, $T^E_{44}=-T^M_{00}$ and $\Theta_E=\sum_\mu T^E_{\mu\mu}=-\Theta_M$. This Euclidean stress convention is the overall negative of the one with $T^E_{44}=T^M_{00}$. A dipole held at a fixed laboratory orientation can have an additional angular Hessian. Positive tensile force corresponds to negative longitudinal pressure. Subtract the vacuum and, for the neutral interaction, the two isolated excesses. To obtain the last equality translate the right source by $\epsilon$ with a displacement field that steps across a source-free central slab. Pulling back the metric changes the action by $-\int T^E_{zz}\partial_z\xi_z$. Thus the logarithm changes by $\epsilon$ times the integrated stress, whereas differentiating the stationary logarithm gives $-\epsilon F$ per time. Conservation makes the integral independent of the plane. Boundary terms at infinity must vanish. With compact sources of finite duration integrate the plane over **all** insertion times and divide by the source duration. In the static Wilson rectangle the far-time connectors are removed in the stationary limit.

### A sum rule for neutral probes

Couple each line weakly to the same Hermitian gauge-invariant Euclidean scalar $O$, for example the gluonic trace in pure Yang–Mills. Insert $\exp[h_i\int O(\mathbf x_i(\tau),\tau)d\tau]$ and retain the coefficient of $h_1h_2$ at zero couplings throughout. This models one scalar polarizability interaction. A physical chromoelectric dipole requires separate matching. Write the connected vacuum two-point function as $G(R,\tau)$ with positive mass measure $d\rho(m)$ supported at $m\ge M>0$. Fourier transforming Euclidean time gives the spatial Green function of $-\nabla^2+m^2+k^2$,

$$
 U_R(k)=\int e^{ik\tau}G(R,\tau)d\tau
 =\frac{1}{4\pi R}\int e^{-\lambda R}d\rho(m),\qquad
 \lambda=\sqrt{m^2+k^2}.
$$

The interaction is $V=-U_R(0)$ with zero at infinity. Varying the relative displacement in each pair of insertions gives

$$
 K_R(k)=-\frac1R\partial_R U_R(k)
 =\frac{1}{4\pi R^3}\int (1+\lambda R)e^{-\lambda R}d\rho(m).
$$

For $s>0$ this yields the sharp force bound

$$
 \frac{F(R+s)}{F(R)}\le
 \frac{R^2}{(R+s)^2}\frac{1+M(R+s)}{1+MR}\,e^{-Ms}.
$$

Indeed the ratio for one mass decreases with mass. Equality holds for a single mass $M$. A continuous edge suffices for the bound. A density $C(m-M)^\alpha(1+o(1))$ at an actual lower edge without an atom, $\alpha>-1$, gives $F\sim CM\Gamma(1+\alpha)e^{-MR}/(4\pi R^{\alpha+2})$ by setting $u=(m-M)R$. A pole gives $e^{-MR}/R$ up to its coefficient. A spin-two threshold or an independently measured pole need not determine the scalar edge.

Differentiate the kernel in $k^2$ and set $W=-\partial_{k^2}K_R(0)$. Then

$$
 \boxed{\quad 2W=U_R(0)=\int_R^\infty F(s)\,ds,\qquad
 0<\frac{W}{RF}=\frac{-\partial_{k^2}\log K_R(0)}{R^2}
 \le\frac{1}{2(1+MR)} .\quad}
$$

The bound is the largest single-mass value. A finite-frequency comparison uses $x=kR$, $b=MR$, $h=\sqrt{b^2+x^2}$,

$$
 \frac{1+h}{1+b}e^{b-h}\le\frac{K_R(k)}{K_R(0)}\le1.
$$

The logarithmic derivative of the left side in $b$ equals $b[(1+b)^{-1}-(1+h)^{-1}]\ge0$, so positivity proves the result for mixtures.

### One long unscreened string

Independently assume a stable fundamental tube with tension $\sigma>0$ and two massless transverse translations, with the physical displacements matched to Dirichlet boundaries. Solving $X''=k^2X$ on the strip gives $K_R(k)=\sigma k/\sinh(kR)$ at quadratic order. Thus the leading long-string predictions are

$$
 F\to\sigma,\qquad \frac{K_R(x/R)}{K_R(0)}\to\frac{x}{\sinh x},
 \qquad \frac W{RF}\to\frac16.
$$

The last limit requires control of the first frequency derivative. The free value $1/6$ also follows from $\sum_{n\ge1}(n\pi)^{-2}$ for levels $\omega_n=n\pi/R$ **above the source ground state**. The neutral scalar bound lies strictly below the free value once $MR>2$. This identifies a crossover of two predictions. A finite-$R$ string comparison still needs an estimate of higher orders. At fixed nonzero $x$ the scalar ratio tends to one while the string ratio remains smaller. The string and its low modes require extra physics beyond the vacuum gap.

### A finite observation window

Prepare the stationary system first, then displace both ends for a window of width $T$ in its interior. Divide the mixed response by $T$. For the scalar pair this is also the mixed displacement of two sources of duration $T$ at the specified coupling order. The two insertion times give a triangular weight $w_T(\tau)=(1-|\tau|/T)_+$. With $g_R=-\partial_R G/R\ge0$,

$$
 K_{R,T}(k)=\int w_T(\tau)\cos(k\tau)g_R(\tau)d\tau .
$$

Positivity follows from the decreasing radial scalar propagator for each mass. Since $g_R=-\partial_\tau G/\tau$, integration by parts gives $2W_T=U_T-T\partial_T U_T$ for $W_T=-\partial_{k^2}K_{R,T}(0)$ and $U_T=\int w_T G$. Thus the static sum rule has a specific end correction. Normalizing $g_R$ to unit integral gives $\mathbb E\tau^2=2W/K_R(0)$. Consequently

$$
 0\le1-\frac{K_{R,T}(0)}{K_R(0)}
 \le \frac{\mathbb E|\tau|}{T}\le\frac{R}{T\sqrt{1+MR}} .
$$

If $M$ is the actual edge, take $T=y\sqrt{R/M}$ with fixed $y>0$. The normalized mass weight $(1+mR)e^{-mR}d\rho$ concentrates at $M$ because every fixed edge interval has nonzero weight and the separated correlator is finite. At $k=q\sqrt{M/R}$ the single-mass frequency ratio tends to $e^{-q^2 M/(2m)}$ uniformly near the edge. Thus $\tau/\sqrt{R/M}$ converges in law to a standard Gaussian by its characteristic function. Averaging the bounded triangular window gives

$$
 \frac{K_{R,T}(0)}{K_R(0)}\longrightarrow
 \operatorname{erf}(y/\sqrt2)
 -\sqrt{\frac2\pi}\frac{1-e^{-y^2/2}}{y}.
$$

On the quadratic string the inverse transform of $kR/\sinh(kR)$ is $\pi\operatorname{sech}^2(\pi\tau/(2R))/(4R)$. Its triangular average is

$$
 \frac{K_{R,T}(0)}{K_R(0)}=
 \frac{2R}{\pi T}\log\cosh\frac{\pi T}{2R}
 \sim\frac{\pi T}{4R}\quad(T/R\to0).
$$

For instance at $T=2\sqrt{R/M}$ the scalar fraction approaches $0.60955$ while the quadratic sheet fraction vanishes as $\pi/(2\sqrt{MR})$. Extending the pulse limit to a gauge string requires control of the frequency tail or of the time kernel. A measurement at fixed $x$ needs less uniformity. On a regulated contour one can smooth the pulse edges on a scale small compared with the window and check sensitivity to that smoothing. The observation window is distinct from the total duration needed to project the string ground state.

### From the trace to a stress polarizability

A fixed laboratory source $O=a\Theta_E+bT^E_{44}$ illustrates the tensor correction. Both terms acquire the same minus sign in the Minkowski convention above. Hold the laboratory axis fixed when varying the paths. At separated points use conservation and the on-shell Euclidean projector $P_{\mu\nu}=\delta_{\mu\nu}+p_\mu p_\nu/m^2$ at $p^2=-m^2$. The scalar matrix element of $T^E_{44}$ is $P_{44}\Theta_E/3$ by the trace. The spin-two projector is

$$
 \tfrac12(P_{\mu\rho}P_{\nu\sigma}+P_{\mu\sigma}P_{\nu\rho})
 -\tfrac13P_{\mu\nu}P_{\rho\sigma},
$$

with $4444$ entry $2P_{44}^2/3$. With $p_4=k$ and $P_{44}=1+k^2/m^2$, the two positive static spectral measures acquire factors $(1+\eta_i k^2/m^2)^2$ for $\eta_0=b/(3a+b)$ and $\eta_2=1$. Here we absorb the static coefficients into the measures and assume $3a+b\ne0$. At cancellation the scalar exchange starts at $k^4$ and drops out of both $F$ and $W$. Contact terms vanish at $R>0$.

The static force bound survives with the joint threshold. Differentiating the factors yields the correction $-2\sum_i\int (\eta_i/m^2)dK_{R,i}(0)$ to $W$, with $dK_{R,i}(0)$ the positive contributions to the static displacement kernel. Thus

$$
 \left|\frac{W}{RF}-\frac{U_R(0)}{2RF}\right|
 \le \frac{2\max_i|\eta_i|}{(MR)^2}.
$$

In particular, this ratio $W/(RF)$ still tends to zero, but the scalar crossover at $MR=2$ need not persist. Velocity-dependent couplings, resolved dipole sizes, nonperturbative higher exchanges and screening require separate analysis. A gap controls two **fixed finite** reflected loops through their vacuum transfer measure. Taking their time extent to infinity inside a logarithm needs additional uniform control. The weak-source mixed derivative above avoids making that exchange of limits. With dynamical fundamentals one must resolve static-light states before identifying an excited string, and light hadrons can set the neutral threshold.

### What the measurements already provide

The [Wilson endpoint prescription, §§1–2](https://github.com/arivero/qcdstring/blob/2b298684df13a109d68bc49e6234fafbc2e6b33f/outputs/2025-where-the-flux-lives/moving-endpoints.md) supplies the static rotation identity and string kernel. The [velocity potentials, equations (8)–(10)](https://github.com/arivero/qcdstring/blob/2b298684df13a109d68bc49e6234fafbc2e6b33f/outputs/2025-where-the-flux-lives/quantum-displacement.md) give the one-polarization reading $W=-V_b-V_c/3$ on the Wilson side and leave its asymptotic normalization unsettled. [The midpoint analysis, §§8.1–8.3](https://github.com/arivero/qcdstring/blob/2b298684df13a109d68bc49e6234fafbc2e6b33f/outputs/2025-where-the-flux-lives/paper.md) distinguishes action profiles from matched stress and discusses screened references. The 1.2 fm profile there cannot substitute for the stress integral. [The separate finite-probe comparison](https://github.com/arivero/qcdstring/blob/2b298684df13a109d68bc49e6234fafbc2e6b33f/outputs/2025-where-the-flux-lives/three-length-response.md#two-neutral-probes) projects the translation of the whole contour. Here $k$ drives its displacement. [QCDString 19](https://github.com/arivero/qcdstring/issues/19) concerns the source dictionary and [YM-gap 14](https://github.com/arivero/ym-gap/issues/14) distinguishes the two sectors.

## An explicit SU(3) example on a small spatial circle

Here $x$ will denote distance along a long string, $z$ distance across it and $y$ the compact direction. We change from ordinary four-dimensional Yang–Mills to its semiclassical centre-stabilized relative. The reduction and the string boundary condition follow [Ünsal and Yaffe, section 3](https://arxiv.org/abs/0803.0344) and [Poppitz and Shalchian, Eqs. (2.40), (2.49)–(2.51) and (3.4)–(3.7)](https://arxiv.org/abs/1708.08821). We define all coefficients by the action below. The elementary small-fluctuation mass $m$ in this section and the neutral vacuum edge $M$ in the preceding section are different quantities.

The two light modes of the compactified theory are called dual photons. They carry opposite nonzero charges under the zero-form centre associated with the circle. An insertion local in four dimensions and neutral under that centre cannot create either by itself. A gauge-invariant probe winding around the circle can carry centre charge. A pair of elementary modes can have total charge zero. This is a useful distinction between the states probed by a local neutral source and by an extended object. See [Aitken, Cherman, Poppitz and Yaffe, sections 3, 5 and 8](https://arxiv.org/abs/1707.08971).

The fundamental kink and tension are known. We study the second fluctuation direction, its reflection selection rule and the change in tension when the profile is allowed to relax at a constant vacuum angle.

**Result.** In this leading small-circle theory even neutral sources exchange two free massive quanta. A fundamental string has a reflection-odd localized mode with $M_b^2/m^2=(\sqrt{33}-1)/6$, alongside its translation mode. A constant vacuum angle probes the whole odd Hessian. At fixed fugacity and stiffness the predicted curvature satisfies
$$
 0.081443<-\sigma_{\rm str}''(0)/\sigma_{\rm str}(0)<0.081444.
$$

### Geometry and classical charge

Use three large Euclidean coordinates $(\tau,x,z)$ and a small **spatial** circle $y$. A long fundamental rectangle lies along $(\tau,x)$, with $z$ the noncompact normal. The assumed reduced action on $\sum_i\sigma_i=0$ is
$$
 S_\theta=\int d^3r\,\left\{\frac{K}{2}\sum_i(\partial\sigma_i)^2
 +\zeta\sum_{i=1}^3[1-\cos(\Delta_i+\theta/3)]\right\},
 \qquad \Delta_i=\sigma_i-\sigma_{i+1},\quad \sigma_4=\sigma_1.
$$
Here $K>0$ has mass dimension one, $\zeta>0$ dimension three. The common phase assumes equal elementary topological charges $1/3$, fixed center-symmetric holonomy and the branch continuous through zero. Use $m^2=3\zeta/K$, $m/K\ll1$, $m$ much smaller than the omitted heavy masses. Resolve only the circle zero modes. Operators are three-dimensional, with any circle integration already included.

At $\theta=0$ impose the lifted winding $2\pi\rho_1$, $\rho_1=(2,-1,-1)/3$. Then
$$
 \sigma=\rho_1 q,\quad q=4\arctan e^{m(z-Z)},\quad
 \Delta=(q,0,-q).
$$
This is a global minimum for that winding. In fact $\sum\sigma_i'^2=\sum\Delta_i'^2/3$, so dropping the constraint on the differences gives three sine-Gordon lower bounds, saturated simultaneously for windings $(1,0,-1)$. Each unit winding costs $8\sqrt{K\zeta/3}$. Hence
$$
 \sigma_{\rm str}=16Km/3=16\zeta/m.
$$

$$
 O=\partial_\zeta{\cal L}=\sum_i(1-\cos\Delta_i),\quad
 P(z)=O_{\rm kink}-O_{\rm vac}=4\,\operatorname{sech}^2(m(z-Z)).
$$
Its integral $I_0=8/m=\partial_\zeta\sigma_{\rm str}|_K$ follows also by stationarity. The tension density is $2\zeta P$.

### The odd bound fluctuation

Use $u=m(z-Z)$, $h(u)=\operatorname{sech}^2u$, $e_\parallel=(2,-1,-1)/\sqrt6$, $e_\perp=(0,1,-1)/\sqrt2$. Expand $\sigma=\sigma_{\rm cl}+K^{-1/2}\sum e_i\eta_i$. The quadratic potential is the weighted cycle Laplacian with edge weights $(\cos q,1,\cos q)\zeta/K$. The eigenvalues before adding the transverse kinetic term are $m^2\cos q$ and $(\zeta/K)(2+\cos q)$. Including the kinetic term gives
$$
 H_\parallel=m^2[-\partial_u^2+1-2h],\quad
 H_\perp=m^2{\cal L},\quad {\cal L}=-\partial_u^2+1-\tfrac23 h .
$$
The parallel mode has the translation zero mode proportional to $\operatorname{sech}u$. Write $\beta(\beta+1)=2/3$ with $\beta=(\sqrt{33}-3)/6$. Factor
$$
 {\cal L}=A^\dagger A+1-\beta^2,\qquad A=\partial_u+\beta\tanh u .
$$
Its partner is $-\partial_u^2+1+\beta(1-\beta)h\ge1$. There is precisely one bound eigenfunction,
$$
 \psi_b(u)=\frac{\operatorname{sech}^{\beta}u}{\sqrt{\mathrm B(1/2,\beta)}},
 \qquad M_b^2=m^2(1-\beta^2)=m^2(\sqrt{33}-1)/6 .
$$
The continuum begins at $m^2$. The parallel statement follows by the same factorization with $\beta=1$.

**Symmetry and Wilson trace.** Interchanging indices 2 and 3 fixes the first kink and negates $e_\perp$. A physical origin of this reflection in the compactified theory requires an unbroken reflection $y\mapsto-y$ of the compact coordinate, including stabilization and probe. Choose the fixed holonomy $\Omega=\operatorname{diag}(1,\omega,\omega^*)$, $\omega=e^{2\pi i/3}$. Reflection inverts $\Omega$. Returning to the original ordering exchanges labels 2 and 3 while the field strength with both indices noncompact has no intrinsic sign under this reflection. Dualization with the fixed three-dimensional orientation gives $P_{23}\sigma$, up to a compact vacuum shift. A Weyl relabeling alone changes the holonomy labels too and does not by itself furnish a physical selection rule. Ordinary charge conjugation gives $-P_{23}\sigma$ in this convention. Longitudinal reflection combined with charge conjugation acts by $P_{23}$ and $x\to-x$, so the bound amplitude at zero longitudinal momentum is odd under that operation too.

The zero-form center transformation associated with the circle cycles the three weights after restoring the eigenvalue order. A nonwinding fundamental rectangle on the reflection-fixed slice is invariant. The three saddles and their Hessians are related by this cycle. The odd insertion below is cyclically invariant, so each saddle gives exactly the same two-point residue. Dividing by the traced loop normalizes the sum. A one-point function vanishes. The static traced loop by itself cannot excite a single odd mode. Equivalently, of the three rotated bound modes the cyclic singlet is odd under the reflection, while the cyclic singlet made from the three displacement modes is even. Pure displacements cannot saturate an odd, center-neutral correlator. This argument assumes the equal-weight saddle expansion. A single weight specifies a semiclassical boundary condition in a fixed holonomy frame, rather than a separately gauge-invariant colour measurement.

### The angular insertion and its residue

With the common $\theta/3$ deformation the potential contribution to the local angular insertion is
$$
 Q_\theta=\left.\partial_\theta{\cal L}_{\rm pot}\right|_0
 =\frac{\zeta}{3}\sum_i\sin\Delta_i,\qquad
 Q_\theta(\sigma_{\rm cl})=0,\qquad
 \nabla_\sigma Q_\theta(\sigma_{\rm cl})=\frac{2\sqrt2\,\zeta}{3}h(u)e_\perp .
$$
There is no linear displacement coupling. In the vacuum the linear terms cancel and the leading term is cubic. At separated points its normal-ordered free covariance is $\zeta^2 D_m(r)^3/(3K^3)$ with $D_m(r)=e^{-mr}/(4\pi r)$ because the difference-field covariance matrix is $(3\delta_{ij}-1)D_m/K$.

Let $U_b(z)=\sqrt m\,\psi_b(m(z-Z))$ and $\eta_\perp=U_b(z)\varphi(\tau,x)+\cdots$. The action for $\varphi$ has canonical two-dimensional kinetic term. The pole part at parallel Euclidean momentum $p$ is
$$
 {\langle Q_\theta(z)Q_\theta(z')\rangle}_{b}(p)
 =\frac{8\zeta^2}{9K}\,
 \frac{h(u)U_b(z)\,h(u')U_b(z')}{p^2+M_b^2}.
$$
The position-space propagator is $K_0(M_b d)/(2\pi)$ at nonzero parallel separation $d$. Integrate both transverse coordinates and use the connected string correlator minus vacuum at finite transverse cutoff, extending the cutoff only after subtraction. The predicted pole residue is
$$
 \frac{Z_\theta}{\sigma_{\rm str}m^2}
 =\frac{\mathrm B(1/2,1+\beta/2)^2}{54\,\mathrm B(1/2,\beta)} .
$$
Integrating removes rigid shifts in the leading profile. At finite transverse momentum the ratio of a single transition profile to its zero-momentum value is
$$
 \frac{\Gamma(1+\beta/2+ik_z/(2m))\Gamma(1+\beta/2-ik_z/(2m))}{\Gamma(1+\beta/2)^2}.
$$
This residue concerns the displayed matched source. A microscopic space-dependent vacuum angle can generate additional derivative couplings. If $S_E\supset-i\int\theta q_E$, then the noncontact part of the Euclidean $q_E$ covariance has the opposite sign from the effective $Q_\theta$ covariance. The physical norm uses the corresponding reflection sign. Differentiating twice also generates a local term. The constant-angle result below avoids gradient matching.

### Vacuum-subtracted constant-angle sum rule

Assume fixed $K,\zeta$, no competing branch switch and the same winding for small $\theta$. A shift $\theta\mapsto\theta+2\pi$ can be accompanied by adding $(-2\pi/3,0,2\pi/3)$ to the dual scalars, moving both vacuum lifts together and preserving the winding. Only a neighborhood of zero is used below. The homogeneous vacuum stays stationary at zero because the sum of the three differences vanishes identically. Fix the translation mode. The Hessian on its complement is positive with gap at $\theta=0$, so the nearby pinned branch is differentiable. The mixed source is entirely transverse. The direct second derivative of the tension at frozen profile is $-\zeta I_0/9=-\sigma_{\rm str}/18$ after vacuum subtraction. Relaxing the minimizer subtracts the source–inverse-Hessian–source contraction $8\zeta^2 I/(9Km^3)$. Thus
$$
 -\frac{\sigma_{\rm str}''(0)}{\sigma_{\rm str}(0)}
 =\frac{1}{18}+\frac{I}{54},\qquad I=\langle h,{\cal L}^{-1}h\rangle_{L^2(du)} .
$$
In particular, for $b=|\langle h,\psi_b\rangle|^2=\mathrm B(1/2,1+\beta/2)^2/\mathrm B(1/2,\beta)$ and $I_b=b/(1-\beta^2)$,
$$
 I_b\le I\le I_b+4/3-b,\qquad
 I_b/54=\frac{Z_\theta}{\sigma_{\rm str} M_b^2}.
$$
This follows from the continuum lower bound one and $\int h^2du=4/3$. The pole accounts for a fraction of the relaxation term, not the direct contact term.

**Explicit resolvent.** Put $x=\tanh u$ and solve ${\cal L}Y=h$. Division by $1-x^2$ gives
$$
 \left[-\partial_x(1-x^2)\partial_x+\frac{1}{1-x^2}-\frac{2}{3}\right]Y=1,
 \qquad I=\int_{-1}^1 Y\,dx .
$$
Use the finite-energy endpoint condition. The energy form before subtracting $2/3$ is $\int[(1-x^2)|Y'|^2+|Y|^2/(1-x^2)]dx$, exactly the original free $H^1(du)$ norm. The associated Legendre functions $P_l^1=-\sqrt{1-x^2}P_l'$ diagonalize the unshifted operator with eigenvalues $l(l+1)$, $l\ge1$. Their span is dense since the derivatives span all polynomials and the weight is nonzero inside. They have norm squared $2l(l+1)/(2l+1)$. Even $l$ drop out by parity. For $l=2n+1,\ c_n=\binom{2n}{n}/4^n$, integration by parts and the recurrence for $xP_l$ give
$$
 \int_{-1}^1P_l^1(x)\,dx
 =-\int_{-1}^1\frac{xP_l(x)}{\sqrt{1-x^2}}dx=-\pi c_n^2\frac{l}{l+1}.
$$
Here $\int_0^\pi P_{2n}(\cos v)\,dv=\pi c_n^2$, from the constant Fourier component of the generating function $(1-te^{iv})^{-1/2}(1-te^{-iv})^{-1/2}$.

Consequently
$$
 I=\sum_{n\ge0}\frac{w_n}{l(l+1)-2/3},\qquad
 w_n=\frac{\pi^2 c_n^4 l(2l+1)}{2(l+1)^3},\quad l=2n+1.
$$
By Parseval the $w_n$ sum to two. The remaining tail after $N$ is bounded by
$$
 0\le I-I_N\le \frac{2-\sum_{n=0}^N w_n}{(2N+3)(2N+4)-2/3}.
$$
Taking $N=8$ and $9.86960<\pi^2<9.86961$ gives $1.39794<I_8<1.39796$, $\sum_{n=0}^8 w_n>1.9965$, and hence $1.39794<I<1.39797$. This gives the curvature interval above. In the convention $\sigma(\theta)/\sigma(0)=1+s_2\theta^2+\cdots$ the coefficient is half the signed curvature, $s_2\simeq-0.040722$. Independent angle dependence of stiffness, fugacity, holonomy or higher harmonics can change it.

### Vacuum exchange and a shape test

For the two canonical vacuum fields $\phi$, $O=3\phi^2/(2K)+\cdots$. The connected free-field Wick contraction at nonzero separation is
$$
 G_O(r)=\frac{9}{K^2}D_m(r)^2,\qquad
 \frac{\sigma_{\rm str}^2G_O(r)r^2e^{2mr}}{m^4 I_0^2}=\frac{1}{4\pi^2}.
$$
This is a two-propagator contribution. For two weak scalar lines $+\sum g_i\int d\tau\,O$ a separation $R$ apart, the mixed static energy after self-energy subtraction is
$$
 V_{12}(R)=-\frac{9g_1g_2}{8\pi^2K^2 R}\operatorname{Ki}_1(2mR),\qquad
 \operatorname{Ki}_1(x)=\int_0^\infty \frac{e^{-x\cosh u}}{\cosh u}du
 =\int_x^\infty K_0(v)\,dv.
$$
Use $\tau=R\sinh u$. At large $mR$ the free result gives
$$
 V_{12}\sim-\frac{9g_1g_2 e^{-2mR}}{16\pi^{3/2}K^2\sqrt m\,R^{3/2}}.
$$
Like sources attract. The first-order energy of one such weak probe near a pinned string shifts by $gP(z)$, with the sign of $g$. Integrating the vacuum kernel over a uniform two-dimensional sheet gives $9E_1(2m|z|)/(8\pi K^2)$, where $E_1(u)=\int_u^\infty e^{-v}dv/v$. Its tail contains an extra factor $1/|z|$ compared with $P$. The winding condition for a fundamental rectangle differs from linear superposition of neutral scalar sources.

For the centered profile the normalized Fourier factor is $X/\sinh X$, $X=\pi k_z/(2m)$. Expanding its logarithm gives
$$
 {\rm Var}_{\rm core}=\frac{\pi^2}{12m^2},\qquad
 \kappa_{4,{\rm core}}=\frac{\pi^4}{120m^4}.
$$
The weak-exchange mass parameter $\mu=2m$ therefore obeys $\mu^4\kappa_4=2\pi^4/15$ at this order. A Gaussian shift of the center convolves the profile, preserving its area and fourth cumulant. Its variance adds. For a long open string with one free noncompact displacement and Dirichlet ends the midpoint contribution is $\log(L/L_0)/(2\pi\sigma_{\rm str})$ at leading order. Indeed the equal-time oscillator sum is $\sum_{n\ {\rm odd}}1/(\pi\sigma_{\rm str}n)$ up to a matching cutoff of order $L/L_0$. The separation of a constant width and the short-scale cutoff needs matching. A freely translated infinite kink has no normalized center distribution. Pin it, measure relative to its center, or retain finite endpoints. Non-Gaussian broadening and intrinsic profile corrections can change $\kappa_4$.

### Limits and failure modes

Take an effectively infinite Euclidean time extent to project the static state at each fixed $L$. The central strip formulas apply far from all ends, with $mL\gg1$ and separations along the strip much smaller than the distances to the ends. Alternatively use the finite-strip spectrum with matched boundary conditions. A Dirichlet odd field, for example, has free energies $\sqrt{M_b^2+(j\pi/L)^2}$, $j\ge1$. The boundary condition for the odd mode is extra input. A temporal fit must resolve the separation from $m$ while controlling endpoint and discrete-level effects.

Use the leading semiclassical expansion at fixed scaled distances before taking large-distance asymptotics of its coefficients. At fixed nonzero coupling the lightest vacuum singlet can receive mass shifts or bind. [Aitken et al., Eq. (3.14) and section 8](https://arxiv.org/abs/1707.08971) discuss weak opposite-charge binding. The two-propagator formula is for the specified neutral insertion at leading order. A traced static dipole with degenerate internal weight states can also require degenerate perturbation theory before taking an infinite-time limit. Reflection forbids a decay to displacement modes alone under the stated assumptions. It allows odd modes accompanied by soft even phonons, whose threshold can coincide with the mode mass. The Gaussian pole is not an all-orders proof of an isolated quantum particle. Additional light compact excitations, explicit reflection breaking, unequal weights, screening or an unmatched microscopic angular source can invalidate particular tests. No decompactification limit or ordinary four-dimensional Yang–Mills inference follows here.

## Comparing the predictions to measurements

For a nonwinding fundamental Wilson rectangle $W$ of area $\mathcal A$, write $\langle X\rangle_W=\langle WX\rangle/\langle W\rangle$. With the microscopic convention $\exp(i\theta Q_{\rm top})$, differentiation at zero in a matched finite volume gives
$$
 \frac{d^2}{d\theta^2}[-\log\langle W\rangle_\theta]_{\theta=0}
 =\langle Q_{\rm top}^2\rangle_{W,c}-\langle Q_{\rm top}^2\rangle_c.
$$
Here $c$ subtracts the squared mean. Use a common topological-charge prescription including contact terms, subtract before taking the large-volume limit, and separate perimeter and corner terms. Under control of the area limit and its first two derivatives, the difference divided by $\mathcal A$ tends to $\sigma_{\rm str}''(0)$. A negative result measures a deficit in the integrated topological response per area. It is not a negative squared norm. This measurement requires neither a local normalization for a varying vacuum angle nor a fit to a bound-state pole.

A separate measurement projects the compact-reflection-odd, centre-neutral channel of a long string extending in a **noncompact** direction. Use a transverse integral of the angular insertion and measure the connected two-point function along the string, subtracting its vacuum counterpart. Compare its energy with the elementary mass in the winding-sensitive sector. Vary the long length and the compact circumference independently and check the stability and matching of the operator. Infinite-length and weak-coupling extrapolations have different errors. Even a signal in the odd channel need not be an isolated pole once soft string excitations interact.

For context, [Bonanno et al., Eq. (3.6)](https://arxiv.org/abs/2402.03096) find $s_2=-0.0258(14)$ for ordinary four-dimensional pure $SU(3)$ in the convention $\sigma(\theta)/\sigma(0)=1+s_2\theta^2+\cdots$. The leading small-circle prediction here is about $-0.04072$. Their difference is a reason to follow the observable as the circle changes. A common numerical coefficient is not a consequence of continuity of the confining phase. Trace-deformed [vacuum topology](https://arxiv.org/abs/1807.06558) and [winding ground-state spectroscopy](https://arxiv.org/abs/2010.03618) measure different quantities.

The elementary sine-Gordon fluctuation calculation in [Aharony, Barel and Sheaffer, section 3.1](https://arxiv.org/abs/2412.01313) yields a translation mode in a one-field theory. The additional mode here uses the second Cartan direction. A massive relative-wall excitation was already found for the two-wall mechanism of [Anber, Poppitz and Sulejmanpasic](https://arxiv.org/abs/1501.06773). Its microscopic origin differs from the single-kink calculation. For another comparison, in centre-stabilized $SU(2)$ the leading result [of Ünsal, Eq. (4.26)](https://arxiv.org/abs/1201.6426) gives a tension proportional near zero to $\sqrt{\cos(\theta/2)}$. At rank two the profile can respond in a new direction. These observations motivate looking for both the odd fluctuation and its contribution to the static curvature. They do not identify it with the massive world-sheet resonance reported for strings in uncompactified four-dimensional gauge theory.
