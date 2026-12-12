# The flavour radius and the tunnelling doublet of a non-Abelian vortex

**QCDS-03/S1 · December 2003 · Supplement in the counterfactual QCD string series**

## Abstract

A magnetic vortex in a completely Higgsed two-flavour gauge theory can turn in an internal sphere. We calculate how that motion appears in the gauge-invariant scalar density across the string. In a classically tuned bosonic $U(2)$ theory the singlet and flavour squared radii both equal $6/(gv)^2$ at equal gauge couplings. In these mass units their slopes under a change of $e/g$ are $-10$ and $-2$, respectively, while the tension and angular inertia stay fixed. We obtain the singlet moment exactly for arbitrary positive couplings and order the two normalized tails at every radius. A spatial flavour twist selects two opposite orientations on a wound vortex. At large stiffness $K=2\pi/g^2$ and fixed scaled angle $h=K\theta$ the flavour triplet becomes a tunnelling line and a transverse pair. In that leading rotor limit at fixed $h=4$ as $K\to\infty$ the respective gaps in units $1/(KL)$ are $0.06254$ and $3.12080$. We derive an action bound for a transition with unrestricted spatial dependence in the two-derivative theory. We also specify how to separate the internal signal from translational recoil, which can exceed the gap itself. The prediction uses classical transverse matching and leading finite-volume quantization. It concerns a local magnetic string with physical flavour sources.

## 1. Looking for a coordinate inside a string

What would a detector have to measure to locate a string in an internal space? The electric string in [QCDS-00/1](../2000-twisted-electric-string/paper.md) can be placed on a three-sphere in a wrapped fivebrane construction. A twist of the spatial circle changes the energies of its angular excitations. A second question, the strength of the signal from an imposed metric strain, required specifying a probe in the interior. Propagation from a four-dimensional source to that probe was left open. The higher-charge example in [QCDS-01/S1](../2001-flux-sphere/paper.md) makes the problem particularly sharp. A source may see nearly none of an existing rotational line because it averages the profile over an extended carrier of flux.

This year two constructions of non-Abelian vortices have supplied an alternative experiment. A string in ordinary four-dimensional space can have a sphere of internal orientations because rotating the scalar condensate in its core changes *which flavour is depleted*. The position on that sphere can be read with the very fields appearing in the action. An independent perturbation of the theory changes the width of the core. Does it also change the energy of the angular line? If the energy stays fixed, is there a change in the matrix element by which we see it?

We choose an example with two scalar flavours and two vector masses. In the static field equations the trace and traceless parts of the gauge curvature are tied to the corresponding scalar densities. At equality of the masses the solution uses a single winding scalar and the other scalar stays at its vacuum value. Close to this point even the *sign* of the response of the unwound scalar is informative. It can rise above the vacuum value where its neighbour is depleted. Normalizing the two densities to the same integral reveals an ordering over the whole cross section. This helps distinguish a changing transverse distribution from a change of the total charge.

There is also a qualitative change in the slow motion compared with the three-sphere. One rotation of a two-sphere has two isolated fixed points. A classical orientation at either pole costs no gradient energy on the twisted spatial circle. A quantum vortex of finite length can change from one to the other. The gap for this motion can be small precisely when the corresponding flavour matrix element is largest. We will give a lower bound against all paths that try to lower the action by turning a short piece of string at a time. The bound is in the two-derivative angular field theory. We then calculate the prefactor of the splitting in its collective-coordinate limit.

The construction uses gauge fields to obtain an observable which in the geometric example was introduced as an external strain. There is a price. The charged object here is a magnetic vortex in a Higgs vacuum. Neither an exchange of the words electric and magnetic nor equality of some angular level ratios would map its sources to those of a confining theory of quarks. The distinction already arose in comparing the local vortex of [QCDS-92/1](../1992-scalar-doublet/paper.md) with its application to a dual monopole vacuum in [QCDS-95/S1](../1995-electric-string-corollary/paper.md). We will state precisely which measurements the present construction makes possible without any such map.

## 2. A local string with a flavour sphere

### 2.1. The magnetic charge and the vacuum

Two constructions available this year identify the orientational collective coordinate. [Hanany and Tong, §2](https://arxiv.org/pdf/hep-th/0306150#page=8) obtain a complex projective space from a unit vortex in $U(N)$ gauge theory. [Auzzi, Bolognesi, Evslin, Konishi and Yung, §§3 and 5](https://arxiv.org/pdf/hep-th/0307287#page=15) exhibit the rotated flux and obtain the kinetic functional for the two-sphere in a low-energy sector of supersymmetric gauge theory. We use the local bosonic problem with precisely two flavours. This lets us vary two penetration lengths separately and measure the internal coordinate with gauge-invariant four-dimensional fields.

Write $Q$ as a matrix with a gauge row and a flavour column. Our action in Minkowski signature $(+---)$ is
$$
 \begin{aligned}
 {\cal L}&=-\frac{(F_{\mu\nu}^0)^2}{4e^2}
   -\frac{\sum_a(F_{\mu\nu}^a)^2}{4g^2}
   +\mathrm{tr}\,(D_\mu Q)^\dagger D^\mu Q - V,\\
 V&=\frac{e^2}{8}\big(\mathrm{tr}\,Q^\dagger Q-2v^2\big)^2
     +\frac{g^2}{8}\sum_{a=1}^3
             \big(\mathrm{tr}\,\sigma_a QQ^\dagger\big)^2 .
 \end{aligned}
$$
In the second term the trace contains both $\sigma_a$ and $QQ^\dagger$. Let $T_0={\bf1}/2$, $T_a=\sigma_a/2$ with the Pauli matrices $\sigma_a$, and $\mathcal A_\mu=A_\mu^I T_I$, $I=0,1,2,3$. Then $D_\mu Q=\partial_\mu Q-i\mathcal A_\mu Q$ and $[D_\mu,D_\nu]Q=-iF_{\mu\nu}^I T_I Q$. The label 0 on a field strength refers to the central generator. Both couplings are positive and dimensionless. We have set the four-dimensional topological angles to zero.

With these normalizations the vacuum $Q=v{\bf1}$, $v>0$, gives vector masses $ev$ and $gv$. Indeed $\mathrm{tr}\,T_I T_J=\delta_{IJ}/2$, and the kinetic term of the vacuum field contributes $v^2\sum_I(A_\mu^I)^2/2$ before vector rescaling. Hermitian fluctuations $\delta Q=s^I T_I$ have canonical kinetic terms and the same two masses from the potential. The four anti-Hermitian variations are gauge directions. A flavour rotation of the vacuum can be cancelled by a gauge transformation. The physical global rotations survive in this diagonal action. There is no physical massless flavour boson propagating in the vacuum.

The relative coefficients of the quartic terms and gauge kinetic terms are a classical tuning. We use “BPS” for saturation of the resulting Bogomolny bound. The theory defined above contains no fermions. It also omits the extra flavours that can give extended cores with size parameters, a possibility explicitly distinguished in [the discussion preceding Eq. (3.1) of Auzzi et al.](https://arxiv.org/pdf/hep-th/0307287#page=14). The distinction matters both for the convergence of radial moments and for the vacuum of the fast fields on a circle. In making a weak-coupling prediction we fix the tuned coefficients at the scale of the massive fields. Radiative corrections need separate matching.

Consider a straight string along $x^3$ with finite energy per unit length in the plane $(x^1,x^2)$. At large radius the field tends to $v$ times a unitary matrix, with vanishing covariant derivative. The map of its determinant around the circle at infinity has integer winding. For a positive unit take $\mathrm{diag}(e^{i\varphi},1)$ as representative. Its central and traceless rotations both end at a minus sign after $2\pi$. Their product is single valued in the gauge group $U(2)=[U(1)\times SU(2)]/\mathbb Z_2$. With the chosen orientation
$$
 \int d^2x\,F_{12}^0=\oint \mathrm{tr}\,\mathcal A=2\pi .
$$
This charge is magnetic. A fundamental electric test charge can be screened by the Higgs fields. In a larger theory with suitable monopoles the magnetic tube may join a pair of monopoles. Neither the electric Wilson line of the monopole vacuum in [QCDS-95/S1](../1995-electric-string-corollary/paper.md) nor an identification of this magnetic unit with the fundamental electric charge of pure Yang–Mills theory is assumed here. The configuration we measure winds around an ordinary spatial circle and needs no localized sources at its ends.

### 2.2. First-order equations and physical orientations

Let $e_0=e$, $e_a=g$ and $\mu_I=\mathrm{tr}\,T_I(QQ^\dagger-v^2{\bf1})$. Integration by parts in the transverse plane gives the tension
$$
 T=v^2\int F_{12}^0\,d^2x+
 \int d^2x\left\{
       \|(D_1+iD_2)Q\|^2+
       \sum_I\frac{(F_{12}^I+e_I^2\mu_I)^2}{2e_I^2}
                         \right\},
$$
where $\|M\|^2=\mathrm{tr}\,M^\dagger M$. The cross term of the first square integrates to $-\int \mathrm{tr}(F_{12} QQ^\dagger)$, with $F_{12}$ the matrix curvature. The magnetic squares restore that trace and leave the central boundary term displayed above. The boundary calculation uses regular fields before changing gauge. At saturation $T=2\pi v^2$, independent of the two vector masses.

Introduce a Hermitian projector onto the wound line,
$$
 P=\frac{{\bf1}+n_a\sigma_a}{2},\qquad n_an_a=1 .
$$
The rank-one projector identifies $S^2$ with $\mathbb{CP}^1$. A common rotation of colour and flavour acts on $P$ by conjugation. In a smooth gauge at the origin the solution has the form
$$
 \begin{aligned}
 Q_{\rm reg}&=A(r)e^{i\varphi}P+B(r)({\bf1}-P),\\
 \mathcal A_{\rm reg}&=\left[(1-F(r))T_0+
                         (1-G(r))n_a T_a\right]d\varphi .
 \end{aligned}
$$
Here $A,B$ are nonnegative scalar amplitudes with mass dimension one, and $F,G$ are dimensionless gauge profiles. Rotate the fields on the punctured plane by $e^{-i\varphi P}$ on the left. The singular gauge representative becomes
$$
 Q=A P+B({\bf1}-P),\qquad
 \mathcal A=-[F T_0+G n_a T_a]\,d\varphi .
$$
It is useful at infinity because $Q$ tends to the same constant at every orientation. The magnetic curvature at the origin is evaluated in the smooth patch. In particular differentiating a singular gauge potential as an everywhere defined distribution would add a fictitious point flux.

The vanishing of the squares gives, with primes denoting $d/dr$,
$$
 \begin{aligned}
 2r A'&=(F+G)A,&\qquad 2r B'&=(F-G)B,\\
 -2F'&=e^2 r S,& -2G'&=g^2 r D,\\
 S&=2v^2-A^2-B^2,& D&=B^2-A^2 .
 \end{aligned}
$$
The boundary values are $F(0)=G(0)=1$, $F(\infty)=G(\infty)=0$, $A(0)=0$ and $A(\infty)=B(\infty)=v$. Regularity gives $A=a_1r+O(r^3)$ and $B=B_0+O(r^2)$ with $a_1,B_0>0$. These are the equations of [Auzzi et al., Eqs. (3.7)–(3.10)](https://arxiv.org/pdf/hep-th/0307287#page=16) on the local $(1,0)$ solution, with $e=g_1/\sqrt3$, $g=g_2$ and $v^2=\xi$ in the notation used there. We keep $e/g$ free. Positivity of each amplitude at finite $r>0$ follows from the first two equations and the positive boundary values at infinity. For $e=g$ the embedded Abelian solution has $B=v$ and $F=G$.

A right null vector of $Q_{\rm reg}(0)$ spans the line $P$. Multiplication by a nonsingular gauge transformation on the left cannot alter that line. In terms of fields that can be observed without choosing a colour frame, define
$$
 S=2v^2-\mathrm{tr}\,Q^\dagger Q,\qquad
 D_a=-\mathrm{tr}\,(\sigma_a Q^\dagger Q).
$$
They give exactly the $S$ above and $D_a=D n_a$. In particular the opposite poles of the sphere interchange the flavour of the wound component. Identifying them would lose the sign of a measurable operator.

### 2.3. What other coordinates can be slow?

We assume the smooth unit solution with the radial data of Section 2.2. The computations below construct its profiles numerically. We need neither a classification of all finite-energy solutions nor a uniqueness assertion about other branches. For fluctuations we use the regular finite-energy domain in the smooth gauge patches, fixing the asymptotic vacuum and dividing by regular gauge variations. We take the self-adjoint operator associated with the closure of the nonnegative quadratic form on smooth localized variations. This choice excludes independent point interactions at the core. We assume a regular gauge slice for the linearized problem and the usual massive essential threshold of the asymptotic Higgs vacuum.

It is useful to check the local zero-mode count in the presence of the two kinetic coefficients. At a saturating field the quadratic energy in a fixed topological sector is the norm squared of the linearizations of the first-order equations. A normalizable zero mode therefore solves all those linear equations. Fix the centre and the line $P$ at the zero of the determinant. This removes two real translations and two real rotations. We show that a residual variation is pure gauge.

On the punctured plane put $X=\delta Q\,Q^{-1}$. In the smooth patch the column of $Q$ along $P$ has a simple zero proportional to $x^1+i x^2$, and the other column is nonsingular. The variation of the first column vanishes at the origin once the centre and kernel have been fixed. Thus $X$ is bounded there. To see the separation into these four real data explicitly, at the origin the variation of the wound column parallel to its original colour line is an arbitrary complex displacement of the simple zero. Its variation in the other colour line can be cancelled by varying the complex kernel direction because the second column does not vanish. The variations obtained by translations and rotations realize just these changes. The linearized complex equation gives $\delta\mathcal A_+=-i D_+ X$, with $+=1+i2$ and the derivative on $X$ in the adjoint. This equation holds weakly across the puncture since the boundary term of a bounded field is $O(r)$. Local elliptic regularity of $D_+$ in the smooth frame then makes the extension regular.

The anti-Hermitian part of $X$ is an infinitesimal gauge transformation. Write its remaining Hermitian part as $Y=Y^I T_I$. Hermiticity of the connection gives $\delta\mathcal A_1=D_2Y$, $\delta\mathcal A_2=-D_1Y$. The magnetic variations are $-D_iD_iY$ and the moment variations are $\mathrm{tr}\,T_I\{Y,QQ^\dagger\}$. Multiply each of the linearized magnetic equations by $Y^I/e_I^2$, integrate and add. One obtains
$$
 0=\int d^2x\,\left[
     \sum_{i,I}\frac{|(D_iY)^I|^2}{e_I^2}
                    +2\,\mathrm{tr}\,(Y^2 QQ^\dagger)\right].
$$
The weights are invariant under the adjoint action. At infinity $Q$ is invertible with singular values bounded away from zero, so a localized variation permits the integration by parts, alternatively with cutoffs tending to infinity. Both terms are nonnegative, and the second excludes any nonzero $Y$ off the core. This proves the claimed count around the smooth unit solution. It uses full rank away from a single simple zero and would require revision for a rectangular Higgs matrix.

With a background gauge condition the transverse fluctuation problem is elliptic and tends, in the vacuum gauge at infinity, to massive free fields. The deviations there vanish exponentially at fixed positive couplings. The essential spectrum of the physical mass-squared problem thus starts at a positive mass squared. This follows by cutting off a compact core, on which the elliptic resolvent gains derivatives and has compact inclusion into square-integrable fields, and comparing the exterior to the vacuum operator. Local frame changes at the centre do not change this comparison. The longitudinal gauge component along the static string at zero worldsheet momentum adds a positive covariant gradient and Higgs mass form. It has no zero mode by the same full-rank argument. For a fixed finite coupling ratio there may be localized positive levels below the bulk masses, as in the Abelian problem of [QCDS-91/S1](../1991-vortex-pseudoscalar/paper.md). We require energies small compared with the first such level as well. In units $gv$, the classical transverse operators depend only on $e/g$. Their gap above the collective coordinates can therefore be kept finite in these units along the weak-coupling limit at fixed ratio. We make no claim of a uniform bound when one coupling is sent to zero relative to the other.

## 3. Solving the gauge constraint in motion

### 3.1. The horizontal field

Let $\alpha=0,3$ and allow the projector to vary with $x^\alpha$. Merely substituting $P(x^\alpha)$ in the static solution gives a divergent kinetic energy at the origin in singular gauge. The colour connection along the tube must follow the rotating singular frame. Write the compensating field as
$$
 \mathcal A_\alpha=-i(1-u(r))[\partial_\alpha P,P],
 \qquad u(0)=0,\quad u(\infty)=1 .
$$
Here $u$ is the part of the change that remains in the angular magnetic derivative. At the origin the compensator cancels the rotation of the singular transverse potential. At infinity its vanishing is required by the nonzero vacuum field. This expression depends directly on the projector. A change of the phase of a vector spanning its range has no effect.

A check of the gauge constraint must include all components of the connection. For each velocity the kinetic functional to minimize is
$$
 \int d^2x\left[
   \sum_{i,I}\frac{|\partial_\alpha A_i^I-(D_i\mathcal A_\alpha)^I|^2}{2e_I^2}
       +\|\partial_\alpha Q-i\mathcal A_\alpha Q\|^2\right].
$$
We have written the positive norm for one derivative. For time it gives Gauss law, and for a spatial gradient it gives the static relaxation at this order. The second variation in a change $a$ of $\mathcal A_\alpha$ is a sum of the gauge gradient norm and $\|aQ\|^2$ with positive factors. It has no kernel for the homogeneous boundary conditions. It suffices to find a stationary field with respect to arbitrary variations.

At a given worldsheet point choose $P=\mathrm{diag}(1,0)$ and denote $(\partial_\alpha P)_{12}$ by $t$. Then $|t|^2=(\partial_\alpha n)^2/4$ for the single derivative. The background angular matrix is diagonal and independent of $\varphi$, and the source of the constraint is off diagonal and independent of $\varphi$. In particular $\partial_\alpha Q$ and $\partial_\alpha\mathcal A_\varphi$ have zero diagonal. The constraint separates into angular Fourier modes and into diagonal and off-diagonal entries. In the $12$ entry the angular covariant derivative is $\partial_\varphi+iG$, so its squared norm in the invariant mode contributes $G^2/r^2$. The scalar mass matrix in the constraint is the anticommutator with $QQ^\dagger$ and acts on both off-diagonal entries with the same real multiplier. The only possible driven component is proportional to $it$ in the $12$ entry. Indeed the entries of the trial field and the induced derivatives are
$$
 \begin{aligned}
 (\mathcal A_\alpha)_{12}&=i(1-u)t,\qquad
 (F_{\alpha\varphi})_{12}=-G u t,\\
 (D_\alpha Q)_{12}&=(A-uB)t,\qquad
 (D_\alpha Q)_{21}=(uA-B)t^* .
 \end{aligned}
$$
A real multiple of $t$ added to the $12$ entry of the connection produces imaginary relative changes in both matter derivatives and in $F_{\alpha\varphi}$. Its linear term therefore vanishes. The colour singlet, the traceless diagonal field, the orthogonal complex component and all other Fourier modes obey homogeneous equations. For variations of the same regular physical fields their homogeneous quadratic forms exclude nonzero solutions. This justifies reducing the full constraint to the single real $u$.

### 3.2. A boundary value for the norm

The orientational action following from the two positive norms, with the time and spatial signs restored, is
$$
 \begin{aligned}
 S_{\rm or}&=\frac K2\int dx^0 dx^3\,\partial_\alpha n\cdot\partial^\alpha n,\qquad
 K=\frac{2\pi}{g^2}\,\mathcal I,\\
 \mathcal I&=\int_0^\infty r\,dr\left[
 (u')^2+\frac{G^2u^2}{r^2}
        +\frac{g^2}{2}\big((A-uB)^2+(uA-B)^2\big)\right].
 \end{aligned}
$$
For example $\mathrm{tr}\,F_{\alpha\varphi}^2=2G^2u^2|t|^2$ supplies the second term. The factor of $2\pi$ comes from the spatial azimuth. The central field strength has no direct orientational variation. Its effect on the integrand enters via the two scalar amplitudes and the solution for $G$. On putting $1-u$ equal to the longitudinal profile this is the functional in [Auzzi et al., Eq. (5.6)](https://arxiv.org/pdf/hep-th/0307287#page=31).

The equation of stationarity is
$$
 -u''-\frac{u'}r+\frac{G^2}{r^2}u+
          \frac{g^2}{2}\left[(A^2+B^2)u-2AB\right]=0 .
$$
The static first-order equations give $r(A/B)'=G(A/B)$. Substituting once more for $G'$ in its derivative shows that
$$
 u=A/B
$$
solves the entire second-order problem with the required boundary values. The profile of the compensating potential is $1-A/B$. In this solution one off-diagonal component of $D_\alpha Q$ vanishes and the other has coefficient $-D/B$. The integrand including $r$ in $\mathcal I$ becomes
$$
 2G^2u^2/r+(g^2r/2)D(1-u^2)
       =-\frac{d}{dr}\left[G(1-u^2)\right].
$$
The bracket is one at the origin and zero at infinity. Thus $\mathcal I=1$ and
$$
 K=\frac{2\pi}{g^2}=\frac{T}{(gv)^2}.
$$
The equality holds for all positive $e/g$ on the classical profiles. It fixes a dimensionless stiffness from two independently measurable dimensionful parameters. For equal couplings the profile reduces to the embedded wound scalar divided by its asymptotic value, as suggested by the compensated rotations in [Hanany and Tong, Eqs. (2.10)–(2.11)](https://arxiv.org/pdf/hep-th/0306150#page=9).

Worldsheet derivatives of $\mathcal A_\alpha$ itself enter the action at higher order, since $F_{03}$ starts with two derivatives. Relaxations of the massive transverse profiles caused by slow motion also start at second derivative order and enter the action beyond the kinetic term by stationarity of the static solution. A spatially uniform orientation on a circle of length $L$ has inertia $KL$. At fixed $g,v$ the whole two-derivative prediction is insensitive to the central coupling. This does not imply that measurements performed at a point in the core are insensitive to it.

### 3.3. The current and the coordinate are different probes

The Noether current for the right variation $\delta Q=i Q T_a\varepsilon_a$ is
$$
 J^\alpha_a=2\,\mathrm{Re}\,\mathrm{tr}\big[(D^\alpha Q)^\dagger i Q T_a\big].
$$
We fix this representative by coupling a background flavour field to the derivative in the microscopic scalar action. A compensating constant gauge rotation in the vacuum makes the action on the orientation $\delta n=\varepsilon\times n$. In the diagonal frame choose $n$ along axis 3 and $\partial_\alpha n$ along axis 1. The $21$ entry of $i Q T_2$ is $-B/2$. For the exact gauge profile the $21$ entry of $D_\alpha Q$ is $-(D/B)\partial_\alpha n_1/2$. Their product and its conjugate give $D\,\partial^\alpha n_1/2$ with the Lorentz index raised. The components along axes 1 and 3 vanish. Rotation covariance gives at every point across the tube, to first order in worldsheet derivatives,
$$
 J_a^\alpha(r)=\frac{D(r)}2\,(n\times\partial^\alpha n)_a .
$$
Had we left the gauge field undetermined, the scalar coefficient would have been $(A^2+B^2-2uAB)/2$. The difference is measurable at finite radius.

Integrating the two magnetic equations fixes three normalizations,
$$
 \int d^2x\,S=\frac{4\pi}{e^2},\qquad
 \int d^2x\,D_a=\frac{4\pi}{g^2}\,n_a,\qquad
 \int d^2x\,J^\alpha_a=K(n\times\partial^\alpha n)_a .
$$
The last relation is the Noether current of the reduced action, providing a check on the metric without integrating its gauge and matter contributions separately. The middle one fixes an operator creating the orientational line. The first is a singlet and is blind to $n$ in a rigidly rotated static solution.

Although the same radial function occurs twice, the integrated charge and coordinate have different matrix elements. In a rotationally invariant singlet ground state the total charge annihilates the state. The vector $n_a$ instead takes the constant wave function to degree one on the sphere. A measurement of the susceptibility to a conserved charge and a measurement of a transition induced by $D_a$ must be distinguished. The latter is possible because the two independent columns of the Higgs field supply a physical flavour frame. Contracting a bare non-Abelian magnetic field with a fixed colour vector would depend on the gauge.

## 4. How widely is the flavour distributed?

### 4.1. A comparison at every radius

A normalized transverse distribution can be characterized by the fraction outside a circular aperture. The first-order equations identify these fractions exactly,
$$
 F(r)=\frac{e^2}{2}\int_r^\infty s\,S(s)\,ds,\qquad
 G(r)=\frac{g^2}{2}\int_r^\infty s\,D(s)\,ds .
$$
We now show that both densities are positive and that one of these fractions is larger than the other at *every* finite positive radius unless $e=g$.

First, the equation for $w=\log(A/B)$ is $\Delta_\perp w=-g^2 D/2$ away from the core. At a positive maximum we would have $D<0$ and hence a positive Laplacian there. Since $w$ tends to minus infinity at the origin and to zero at infinity, it is nonpositive. Interior equality is excluded by uniqueness of the regular ordinary differential equation at a point where $w=w'=0$. Thus $D>0$ at finite radius.

Put $U=A^2+B^2$. The scalar equations give
$$
 \Delta_\perp U=4[(A')^2+(B')^2]+\frac12\big(g^2 D^2-e^2 S U\big).
$$
The identity extends by continuity to the centre, where $U$ is smooth as a function of the two Cartesian coordinates. At any finite maximum with $U\geq2v^2$ the right side is strictly positive. As the limiting value is $2v^2$, this proves $S>0$. In particular both $F$ and $G$ decrease strictly from one to zero, and $B_0<\sqrt2\,v$. The unwound scalar can exceed $v$ without violating this bound.

Differentiation of the magnetic equations gives
$$
 F''-F'/r=\tfrac12e^2(UF-DG),\qquad
 G''-G'/r=\tfrac12g^2(UG-DF).
$$
For $H=F-G$ subtract these equations to obtain
$$
 H''-\frac{H'}r-\frac{e^2 U+g^2 D}{2}H
     =(e^2-g^2)A^2 G,\qquad H(0)=H(\infty)=0.
$$
For $e>g$ a positive interior maximum is impossible and equality to zero at an interior maximum is also impossible. For $e<g$ apply the same argument to $-H$. At equality the homogeneous equation excludes either sign. We conclude
$$
 \begin{array}{c|c|c}
  &\text{outside fractions at }r>0&\text{unwound amplitude at finite }r\\ \hline
 e>g& G>F & B>v\\
 e=g& G=F & B=v\\
 e<g& G<F & B<v .
 \end{array}
$$
The last column follows by integrating $2r B'/B=H$ inwards from infinity. The integrated normalizations alone would imply an overshoot somewhere for $e>g$, since $D-S=2(B^2-v^2)$ integrates to a positive number. The comparison equation proves monotonic relaxation from that overshoot and determines the order of the normalized tails even where both are small.

Every increasing function of radius with convergent expectation preserves this order on taking its average. Indeed the difference of the two averages of a smooth observable $l(r)$ is $\int_0^\infty l'(r)[G(r)-F(r)]\,dr$, in flavour minus singlet order, by integration by parts. A central detector with strictly decreasing positive sensitivity sees the reverse order after normalization. A Fourier component can oscillate in radius, so the argument fixes its initial slope and does not by itself order its response at arbitrary momentum.

### 4.2. Exact second moments

Denote normalized second moments by $R_S^2$ and $R_D^2$. They are $2\int rF\,dr$ and $2\int rG\,dr$ respectively. The two scalar equations also give
$$
 rS'=-2v^2F+FS+GD,\qquad
 rD'=-2v^2G+GS+FD .
$$
Multiply the first identity by $r$ and integrate. The left side is $-2\int rS\,dr=-4/e^2$. On the right $\int rFS\,dr=-(2/e^2)\int FF'\,dr=1/e^2$, and the analogous $GD$ term gives $1/g^2$. The result is a moment of the entire solution fixed by the two masses,
$$
 R_S^2=\frac{5}{(ev)^2}+\frac{1}{(gv)^2}.
$$
At $e=g$ this recovers the Abelian moment. In unit-mass coordinates the integral of $r^2 B_{\rm mag}$ for a single centred vortex is $12\pi$, with flux $2\pi$, in [Manton and Nasir, Eq. (4.36)](https://arxiv.org/pdf/hep-th/9809071#page=14). Their magnetic field is denoted here by $B_{\rm mag}$ to distinguish it from the scalar amplitude. The new comparison varies the two masses separately.

The $1/(gv)^2$ contribution survives even if the central vector is very heavy relative to the traceless vectors. This concerns the *normalized* singlet distribution. Its integral itself tends to zero if $e$ is taken large at fixed $g$. The identity is classical and assumes no strong-coupling extrapolation of the quantum theory.

For the other moment the cross terms keep one number depending on the radial solution. Write
$$
 W=\int_0^\infty (-F')G\,dr,\qquad
 \int_0^\infty (-G')F\,dr=1-W .
$$
The second equation follows from the values of $FG$ at the two ends. Integrating the $D'$ equation now gives
$$
 \begin{aligned}
 v^2R_D^2&=\frac{6}{g^2}+2\left(\frac1{e^2}-\frac1{g^2}\right)W,\\
 v^2(R_S^2-R_D^2)&=(5-2W)\left(\frac1{e^2}-\frac1{g^2}\right).
 \end{aligned}
$$
For two independent radii drawn from the normalized singlet and flavour distributions, $W$ is the probability that the flavour radius exceeds the singlet one. Thus $0<W<1$. Subtraction of $\int(-F')F=1/2$ and the strict comparison of the profiles give $W>1/2$ for $e>g$ and $W<1/2$ for $e<g$. This sharpens the bounds from positivity alone. In particular at $e/g=2$ we have $4.5<(gv)^2 R_D^2<5.25$, while $(gv)^2 R_S^2=2.25$. A radius inferred from the singlet alone would significantly underestimate the flavour extent.

### 4.3. Changing one coupling at fixed inertia

Keep $g,v$ fixed and put $\kappa=e/g$, $\delta=\kappa-1$, $x=gv r$. At $\delta=0$ the two dimensionless squared radii both equal six. The derivatives with respect to $\delta$ at zero are $-10$ for the singlet and $-2$ for the flavour. Only the value $W=1/2$ at equality enters these two predictions. One can go further and determine the first dependence of $W$ on the perturbation from the *single* embedded vortex at equality.

Use $\widehat S=S/v^2$, $\widehat S_0=\widehat S|_{\delta=0}$, $b=B/v$ in this calculation. The equation for the unwound field reads
$$
 \Delta_x\log b=\tfrac14(1-\kappa^2)\widehat S+
                  \tfrac12(b^2-1),\qquad
 \Delta_x=\partial_x^2+x^{-1}\partial_x.
$$
Consequently $w_1=\partial_\delta\log b|_0$ solves a free massive radial equation,
$$
 (-\Delta_x+1)w_1=\widehat S_0/2 .
$$
The term multiplying the unknown variation of $\widehat S$ vanishes at equality. Regularity at zero and decay at infinity specify the solution uniquely. The inverse kernel in measure $y\,dy$ is $I_0(\min(x,y))K_0(\max(x,y))$, the product of the regular and decaying modified Bessel functions. Its derivative jump follows from their Wronskian $-1/x$. Differentiability of the profiles here is the ordinary local response of the centred radial solution. The homogeneous linearization at fixed centre and fixed orientation has no physical zero mode by Section 2.3. Equivalently, the separate unwound linear equation above and the massive linearized embedded equation have positive radial operators with the imposed boundary data.

Since $G-F=-2x\partial_x\log b$, the derivative of $W-1/2=\int(-F')(G-F)\,dr$ acts only on this difference at equality. It yields
$$
 W_1=\left.\frac{dW}{d\delta}\right|_0
    =-\int_0^\infty x^2\widehat S_0\,\partial_x w_1\,dx
    =2\int_0^\infty xw_1^2\,dx .
$$
For the last equality insert $2(-\Delta_x+1)w_1$ in place of $\widehat S_0$. The radial gradient terms add up to the integral of $\partial_x[x^2(\partial_x w_1)^2]$ and both boundary values vanish. The mass term leaves the positive norm shown. Thus the response of the flavour radius is
$$
 (gv)^2R_D^2=6-2\delta+(3-4W_1)\delta^2+O(\delta^3).
$$
This coefficient offers a comparison of two different boundary problems. A free radial Green function acting on one embedded solution predicts a curvature that can also be measured by changing the coupling in the full nonlinear equations. The comparison through second order extends the originally registered moment test.

## 5. Transverse form factors and numerical tests

### 5.1. A local insertion in an angular measurement

The static transverse profile fixes the leading momentum dependence of the operator for an angular transition. Define the Fourier transform with respect to displacement from the centre of the string. At a fixed worldsheet point let $\mathbf p$ denote transverse momentum and $p=|\mathbf p|$. With $J_0$ the ordinary Bessel function,
$$
 \begin{aligned}
 \mathcal O_a(\mathbf p)
   &=\frac{g^2}{4\pi}\int d^2x\,e^{i\mathbf p\cdot\mathbf x}D_a(\mathbf x)
     =\mathcal F_D(p)n_a,\\
 \mathcal F_D(p)
   &=\frac{g^2}{2}\int_0^\infty r\,dr\,J_0(pr)D(r)
     =1-\frac{p^2R_D^2}{4}+O(p^4).
 \end{aligned}
$$
These equalities for the fields hold at leading order in slow derivatives. Use $e^2 S$ in place of $g^2 D$ for the normalized singlet transform $\mathcal F_S$. Their small-$p$ slopes follow from the azimuthal average of the exponential. The same transform $\mathcal F_D$ multiplies the worldsheet current in a Fourier measurement of $J^\alpha_a$. This is a property of the specified microscopic current and the first-order constraint. A different local operator with the same integrated charge could have a different slope.

For two low angular eigenstates $i,j$ connected by $n_a$, the ratio of squared matrix elements of the centred $\mathcal O_a(\mathbf p)$ at momentum $p$ and zero is $|\mathcal F_D(p)|^2$ at this order. A uniform average along the string can project onto its slow motion. In a spatially twisted experiment use the same local flavour frame along the circle for the insertion and for the angular wave functions. The result predicts the same ratio for all the low lines at a given polarization, even if an applied twist transfers strength from one line to another. At small momentum the ratio is $1-p^2R_D^2/2+O(p^4)$. A normalized, static singlet profile supplies a control with a separately predicted slope. In particular, changing the central vector mass at fixed $g,v$ changes the slopes while leaving the leading angular gaps intact.

There is an important qualification to a Fourier measurement. For a moving unpinned centre $\mathbf X$ the uncentred transform contains a phase $e^{i\mathbf p\cdot\mathbf X}$. The insertion can transfer ordinary momentum as well as rotate the vortex. Even the nonrelativistic recoil $p^2/(2TL)$ for the translational zero mode can be comparable to an angular gap $1/(KL)$ when $p\sim gv$. Use relative coordinates, for example by centring on the zero of the determinant in each transverse slice in the classical collective description. Alternatively isolate and subtract the known translational propagation and determine the effect of nonuniform displacements on the overlap. In a microscopic correlation function the prescription for locating the centre and the renormalization of the composite scalar operator belong to the measurement. Here the prediction is for the intrinsic profile in the first prescription. It is at tree matching, at small longitudinal frequency and wave number compared with the core gap. The source may have a transverse wavelength comparable to the core diameter. A weak insertion at that wavelength probes the shape without exciting a massive mode in the selected low-energy matrix element.

### 5.2. Profiles, projection and resolution

The [calculation](code/gauge.py) uses the dimensionless radius $x$ and scalar fields in units of $v$. First solve the four first-order equations by collocation in $\log x$. Set $F=G=1$ at the small end and $A=B=v$ at the large end. We use $(10^{-7},52)$ with residual tolerance $2\times10^{-8}$ and $(10^{-8},68)$ with tolerance $2\times10^{-10}$. At $\kappa=1/2$ the longer singlet tail matters. In a preliminary run ending at $x=40$ we obtained $20.999949$ for the singlet moment instead of 21. Extending the interval removes that discrepancy. The extra radial powers in a second moment make the tail test more sensitive than the integrated charge.

For the gauge projection solve the second-order Gauss equation again on a different grid, with 8192 and 32768 equal steps in $\log x$ for the two runs. For $t=\log x$ the differential part multiplied by $x^2$ in dimensionless units is $-\partial_t^2$ and the potential is $G^2+x^2(A^2+B^2)/(2v^2)$. Centre the second difference and invert the tridiagonal matrix with boundary data zero and one. The scalar ratio enters only in comparing the resulting solution. Evaluate the original norm functional, the current with coefficient $(A^2+B^2-2uAB)/2$ and the two moments by direct quadrature. Compute $W$ independently of the moment difference by integrating $e^2rSG/2$ in $r$. The results in the following table are dimensionless, with radii multiplied by $gv$ before squaring.

| $e/g$ | $B_0/v$ | $W$ | $(gv)^2 R_S^2$ | $(gv)^2 R_D^2$ | $\mathcal I$ |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.812260 | 0.330169 | 21.000000 | 7.981015 | 0.99999996 |
| 1 | 1.000000 | 0.500000 | 6.000000 | 6.000000 | 0.99999997 |
| 2 | 1.183610 | 0.638398 | 2.250000 | 5.042402 | 0.99999997 |

![Fractions of the normalized probes outside radius $r$. The common horizontal scale uses the traceless vector mass in all three theories. A common tension and orientational inertia allow distinctly different transverse profiles.](results/gauge.png)

The two normalized integrated scalar charges differ from one by less than $10^{-8}$ on the fine grid. The maximum absolute error of $u$ against $A/B$ decreases from below $1.2\times10^{-7}$ to below $9.4\times10^{-9}$. The current coefficient divided by $v^2$ agrees pointwise with $D/(2v^2)$ to $5.5\times10^{-9}$ on the finer grid. The moment residuals against the two integral formulas are below $5\times10^{-8}$ on the coarse runs and $3\times10^{-9}$ on the fine runs. These are comparisons of classical equations and their discretizations. The gauge solve uses the static profiles but is independent of the analytic gauge solution. The residuals test the constraint and moment identities on shared profiles. They do not bound the continuum error of the profiles or substitute for a moving solution of the full field equations.

The Green integral of Section 4.3 gives $W_1=0.23624123$ and the predicted quadratic coefficient $2.055035$. We evaluated its inner and outer integrals separately in their natural directions to avoid subtraction of a large growing Bessel contribution. Centred differences of the nonlinear solutions at $\kappa=1\pm d$ give the following checks. The last column is the second difference of the dimensionless flavour moment divided by $2d^2$.

| $d$ | Singlet slope | Flavour slope | Slope of $W$ | Flavour quadratic |
|---:|---:|---:|---:|---:|
| 0.04 | −10.032077 | −2.003155 | 0.236374 | 2.058012 |
| 0.01 | −10.002000 | −2.000197 | 0.236250 | 2.055221 |
| 0.0025 | −10.000125 | −2.000012 | 0.236242 | 2.055045 |

For a comparison at a finite transverse wave number, choose $p=gv/2$. The two normalized transforms and the factor multiplying the angular weight are

| $e/g$ | $\mathcal F_S(p)$ | $\mathcal F_D(p)$ | $\lvert\mathcal F_D(p)\rvert^2$ |
|---:|---:|---:|---:|
| 0.5 | 0.373008 | 0.627948 | 0.394318 |
| 1 | 0.707293 | 0.707293 | 0.500263 |
| 2 | 0.871503 | 0.749916 | 0.562374 |

The [printed calculations](results/gauge.txt) include two other wave numbers and the transform of the independently projected current. The distinction between a change in amplitude and a change in weight is sizable already at half a vector mass. At equal couplings the intensity happens to be close to one half at this momentum. The result is a numerical integral, with no identity requiring precisely one half. We turn now to the line positions and the weights at zero transverse momentum.

## 6. A spatial flavour rotation

### 6.1 Defining the sector

Let $y=x^3$ have period $L$ and take one magnetic winding through the transverse plane. A spatial translation through $L$ is accompanied by a global flavour rotation. In a trivialization that leaves the vacuum fixed, use the same constant matrix on the left as a gauge transformation. With $U=\exp(-i\theta\sigma_3/2)$ the boundary data can be written as

$$
 Q(y+L)=UQ(y)U^{-1},\qquad
 {\cal A}_\mu(y+L)=U{\cal A}_\mu(y)U^{-1}.
$$

The identification is understood also on the patches of the unit vortex. In a regular gauge the winding at large transverse radius transforms by the same conjugation. In a gauge with fixed vacuum there, the core patch must be transformed as well. A dynamical colour holonomy alone would be a different prescription. A gauge transformation acts trivially on $Q^\dagger Q$, whereas the imposed rotation acts on both its flavour indices. In particular $n_+=n_1+i n_2$ acquires the phase $e^{i\theta}$ and $z=n_3$ is periodic. The common centre at $2\pi$ acts trivially in these boundary data. We use $|\theta|<\pi$ so the smallest magnitude of a shifted Fourier momentum is unambiguous.

At either pole the whole static solution commutes with the identification. The energy remains $TL$ at the classical minimum. In fact the two-dimensional bound can be applied on every slice of a smooth static configuration with the prescribed asymptotics. The remaining squares in the energy are nonnegative, so a redistribution along the string cannot lower this value. Saturation requires a covariantly constant configuration along the string with zero mixed curvatures. In particular the gauge-invariant $D_a$ must be independent of $y$ in the covering description. At nonzero twist this leaves just the two poles of the unit orientation sphere. A gauge transformation cannot exchange the two matrices $Q^\dagger Q$ there. A flavour rotation by $\pi$ about a transverse axis, accompanied by reversal of $y$ to invert the twist, exchanges them. The background contains no term odd under this operation. We use the bosonic theory at zero topological angle throughout.

Let $m_g=gv$ and $m_e=ev$. Our finite-volume limit holds $e/g$ and $m_g L$ fixed, takes $K$ large and holds $h=K\theta$ fixed. One implementation keeps $m_g$ fixed as $v$ increases. Choose a long enough string to discuss its slow derivatives on the core scale. For a common numerical example $m_g L=12$ and $e/g$ ranges from $1/2$ to 2. At any fixed ratio the scale hierarchy needed below is

$$
 \frac{\max(1,|h|)}{KL}\ll \frac{2\pi}{L},
 \qquad
 \frac{\max(1,|h|)}{KL}\ll m_{\rm core},
 \qquad L\sqrt T\gg1 .
 \tag{1}
$$

Here $m_{\rm core}$ denotes the first positive scale transverse to the string after removing the collective directions. Bound states could make it smaller than either vacuum mass. For a fixed positive mass ratio in the local theory, the nonzero transverse frequencies at classical order scale with $m_g$, with coefficients independent of $K$. Condition (1) does not assume the lightest coefficient equals one. Extremely disparate couplings taken to a singular limit along with $K$ would require a new transverse analysis.

### 6.2 Retaining the uniform coordinate

Use a frame rotating about the third axis with rate $\theta/L$ along $y$. In the resulting periodic variables, again denoted by $n$, the leading angular Euclidean action is

$$
 S_E=\frac K2\int d\tau\,dy\,
 \left[|\partial_\tau n|^2+
 \left|\partial_y n+\frac{\theta}{L}\,\mathbf e_3\times n\right|^2\right].
 \tag{2}
$$

The coefficient of the connection is fixed by the transformation of the scalar matrix. The colour connection induced by the slow motion has already been minimized in Section 3. Adding a separately fitted screening factor in front of $\theta$ would change the physical identification. For a spatially uniform periodic field the action has inertia $KL$ and potential $K\theta^2(1-z^2)/(2L)$. The limiting dimensionless Hamiltonian is therefore

$$
 H_h=-\tfrac12\Delta_{S^2}+\tfrac12h^2(1-z^2).
 \tag{3}
$$

One unit of energy in (3) means $1/(KL)$. At this order terms independent of orientation can be discarded in a gap. In calculations of the absolute change in energy the constant $h^2/2$ must be retained. The rotation generators act on ordinary scalar wave functions on the sphere. The next paragraphs explain the conditions behind that choice.

First remove the two translation zero modes at fixed momentum. A centred string has a nondegenerate bosonic vacuum of nonzero oscillators at fixed orientation in the quadratic theory. The stabilizer of an orientation is now a circle, which *can* carry a one-dimensional charge. The group argument for the three-sphere in QCDS-00/1 does not rule out a monopole connection here. In the present theory one may quantize the constrained quadratic modes in real coordinates. There is a positive kinetic metric, a real potential and no term linear in velocities left by Gauss law. The oscillator vacuum is a positive Gaussian. Rotations preserving the background preserve this positive normalized function and cannot act by a nonzero phase. In a finite bosonic regulator the same real choice has vanishing Berry connection by differentiating its norm. This argument assumes an isolated vacuum and the ordinary single-valued quantization invariant under gauge transformations in the zero-angle sector. It would have to be reconsidered with fermion zero modes, a term first order in time, or a nontrivial phase for a large gauge transformation.

Next expand in nonzero spatial waves, with tangent displacement $\eta/\sqrt K$ of zero spatial average. The part of the linear twist current of order $\sqrt K$ is an integral of $\partial_y\eta$ and vanishes. The quadratic fluctuation current is of order one. Its vacuum expectation is zero by reversal of the spatial coordinate at zero twist. Two insertions through a gapped mode and the contractions of the term quadratic in the background angle cost order $\theta^2/L$ at fixed mass ratios and $m_g L$. The uniform classical cost is order $K\theta^2/L$. A scalar energy produced by projection of the untwisted kinetic term onto the nonzero modes is constant by flavour symmetry. An invariant ordering curvature of the round sphere is constant as well. Higher derivative terms from core relaxation are controlled by powers of the slow frequency or imposed gradient divided by $m_{\rm core}$.

Finally, the stiffness used at $1/L$ can differ from its classical value. We require the change to be $o(K)$, and relative corrections to the two scalar probe normalizations to vanish in the same limit. Convergence of the matrix elements presupposes a regulator and renormalization prescription preserving the flavour symmetry and this weak-coupling tuning. The zero-mode count for a classical Hessian does not prove a spectral gap of the full interacting quantum theory. The limit at fixed $m_g L$ keeps the running interval finite. It avoids sending $L$ through the scale where the two-dimensional orientational theory becomes strongly coupled. We do not use (3) to predict an infinite-string mass gap. Finite shifts of the couplings and mixing of composite operators have to be included before the tree predictions can be used at high relative precision.

There is a useful longitudinal momentum convention. The spatial average in the periodic frame has zero momentum under the combined translation and flavour rotation. A state of charge $m$ under rotations about axis 3 can have covering momentum shifted by $m\theta/L$, with the sign set by the frame. The gradient energy in (2) already accounts for the twist. Imposing zero ordinary covering momentum in addition to zero momentum in the periodic frame would lose the charged transitions. Transverse momentum transfer presents a separate effect considered in Section 10.

## 7. Spectral lines seen by a flavour density

### 7.1 Projections and moments

Separate the azimuthal factor $\exp(i m\varphi)$ on $S^2$, put $P(z)=1-z^2$ and normalize the radial wave functions with $dz$ on $[-1,1]$. The azimuthal measure is $d\varphi/(2\pi)$. The radial equation is

$$
 H_m u=-\tfrac12(Pu')'+\frac{m^2}{2P}u+
                     \tfrac12h^2P u=\epsilon u .
 \tag{4}
$$

Smoothness requires a regular function times $P^{|m|/2}$. The logarithmic solution at $m=0$ has infinite kinetic energy. In each sector separate the two parities of $z$. The lowest state $f$ of the sphere is positive and unique, with $m=0$ and even parity. Rotations and the reflection of $z$ leave it invariant. The normalized intrinsic flavour operator along the rotation axis creates $m=0$ odd states. One transverse real component excites the two charges $m=\pm1$ with even radial parity. The two real components have identical correlators. In this part of the paper “longitudinal” and “transverse” applied to *flavour* refer to these axes on the internal sphere.

Let $u_{aj}$ denote the corresponding radial eigenfunctions in order of increasing energy, starting at $j=0$ within each selected sector $a=z,x$. Define

$$
 \begin{aligned}
 G_{aj}&=\epsilon_{aj}-\epsilon_0,\qquad
 s_z=z,\qquad s_x=\sqrt{P/2},\\
 W_{aj}&=\left|\int_{-1}^1 u_{aj}(z)s_a(z)f(z)\,dz\right|^2 .
 \end{aligned}
 \tag{5}
$$

The two signs in the transverse sector have already been summed in $W_{xj}$, through the azimuthal mean of $\cos^2\varphi$. This is the weight of *one* real transverse component. For the centred operators of Section 5 with opposite Fourier arguments the predicted Euclidean correlator of the spatial averages at slow times is

$$
 C_a(p,\tau)=|\mathcal F_D(p)|^2
       \sum_j W_{aj}\exp[-G_{aj}|\tau|/(KL)]+o(1).
 \tag{6}
$$

The limit is at fixed positive $|\tau|/(KL)$, $p/m_g$ and $h$. Connected matrix elements in the one-vortex sector are meant, with the vacuum energy measured on the same quotient. Contributions of massive vacuum fluctuations, including those in the region far from the core, must be removed or suppressed before forming an infinite-area integral. For example take a finite transverse box first, isolate the vortex levels at large time and then increase the box with the source centred. The rank-one product of the radial and angular dependences in (6) is a test of the slow matching. A second light profile mode could change the relative strength at two momenta even if the energy of the lowest line agreed.

At $h=0$ there is exactly one line for each of the three components at gap one and weight $1/3$. For general $h$ the equal-time sums $B_a=\sum_j W_{aj}$ within the rotor satisfy

$$
 B_z+2B_x=1,\qquad
 \partial_{h^2}\epsilon_0=B_x,\qquad
 \sum_j G_{aj} W_{aj}=\frac{1-B_a}{2}.
 \tag{7}
$$

The first equation follows from $n^2=1$ and the second from the derivative of (3). For the third, commute the Hamiltonian twice with the Cartesian coordinate in the ground state. Only the Laplacian contributes, leaving the tangent gradient squared, $1-n_a^2$. The spectral expectation of $[n_a,[H_h,n_a]]$ gives twice the displayed first moment. These relations are internal to the slow theory. Contact terms of the microscopic operator at coincident times need not satisfy the last equality.

### 7.2 How the triplet splits

For small $h$ the perturbation parameter is $h^2$. At zero twist the expectation of $z^2$ is $1/3$ in the scalar vacuum, $3/5$ in the axial vector and $1/5$ in a transverse vector. These three values follow by integrating respectively with densities proportional to $1,z^2,1-z^2$. The perturbation is diagonal in the remaining azimuthal charge. Subtracting the ground shift gives

$$
 G_{z0}=1-\frac{2h^2}{15}+O(h^4),\qquad
 G_{x0}=1+\frac{h^2}{15}+O(h^4).
 \tag{8}
$$

The mean of the three gaps has no correction through this order. A measurement averaging the polarizations before separating the exponentials could be insensitive to the leading effect.

Use normalized Legendre states $|\ell\rangle$ in the $m=0$ sector. The only admixture into the free vacuum through this order is $h^2|2\rangle/(9\sqrt5)$, since $\langle2|z^2|0\rangle=2/(3\sqrt5)$ and the energy denominator is three. The first axial state acquires a degree-three component $h^2\langle3|z^2|1\rangle/10$. The total axial strength changes through the vacuum admixture, giving $B_z=1/3+4h^2/135+O(h^4)$. Only one higher state has an amplitude at order $h^2$. Using the rotation of the excited states as well as that of the vacuum gives

$$
 \begin{aligned}
 \langle 3;h|z|0;h\rangle
 &=h^2\left[\frac{\langle3|z|2\rangle}{9\sqrt5}
       -\frac{\langle3|z^2|1\rangle}{10\sqrt3}\right]+O(h^4)\\
 &=\frac{2h^2}{75\sqrt7}+O(h^4).
 \end{aligned}
$$

Here $\langle3|z|2\rangle=3/\sqrt{35}$ and $\langle3|z^2|1\rangle=6/(5\sqrt{21})$. Consequently

$$
 W_{z0}=\tfrac13+4h^2/135+O(h^4),\qquad
 B_z-W_{z0}=4h^4/39375+O(h^6).
 \tag{9}
$$

At general $h$ the second quantity sums all the higher axial lines. Keeping only the vacuum rotation would overestimate even its leading coefficient. The transverse first weight begins at $1/3-2h^2/135$, by (7) and the absence of order-$h$ mixing. Thus the lower gap gains strength while both higher components lose it. The weak-twist signs are fixed independently of the shape of the core.

## 8. The route from one pole to the other

### 8.1 A bound on the spatial field

The potential of (3) has minima at $z=1,-1$. If $|h|$ is large, local motion near either minimum has a frequency of order $|h|$. The lowest excitation of the pair of wells has a quite different origin. Before computing a tunnelling splitting in one coordinate, we ask whether the string could change its orientation more economically by admitting a sharply localized turning region.

Return to the covering field $n(y,\tau)$ with twisted boundary conditions and ordinary derivatives. Fix the north pole in the remote Euclidean past and the south pole in the remote future, at every $y$. Take a nonzero angle of magnitude less than $\pi$. At each time the Fourier modes of $n_+$ have momenta $(2\pi l+\theta)/L$ for integer $l$. Positivity of the omitted $z$ gradient gives

$$
 \int_0^L|\partial_y n|^2\,dy\ \geq\
 \frac{\theta^2}{L^2}\int_0^L (1-z^2)\,dy .
 \tag{10}
$$

The unit-length constraint implies
$|\partial_\tau z|\leq\sqrt{1-z^2}|\partial_\tau n|$ by projecting the third axis onto the tangent plane. Combine (10) with the time kinetic energy using $a^2+b^2\geq2|ab|$,

$$
 S_E\ \geq\ \frac{K|\theta|}{L}
    \int_0^Ldy\int_{-\infty}^{\infty}d\tau\,|\partial_\tau z|
     \ \geq\ 2K|\theta|.
 \tag{11}
$$

Each point of the string has to cover the full range of $z$. A path with a short turning region would use higher spatial modes and cannot improve the bound. Equality is attained simultaneously in all three inequalities. With $w=|\theta|(\tau-\tau_0)/L$ the solution is

$$
 z=-\tanh w,\qquad
 n_+=e^{i(\phi_0+\theta y/L)}\,\operatorname{sech} w .
 \tag{12}
$$

It has two continuous parameters, the centre time and the azimuth. Its inverse duration is $|\theta|/L$, small compared with the core scale in (1). The two-dimensional integral of $n\cdot(\partial_\tau n\times\partial_y n)/(4\pi)$ on this open history is $\theta/(2\pi)$, since the integrand is $-(\theta/L)\partial_\tau z/(4\pi)$. It need not be an integer with the stated boundary data. At fixed twist one can replace $\theta$ in the solution by $\theta+2\pi l$. The other actions are $2K|\theta+2\pi l|$ and the nearest competitor becomes degenerate at $|\theta|=\pi$. Our small-angle sector stays away from this degeneracy. A topological term could change the relative phase of such contributions. It is absent from our calculation.

The field bound is exact for (2). It is especially useful because the winding of the *magnetic* string only fixes the charge on a transverse slice. It does not impose a field of unit length at every point of the full configuration space of the gauge and scalar theory. An interpolation that collapses the internal profile, or leaves the classically minimizing transverse family in some other way, need not have the same pointwise inequality. A core modification of order unity over a region of core size in all four Euclidean directions naturally has action of order $1/g^2$ by rescaling the original action in units of $m_g$. This observation motivates the low-action path at fixed $h$ but supplies no uniform lower bound on all possible four-dimensional histories. We restrict the minimization statement accordingly.

### 8.2 A direct relaxation with spatial structure

For a separate check discretize both coordinates and keep all the interior unit vectors independent. Use $N_y$ points around the circle and $N_\tau$ time steps, spacings $a=L/N_y$ and $d$. In the periodic frame the lattice action divided by $K$ is

$$
 \frac12\sum_{\tau,j}\left[
 \frac a d |n_{\tau+d,j}-n_{\tau,j}|^2+
 \frac d a |R_3(\theta/N_y)n_{\tau,j+1}-n_{\tau,j}|^2\right].
$$

Use all existing time links and periodic spatial links. Fix the first and last time slices to the two poles. The runs have $L=1$, $|\theta|=2$, $-8\leq|\theta|\tau/L\leq 8$ and $N_\tau=8N_y$. Choosing a large angle here tests (11) in the spatial action at a finite fraction of the Fourier interval. The test is independent of taking the slow quantum limit of (3). We normalize unconstrained three-vectors at every evaluation, adding a separate positive penalty for deviation of the unnormalized length from one. The penalty vanishes at a stationary radial length. The gradient includes the tangent projection of the link forces.

We start at a distorted transition with its centre varying as a cosine around the circle and its azimuth varying both spatially and in time. Add a random displacement to every component before normalization. The [relaxation program](code/transition.py) uses two such starts at each sign of the twist. For example, at positive angle and seed one the initial and final actions divided by $K$ are

| $N_y$ | $N_\tau$ | Initial | Relaxed | Relaxed divided by 4 |
|---:|---:|---:|---:|---:|
| 8 | 64 | 19.9374 | 3.9791564 | 0.9947891 |
| 16 | 128 | 28.9336 | 3.9947928 | 0.9986982 |
| 32 | 256 | 62.3174 | 3.9986997 | 0.9996749 |

At the finest spacing all four relaxed fields have maximum spatial deviation from their slice mean below $7\times10^{-8}$ in the periodic frame. The link energy uses a chord. Its spatial Fourier minimum is $4\sin^2[\theta/(2N_y)]/a^2$, less than the continuum value. The time link is also a chord, and the lattice action can lie below the continuum lower bound. The deficit decreases by a factor close to four on each refinement. There is also a small, common finite-time error since the imposed endpoint values are exactly the poles. The proof of (11) and the explicit saturating solution decide the continuum minimum. Relaxation tests the implementation and the fate of spatially varying initial conditions. It cannot alone certify that all local minima were found.

### 8.3 The splitting and the absolute normalization of the tail

Use $h>0$ for the rest of the calculation. The action $2h$ fixes the leading exponential expected in the rotor. To find the multiplier we solve for the tail of the north-pole ground state in (4) with $m=0$. Let $u$ be normalized with $\int_0^1u^2 dz=1$ up to exponentially small changes, taking the solution decaying from the north pole toward the middle. Near $z=1$ put $\xi=h(1-z)$. At fixed $\xi$ the leading equation is

$$
 h[-(\xi u_\xi)_\xi+\xi u]=\epsilon u .
$$

Its lowest regular decaying solution is proportional to $\exp(-\xi)$, with $\epsilon/h\to1$. Normalization gives $u\simeq\sqrt{2h}\exp(-\xi)$. The first correction to the north energy is $-1/2$. Indeed the kinetic correction to the quadratic form is $-\xi^2 |u_\xi|^2/2$ and the potential correction is $-\xi^2|u|^2/2$, in the rescaled measure. The mean of $\xi^2$ in the normalized exponential density $2e^{-2\xi}$ is $1/2$.

Simply continuing the leading exponential to $z=0$ would miss a finite factor. Write $u=e^{h(z-1)}A(z)$. Cancellation of the $h^2P$ terms gives

$$
 -\tfrac12(PA')'-hP A'+h z A=\epsilon A .
$$

Throughout the forbidden region away from the pole the leading transport equation is $(1+z)A'=-A$. Match at $1\ll h(1-z)\ll h$ to get

$$
 u(z)=\sqrt{2h}\,\frac{2}{1+z}\,e^{h(z-1)}[1+o(1)] .
 \tag{13}
$$

For the decaying branch this expansion reaches the equator. The first neglected second derivative of the slowly varying amplitude is of relative order $1/h$ in the transport equation on compact subintervals of $[0,1)$. In the overlap one can take $1-z=h^{-1/2}$ so the fractional error from the variation of the prefactor in the inner solution tends to zero as well. The other exponential component, arising from the opposite well, must be included in the even and odd eigenfunctions.

To see the numerical consequence, let $f_e,f_o$ be the exact lowest even and odd normalized functions with positive northern lobe. Subtract their radial equations after cross multiplication and integrate from the equator to the north pole. The regular endpoint contributes zero. The equator gives

$$
 (\epsilon_o-\epsilon_e)\int_0^1 f_e f_o\,dz
             =\tfrac12 f_e(0) f_o'(0).
 \tag{14}
$$

For large separation of the two lobes in units of their width, both functions equal $u/\sqrt2$ in the north well to leading order. Their overlap on the half interval tends to $1/2$. In the middle they are respectively the sum and difference of the two reflected tails divided by $\sqrt2$. This gives $f_e(0)\simeq\sqrt2\,u(0)$ and $f_o'(0)\simeq\sqrt2\,u'(0)$. The energy difference is exponentially small relative to the order-$h$ spacing to the next local oscillator. Its effect on the decaying amplitude transported from either well is subleading. Thus

$$
 G_{z0}\sim2u(0)u'(0)\sim16h^2e^{-2h},\qquad h\to\infty .
 \tag{15}
$$

The limit in (15) is sequential. First take $K\to\infty$ at fixed $h$ to obtain (3), then take $h\to\infty$ inside (3). At finite stiffness an exponentially small splitting requires control of symmetry-breaking biases and of corrections to the two energies *relative to their difference*. An error estimate small compared with the oscillator spacing need not suffice.

The factor four from the square of the transport multiplier at the equator survives. This is the oblate spheroidal problem known in molecular alignment, where double-well splittings can be studied without a field theory. See [Friedrich and Herschbach (1996)](https://doi.org/10.1007/BF01426407). Here the barrier follows from the spatial boundary condition and the coefficient of the string kinetic term.

The $z$ matrix element between the two states is asymptotic to the mean of $z$ in the north well, $1-1/(2h)+O(h^{-2})$. Its square tends to one. In either tangent plane around a pole the two Cartesian displacements are local oscillators of frequency $h$. A transverse coordinate excites one such quantum, and its even combination between the wells has $G_{x0}\sim h$ and $W_{x0}\sim1/(2h)$. This gives a sensitive distinction between motion on a two-sphere and the circle surviving in QCDS-00/1. Here there is no free angular coordinate at either minimum. The exceptionally light line results from quantum passage between two minima.

## 9. Resolving a very small gap

### 9.1 Three numerical procedures

In an orthonormal basis of spherical harmonics with fixed $m$, multiplication by $z$ connects $\ell$ only with $\ell\pm1$. The upper coefficient is
$a_\ell=\sqrt{[(\ell+1)^2-m^2]/[(2\ell+1)(2\ell+3)]}$, with the absent lower coefficient at $\ell=|m|$ set to zero. Squaring the recurrence before truncating gives the following diagonal and upper off-diagonal entries in a chain of fixed parity,

$$
 d_\ell=\frac{\ell(\ell+1)}2+\frac{h^2}2(1-a_\ell^2-a_{\ell-1}^2),
 \qquad b_\ell=-\frac{h^2}{2}a_\ell a_{\ell+1}.
$$

In particular the diagonal at the last retained degree contains the intermediate degree just beyond the cutoff. We compute both parities for $m=0$ and the even radial functions for $m=1$. The weight integrals in (5) use Gaussian quadrature, with the endpoint square root of the transverse source pairing with the one in the associated Legendre function. At 32 retained states per sector we use 68 nodes, enough for the resulting polynomials. Increasing the dimension to 48 changes the displayed gaps and weights below by less than $10^{-10}$ in absolute value.

Specifically, at each tabulated angle and $h=0.25,10,12$ we compare the maximum absolute difference in a seven-entry vector comprising the ground energy and, for each polarization, the gap, first weight and sum over higher weights. The program stops on a difference of $10^{-10}$ or more. At $h=12$ ordinary double precision gives $7.95989195\times10^{-8}$ for the axial gap, whereas the separate precision calculation gives $7.95989338\times10^{-8}$. The comparison threshold is absolute. Relative accuracy in a tiny difference cannot be inferred from it.

The second procedure discretizes (4) directly in equal cells. Factor out $P^{|m|/2}$ and use the regular radial function. The kinetic operator on a regular function $v$ gives $-(P^{|m|+1}v^\prime)^\prime/(2P^{|m|})$, with an additional constant $|m|(|m|+1)/2$. Use the flux differences at the cell edges and the measure at the centres. At both ends the flux vanishes. We retain both parities on one grid so the calculation can distinguish the low gap without specifying the even or odd shape at the equator. On the set $h=0,1,2,4,6$ the maximum absolute discrepancy for the axial gap is $1.22\times10^{-4}$ or less for 128 cells and $2.68\times10^{-8}$ for 8192 cells. The transverse gap has the larger absolute discrepancy $3.41\times10^{-6}$ at the finest spacing. The two first weights agree with the harmonic calculation within $1.17\times10^{-7}$ there.

A third calculation is needed when two energies of order $h$ agree through many decimal places. For each of the two $m=0$ matrices use the successive pivots of $H-E$, starting with $d_0-E$ or $d_1-E$ as appropriate and continuing with $d_\ell-E-b_{\ell-2}^2/p_{\ell-2}$ where $p_{\ell-2}$ denotes the previous pivot. Positivity of all pivots is equivalent to $E$ being below the lowest eigenvalue. Bisect between zero and the first diagonal entry independently in the two parities. The calculation uses arbitrary precision with integer numerator and denominator for each squared angular coefficient, divided at the working precision. We compare 80 states at 80 decimal digits with 110 states at 100 digits. This controls cancellation and basis dependence within the same operator. It does not supply an independent microscopic transfer matrix.

### 9.2 Numerical spectrum and sensitivity

The first two polarizations evolve as follows. The last column is the total axial weight above the first axial line. All energies in the table are dimensionless. We give one member of the transverse pair.

| $h$ | $\epsilon_0$ | $G_{z0}$ | $W_{z0}$ | $G_{x0}$ | $W_{x0}$ | $B_z-W_{z0}$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 0.33333 | 1 | 0.33333 | 0 |
| 0.5 | 0.08287 | 0.96692 | 0.34082 | 1.01699 | 0.32958 | 0.00000653 |
| 1 | 0.32570 | 0.87090 | 0.36419 | 1.07195 | 0.31777 | 0.00011283 |
| 2 | 1.20275 | 0.54462 | 0.46575 | 1.35652 | 0.26472 | 0.00213758 |
| 3 | 2.32835 | 0.22195 | 0.61309 | 2.03694 | 0.18411 | 0.00884294 |
| 4 | 3.42460 | 0.06254 | 0.72240 | 3.12080 | 0.12744 | 0.01286031 |
| 6 | 5.47301 | 0.002923 | 0.82379 | 5.38428 | 0.08319 | 0.00825850 |
| 8 | 7.48191 | 0.0001004 | 0.87013 | 7.43798 | 0.06247 | 0.00453255 |

![Polarized scalar response of the centred vortex at zero transverse momentum. The gap axis is logarithmic. Each transverse polarization carries the indicated weight.](results/tunnel.png)

At $h=0.01$ the divided differences of the two gaps with respect to $h^2$ are $-0.13333294$ and $0.06666718$. The first axial weight gives $0.02962976$ in the same comparison and the higher axial weight divided by $h^4$ is $0.0001015885$. The predictions are $-2/15,1/15,4/135$ and $4/39375$, respectively. Both sum rules for the spectral moments were imposed as checks after projecting the source. No weight was fitted from a slope. The [numerical record](results/tunnel.txt) also shows how slowly the asymptotic multiplier of the exponentially small splitting approaches its limit.

| $h$ | Odd minus even | Ratio to $16h^2 e^{-2h}$ |
|---:|---:|---:|
| 4 | $6.2541354\,10^{-2}$ | 0.728254 |
| 8 | $1.0040134\,10^{-4}$ | 0.871267 |
| 12 | $7.9598934\,10^{-8}$ | 0.915150 |
| 16 | $4.8587924\,10^{-11}$ | 0.936681 |
| 24 | $1.2582452\,10^{-17}$ | 0.957983 |
| 32 | $2.5450609\,10^{-24}$ | 0.968557 |
| 64 | $1.6593045\,10^{-51}$ | 0.984328 |

The two precisions agree in the tiny difference at $h=64$ to better than one part in $10^{25}$. That comparison is deliberately stringent for the rotor. At $h=4$ the use of (15) alone would overestimate the splitting appreciably. A fit of an exponential at moderate angles could easily compensate a wrong power with a change of slope. The numerical separation of parity sectors makes it possible to test the power and multiplier without such a fit.

For the microscopic string the ordering of limits matters much more than high arithmetic precision. A small uncertainty in $K$ changes $h$ at fixed $\theta$, which changes the logarithm of the gap by approximately $-2\theta\,\delta K$ at large $h$. Other omitted operators can alter the barrier, and even a weak field odd under pole exchange can give a larger energy bias than the tunnelling matrix element. We first keep $h$ fixed as the hierarchy (1) is improved. The row at 64 checks the asymptotic solution of (4). It would be inappropriate to assign that accuracy, or even that minute gap at a given finite $K$, to the four-dimensional string.

## 10. Measuring a moving vortex

### 10.1 Separating recoil from internal excitation

The momentum dependences of Section 5 are defined for a centred string. The corresponding experiment on a freely moving string tests a different energy. Take an initial state at zero ordinary transverse momentum. Denote by $M_0$ the rest energy of the wound ground state above the vacuum, and by $M_j=M_0+\Delta_j$ the analogous rest energy of a low excitation on the same circle. The remaining ordinary boosts in the time and two noncompact transverse directions are symmetries of the twist. For a stable level in infinite transverse area, they fix the energy transfer to

$$
 \Omega_j(p)=\sqrt{M_j^2+p^2}-M_0 .
 \tag{16}
$$

The form factor is a property of the internal transition, while the phase due to the centre translates the entire string by momentum transfer. Use normalized one-string states in a box and pass to the large-area response with the usual momentum delta function removed. Factors converting relativistic to unit state normalization approach their zero-recoil values as $p/M_0$ tends to zero.

With $M_0=TL[1+o(1)]$, $T=K m_g^2$ and $\Delta_j=G_j/(KL)+o(1/(KL))$, (16) gives

$$
 KL\,\Omega_j(p)=G_j+\frac{p^2}{2m_g^2}+o(1).
 \tag{17}
$$

The second term survives although the centre moves nonrelativistically. Increasing the inertia to suppress recoil also lowers the rotational energy. At $p=m_g/2$ the additive term is $1/8$, about twice the axial gap at $h=4$. A direct reading of the first axial energy as a rotational splitting would therefore be wrong by a large factor. The singlet operator is independent of orientation in the static family. It can transfer the same momentum while leaving the internal state unchanged, giving a reference energy $\Omega_0(p)$. Take the difference on the same ensemble,

$$
 \Omega_j(p)-\Omega_0(p)
 =\Delta_j\frac{M_j+M_0}
          {\sqrt{M_j^2+p^2}+\sqrt{M_0^2+p^2}} .
 \tag{18}
$$

This ratio tends to one after division by $\Delta_j$ even for a very small gap. A correction at known $M_0$ can also be made by solving (16) for $M_j$ at each measured momentum. The experimental difficulty is then measuring two neighbouring energies with sufficient correlated precision.

For an illustration take $m_g=1$, $L=12$, $h=4$, $p=1/2$ and use the explicit rest model $M_0=KL+\epsilon_0/(KL)$ with no other common energy. It keeps the leading twist energy and omits the absolute vacuum correction. The following numbers from the relativistic dispersion test only the recoil and subtraction algebra, with the angular spectrum calculated above.

| $K$ | $KL\,\Omega_0$ | $KL\,\Omega_z$ | $KL(\Omega_z-\Omega_0)$ | $KL(\Omega_x-\Omega_0)$ |
|---:|---:|---:|---:|---:|
| 4 | 0.1248111 | 0.1873491 | 0.0625380 | 3.1206277 |
| 16 | 0.1249882 | 0.1875293 | 0.0625411 | 3.1207857 |
| 64 | 0.1249993 | 0.1875406 | 0.0625413 | 3.1207956 |

These are kinematic benchmarks at $m_gL=12$. The coefficients of the corrections from core relaxation, running of the stiffness, and finite renormalization of the composite probes have not been determined. The numerical comparisons therefore supply no physical error bar at any of the displayed finite $K$. Operator mixing, nonuniform string fluctuations and overlap with excited singlets must be measured or extrapolated before identifying a clean elastic reference.

The recoil prediction was registered after the separate radial and rest-frame calculations, before combining them. A measured singlet line also supplies a check that a translation has been selected. In the limit $p\to0$ this line becomes the elastic contribution at zero energy. It must be retained for the calibration even if one normally subtracts a static expectation value before measuring internal excitations.

### 10.2 A joint prediction with no adjustable radius

In the limit stated after (1), the three couplings in the table of Section 5 give the following leading elastic and inelastic weights at the same $h=4$ and $p=m_g/2$. We normalize both insertions by their own static integrals, as in Section 5. The first column of weights uses the squared singlet transform. The remaining columns use the squared flavour transform times the first weight of the indicated component.

| $e/g$ | Singlet elastic | Axial line | One transverse line |
|---:|---:|---:|---:|
| 0.5 | 0.139135 | 0.284857 | 0.050253 |
| 1 | 0.500263 | 0.361391 | 0.063755 |
| 2 | 0.759518 | 0.406260 | 0.071671 |

The measured *axial to transverse* ratio should agree at these three couplings. The axial to *elastic singlet* ratio changes strongly. This is possible because the angular operator is the same at fixed $h$ while the singlet and adjoint radii respond differently. At very small $p$ the logarithmic derivative with respect to $p^2$ of the ratio of an inelastic weight to the elastic weight is $(R_S^2-R_D^2)/2$. It changes sign exactly at equal couplings. Its derivative with respect to $e/g$ there, in units of $1/m_g^2$, is $(-10+2)/2=-4$. A change of angular normalization independent of $p$ drops out of this derivative. This makes a useful test even if the absolute normalization of a lattice scalar operator is uncertain.

At finite stiffness nonuniform displacements give additional factors in an uncentred Fourier matrix element. For example, at Gaussian order a local position fluctuation $X$ in the direction of the momentum multiplies the elastic amplitude by $\exp[-p^2\langle X^2\rangle/2]$. Here the uniform translation is excluded. Integrating the propagator of the translation with kinetic coefficient $T$ between $1/L$ and a fixed core cutoff gives $\langle X^2\rangle$ of order $\log(m_{\rm core}L)/T$ for a long string. The effect vanishes at fixed $m_g L$ and $p/m_g$ as $K$ grows. To leading factorized order it cancels in the ratio of the two weights measured at the same momentum. At higher order, correlations between position, orientation and radial excitations can spoil that cancellation. This is one reason to compare the freely translating measurement with the centred one.

### 10.3 An experiment in the gauge theory

A direct calculation would impose one unit of magnetic charge on each transverse slice and use boundary data tending to the Higgs vacuum there. Fix the two vacuum vector masses in independently measured channels and the tension from the slope of the long-string energy, before determining any angular energy. The tree relation $K=T/m_g^2$ then fixes both the angle $\theta=4/K$ and the scale of the predicted gaps for the specified experiment. Use several successively weaker couplings at fixed mass ratio and fixed $m_g L$. The physical current provides a second way to check the stiffness. Its spatial rotation response can be measured with fixed orientation at an intermediate time, keeping that condition separate from the free rotational trace.

On each ensemble one needs the two-point matrix of singlet and adjoint insertions at opposite transverse momenta, resolved into residual charge and reflection sectors. Specify the rotating frame in the charged insertions. Subtract the empty-sector contribution at the same twist, isolate the single-string part and account for operator renormalization at the core scale. Extrapolate the spacing and transverse box size at each stiffness. The axial operator is odd under the pole exchange for the spatially averaged neutral measurement. An even singlet contribution in that channel would signal faulty projection or explicit breaking of the exchange symmetry. A source odd under pole exchange provides an experimental control on how easily the doublet is biased.

For the simple limit of a perturbation $-j z$ in (3) at large $h$, the even and odd states give a scaled level difference $\sqrt{G_{z0}^2+4j^2W_{z0}}$ to two-state accuracy. This expression follows by diagonalizing the projected matrix with vanishing diagonal elements of $z$. Contributions of the next axial states are suppressed by their gaps when $|j|$ is small on the local oscillator scale. The matrix element measured in the zero-field correlator thus also controls the curvature under a static bias. If the measured doublet stays split by much more than the predicted tunnelling scale, checking the symmetry and the bias response should precede any inference of a changed barrier.

## 11. Conclusion

In this theory the internal coordinate is a direction in the flavour density of the vortex core. Its integral normalizes a transition operator. Its radial shape fixes the slope of the corresponding Fourier weight. Solving the gauge constraint gives a second use for the same shape in the physical flavour current. The two operators have different selection rules. Their relation at the level of a local profile gives a way to test the internal interpretation in ordinary space.

The two penetration lengths separate questions that are often combined in an estimate of string thickness. Changing the central coupling at fixed $v,g$ changes neither the classical tension nor the leading kinetic coefficient. It changes the singlet and flavour squared radii five times as rapidly in one channel as in the other near equality. At unequal couplings the singlet squared radius follows from just the masses. The other requires a cumulative overlap, whose derivative can be computed in the unperturbed embedded solution. These are classical statements backed by the independent gauge projection and the nonlinear radial integrations.

P40 is reached for the transverse identities and the indicated leading angular problem. The spatial bound excludes a cheaper extended turn for a unit vector obeying the prescribed twisted boundary condition in the two-derivative action. A deformed or collapsed core remains a possible competitor in the microscopic theory. A direct microscopic measurement including the coupled core and angular dynamics remains open. The next decisive comparison would resolve the recoil-subtracted axial gap and its momentum slope simultaneously while changing the central coupling. Agreement on just the gap would leave the spatial matching untested. The historical question about the hidden directions of an electric confining string has been narrowed to a source problem. A corresponding four-dimensional electric construction would need a gauge-invariant internal insertion and a dynamical argument that the states it connects survive the change of vacuum. The magnetic winding of the present two-flavour model supplies neither by itself.

In the selected literature compared in the appendix and [source record](SOURCES.md), the orientation sphere, kinetic functional, equal-mass radius and molecular rotor all have precedents. So do the compensated profile and the ordering of the exterior fractions in the subsequent record. The specific unequal-coupling integrated identities and the calibrated joint signal are candidate contributions relative to those sources. The recoil subtraction uses elementary kinematics once the state and form factor are fixed. No exhaustive priority claim is intended.

## Appendix. Memory and historical record

**Remembered and derived.** The non-Abelian orientation sphere and the functional to minimize for slow motion are in the two 2003 constructions cited in Section 2. The equal-coupling squared radius is contained in the Abelian moment of [Manton and Nasir, Eq. (4.36)](https://arxiv.org/pdf/hep-th/9809071#page=14). The ordinary alignment and tunnelling problem is familiar from [molecular rotations](https://doi.org/10.1007/BF01426407). We use the angle and normalization derived for the vortex and rederive the level and tail formulas.

**Remembered to choose the calculation.** A proposed kinship of electric and magnetic strings motivates looking at internal motion in a Higgs phase. No value of a pure-gauge tension, level, coupling or internal mass has been used. Familiarity with topology in two-dimensional field theory suggests checking the transition against spatially nonuniform paths. Inequality (11) gives the needed minimum directly.

**Without a specific remembered numerical answer.** The unequal-coupling second moments, the free Green-function computation of the curvature of the flavour radius, and the joint momentum and twist comparison are the results to scrutinize most closely. The radial, angular and combined calculations have different evidential status. The [first registration](https://github.com/arivero/qcdstring/commit/ed2106f) preceded the radial and rotor tests. The [extension](https://github.com/arivero/qcdstring/commit/b7daf81) preceded the spatial relaxation and kinematic comparison. The curvature calculation extends the first registration. [Radial program](code/gauge.py) · [Spectral program](code/tunnel.py) · [Transition and recoil program](code/transition.py) · [Combined printout](results/transition.txt)

**Actual record beyond the historical cutoff.** The exact gauge compensation was obtained in [Shifman and Yung (2004)](https://arxiv.org/pdf/hep-th/0403149#page=23). [Eto et al. (2009)](https://arxiv.org/pdf/0903.1518#page=3) give profile signs implying the ordering of the exterior fractions. [Forgács, Lukács and Schaposnik (2015)](https://arxiv.org/pdf/1504.05129#page=10) give the closely related charge density. Fractional transitions on a twisted sphere have a separate literature, including [Bruckmann (2007)](https://arxiv.org/abs/0707.0775). These are retrospective comparisons. The [source record](SOURCES.md) identifies the scope of the historical inputs and the limits of the novelty judgment.
