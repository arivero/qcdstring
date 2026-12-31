# Three measurements of a pion on a joined flavour brane

**QCDS-04/1 · 29 December 2004 · Counterfactual QCD string series**

## Abstract

A source acting on one chiral flavour group can be detected by the other group, by a charged pion or by a pion converting into two vector currents. We ask how much freedom there is in the three answers. For a connected interval with a positive two-derivative gauge action we find a common integration variable. The pion samples the vector field uniformly in this variable. Transmission between the two currents measures its inverse square, and the anomalous vertex measures its square. Taking the Chern–Simons term as the only parity-odd cubic contribution in a channel with nonzero anomaly, the three normalized spacelike responses obey $D<F^2<K<F$ away from zero momentum. We calculate the difference at small momentum and give a spectral version involving the complete tower.

In the antipodal D4/D8 construction, direct reduction gives $f_\pi^2/\sigma=N_c/(4\pi^3)$ with the classical string tension. This is half the value obtained by combining the expression for the pion constant in the December preprint with that tension. With $q=Q/M_{\rm KK}$ and $\ell$ the optical length in the same units, the leading brane action predicts $e^{q\ell}DF\to32$ and $e^{q\ell}DK\to7$ for equal photon virtualities in the last expression. We check the constants in a second, exactly soluble gauge interval with the same endpoint behaviour. We give the changes for unequal ends and for a source at a finite radial cutoff. Large momentum here is a limit of the reduced equations. Control at arbitrarily high energy in four-dimensional QCD is a separate question.

## 1. Which ends carry the charge?

A quark which terminates an electric string has a flavour index. A rotation of that index changes the preparation of the string. One may ask whether a light particle carrying the same charge can be produced by acting on the vacuum. This question involves a matrix element. Counting the possible indices on the string gives very little information about it.

In the magnetic example of our preceding supplement [1], the orientation of a vortex and the scalar density by which it can be seen have different dependences on the gauge couplings. A conserved charge alone gives no radius. In the example of a wrapped electric string [2], a perturbation imposed at a finite distance from the string can lose almost its entire coupling to one of the local oscillations. There the propagation of the probe was part of the prediction. This year we have an opportunity to apply both lessons to the chirality of an ordinary quark.

The December construction of Sakai and Sugimoto [3] places a stack of D8 branes and a stack of opposite orientation in the confining D4 background [4]. Far out in the radial direction a gauge transformation can approach two independent constant matrices, one on each stack. In the interior one can follow the world volume continuously from one stack to the other. The group element acquired by parallel transport is the chiral field. The independent variables at infinity and the derivative cost of changing their relative orientation can be calculated from one action.

There are three ways of using this arrangement.

1. Apply a small transverse left source while holding the right end fixed. Read the induced right current. Remove its zero-momentum normalization but retain its sign convention. We denote the result by $D$.
2. Scatter a charged, massless pion from a vector current. Divide the matrix element by the group generator and the sum of the two pion momenta. We denote the form factor by $F$.
3. Couple a neutral pion to two conserved vector sources in a channel with nonzero flavour anomaly. Divide out the parity-odd momentum tensor and the coefficient at zero virtualities. We use $K(q_1,q_2)$ for this last form factor and $K$ without arguments for its value at equal virtualities.

One reading crosses the whole interval. The other two can be produced close to either end. Their different behaviour at short distances is a way of measuring the distribution of flavour along the brane. The distribution is in a gauge action for mesons in the vacuum. A measurement of the colour field transverse to a line between two static sources would require inserting that line.

We use the leading probe approximation, large $N_c$ at fixed number $N_f$ of flavours, the antipodal embedding and a massless nonsinglet pion. At the level of the string construction we also need large curvature radius in string units and small local string coupling in the region used. The four-dimensional coordinates have their usual dimensions. The integration variable $Z$ on the brane and the variables $y,z$ derived from it will be dimensionless. Our convention is $\hbar=c=1$. The pole mass of a mode will be quoted in units of $M=M_{\rm KK}$. A Fourier momentum on a spacelike vector leg has $Q^2=-k^2\ge0$, and $q=Q/M$. We analytically continue invariant functions from spacelike arguments, keeping the pion pole on its own leg. We use real profiles on the positive Euclidean axis.

The flavour matrices are Hermitian with $\operatorname{tr}(t^a t^b)=\delta^{ab}/2$ in the fundamental representation. In formulas for the gauge transformation we take $D_\mu=\partial_\mu-iA_\mu$ and $F=dA-iA^2$. The charge of a fundamental string end is the coefficient of $\int A$ in its boundary action. Fixing this coefficient is essential when comparing a two-point function with a three-point function. In particular we cannot change the normalization of a boundary source to make the value of the pion constant agree with a preferred phenomenological input.

Our comparison with a second interval uses only five-dimensional gauge fields and a specified inflow term. The open chain of gauge groups of [5] provides an independent way to formulate this comparison. An interval in a proposed dual theory with two different gauge bundles would have to supply a field transporting one frame to the other and a law for its kinetic energy. We will state explicitly which parts of the calculation are sensitive to that law.

## 2. Fixing both units

### 2.1 The closed background and the electric tension

We recall the normalization because a factor in the gauge action will affect one of the comparisons. Let $l_s^2=\alpha'$, write $R_c$ for the curvature parameter, and denote the minimum of the radial coordinate $U$ by $U_0$. With the Euclidean continuation understood the string-frame solution outside the source stack is [3,4]
$$
\begin{aligned}
 ds^2&=a(U)\big(dx_\mu dx_\mu+f(U)d\tau^2\big)
       +a(U)^{-1}\left(\frac{dU^2}{f(U)}+U^2d\Omega_4^2\right),\\
 a(U)&=(U/R_c)^{3/2},\qquad f(U)=1-U_0^3/U^3,\\
 e^\Phi&=g_s a^{1/2},\qquad R_c^3=\pi g_s N_c l_s^3 .
\end{aligned}                                                    \tag{1}
$$
The electric string extends in one ordinary spatial direction. The compact coordinate $\tau$ is spatial before the continuation. Its period follows by expanding the last two metric coefficients of the cigar about $U_0$. If $v=U-U_0$, the radial proper distance to leading order is $2\sqrt{U_0 v/(3a_0)}$, where $a_0=a(U_0)$. The angular coefficient divided by the square of this distance is $9a_0^2/(4U_0^2)$. Smoothness gives a period $2\pi/M$ with $M=3U_0^{1/2}/(2R_c^{3/2})$. Define the D4 coupling in the convention of (3.4) in [3],
$$
 \lambda=2\pi g_s N_c l_s M,\qquad
 R_c^3=\frac{\lambda l_s^2}{2M},\qquad
 U_0=\frac{2\lambda M l_s^2}{9}.                                  \tag{2}
$$
The definition is at the compactification scale. No running to a scale in the hadron spectrum has been made.

For a long static fundamental strip at constant $U$ the area per unit projected area is $a(U)$. Its minimum is $a_0$. For fixed outer ends the two arms reaching down to this strip give a bounded cost as the separation increases, after a common endpoint subtraction. The area of any competing connected sheet is bounded below by the area of its projection times $a_0$. Thus the classical coefficient of the linear term in this sector is
$$
 \sigma=\frac{a_0}{2\pi l_s^2}
       =\frac{2\lambda}{27\pi}M^2 .                               \tag{3}
$$
It is the tension used in the point-string calculation of [6]. In the theory with light quarks an arbitrarily long state of lowest energy at fixed finite $N_c$ can screen both ends. We use (3) on the connected saddle, in the order of limits in which creating additional quark boundaries is suppressed. Pair creation, fluctuations of the sheet and the response of the background to a finite density of branes do not enter (3). In particular the finite one-loop shift calculated this autumn [9] would change conversion to string units. Including it on just one side of the comparison would give an incomplete correction to the ratio in (9).

A useful distinction is already visible. The electric string is measured by a surface with a specified fundamental boundary. The pion will be measured by varying an open-string gauge connection on the flavour brane. They share the metric and the conversion (2). Equating the coefficient of one action to that of the other would discard the dependence on the number of colours.

### 2.2 The two sheets form one coordinate line

At antipodal separation the two branches meet at the smooth origin of the cigar. Set
$$
 U^3=U_0^3(1+Z^2),\qquad k(Z)=1+Z^2,\qquad -\infty<Z<\infty .
$$
Each sign of $Z$ occurs once. The classical curve runs along a diameter and has no slope in $\tau$ off the origin. This solves the embedding equation since the momentum conjugate to the cyclic angle vanishes there. Reflection and smooth continuation fix the opposite ray. We use the connected saddle of [3]. Establishing its dominance in the presence of a different heavy source or at a different period would require comparing brane actions.

The induced metric in the four Cartesian directions is $a\delta_{\mu\nu}$. Write $b\,dZ^2$ for the metric along the diameter, and $c\,d\Omega_4^2$ for that on the sphere. From (1),
$$
 b=\frac49 R_c^{3/2} U_0^{1/2} k^{-5/6},\qquad
 c=R_c^{3/2} U^{1/2},\qquad \frac{a}{b}=M^2 k^{4/3}.                \tag{4}
$$
For example $dU/dZ=2U_0 Z/(3 k^{2/3})$ and $f=Z^2/k$. The apparent singularity at the join cancels exactly. There is no independent reflection condition on fluctuations at $Z=0$ before resolving them into even and odd sectors. Continuity of the field and the radial flux follows by varying the action on the whole line.

The gauge part of the Euclidean Dirac–Born–Infeld action to quadratic order in field strengths is
$$
 \frac{\mu_8(2\pi l_s^2)^2}{4}
 \int e^{-\Phi}\sqrt{\det g}\ \operatorname{tr}F_{ab}F^{ab},
 \qquad \mu_8=(2\pi)^{-8}l_s^{-9}.
$$
The coefficient results from the quadratic term of $\tfrac12\operatorname{Tr}\log(1+2\pi l_s^2 g^{-1}F)$, where the trace in the logarithm acts on spacetime indices. The linear term vanishes. We keep the singlet of the internal sphere, with external gauge fields in flavour space. The integral of the unit sphere measure is $8\pi^2/3$. With the inverse metrics on two Cartesian indices, the remaining determinant factor is
$$
 e^{-\Phi} a^2\sqrt b\,c^2 a^{-2}
 =g_s^{-1}a^{-1/2}\sqrt b\,c^2
 =\frac{2R_c^{9/2}U_0^{1/2}}{3g_s}\, k^{-1/3}.
$$
Replacing one inverse Cartesian metric by $b^{-1}$ and counting both orders of the antisymmetric indices gives the other term. We find
$$
 S_{\rm YM}=\kappa\int d^4x\,dZ\,\operatorname{tr}
 \left(\tfrac12 k^{-1/3}F_{\mu\nu}F_{\mu\nu}
               +M^2 k F_{\mu Z}F_{\mu Z}\right),                 \tag{5}
$$
$$
 \begin{aligned}
 \kappa&=\frac{(2\pi l_s^2)^2}{2(2\pi)^8 l_s^9}
       \frac{8\pi^2}{3g_s}\frac{2R_c^{9/2}U_0^{1/2}}{3}\\
       &=\frac{M R_c^6}{108\pi^4 g_s l_s^5}
        =\frac{\lambda N_c}{216\pi^3}.
 \end{aligned}
$$
In (5) $F_{\mu Z}$ has one power of mass and $F_{\mu\nu}$ two. The dimensionless coefficient multiplies the fundamental trace. A calculation using only the half-line includes a factor two for a reflection-even integrand. In (5) both halves are already present.

The antisymmetric part of the brane action also fixes an integer. In the convention for the RR field of (5.79) in [3], the integral of its four-form divided by $2\pi$ is $N_c$. The Wess–Zumino term, written using the flux on the sphere, gives in Minkowski signature
$$
 S_{\rm CS}=\frac{N_c}{24\pi^2}\int\omega_5(A),\qquad
 d\omega_5=\operatorname{tr}F^3.                                 \tag{6}
$$
One way to check the coefficient is to use the cubic term of the Chern character, $2\pi N_c\,\operatorname{tr}(F/2\pi)^3/3!$, in one higher dimension. We choose the orientation with positive inflow at the left flavour boundary. Reversal exchanges the two boundaries and changes the pion sign convention below. This integer and the metric-dependent number $\kappa$ have independent origins. Matching one gives no freedom to rescale the other.

## 3. The massless state and its two currents

### 3.1 Holonomy with charged ends

Call the gauge transformations at $-\infty$ and $+\infty$ respectively $g_R$ and $g_L$. Gauge transformations trivial at the two ends are redundancies. At zero external sources the independent constant transformations act on states. The Wilson line
$$
 {\cal U}(x)={\cal P}\exp\left(i\int_{-\infty}^{\infty} A_Z(x,Z)dZ\right),
 \qquad {\cal U}\longmapsto g_L{\cal U}g_R^{-1}                  \tag{7}
$$
cannot be set to unity by a redundancy unless its value is already the identity. Fixing $A_Z=0$ instead uses a change of boundary frames. In that gauge one must retain the induced pure gauges at the ends. Dropping them would remove the pion by hand.

For a small Hermitian traceless matrix $\vartheta$ with ${\cal U}=1+i\vartheta+\cdots$, minimize the static cost of $\partial_\mu\vartheta$ at fixed holonomy. In the absence of boundary sources the linearized field strength has integral $\partial_\mu\vartheta$. The minimum of $\int k\,\operatorname{tr}F_{\mu Z}^2 dZ$ is attained when $k F_{\mu Z}$ is independent of $Z$. This follows either from the gauge equation or by subtracting the constant-flux solution and completing a square. Thus
$$
 y=\frac{1}{\pi}\int_{-\infty}^Z\frac{dZ'}{k(Z')}
    =\frac12+\frac1\pi\arctan Z,\qquad
 A_Z=\vartheta\,\partial_Z y,\quad A_\mu=0                       \tag{8}
$$
represents the free pion. It solves the remaining field equation for $\partial^2\vartheta=0$. The norm is finite because the total integral of $1/k$ is $\pi$. We call $y$ the resistance coordinate since the zero-momentum flux for a prescribed potential difference is uniform in it. The coordinate is fixed by the kinetic term and the orientation of the ends.

With external sources $r_\mu,l_\mu$ the integral constraint is $\partial_\mu\vartheta-l_\mu+r_\mu$ to linear order. At two derivatives, chiral symmetry covariantizes this expression. The minimum action is
$$
 \frac{f_\pi^2}{4}\int d^4x\,\operatorname{tr}
     (D_\mu{\cal U})^\dagger D_\mu{\cal U},\qquad
 D_\mu{\cal U}=\partial_\mu{\cal U}-il_\mu{\cal U}+i{\cal U}r_\mu .
$$
For ${\cal U}=\exp(2i\pi^a t^a/f_\pi)$ the real pion has the canonical kinetic term. The two normalizations give
$$
 \boxed{f_\pi^2=\frac{4\kappa M^2}{\pi}
          =\frac{\lambda N_c M^2}{54\pi^4},\qquad
        \frac{f_\pi^2}{\sigma}=\frac{N_c}{4\pi^3}.}                \tag{9}
$$
These equations use the large-$N_c$ classical tension and the first nonzero brane kinetic term. For fixed $N_c$ the ratio eliminates both $\lambda$ and $M$. A change of the parameter assigned to the fundamental string cannot repair a discrepant relative coefficient.

The December version of [3] gives twice our first result in (5.32) in the variables (3.4) of that preprint. The discrepancy is already in the normalization of the quadratic action. Equations (1)–(5) give all factors needed to compare, including the use of a single signed coordinate and the trace convention. As an additional check, in the original dimensional coordinate $Z_{\rm dim}=U_0 Z$ the coefficient called $\widetilde T(2\pi\alpha')^2$ in that calculation is $M N_c/(108\pi^3 l_s^2)$ in our reduction. The Cartesian term of (5.1) there carries an extra $R_c^3/(2U)$ before changing to $Z$. Since $dZ_{\rm dim}=U_0 dZ$, the coefficient multiplying $k^{-1/3}$ becomes $\widetilde T(2\pi\alpha')^2R_c^3/2=\kappa/2$, as in (5).

### 3.2 Which residue?

Write $l=v+a_{\rm ext}$, $r=v-a_{\rm ext}$. At quadratic order the small-field action contains
$$
 \tfrac12\int d^4x\,
       (\partial_\mu\pi^a-f_\pi a^a_{{\rm ext},\mu})^2 .
$$
Eliminating the pion gives $\tfrac12 f_\pi^2\,a_{\rm ext}P_T a_{\rm ext}$, where $P_T$ is the transverse projector $\delta_{\mu\nu}-Q_\mu Q_\nu/Q^2$. The local term and the pole are required together by current conservation. In a convention for the axial matrix element with positive $f_\pi$ we obtain
$\langle 0|J_{A\mu}^a|\pi^b(p)\rangle=i\delta^{ab} f_\pi p_\mu$.
For independent variations with respect to the left and right sources the transverse mixed kernel in the positive Euclidean on-shell action has value $-f_\pi^2/4$ at zero. Correspondingly its invariant function after factoring out $Q^2P_T$ has a pole with coefficient $-f_\pi^2/4$. We will normalize $D$ by dividing this *kernel* at $Q$ by its constant limit. Confusing the kernel with the invariant function would leave an extra $1/Q^2$ in $D$.

There is no second massless transverse vector generated by the join. A mode with zero four-dimensional mass and no boundary source obeys $\partial_Z(k\partial_Z A_\mu)=0$. Both boundary values vanish. The only solution is zero. A constant nonzero vector, if allowed as a source, has infinite four-dimensional kinetic norm $\int k^{-1/3}dZ$. Gauging one of the boundary symmetries with an extra boundary action would change this statement. The pion norm instead uses $\int k^{-1}dZ$. It is this difference between two integrals of the same background that allows a dynamical scalar and a prescribed vector source.

### 3.3 Representations and the first lines

In the open-string description the two possible orientations of a string connecting the colour and flavour stacks give conjugate charges. A colour fundamental with its left index at one asymptotic intersection is in a fundamental or antifundamental flavour representation according to the chosen orientation. A gauge-invariant interpolator $\bar q_R q_L$ has the matrix law (7). The two chiral actions are independent before choosing a vacuum. At ${\cal U}=1$ the stabilizer is $g_L=g_R$. Under it the tangent to the nonsinglet pion manifold is the adjoint, of dimension $N_f^2-1$. We omit the singlet axial mode, whose mixing with bulk RR fields is important in a different order of the colour expansion.

The massive transverse equation obtained below is reflection invariant. On the full interval its lowest Dirichlet eigenfunction is strictly positive in the interior, even under reflection, and gives a vector. The next has one node, is odd, and gives an axial vector. There is one spin triplet per generator for each massive mode in four dimensions. These statements follow by the node theorem on the cut interval followed by the finite-norm limit, or by the positive inverse operator constructed in Section 5. They refer to the brane gauge field. Embedding fluctuations and harmonics on the sphere supply additional representations.

| Four-dimensional state | Vector flavour | Radial datum | Matrix element fixing the identification |
|---|---|---|---|
| Goldstone pion | adjoint | constant $A_y$ | $i f_\pi p_\mu$ in $J_A$ |
| Lowest spin one | adjoint | even Dirichlet mode | equal outward fluxes in $J_L,J_R$ |
| Next spin one | adjoint | odd Dirichlet mode | opposite outward fluxes |
| Classical electric string | fixed external indices if present | minimum of $a(U)$ | fundamental loop area (3) |

A gauge field at a point in the interior does not by itself act as a left-handed quark operator. The flavour charge of a particular meson is determined by the transformation of both of its indices. The following comparison keeps the two boundary matrices independent until after functional differentiation.

## 4. A single equation for three experiments

### 4.1 Dirichlet data and the mixed term

In the coordinate (8), the gauge action becomes
$$
 S_{\rm YM}=\frac{f_\pi^2}{4}\int d^4x\,dy\,\operatorname{tr}
  \left(F_{\mu y}F_{\mu y}
       +\frac{w(y)}{2M^2}F_{\mu\nu}F_{\mu\nu}\right),
 \quad w(y)=\pi^2\sin^{-4/3}(\pi y).                              \tag{10}
$$
In fact $dZ=\pi k\,dy$ and $k=\csc^2(\pi y)$. This derivation also gives an interval formulation independent of (1). For coefficients $p(\xi)>0$ on $F_{\mu\xi}^2$ and $r(\xi)>0$ on $F_{\mu\nu}^2/2$, absorb the common trace normalization into them. If $B=\int d\xi/p(\xi)$ is finite, set $dy=d\xi/(Bp)$. Then $f_\pi^2/4=1/B$ and $w=M^2B^2pr$. Once the two endpoints have been identified, an ordinary reparametrization of $\xi$ cannot change $w$ expressed as a function of $y$.

Put $s=q^2$ for the moment. For one transverse Fourier component work with real data at the two ends of the interval. The Euler equation, with its sign fixed by positivity, is
$$
 -v''+s w v=0,\qquad v(0)=r,\quad v(1)=l .                       \tag{11}
$$
The field with $r=l=1$ is $V_s$. Let $B_s$ denote the solution with $r=0,l=1$. The two boundary fluxes of a solution are $-v'(0),v'(1)$. Differentiation of the quadratic on-shell action gives the coefficient $-f_\pi^2 B_s'(0)/4$ for the mixed derivative. The two diagonal entries may need subtractions. At fixed cutoff this follows immediately by integration by parts. The constancy of the Wronskian of two solutions guarantees equality of the two mixed derivatives even when the interval is asymmetric. Thus $D=B_s'(0)$.

For $s\ge0$, $V_s$ is strictly positive, by minimization or the differential equation. Reduction of order gives
$$
 B_s(y)=V_s(y)\frac{\int_0^y V_s(u)^{-2}du}{\int_0^1 V_s(u)^{-2}du},
 \qquad D(q)=\left(\int_0^1 V_s(y)^{-2}dy\right)^{-1}.             \tag{12}
$$
At a singular end $V_s'$ can diverge. In the derivative of this formula it is multiplied by an integral of order $y$. For (10) the divergence is at worst $O(y^{-1/3})$ since $V_s$ is bounded and $V_s''=s w V_s$. The product tends to zero. A localized kinetic counterterm for the right source or the left source alone cannot change (12). A boundary functional containing an independent link joining the two sources could do so.

This answer has a second interpretation. Keep the two boundary values of the difference from a multiple of $V_s$ fixed, and write $v=V_s h$. In the quadratic action the field equation for $V_s$ cancels the undifferentiated $h^2$ terms up to a local boundary term. The interior minimization is exactly that of $\int V_s^2 |h'|^2dy$. Its conductance is (12). The change of variable must be made *after* fixing the external source normalization, since a momentum-dependent rescaling of the boundary values would also change this conductance.

### 4.2 The elastic vector vertex

Consider two normalizable pion legs on mass shell and one external transverse vector with adjoint index $a$. In a charged channel define $F$ by
$$
 \langle \pi^b(p')|J_{V\mu}^a|\pi^c(p)\rangle
    =(T^a_{\rm adj})_{bc}\,(p'+p)_\mu F(q),
 \qquad p^2=p'^2=0,\quad Q^2=-(p'-p)^2.                           \tag{13}
$$
We use a unit generator, so $F(0)=1$. This amplitude can be obtained from the cubic action on the three linearized solutions. Terms in the quadratic action involving the second variation of the solution disappear by stationarity with fixed external vector data and by taking the pion residues. Equivalently, one can take small wave packets and use the free equations on the external pion legs. A mixing term proportional to the pion equation of motion contributes to contact terms in the current correlator but has no double pion pole.

For clarity take $A_y=2\pi^b(x)t^b/f_\pi$ for the pion waves, independent of $y$, and $A_\mu=V_s(y)v_\mu^a t^a$ for the vector. The linear pion mode has zero $A_\mu$. The only term with two pion amplitudes and one vector in (10) comes from the cross between $\partial_\mu A_y$ and $-i[A_\mu,A_y]$. The term containing $-\partial_y A_\mu$ in the same square has at most one pion at cubic order. The transverse field strength has none. With the canonical kinetic norm the coefficient multiplying the adjoint generator is therefore
$$
 F(q)=\int_0^1 V_s(y)\,dy .                                        \tag{14}
$$
This integral also explains how infinitely many massive vectors can contribute to a unit charge. At zero momentum their common source solution is the constant one, including arbitrarily close to the ends. Projecting it on a small number of normalizable fields before taking the integral need not preserve its value.

One may instead gauge away $A_y$ using a transformation linear in $y$ at first order in the pion. Part of the answer then comes from a boundary rotation of the source and part from transverse interactions. Using (11), the integration by parts that reconciles these descriptions is particularly simple. Define $a_*(y)=y(1-y)$. Since $a_*''=-2$ and $a_*$ vanishes at both ends,
$$
 s\int_0^1 a_* w V_s\,dy
     =\int_0^1 a_* V_s''\,dy=2(1-F(q)).                           \tag{15}
$$
The first term in $1-(s/2)\int a_*wV_s$ is precisely the charge. The integral contains the profile difference between a linear interpolation and its square. Its separate convergence at both ends follows from $a_* w=O(y^{-1/3})$ near zero and the reflected estimate near one. The cancellation controls the use of (14) at large virtuality.

### 4.3 A parity-odd measurement

Use two vector currents with commuting generators $Q_1,Q_2$ and a pion generator $t$ with $\operatorname{tr}(t\{Q_1,Q_2\})\ne0$. At this order the pseudoscalar amplitude is proportional to
$\epsilon_{\mu\nu\alpha\beta}k_1^\alpha k_2^\beta$.
The coefficient of this tensor can be defined at noncollinear momenta by analytic continuation and then taken to zero virtualities. A strictly collinear zero-mass decay has vanishing physical phase space. It is the invariant amplitude, or a residue of a current correlator, that enters our test.

Choose the local polynomial in the external sources which conserves vector charge. In the gauge just used the pion vanishes in the pullback of $A$ to either four-dimensional boundary. The cubic, commuting part of $\omega_5$ is $\operatorname{tr}(A\,dA\,dA)$. Vary it once with respect to $A_y\,dy$. The two terms containing derivatives of the variation can be integrated by parts, giving three equal terms. The pullback of a boundary term containing $dy$ vanishes. The two remaining field strengths must both have their indices in ordinary space. Inserting the pion and the two linear vector solutions leaves, with the sign of (6), the tensor coefficient
$$
 {\cal A}(q_1,q_2)
   =\frac{N_c}{4\pi^2 f_\pi}\operatorname{tr}(t\{Q_1,Q_2\})\,K(q_1,q_2),
 \qquad
 K(q_1,q_2)=\int_0^1 V_{q_1^2} V_{q_2^2}\,dy .                    \tag{16}
$$
For $t=\operatorname{diag}(1,-1)/2$ on the first two flavours and both generators $\operatorname{diag}(2,-1)/3$ the trace is $1/3$. With three colours this gives $1/(4\pi^2 f_\pi)$ at zero, with the external gauge couplings stripped. The anomaly convention can also be fixed by descent of (6). The variation is the difference of the two boundary descent forms. A simultaneous vector transformation has a conserved current after the vector prescription. For an axial transformation the coefficient of the two-vector anomaly is saturated by the pion at zero momentum. With sources alone a local polynomial can redistribute contact terms. It has no propagating pion pole.

In particular the form factor with one real vector leg is exactly (14) in this action. This equality uses both the pion profile and the absence of an independent parity-odd three-field vertex. Chiral symmetry by itself fixes the soft anomaly. It allows derivative interactions which modify the finite-momentum continuation. In the equal-virtuality measurement we write $K(q)=K(q,q)$.

The normalizations in (9), (12), (14) and (16) can be fixed in different experiments. First determine the current generators and $N_c$, then take the axial pole residue in a two-point function. Determine the tension from the colour sector. Measure (13) with one charged transition and (16) with a suitable neutral state. In (12) one differentiates with respect to sources at opposite ends. There is no need to compare a scheme-dependent diagonal current expectation at two different momenta.

## 5. A transmission experiment using the spectrum alone

### 5.1 The singular endpoints

The integrated length in $y$ is finite, yet the weight of the constant function in the transverse vector Hilbert space is infinite. We give an argument that keeps track of this distinction. Let
$$
 G(y,x)=\min(y,x)\,[1-\max(y,x)],\quad
 L_s=-\partial_y^2+s w,\quad
 A=\int_0^1 y(1-y)w(y)dy .
$$
$G$ is the Dirichlet inverse at $s=0$ in Lebesgue measure. In this section $w$ can be any strictly positive, locally integrable weight with $A<\infty$. The D8 example satisfies this condition. Assume real data for the comparison argument. The complex extension used for the poles will follow from an absolutely convergent determinant.

For a zero-end function of finite derivative norm, $v(y)$ is the inner product of $v'$ with $\mathbf1_{[0,y]}-y$ in the space of functions of zero mean. In particular
$$
 |v(y)|^2\le y(1-y)\int_0^1|v'|^2dy .
$$
The map $v'\mapsto\sqrt w v$ is Hilbert–Schmidt with squared norm $A$. Its product with its adjoint is the positive trace-class operator $B=\sqrt w\,G\,\sqrt w$ on ordinary $L^2$. There is no vector zero mode. Its nonzero eigenvalues are $1/\lambda_n$, where
$$
 -v_n''=\lambda_n w v_n,\qquad v_n(0)=v_n(1)=0,\qquad
 \int_0^1 w v_m v_n\,dy=\delta_{mn},\qquad m_n^2=M^2\lambda_n .     \tag{17}
$$
The eigenfunctions have finite derivative energy. Cutting off $w$ near the endpoints changes the Hilbert–Schmidt map by a norm bounded by the square root of the omitted trace. This gives trace-norm convergence of the products. The singular endpoints cannot add a continuum of low eigenvalues in this limit.

For the D8 endpoint, matching the Dirichlet solution to a prescribed slope at zero is legitimate because $\int_0^c y w(y)dy<\infty$ for $c<1$. The solution with zero value and unit slope obeys
$$
 u_s(y)=y+s\int_0^y(y-x)w(x)u_s(x)dx.                             \tag{18}
$$
Iteration starting with $y$ gives a convergent expansion. To see the control through the other end, the coefficient of $s^j$ in $u_s(1)$ is an integral over ordered points $0<x_1<\cdots<x_j<1$ of
$$
 x_1(x_2-x_1)\cdots(x_j-x_{j-1})(1-x_j)\prod_i w(x_i).
$$
Each middle difference is at most $x_{i+1}(1-x_i)$. Thus the integral is bounded by $A^j/j!$. The same majorant after division by $y$ applies at a truncated upper end by using $1-x_j/y\le1-x_j$. The solution is entire in $s$ at every point including one. Reflection constructs the unit-slope solution vanishing at the other end. For real nonnegative $s$ their endpoint normalizations are positive.

### 5.2 The characteristic function

The product of differences in the ordered integral is also $\det G(x_i,x_j)$. For example, start with the covariance matrix $\min(x_i,x_j)$ including $x_{j+1}=1$. Successive first differences make it the diagonal matrix of interval lengths under a triangular congruence with determinant one. Taking the Schur complement of the last entry, equal to one, gives $G$. Consequently the ordered coefficients of (18) are precisely those of the Fredholm determinant of $1+sB$. One may first work with bounded weights and then use the trace estimate. Normalization of the solution at one gives $B_s=u_s/u_s(1)$, so
$$
 \boxed{D(q)=\frac{1}{u_s(1)}
       =\prod_{n=1}^{\infty}\left(1+\frac{Q^2}{m_n^2}\right)^{-1}.} \tag{19}
$$
The symbol $B_s$ is the boundary solution in (12), whereas the operator $B$ has no subscript. A finite chain with nearest-neighbour links already has a product of this kind [7]. The derivation here specifies which singular continuum limit preserves the normalization. An entire multiplier equal to unity at zero would be invisible in a list of poles. Its absence follows from (18), including the derivative normalization at the far end.

To exhibit the pole weight, normalize a real Dirichlet eigenfunction as in (17). Differentiate (18) or the equation for $u_s$ at $s=-\lambda_n$. The derivative of $u_s(\partial_s u_s)' -u_s'\partial_s u_s$ is $w u_s^2$. The resulting endpoint relation is
$$
 -u'_{-\lambda_n}(1)\left.\partial_s u_s(1)\right|_{-\lambda_n}
   =\int_0^1 w u_{-\lambda_n}^2 dy .
$$
Finiteness at the right boundary follows by using the reflected unit-slope solution for $u_{-\lambda_n}$. For (10) the product of its linear zero with the possible divergence of $(\partial_s u_s)'$ vanishes. Hence the residue of $D$ in $s$ is $-v_n'(0)v_n'(1)$. The lowest has opposite endpoint slopes. The sign alternates with the number of nodes. No positive spectral measure for a single Hermitian field has been inferred from this mixed response.

Two useful experimental bounds require only a positive spacelike momentum. If the first $N$ masses give a partial product $D_N$ and $A_N=\sum_{n\le N}\lambda_n^{-1}$, the omitted contribution obeys
$$
 D_N e^{-s(A-A_N)}\le D\le D_N .
$$
They follow by bounding $\log(1+s/\lambda_n)$ between zero and $s/\lambda_n$. The slope sum can be obtained by measuring the elastic charge radius, as shown next. The result gives a finite-resolution check of the mixed response without assuming that any finite number of vectors saturate the current. A bound on the error in a timelike pole residue would require a separate continuation estimate.

## 6. Consequences at finite momentum

### 6.1 A strict ordering

For $s>0$ the solution $V_s$ lies between zero and one in the interior. Indeed an interior negative minimum contradicts the equation. Nonnegative solutions with an interior zero have zero derivative there and vanish identically by uniqueness. A positive interior maximum above the common boundary value contradicts convexity. These arguments can be made with the positive Dirichlet inverse for nonsmooth $w$. The solution decreases at each interior point with increasing $s$, since $-\partial_s V_s=L_s^{-1}(wV_s)$ with zero end values and the inverse has positive kernel. For (10) the integral is finite by the linear zero of that kernel against the source singularity.

Equip the interval with the probability measure $dy$. The function $v\mapsto v^{-2}$ is strictly convex for positive $v$. Jensen's inequality, the variance inequality and $V_s^2<V_s$ now give
$$
 \boxed{0<D(q)< F(q)^2 < K(q) < F(q)<1,\qquad q>0.}               \tag{20}
$$
Equality at the origin follows from the unit vector charge. For two distinct positive arguments the monotonicity in $s$ alone need not order the values of $V_s$ at two *different points*. For a reflection-symmetric interval, however, symmetry and convexity put the minimum at the centre for every $s$. Both profiles then increase with the distance to the centre. Integrating their product of differences at two independent points gives
$$
 F(q_1)F(q_2)\le K(q_1,q_2)
       \le\sqrt{K(q_1,q_1)K(q_2,q_2)} .
$$
The second bound uses only Cauchy–Schwarz. In an asymmetric interval one should retain the latter bound and test the former.

The ratio $K/F^2-1$ measures the variance of the field sampled by a unit pion, divided by the squared mean. An overall factor in a linear leg disappears. Transmission has the opposite sensitivity. A very small value of the profile in a restricted region makes a large contribution to $\int V^{-2}$. An ambiguity in the coupling of a source there can thus affect the mixed experiment with very little effect on the pion. Quantifying that sensitivity is useful before using (20) to test a putative flavour sector.

For example, vary $w\mapsto w+\delta w$ while keeping the resistance coordinate and the pion kinetic coefficient fixed. At positive $s$ let $G_s(y,x)$ be the zero-end Green function of $L_s$ in $dy$. Variation of the boundary solution and of the determinant gives
$$
 \begin{aligned}
 \delta F&=-s\int dx\,\delta w(x)V_s(x)\int dy\,G_s(y,x),\\
 \delta\log D&=-s\int dx\,\delta w(x)G_s(x,x).
 \end{aligned}                                                    \tag{21}
$$
These formulas are exact to first order for bounded compactly supported perturbations. The second follows also by varying the Wronskian in (12). The two kernels have the same shape at $s=0$ after taking out $-s$ and a factor two. At larger momentum one can distinguish the effects of adding a small vector kinetic term near the centre and adding one near an end. They can be simulated in a chain by changing a single inverse gauge coupling. Neither perturbation changes the pion decay constant at this order.

### 6.2 Slopes, curvatures and a measurement without a length calibration

Write
$$
 V_s=1-s\,a+s^2 b+O(s^3),\quad
 a(y)=\int G(y,x)w(x)dx,\quad
 b(y)=\int G(y,x)w(x)a(x)dx .
$$
Here $a$ and $b$ are coefficient functions on the interval and no longer metric components. The map $f\mapsto G(w f)$ is bounded on continuous functions in the supremum norm by $A$, since $G(y,x)\le x(1-x)$. This justifies expansion in a neighbourhood of zero, with endpoints included. Write $\langle\cdot\rangle$ for the uniform average, $\bar a=\langle a\rangle$ and $\bar b=\langle b\rangle$. Integration of $G$ gives $\bar a=A/2$. Expanding the three measurements gives
$$
 \begin{aligned}
 F&=1-\bar a s+\bar b s^2+O(s^3),\\
 K&=1-2\bar a s+(2\bar b+\langle a^2\rangle)s^2+O(s^3),\\
 D&=1-2\bar a s+
      (2\bar b-3\langle a^2\rangle+4\bar a^2)s^2+O(s^3).
 \end{aligned}                                                    \tag{22}
$$
In the usual elastic convention $F=1-Q^2\langle r_\pi^2\rangle/6+\cdots$. Thus
$$
 \langle r_\pi^2\rangle=3\sum_n m_n^{-2},\qquad
 \lim_{q\downarrow0}\frac{F^2-D}{K-F^2}=3 .                       \tag{23}
$$
The ratio is defined because $-a''=w$ prevents $a$ from being constant. The common nonzero coefficient in the denominator after division by $q^4$ is $\langle(a-\bar a)^2\rangle$. No meson mass, tension or choice of unit for the momentum occurs in the ratio. Small errors in the slopes can imitate a large change in it, since the cancellation is through order $q^2$. A comparison of fitted coefficients should first test the linear relations and retain their covariance.

There is an alternative check. Differentiating (19) once at $s=0$ gives the slope $-A$ and twice gives $A^2+\sum\lambda_n^{-2}$. In (22) the same second derivative is $4\bar b-6\langle a^2\rangle+8\bar a^2$. This equality is a constraint on an integral involving the *square* of the Green function. It can be checked directly without spectral residues. With $x\le y$,
$$
 \int_0^1 G(t,x)G(t,y)dt
  =\frac{x(1-y)}{6}\left(2y-y^2-x^2\right).
$$
The three polynomial integrations run over $(0,x),(x,y),(y,1)$. Also
$2\bar b=\frac12\iint [a_*(x)+a_*(y)]G(x,y)w(x)w(y)\,dx\,dy$.
On combining the kernels, $4\bar b-6\langle a^2\rangle+4\bar a^2$ has integrand $G(x,y)^2w(x)w(y)$. The diagonal has no special prescription for an absolutely continuous weight. This verifies the second-order normalization, including the coefficient of $\bar a^2$ from inverting the transmission.

The elastic convention in (23) is the three-dimensional derivative convention of a form factor with invariant momentum transfer. The fluctuating variable in the proof is a coordinate in an internal gauge action. There is no assignment of $y=1/2$ to a distance from the spatial axis of a string. In particular a measurement of a static tube with two transverse directions would use a different Fourier coefficient for its second moment.

### 6.3 A further test with more than two virtualities

For any finite set of nonnegative momenta the matrix $K(q_i,q_j)$ is the Gram matrix of the vector fields in the pion measure. Adjoining $q_0=0$ and taking its Schur complement shows that $K(q_i,q_j)-F(q_i)F(q_j)$ is positive semidefinite. With distinct positive $q_i$ and smooth positive $w$ it is positive definite. To see the strict result, a null direction would give a linear combination of the profiles equal to a constant on the interior. Repeated application of $w^{-1}\partial_y^2$ gives the same relation with each profile multiplied by successive powers of its squared virtuality and the constant removed. The resulting Vandermonde system forces every coefficient to vanish.

In a chain with only finitely many sampling points a corresponding Gram matrix must eventually lose rank. The precise sampling measure in such a chain depends on how the anomalous action is implemented. A finite-rank failure of the continuum test would be informative if one had independently verified that the two vector currents sample the same pion measure. The test does not identify a unique microscopic construction from a positive determinant.

## 7. How far does a large momentum reach?

### 7.1 The metric that enters propagation

The exponential fall of $D$ involves a different length from the integral in (8). Define
$$
 z(y)=\int_0^y\sqrt{w(x)}\,dx,\qquad h(z)=w(y(z))^{1/4},
 \qquad \ell=z(1).
$$
Then $dy=dz/h^2$. For the D8 line the explicit integrals are
$$
 z=\int_{-\infty}^{Z}\frac{dZ'}{(1+Z'^2)^{2/3}},\qquad
 \ell=\frac{\sqrt\pi\,\Gamma(1/6)}{\Gamma(2/3)},\qquad
 h=\sqrt\pi\,k^{1/6}.                                              \tag{24}
$$
The beta integral follows by putting $Z^2=t/(1-t)$ on a half-line. The length in physical units is $\ell/M$. It is the leading attenuation length in the logarithm of the Euclidean transmission. It can also be measured by the high radial level spacing. Cutting off a small length at both ends leaves an ordinary oscillation problem; the inverse-square ends below change the phase by order one. In particular the density of high modes per unit $m/M$ is $\ell/\pi$.

On transforming the wavefunction to $\psi=h v$ we obtain
$$
 -\psi_{zz}+\frac{h_{zz}}h\psi=-q^2\psi,\qquad
 W_z(hv_1,hv_2)= W_y(v_1,v_2).                                    \tag{25}
$$
Here $W(a,b)=ab'-a'b$. The transformation preserves the flux exactly. At the left end, $z=3\pi^{1/3}y^{1/3}[1+O(y^2)]$ and $h=3\sqrt\pi\,z^{-1}[1+O(z^6)]$. At the right end use $\ell-z$. A source has the more singular solution $\psi\sim C/z$, a mode with vanishing boundary data the regular one $\psi\sim{\rm const}\,z^2$. Interchanging these solutions would lead to the wrong factor of momentum multiplying the exponential.

For use below consider the somewhat larger class of intervals with
$$
 h(z)=\frac{C_L}{z}(1+O(z^2)),\qquad
 h(\ell-z)=\frac{C_R}{z}(1+O(z^2)),\qquad C_L,C_R>0 .             \tag{26}
$$
We assume two differentiable orders of the corresponding expansions with $h_{zz}/h-2/z^2$ bounded near each end, and $h$ smooth and positive in the interior. The normalization is $\int dz/h^2=1$. The D8 example has $C_L=C_R=3\sqrt\pi$. Equations (25) and (26) give a precise statement of the hypothesis on the high modes in this class. For example, on a half-interval with either a Dirichlet or a Neumann condition at the interior endpoint one can bracket the potential by $2/z^2$ plus two constants. The regular solutions for the reference problem are proportional to $\sin(kz)/(kz)-\cos(kz)$ at positive energy $k^2$. Counting their zeros gives the density just quoted by ordering the two half-interval spectra. A finite jump of potential at a chosen division point would have no leading effect on this counting.

### 7.2 Matching an end to a regular interior

For the inverse-square potential alone two independent solutions at negative energy are
$$
 d_q(z)=(q+1/z)e^{-qz},\qquad
 g_q(z)=(q-1/z)e^{qz}.
$$
Their sum is regular, $d_q+g_q=(2/3)q^3 z^2+O(q^5z^4)$ near zero. The first is decreasing with a fixed coefficient of the source singularity. For a unit wave incident from the left the boundary-layer profile for $v$ is
$$
 V_{q^2}(t/q)\ \longrightarrow\ (1+t)e^{-t}                       \tag{27}
$$
where the argument on the left denotes the optical coordinate. The limit holds also for the solution with zero source at the far end. One might try to derive the coefficient of $D$ just by extending (27) across the interval. That would propagate a small reflected error by a large factor. A regular solution growing away from each endpoint gives a stable way of calculating the transmission.

In fact let $\psi_L=h u_s$ with $u_s$ given by (18), and let $\psi_R$ have unit inward derivative in $y$ at the right and zero right value before multiplication by $h$. Then $\psi_L\sim z^2/(3C_L)$ at zero. For $0<z\le z_m<\ell$, put
$$
 R_q(z)=\frac{d_q(z)+g_q(z)}{2C_L q^3}.
$$
Both $R_q$ and its derivative are positive there. Write $\psi_L=R_q v_*$ and $U_*=h_{zz}/h-2/z^2$. The new equation has the integral form
$$
 v_*(z)=1+\int_0^z R_q(b)^{-2}
                   \int_0^b R_q(a)^2 U_*(a)v_*(a)\,da\,db .       \tag{28}
$$
The logarithmic derivative of $R_q$ is at least $q$. Indeed $R_q'-qR_q$ is positive near zero, and its derivative plus $q$ times itself is $2R_q/z^2>0$. Hence $R_q(a)/R_q(b)\le e^{-q(b-a)}$ for $a<b$. Iteration of (28) bounds $|v_*-1|$ by $e^{z_m\|U_*\|_\infty/(2q)}-1$ and $|v_*'|$ by $\|U_*\|_\infty e^{z_m\|U_*\|_\infty/(2q)}/(2q)$. This establishes the normalization of the large growing wave with an error small relative to it. The reflected estimate uses $C_R$ and $\ell-z$ on its own segment.

At any fixed interior division point the growing solutions therefore satisfy
$$
 \psi_L=\frac{e^{qz}}{2C_L q^2}(1+O(q^{-1})),\qquad
 \psi_R=\frac{e^{q(\ell-z)}}{2C_R q^2}(1+O(q^{-1})).
$$
The logarithmic derivatives are respectively $q+O(q^{-1})$ and $-q+O(q^{-1})$. At the right end the negative of their Wronskian is $u_s(1)$. Equations (19) and (25) give
$$
 D(q)=2 C_L C_R q^3 e^{-q\ell}(1+O(q^{-1})).                       \tag{29}
$$
This argument fixes the factor two from two inward normalizations. In particular no undetermined surface factor has been set to unity at the middle of the interval.

To justify (27) for integration, the left source in Schrödinger variables is $D\psi_R$, and similarly the right source is $D\psi_L$. On $0<z\le z_m$ an equivalent expression for the left solution is
$$
 \psi_L(z)\left[\int_z^{z_m}\frac{db}{\psi_L(b)^2}
             +\frac{D\,\psi_R(z_m)}{\psi_L(z_m)}\right].
$$
The coefficient follows from the Wronskian. Replacing $\psi_L$ in the integral by $R_q$ incurs a relative $O(q^{-1})$ error by (28). The exact integral with upper limit infinity for $R_q$ gives $R_q(z)\int_z^\infty R_q^{-2}=C_L d_q(z)$, as one sees by differentiating and comparing at zero. The replacement of the upper limit and the displayed matching value contribute only exponentially small corrections on $z\le z_m/2$. The right source is exponentially small there as well. On a closed interior subinterval separated from both endpoints the previous growing-solution estimates bound the sum by a polynomial times an exponentially small factor. These estimates also provide integrable majorants after putting $t=qz$ at either end. Thus the tail of the other endpoint cannot change any of the leading powers in the pion integrals.

### 7.3 One real photon, two virtual photons and a transmitted current

For any fixed $a\ge0$ use vector virtualities $q,aq$. Near an end the measure in (14) and (16) is $z^2 dz/C_i^2$ to leading order. Equations (27)–(29) imply
$$
 \begin{aligned}
 q^3 F(q)&\longrightarrow 8(C_L^{-2}+C_R^{-2}),\\
 \frac{K(q,aq)}{F(q)}
  &\longrightarrow \frac{1}{(1+a)^3}+\frac{3a}{(1+a)^5}.
 \end{aligned}                                                    \tag{30}
$$
Indeed, the first integral is $\int_0^\infty t^2(1+t)e^{-t}dt=2+6$. For the second, the polynomial in the same integral becomes $t^2[1+(1+a)t+at^2]$ and the exponent $-(1+a)t$. The case $a=0$ follows directly from (16). The formula respects interchanging the two legs and rescaling which momentum is taken to infinity. The limit is for fixed ratio. It is not an error estimate uniform in a second momentum changing on an arbitrary scale.

For the D8 line the coefficients are
$$
 \begin{aligned}
 D(q)&\sim18\pi q^3 e^{-q\ell},\qquad
 F(q)\sim\frac{16}{9\pi q^3},\qquad K(q,q)\sim\frac{7}{18\pi q^3},\\
 \boxed{\lim_{q\to\infty} e^{q\ell}D(q)F(q)=32},&\qquad
 \boxed{\lim_{q\to\infty} e^{q\ell}D(q)K(q,q)=7}.
 \end{aligned}                                                    \tag{31}
$$
For unequal ends replace 32 by $16(C_R/C_L+C_L/C_R)$ and 7 by $7(C_R/C_L+C_L/C_R)/2$. The minimum of each coefficient is attained exactly at equal end strengths. These two limits cannot determine which of the ends is stronger. Inverting the first gives the ratio of strengths up to interchange. Their quotient checks the endpoint index independently of the asymmetry. Measurement of $\ell$ is essential because an additive error in it is multiplied by $q$ in the exponential.

A useful variant avoids the exponentially small absolute reading. With two momenta $q$ and $q+b$ for fixed $b>0$, $D(q+b)F(q+b)/[D(q)F(q)]$ tends to $e^{-b\ell}$. It determines the distance but removes precisely the coefficient identifying equal ends. A calibration using this ratio alone, followed by substituting the resulting finite-$q$ length in (31), would need an error $o(1/q)$. Using the high tower or the metric fixes the independent length for that comparison.

## 8. An independent interval calculation

### 8.1 A line with known eigenvalues

It is possible for a boundary expansion to give the correct power of $q$ and an erroneous constant in the exponentially small answer. We test (31) by solving another wall problem in two ways. Keep $\ell$ and take
$$
 x=\pi z/\ell,\quad 0<x<\pi,\qquad
 h=\sqrt{\ell/2}\csc x,\qquad dy=\frac{2}{\pi}\sin^2 x\,dx .
$$
This defines a positive gauge action by (10), with $w=h^4$. Both $C_i$ are $\ell^{3/2}/(\pi\sqrt2)$. The potential in (25) in $x$ units is $2\csc^2 x-1$. Write $\rho=q\ell/\pi$, $p^2=1-\rho^2$. The substitution
$$
 v=\cos x\,f-\sin x\,f',\qquad f''+p^2 f=0
$$
gives $v'=-\rho^2\sin x\,f$ and $v''-2\cot x\,v'-\rho^2 v=0$, with primes now in $x$. To produce Dirichlet vector modes one takes $f=\sin(nx)$ with integer $n$. The apparent mode at $n=1$ gives the identically zero $v$. At $n=0$, a linear $f$ vanishing at both ends is zero. For $n\ge2$ the modes are nonzero and the transformation is invertible away from $\rho=0$. The separate zero-energy equation excludes a missing Dirichlet mode there. Thus the spectrum is $(m_n/M)^2=\pi^2(n^2-1)/\ell^2$, $n\ge2$.

Use these masses directly in (19). Euler's sine product with the first factor removed gives
$$
 D=\prod_{n=2}^\infty\frac{n^2-1}{n^2-p^2}
   =\frac{\pi p\rho^2}{2\sin\pi p}.                               \tag{32}
$$
In the numerator the finite product of $1-1/n^2$ tends to $1/2$. Alternatively take $f=\sin[p(\pi-x)]/\sin(\pi p)$, with values one and zero. The inward flux at the far end is the limit of $-v'/(dy/dx)$ at $\pi$, giving exactly (32). This computation resolves both the fictitious zero mode and the constant factor. In particular removing a massless pion from a list of vector poles by an unnormalized power of momentum would give the wrong answer.

For equal unit sources take
$$
 f=-\frac{\sin[p(x-\pi/2)]}{\sin(\pi p/2)} .
$$
In (14) integrate the derivative of $f$ by parts. The result is $(8/\pi)\int_0^\pi\sin^2 x\cos x\,f\,dx$. For odd $n$, the integral of $\cos(nx)f$ is $2p\cot(\pi p/2)/(n^2-p^2)$ by a boundary Wronskian. The difference for $n=1,3$ gives
$$
 F=\frac{32p\cot(\pi p/2)}{\pi\rho^2(8+\rho^2)}.                   \tag{33}
$$
At $\rho=0$ the two zeros cancel to give one. At $\rho=1$ both (32) and (33) are interpreted by continuity. The absence of the axial poles from (33) follows from reflection of the current, even though they are necessary in (32).

For $\rho>1$ put $\alpha=\sqrt{\rho^2-1}$. Directly from (32) and (33),
$$
 DF=\frac{8\,\alpha^2}{(8+\rho^2)\sinh^2(\pi\alpha/2)} .
$$
Here we used $\sinh(\pi\alpha)=2\sinh(\pi\alpha/2)\cosh(\pi\alpha/2)$. The difference $\pi\rho-\pi\alpha=\pi/(\rho+\alpha)$ tends to zero. This proves the first number in (31) without the growing-solution approximation.

### 8.2 The second insertion

In the same example set $P(x)=\cos x+\alpha\sin x$. The symmetric solution has a simple real expression
$$
 V(x)=\frac{P(x)e^{-\alpha x}+P(\pi-x)e^{-\alpha(\pi-x)}}
             {1-e^{-\pi\alpha}} .
$$
Squaring before integrating keeps an interference term of either sign. More explicitly
$$
 K=\frac{4}{\pi(1-e^{-\pi\alpha})^2}\left[
 \int_0^\pi \sin^2 x\,P(x)^2 e^{-2\alpha x}dx
 +\frac{\pi}{8}(3\alpha^2-1)e^{-\pi\alpha}\right].                \tag{34}
$$
The second term follows from $P(x)P(\pi-x)=\alpha^2\sin^2 x-\cos^2 x$. For the first use
$\sin^2 x\cos^2 x=(1-\cos 4x)/8$,
$\sin^3 x\cos x=(2\sin 2x-\sin 4x)/8$ and
$\sin^4 x=(3-4\cos 2x+\cos4x)/8$.
For even $n$ the cosine and sine integrals with $e^{-a x}$ are $(1-e^{-\pi a})(a,n)/(a^2+n^2)$. Equivalently, rescaling the exact integral by $\alpha$ bounds its integrand by $t^2(1+t)^2e^{-2t}$ after multiplying by $\alpha^3$, with pointwise limit equal to this bound. The integral of the limit is $1/4+3/4+3/4=7/4$. We obtain $\alpha^3 K\to7/\pi$ and from (32) $D\sim\pi\alpha^3 e^{-\pi\alpha}$. This verifies the second number in (31). The interference term alone cannot be used to calculate the anomaly matrix element even though it sees both walls.

These tests use the same endpoint indices and a different interior. They establish the independent interval clause of [P49](../../PREDICTIONS.md#p49--three-measurements-of-a-joined-flavour-brane). They do not measure high modes in the D4 vacuum. To isolate the dependence on the indices we next change the metric power at the two ends while retaining the same holonomy, trace and inflow.

## 9. Two scale-invariant arms

On each of two identical arms take the conformal radial coordinate $0<z\le L$ increasing inwards. Identify the two gauge fields at the common end and set the sum of their inward fluxes to zero. They arise from varying the action with the value at the join free. For a parity-even vector the condition is Neumann. For an axial source it is Dirichlet. Choose the coefficient of $(\partial_z v)^2+q^2 v^2$ proportional to $1/z$. This is the weight of an ordinary Maxwell field in five-dimensional anti-de Sitter space with a reflecting infrared end. In our normalized notation $h^2=L^2/z$ and $|dy|=z\,dz/L^2$ on each arm. The orientation of the pion is continuous in the signed $y$ coordinate. The kinetic measure of the two arms adds to one.

Let $X=qL$ and $t=qz$. Then
$$
 V=t\,[K_1(t)+c I_1(t)],\qquad c=K_0(X)/I_0(X),                    \tag{35}
$$
where $I_\nu,K_\nu$ are the modified Bessel functions. The coefficient is obtained by differentiating $tK_1$ and $tI_1$. The ultraviolet value of the first term is one. Equations (12) and (14) can be integrated without a mode sum,
$$
 D=\frac{X}{2I_0(X)I_1(X)},\qquad
 F=\frac4{X^2}\left(1-\frac1{I_0(X)}\right).                       \tag{36}
$$
For the inverse norm use $(I_1/(K_1+cI_1))'=1/[t(K_1+cI_1)^2]$ and $K_1(X)+c I_1(X)=1/[X I_0(X)]$. For the elastic integral use the primitives $-t^2K_2(t)$ and $t^2 I_2(t)$. The lower limit of $t^2K_2$ is two. The upper endpoint contributes $-2/I_0(X)$ before the factor $2/X^2$. The low-momentum slopes are $-3/8,-3/16$ in $X^2$, as required by (22).

At large $X$ the normalizable tail of the growing Bessel function matters only exponentially in the integrals of positive powers of $V$. The standard large-argument form, obtainable by expanding the exponent at the maximum in the angular integral for $I_n$, gives $D\sim\pi X^2e^{-2X}$ and $F\sim4/X^2$. The equal-virtuality anomalous amplitude obeys
$$
 \lim_{X\to\infty} X^2 K=2\int_0^\infty t^3K_1(t)^2\,dt=\frac43 .
$$
To check the last integral insert $K_1(t)=\frac{t}{4}\int_0^\infty da\,a^{-2}e^{-a-t^2/(4a)}$ twice. The $t$ integral gives $4ab/(a+b)^3$ under $e^{-a-b}da\,db$. Integrating the fraction $a/(a+b)$ and then the sum gives $2/3$. Thus the products after multiplication by $e^{2X}$ approach $4\pi$ and $4\pi/3$. The short-distance quotient $K/F$ is $1/3$ here, compared with $7/32$ for the brane. The same charge assignments, pion constant and optical length can be arranged in the two theories by overall choices of kinetic coefficient and length. They leave this comparison unchanged.

Two uses of the scale-invariant arms are worth separating. They provide a simple four-dimensional form factor falling like $1/Q^2$. They also supply an external state with a specified wavefunction for a test at large centre-of-mass energy. A four-hadron amplitude has four external normalizations, a local scattering kernel and a prescription for continuing through timelike singularities. The power in (36) by itself establishes no fixed-angle scattering rule. A single background would have to predict the stress coupling of the same state and the high-energy amplitude.

## 10. Moving a source in from infinity

The D4 dilaton grows at large $U$. It is useful to know what would be read at a finite surface even in a classical calculation. Cut the optical interval at $z=\epsilon_L,\ell-\epsilon_R$, with $\epsilon_i>0$. Keep the original $h$ there and prescribe unit sources at the cut. Denote by $b$ the retained fraction of the original resistance,
$$
 b=\int_{\epsilon_L}^{\ell-\epsilon_R}\frac{dz}{h^2}.
$$
The pion constant squared increases by $1/b$ and the new averages divide the restricted measure by $b$. With the old optical units the mixed kernel divided by its *new* static value is $b$ times the Wronskian magnitude. These factors cancel in $DF$.

Suppose first that both ends obey (26) and take $q\epsilon_i=d_i$ fixed while increasing $q$. The decaying profile at the new boundary is $(1+d_i)e^{-d_i}$ in the old normalization, up to errors tending to zero. To justify division by it, use the two original source solutions to interpolate the two new boundary values. The matrix of their values at the cut has these two diagonal entries in the limit and exponentially small off-diagonal entries. The Wronskian divides by the determinant of that matrix. With $P(d)=(1+d)e^{-d}$ we get
$$
\begin{aligned}
 \frac{D_{\rm cut}}{bD}&\longrightarrow
                   \frac{1}{P(d_L)P(d_R)},\\
 bq^3F_{\rm cut}&\longrightarrow
      \sum_{i=L,R}\frac{\int_{d_i}^\infty t^2P(t)dt}{C_i^2P(d_i)},\\
 bq^3K_{\rm cut}&\longrightarrow
      \sum_{i=L,R}\frac{\int_{d_i}^\infty t^2P(t)^2dt}{C_i^2P(d_i)^2}.
\end{aligned}                                                    \tag{37}
$$
The first integral in the numerator is $e^{-d}(d^3+4d^2+8d+8)$. Both coefficients change even for two equal cutoffs. The exponent in (31) uses the *original* length here. If the measured length is the truncated one, the products acquire a further factor $\exp[-(d_L+d_R)]$. An extrapolation of the exponent alone misses finite changes in the coefficients.

For a fixed cut with regular ends, a different regime is reached. The local Schrödinger potential is bounded everywhere. The solutions at the two ends have amplitudes $h_i$ in the transformed field. The elementary free growing and decreasing solutions, perturbed by a bounded potential over finite length, now give
$$
 \begin{aligned}
 D_{\rm cut}&\sim2b q h_L h_R e^{-q\ell_{\rm cut}},\\
 F_{\rm cut}&\sim \frac{h_L^{-2}+h_R^{-2}}{bq},\qquad
 K_{\rm cut}\sim \tfrac12 F_{\rm cut},
 \end{aligned}
$$
where $\ell_{\rm cut}=\ell-\epsilon_L-\epsilon_R$ and $h_i$ are the fixed endpoint values. One can obtain the relative $O(1/q)$ error in the growing solution by replacing the reference $R_q$ in (28) by a constant times $\sinh(qz)$ with distance measured from the cut. For equal ends the products with the new exponential are four and two. The two orders of limits are distinguishable even with no statistical error in the measurement.

In the brane theory the useful range for (31) would require a large dimensionless momentum with the boundary layer resolved well before the cutoff. Equivalently $1\ll q\ll1/\epsilon_i$ on both ends. In the layer $z\sim1/q$ one has $|Z|\sim (3q)^3$ and $U/U_0\sim (3q)^2$. Equations (1)–(2) give $e^\Phi$ of order $\lambda^{3/2}q^{3/2}/N_c$ there. Along a family of models one can delay the strong coupling region by increasing $N_c$. The classical derivative expansion must be controlled as well. At the tip the local spacelike momentum in string units is $Q l_s/\sqrt{a_0}=Q/\sqrt{2\pi\sigma}$, of order $q/\sqrt{\lambda}$. It decreases toward the two ends. An exponentially small transmission is particularly sensitive to changes in the propagation equation. Even a small relative perturbation to the optical length must be small on the scale $1/q$. We have no uniform bound on all higher-derivative corrections from the full string theory.

These restrictions specify how the short-distance statements could fail as physical predictions. In the reduced problem they are ordinary asymptotic theorems. In an asymptotically free theory chiral symmetry breaking can give power contributions to the mixed correlator at large Euclidean momentum through local operators. A pure exponential from a separated pair of boundary sources has no such term. The finite chain analysis [7] already makes the short-distance operator expansion an important test. Algebra and anomaly matching do not supply the omitted short-distance operators.

## 11. What must a second realization reproduce?

It is straightforward to put two external flavour groups on an interval and reproduce the transformation law (7). An independent test starts by fixing $N_c$ through inflow, $f_\pi$ through the axial pole, and the static tension in the same model. The relative normalization (9) is then a measurement. Fixing both $M$ and $\lambda$ by fitting two meson observables and using (3) for the first time on an independently measured flux tube is also legitimate. Setting the tension by the very value of $f_\pi$ being tested would give no comparison.

Suppose an interval carries two independent gauge groups on its walls and a membrane can end on either. The light fields confined to one wall alone have no covariant derivative in the direction joining the walls. A pair of wall connections therefore gives no matrix with transformation (7) by multiplication of their separate holonomies. One must specify a common transported bundle, or supply a charged link with the two representations. If such a link is postulated, a four-dimensional kinetic term for it with any positive constant respects the same global symmetries. The anomaly coefficient can be fixed independently by a quantized term. Thus a table of boundary groups, even with both their anomalies, cannot predict (9).

There is a constructive comparison. Approximate the coordinate $y$ by a partition and put a gauge field at every interior vertex. Give each consecutive pair a unitary link. For transverse boundary data the gauge-fixed quadratic cost, in units of the common prefactor, is
$$
 {\cal E}=\sum_i\frac{(v_{i+1}-v_i)^2}{y_{i+1}-y_i}
                +s\sum_{\rm interior}w_i v_i^2 .
$$
Choose $w_i$ as the integral of $w$ in a cell about $y_i$, stopping short of singular endpoints. Link transformations telescope to (7). At $s=0$ minimizing the cost gives a linear interpolation. The fractions of the total pion kinetic norm are the interval lengths $\Delta y_i$ after the gauge constraint is imposed. The determinant of the tridiagonal interior matrix divided by its zero-momentum value gives the inverse transmission. Indeed the corner cofactor is the product of the intervening inverse spacings and has no dependence on $s$. This is a finite-dimensional explanation of [7] in the present variables. The determinant expansion converges to (18) if the measures $a_* w_i$ converge in quadrature including their tails. The open interval gives an actual prescription for the required links, couplings and their transformation laws.

At the anomalous vertex one must also transport the gauge transformation of each link. A sum of link actions with the descent of (6), each of the same integer level and opposite signs at its ends, cancels all interior anomalies. Gauge-invariant local terms on the links can modify momentum-dependent matrix elements. Choosing the continuum vertex (6) constrains them beyond telescoping the anomalies. The elastic amplitude requires the corresponding continuum limit of the ordinary kinetic interaction. These distinctions allow the interval to serve as a test of a proposed heterotic construction without identifying a wall index with a brane gauge field by assumption.

The two walls in the eleven-dimensional construction [8] provide a particularly interesting candidate. Here we have no derivation of the D8 kinetic coefficients from those walls, or of the transport of the two chiral flavour frames by the specified four-dimensional pion. The count of chiral gauge currents allowed by a particular critical string is a constraint on its internal conformal theory. The flavour matrices in (7) describe sources for four-dimensional matter. No bound of sixteen on their rank has been used or obtained. In particular a similarity to the integer part of the one-loop asymptotic-freedom bound for three colours cannot replace a derivation of a representation and its kinetic norm.

## 12. Disposition

We have followed a single pair of external flavour matrices through a vacuum pole, a mixed Euclidean kernel and two on-shell vertices. The most direct test at low momentum is the ratio three in (23). At high momentum a measurement of one real and one virtual photon determines the same normalized function as elastic pion scattering in the leading action. A measurement with two virtual photons then tests the shape of the solution independent of $f_\pi$. The value $7/32$ is specific to the endpoint behaviour in (26). The interval of Section 9 has the same current algebra and gives $1/3$.

The measurement of transmission by the full vector and axial spectrum supplies a second route to the exponential. Its prefactor is fixed here because both the normalizable solution and the pion measure are normalized by the same bulk kinetic term. The exact calculation in Section 8 reproduces the P49 coefficients 32 and 7 for equal ends. It shares the pion measure, the odd vertex and the endpoint indices with the construction under test. The unequal-end factors and the moving-cut formula remain derived predictions awaiting independent tests. The equations for the antipodal construction derive the promised coupling to a normalized state from a specified action. Identifying that state with the pion of light-quark QCD requires control of the additional modes at the compactification scale and of the intermediate range of momenta. Identifying the boundary source with the flavour of a particular long colour string would require an experiment containing that string.

An especially sharp next experiment is available on the two scale-invariant arms. The pion norm in them is already fixed. A tensor perturbation even under interchange of the arms has a specified coupling to that norm at zero momentum. One can ask where its normalizable spin-two pole appears, and whether scattering of the very same pion can be hard at fixed angle. This uses the pion wavefunction as an input to a second calculation instead of adjusting its power in each reaction.

## Appendix. Memory, scope and the historical record

**Remembered and rederived.** The connected embedding, the interpretation of the Wilson line, and the five-dimensional gauge and Chern–Simons terms are inputs from [3]. The gauge coupling reduction and the normalization of the pion have been worked through explicitly because of the discrepancy in the December text. The interval construction and finite spectral product have antecedents [5,7]. The derivation of the determinant in Section 5 also applies in a singular continuum limit.

**Remembered to choose the question.** A possible interval interpretation of chirality motivated the second example. The existence of such an interpretation in a full string compactification, a numerical value of a hadron radius, or the absence of additional low states has supplied no coefficient in the calculation. The action on the two arms is a comparison theory.

**Without a specific remembered answer.** The variance ratio, the asymmetry factor in the two transmission products, and the dependence on a moving radial cutoff are the tests for which we relied on the calculation in this article. The ingredients of the short-distance computation are elementary boundary asymptotics. We make no general priority claim for these combinations.

**Editorial comparison beyond December 2004.** The [August 2007 revision of the D4/D8 preprint](https://arxiv.org/abs/hep-th/0412141) records a normalization correction. Its Eq. (5.32) agrees with (9). The factor in the original version is important to the chronology. The later correction is independent evidence for the normalization and has no place as a discovery of this series. The [subsequent study of meson interactions](https://arxiv.org/abs/hep-th/0507073) and [boundary breaking on a slice](https://arxiv.org/abs/hep-ph/0507049) put the single-vector form factor in a wider setting. For source editions and the limits of the comparison see the [source record](SOURCES.md).

## References available at the date of the calculation

1. QCDS-03/S1, [The flavour radius and the tunnelling doublet of a non-Abelian vortex](../2003-flavour-vortex/paper.md), December 2003.
2. QCDS-02/1, [Seeing a wrapped electric string through the boundary](../2002-boundary-strain/paper.md), December 2002.
3. T. Sakai and S. Sugimoto, [Low energy hadron physics in holographic QCD](https://arxiv.org/pdf/hep-th/0412141v1), 14 December 2004, first preprint.
4. E. Witten, [Anti-de Sitter space, thermal phase transition, and confinement in gauge theories](https://arxiv.org/abs/hep-th/9803131), 1998.
5. D. T. Son and M. A. Stephanov, [QCD and dimensional deconstruction](https://arxiv.org/abs/hep-ph/0304182), 2003 preprint.
6. QCDS-99/S1, [What does the string at the tip carry?](../1999-string-at-the-tip/paper.md), October 1999.
7. R. S. Chivukula, M. Kurachi and M. Tanabashi, [Generalized Weinberg sum rules in deconstructed QCD](https://arxiv.org/abs/hep-ph/0403112), March 2004.
8. P. Hořava and E. Witten, [Heterotic and Type I string dynamics from eleven dimensions](https://arxiv.org/abs/hep-th/9510209), 1995 preprint.
9. F. Bigazzi, A. L. Cotrone, L. Martucci and L. A. Pando Zayas, [Wilson loop, Regge trajectory and hadron masses in a Yang–Mills theory from semiclassical strings](https://arxiv.org/abs/hep-th/0409205), October 2004 revision, §3.
