# Two twists of a confining electric string

**QCDS-00/1 · December 2000 · Counterfactual QCD string series**

## Abstract

A string can wind around a spatial circle and return to a rotated point in the internal space. On the regular wrapped fivebrane we prove that the shortest static string uses the smaller of two plane rotations, allowing all paths in the displayed classical metric. This bound depends on that metric up the throat. For the confining quotient with antiperiodic fermions, hold $L/b$ and the angles times the stiffness $K$ fixed as $K$ tends to infinity. With a nondegenerate fast vacuum and $o(K)$ changes in the dimensionless kinetic coefficients, the low angular motion reduces to a quantum rotor. Its vector gaps in units $1/(KL)$ split from $3/2$ to $0.79637$ and $3.28300$ when the product of the rescaled angles is four. Each component of the lower doublet carries nearly three times the weight of an upper component for a specified probe strain. We derive the total strength above the first line and a separate spin diagnostic from the three-form. A circle survives a subsequent limit of strong alignment. A continuum transfer calculation with all string fields and the identification of a normalized four-dimensional strain source remain open.

## 1. Can a string choose its internal position?

In four ordinary dimensions a long straight tube has two transverse displacements. In the compactified four-brane construction studied in QCDS-99/S1, the string also moves on a four-sphere. The four additional fields can remain light far beyond the length required to observe confinement. Counting oscillators by changing the boundary condition of the fermions is useful there. It leaves a question unanswered. Can we separate the extra *bosonic* fields by a measurement on the tube, and determine whether they move on a common space?

The regular fivebrane solution of [Maldacena and Núñez](https://arxiv.org/abs/hep-th/0008001) gives a particularly simple experiment. A compact three-sphere survives at the bottom of the string potential. Regard a point of the sphere as a unit quaternion $g$. Take space in the direction of the string to be a circle of circumference $L$. In going once around that circle, act on the quaternion by independent left and right multiplications. Each operation separately displaces every point an equal distance. In combination they can keep a whole circle fixed and move the points farthest from it by twice the individual angle. This changes the energy of the tube even though the geometry in each sufficiently small neighbourhood is unaltered.

There are two reasons to do the problem at finite length. First, the energy in a sector carrying one unit of electric flux requires no model of the ends of the string. The comparison with a pair of fixed probes concerns the tension, with the self-energies of the sources removed. Secondly, the slowest motion of a finite tube is the change of its mean orientation. The quantum energy required to localize this coordinate sets a scale for the imposed rotations. The classical answer loses the scale altogether. It selects a plane at arbitrarily small angle, much as an arbitrarily small torque would determine the orientation of a freely suspended classical body at rest.

Let $\sigma$ be the classical tension and $b^2=N\alpha'$ in the four-dimensional coordinates of the solution. The important dimensionless parameter is $K=\sigma b^2$. We use $K\gg1$ and small local string coupling at the tip. Use $L=12b$ for a definite experiment. The derivation allows other fixed values of $L/b$ on the same confining branch. The splitting can be sought in a range where the angular excitation energies are much smaller than the momentum of the first ordinary travelling wave. This is possible even though the inverse radius measured in tension units is small. A measurement of the tension alone would miss this hierarchy.

We follow one wound probe string. The ten-dimensional fields serve as sources of specified interactions and boundary conditions in a gauge system. All flux energies are relative to the unwound vacuum on the *same* quotient with the *same* spin lift. We assume the confining background, suppress changes of string number and take the weak string coupling limit before resolving small splittings. No comparison of the actions of different bulk saddles enters the calculation. Thermal compactification and phases of the bulk vacuum require their own comparisons.

Our first observable is the change of the lowest energy under a pair of spatial rotations. It involves only static boundary data. The second consists of the gaps and matrix elements measured by a strain with a prescribed angular dependence. We give an alternative construction for the gaps with a temporal rotation. The strain amplitudes require more information than the gaps. A microscopic implementation must realize a particular probe on the string. A broad source coupled equally to the whole sphere can have zero overlap with every member of the first multiplet. The weights refer to that stipulated probe insertion. Charge projection requires isolating the wound contribution on the twisted quotient. Neither measurement has been identified with an ordinary Wilson loop in four-dimensional pure gauge theory.

Section 2 gives the classical minimum. Sections 3 and 4 identify the other fields which can respond to the twist. Sections 5 to 8 keep the uniform coordinate quantum mechanical, derive its line strengths and compare the predictions with direct solutions of the wave equation. Section 9 describes measurements in the electric sector and the limits of the four-dimensional inference. The appendix tests the effect of spatial fluctuations in a separate regulated model. We use the chronology of this series throughout the argument. A final historical note records earlier working calculations in the actual order of composition.

## 2. The charged string and the spatial quotient

### 2.1. A unit of electric flux

First we identify the probe, including the end on which to count its charge. In the description with wrapped D5-branes a heavy fundamental electric source is the end of a fundamental string. The other end can be taken to an external oppositely charged source. The large separation cost comes from the long part of the string in the interior. We can close this part through one period of an ordinary spatial circle and dispense with both external masses. The winding in this prescription is in ordinary space. A path around a great circle of the internal three-sphere alone would have no such protection.

Use the coordinates of [Maldacena and Núñez, Eqs. (8)–(11) and (16)](https://arxiv.org/pdf/hep-th/0008001v3#page=6), restoring $\alpha'$ in the internal radii. Write $b^2=N\alpha'$, $g_0=e^{\Phi(0)}$, and $f=e^\Phi/g_0$ in the D5 frame. With $r$ a unit three-vector on the base two-sphere, the string metric is
$$
\begin{aligned}
 ds_s^2 &=g_0 f\left[dx_{1,3}^2+b^2
 \left(d\rho^2+H\,dr\cdot dr+\tfrac14 B\cdot B\right)\right],\\
 H &=\rho\coth(2\rho)-\frac{\rho^2}{\sinh^2(2\rho)}-\frac14,
 \qquad f^2 =\frac{\sinh(2\rho)}{2\sqrt H},\\
 B^a &=\omega^a-A^a,
 \qquad a(\rho)=\frac{2\rho}{\sinh(2\rho)} .
\end{aligned}
$$
In the local polar frame $A=(a\,d\vartheta,a\sin\vartheta\,d\varphi,\cos\vartheta\,d\varphi)$. Here $a(\rho)$ is a profile, distinct from a frame index. With $T_a=i\sigma_a/2$ in terms of the Pauli matrices, $dU\,U^{-1}=T_a\omega^a$ for a fibre matrix $U$. The metric $\omega\cdot\omega/4$ has unit radius. The one-forms $B^a$ are internal frame variables. The NS two-form vanishes. The flux in this description is Ramond–Ramond, with an orientation convention in which
$$
 F_3=\frac{b^2}{4}\left[-B^1\wedge B^2\wedge B^3+
 \sum_a F^a\wedge B^a\right],\qquad
 F^a=dA^a+\frac12\epsilon_{abc}A^b\wedge A^c .
$$

On a fibre, $|\int F_3|=(b^2/4)\,8\,\mathrm{Vol}(S^3)=4\pi^2\alpha' N$. The integer measures a possible disappearance of winding at a junction. A D3 wrapped on this three-sphere has a worldvolume potential $\mathcal A$ normalized to unit charge at a string end. The term $\mu_3(2\pi\alpha')\int C_2\wedge d\mathcal A$, with $\mu_3=(2\pi)^{-3}(\alpha')^{-2}$, contributes a total electric charge of magnitude
$$
 \mu_3(2\pi\alpha')\left|\int_{S^3} F_3\right|=N
$$
to its Gauss law. The spatial worldvolume is compact. It takes $N$ fundamental endpoints of the cancelling orientation to form this vertex. This is the three-form version of the argument in [Witten, §2](https://arxiv.org/pdf/hep-th/9805112#page=5), with the cycle specified in [the wrapped fivebrane construction, §5](https://arxiv.org/pdf/hep-th/0008001v3#page=10). In the smooth coordinates below the internal space retracts onto this sphere, so wrapping any closed three-cycle multiplies the charge by its integral degree. In one vacuum, without inserted domain walls or dynamical fundamental matter, the vertex implements the identification modulo $N$ expected from the centre of $SU(N)$. A wall on which a string could end would change the experiment. We take one string with one unit of winding and neglect string interactions. The energy comparison below is within this sector and does not assume a formula for the tensions of higher centre charges.

The classical tension and the angular stiffness at the cap are
$$
 \sigma=\frac{g_0}{2\pi\alpha'},\qquad
 K=\sigma b^2=\frac{Ng_0}{2\pi}.
$$
Indeed $f(0)=1$, so the induced area for a straight segment is $g_0$ times its coordinate area. A unit angular displacement has proper length $\sqrt{g_0}\,b$ there. Thus the same calculation fixes the two-derivative cost of moving along the sphere. The proper radius squared in string units is $Ng_0$. Suppressing curvature corrections and string loops near the cap calls for $Ng_0\gg1$ and $g_0\ll1$ together. A local inverse radius referred to the ordinary time coordinate is of order $1/b$, hence only $1/\sqrt K$ in tension units. This is exactly the scale problem of [Eqs. (17)–(18) of the construction](https://arxiv.org/pdf/hep-th/0008001v3#page=9). The angular measurement is most accessible where the extra states are light. A pure four-dimensional interpretation would require control in another regime.

### 2.2. Two rotations of the full solution

The round metric at one radius would be insufficient to define the boundary condition. We need an action on the fields throughout the space. The following change of frame displays it and also makes the minimization tractable.

In the polar patch let $h=e^{\vartheta T_1}e^{\varphi T_3}$. At $a=1$ the connection is $dh\,h^{-1}$ in matrix notation. Change variables to
$$
 r^a T_a=h^{-1}T_3h,\qquad
 y=\rho r,\qquad g=h^{-1}U,\qquad
 dg\,g^{-1}=T_a w^a.
$$
The vector $r$ gives the ordinary unit-sphere metric in $\vartheta,\varphi$. Rotate $B$ by $h^{-1}$ in the adjoint. Its components become $w-A_{\rm reg}$ with
$$
 A_{\rm reg}=(a-1)r\times dr
             =\frac{a-1}{\rho^2}\,y\times dy .
$$
To check the sign, set $h^{-1}dh=T_a\Omega^a$. Since $[T_a,T_b]=-\epsilon_{abc}T_c$, differentiation gives $dr=\Omega\times r$. Only the part $\Omega_\perp=r\times dr$ is multiplied by $a$ in $h^{-1}(T_a A^a)h$. Subtracting $h^{-1}dh$ gives the expression above. A change of section $h\mapsto k h$ with $k$ in the $T_3$ subgroup acts also by $U\mapsto kU$ on overlapping patches. The variables $g,r$ agree on the overlap. In particular a sign change of the polar lift around a coordinate seam cannot identify $g$ with $-g$.

At the origin $a-1=-2\rho^2/3+O(\rho^4)$ and $H=\rho^2+O(\rho^4)$. The connection is smooth in $y$, and the full fibre remains when $y=0$. The exact transformations in this frame are
$$
 g\longmapsto U_L g U_R^\dagger,\qquad
 y\longmapsto \mathrm{Ad}(U_L)y .
$$
Under these constant transformations $w$, $A_{\rm reg}$ and its curvature all rotate by the same proper three-dimensional rotation. Both terms in $F_3$ are invariant, as are the metric and dilaton. The right action alone is a pure fibre rotation in these conventions. The other action uses the collapsing directions as well. A shift of a single Euler angle that fails to preserve the connection could give a spurious source. The rotations just derived preserve even the mixed flux components.

Write $x=x^1$ and identify a translation by $L$ with the above rotation, using $U_i=\exp(i\theta_i\sigma_3)$ for $i=L,R$. On the covering space a string of winding one satisfies
$$
 x_{\rm end}=x_{\rm start}+L,\qquad
 g_{\rm end}=U_L g_{\rm start} U_R^\dagger,\qquad
 y_{\rm end}=\mathrm{Ad}(U_L)y_{\rm start}.
$$
Axes can be chosen independently by conjugation. The translation makes the identification free even for a rotation with fixed points. There is a choice of lift for spinors. We continue the antiperiodic choice from zero angles for the small twists of interest. The purely bosonic minimization will hold for arbitrary angles. We work on the quotient of the confining solution and make no comparison with distinct saddles filling the spatial circle. Comparing windings requires subtracting the empty sector with the same angles and spin lift.

### 2.3. Can the string shorten its path away from the cap?

A moving base point could parallel transport the fibre and reduce $|w-A_{\rm reg}|$. Consequently the lower bound $f\geq1$ by itself would miss a possible competitor. For a static string the energy divided by $\sigma$ is length in the positive metric
$$
 d\ell^2=f^2\left[ d\mathbf x^2+b^2
 \left(d\rho^2+H\,dr^2+\tfrac14|w-A_{\rm reg}|^2\right)\right],
$$
where $\mathbf x$ denotes the three ordinary spatial coordinates. Both factors in the static area, time and space, supply a power of the warp factor in $d\ell^2$. We claim that setting $y$ to zero while keeping $g$ and $\mathbf x$ can only shorten the curve. This projection respects the endpoint identification.

Evaluate each one-form on an arbitrary tangent vector and set $v=w/2$. The norm of $A_{\rm reg}/2$ is $(1-a)|dr|/2$. Completing the square, or minimizing the right hand cost over a vector of arbitrary direction in place of $A_{\rm reg}/2$, gives
$$
 H|dr|^2+|v-A_{\rm reg}/2|^2
 \ \geq\ \frac{|v|^2}{1+(1-a)^2/(4H)} .
$$
The sufficient estimate on the warp factor has a simple proof. Put $z=2\rho$, $s=\sinh z$, $c=\cosh z$ and $u=2\sqrt H$. For $z>0$ we have $a=z/s$, $u^2=2ac-1-a^2$, $f^2=s/u$. Hence
$$
 f^2\geq1+\frac{(1-a)^2}{4H}
 \quad\Longleftrightarrow\quad
 us\geq 2a(c-1)
 \quad\Longleftrightarrow\quad
 us\geq 2z\tanh(z/2).
$$
But
$$
 (us)^2=z\sinh(2z)-\frac{\cosh(2z)-1}{2}-z^2
 =\sum_{k=2}^\infty\frac{(2k-1)2^{2k-1}}{(2k)!}z^{2k}
 \ \geq\ z^4 .
$$
The first term already suffices since $2\tanh(z/2)<z$. This proves positivity of $H$ along the way. We obtain the global inequality in the displayed classical solution,
$$
 d\ell^2\ \geq\ d\mathbf x^2+b^2 |w|^2/4 .
$$
At $\rho=0$ it follows by smooth continuation with the positive normal part retained on the left. At positive radius there is strict cost for a nonzero tangent. The proof uses the entire radial functions of this solution. The D5 coupling eventually becomes large far up the throat. The result excludes competing curves in the classical metric, with the minimizing curve itself in the controlled region. A modification of the remote metric need not obey the same inequality.

### 2.4. The minimum and the cost at a specified orientation

Put $g=n_0\mathbf 1+i n_a\sigma_a$, $\sum_{A=0}^3 n_A^2=1$, and define
$$
 p=n_0^2+n_3^2,\qquad D=2p-1=n_0^2+n_3^2-n_1^2-n_2^2 .
$$
The diagonal and off-diagonal entries rotate by angles $\theta_L-\theta_R$ and $\theta_L+\theta_R$ up to complex conjugation. The shortest angular distance $d(g)$ from the initial point to its image therefore obeys
$$
 \cos d(g)=p\cos(\theta_L-\theta_R)+(1-p)\cos(\theta_L+\theta_R),
 \qquad 0\leq d(g)\leq\pi .
$$
Define $\delta$ as the smaller of the two distances of $\theta_L\pm\theta_R$ to $2\pi\mathbb Z$. The maximum cosine is at one end of the interval of $p$ unless both cosines coincide. Thus the minimum of $d(g)$ is $\delta$. The length of any projected path is at least the Euclidean norm of its net ordinary displacement and its shortest internal displacement multiplied by $b$. This holds also for folds in $x$. A straight ordinary path and a constant-speed shortest arc on the selected great circle attain it and join smoothly across the seam. The result is
$$
 E_{\rm cl,min}=\sigma\sqrt{L^2+b^2\delta^2}.
$$
For equal small angles the entire diagonal circle costs no additional energy. For one angle zero the classical cost is independent of the starting point. For small generic angles the choice of great circle switches when the product of angles changes sign.

The same length argument with $g$ fixed at a cut gives the energy infimum $\sigma\sqrt{L^2+b^2 d(g)^2}$. The cut may supply a force in this constrained problem. Equivalently one can distribute the rotations uniformly in $x$, leaving a periodic field with prescribed constant value $g$. Its image on the cover follows the two plane rotations at constant rates. The speed squared in units of $L^{-2}$ is $\theta_L^2+\theta_R^2-2\theta_L\theta_R D$. This trial path agrees with the constrained lower bound through quadratic order. At fixed $L/b$, with $\theta=|\theta_L|+|\theta_R|$, the resulting orientation cost is
$$
 V(g)=\frac{K}{2L}\left(\theta_L^2+\theta_R^2-2\theta_L\theta_R D\right)
       +O(K\theta^4/L) .
$$
In particular the coefficient survives relaxation of the string along its length. At zero twist the kinetic energy of a uniform orientation to leading order in velocity is $KL\,\dot n^2/2$, from the same induced area. When $\theta_i=h_i/K$ the potential competes with the quantized kinetic energy at order $1/(KL)$. Choosing the least costly circle before quantizing would give a cusp proportional to $-|h_Lh_R|$. The fate of this cusp depends on which other fields can accompany the slow motion.

## 3. Which fields can follow a slow turn?

A string on the cap supplies a particularly sensitive check of an angular calculation. The flux through the three-sphere fixes the electric charge that can disappear at a baryon vertex. Its integral contains no information about components of the three-form with two legs outside the sphere. The fermion on the string couples to precisely those components as well. If we keep only the volume form on the sphere, we lose *all* the massless fermions. A second mistake, reversing the relative sign of the two terms in the flux, can pass a test based on the sum of squared masses. We therefore calculate both the eigenvalues and the charges under the rotations that leave a point of the sphere fixed.

### 3.1. Local Cartesian displacements

Choose time and the coordinate along the string, denoted here by $t,x$, as worldsheet coordinates. First take an untwisted, static string. The normal coordinates $y^i$ have Euclidean length $\rho$ to leading order in the dimensionless metric. In the regular frame the shift of the fibre forms by the gauge field starts at order $y\,dy$. It enters the kinetic energy of a fluctuating string at cubic order or higher about a constant fibre position. This last qualification matters for a string that already has a spatial gradient.

Expansion of the functions in the metric gives
$$
 H=\rho^2-\frac49\rho^4+O(\rho^6),\qquad
 \frac{e^\Phi}{g_0}=1+\frac49\rho^2+O(\rho^4).
$$
For example $\sqrt H=\rho(1-2\rho^2/9+\cdots)$ and $\sinh(2\rho)/(2\rho)=1+2\rho^2/3+\cdots$. Both terms contribute to the coefficient in the second expansion. In Euclidean time, let $X$ be the two ordinary displacements in length units and $u$ the three local displacements in a unit orthonormal tangent frame of the sphere. After subtracting the area of the straight surface the quadratic density is
$$
 {\cal L}^{(2)}_B=
 \frac{\sigma}{2}(\partial X)^2+
 \frac{K}{2}\big[(\partial u)^2+(\partial y)^2\big]
 +\frac{4\sigma}{9} y^2 .
$$
Thus the normal triplet has $m_B^2=8/(9b^2)$. The angular triplet and the two translations have zero Hessian. We use $K=\sigma b^2$ with the classical $\sigma$ throughout the leading matching. Static gauge has used up the two tangential fluctuations. We count each other real scalar once, including a scalar whose spatially uniform motion will need a separate quantization.

### 3.2. The three-form in proper units

Write $t^a=(\omega^a-A^a)/2$ for the dimensionless orthonormal fibre forms in a common gauge. Use $q^a=dy^a$ for the orthonormal base forms at the origin. A cyclic triple below means $(a,b',c)=(1,2,3),(2,3,1),(3,1,2)$, with $b'$ an index independent of the scale $b$. Orient the frames so that the base curvature is
$$
 F^a=-\frac43 q^{b'}\wedge q^c
$$
at the origin for each such triple. One can check the relative orientation without continuing the frame through a coordinate pole. In the polar gauge of [Maldacena and Núñez, Eqs. (8)–(11)](https://arxiv.org/pdf/hep-th/0008001v3#page=6) the curvature coefficients along $d\rho\wedge d\vartheta$, $d\rho\wedge\sin\vartheta\,d\varphi$ and $d\vartheta\wedge\sin\vartheta\,d\varphi$ are respectively $a',a',a^2-1$ with $a=2\rho/\sinh(2\rho)$. In the local orthonormal coframe $(e_\rho,e_\vartheta,e_\varphi)$ the coefficients become $a'/\sqrt H,a'/\sqrt H,(a^2-1)/H$. Each tends to $-4/3$. Taking $(q^1,q^2,q^3)=(e_\varphi,-e_\vartheta,e_\rho)$ at the chosen direction of approach gives the stated cyclic order. Rotating both frames together leaves the contraction unchanged.

The Ramond–Ramond field after the duality of [Eq. (16)](https://arxiv.org/pdf/hep-th/0008001v3#page=9), up to a common orientation sign, is
$$
 F_3=b^2\left[-2t^1\wedge t^2\wedge t^3+
             \frac12\sum_a F^a\wedge t^a\right].
$$
The first coefficient integrates on the tip to a flux of magnitude $4\pi^2 b^2$. The second is finite when the base sphere shrinks. To convert to physical orthonormal indices, divide by $(\sqrt{g_0}\,b)^3$. In particular the radius factor in the *coordinate* fermion mass can be read in three steps. Multiply the field by $e^\Phi=g_0$ in the string-frame fermion coupling. Multiply once more by $\sqrt{g_0}$ to pass from proper time along the string to $t$. The product of these factors with $b^2/(\sqrt{g_0}\,b)^3$ is $1/b$. This cancellation also follows from comparing a spatial momentum in the four-dimensional coordinates with the same momentum in a proper string frame.

### 3.3. Clifford operator on the physical spinors

Use mostly positive signature for this calculation. Let $\gamma_i=\partial_i X^M E_M^{\ A}\Gamma_A$ and $\mathcal F=F_{ABC}\Gamma^{ABC}/3!$ with orthonormal ten-dimensional indices. For the two Majorana–Weyl spinors of equal chirality the quadratic derivative needed here is, up to a convention for the overall sign of the flux,
$$
 \mathcal D_i = \partial_i+\tfrac14\omega_i^{AB}\Gamma_{AB}
             +\tfrac18 e^\Phi\mathcal F\gamma_i\tau_1 .
$$
The matrices $\tau_i$ act on the two spinors. The kinetic contraction is proportional to
$\bar\Theta(\sqrt{-h}h^{ij}{\bf1}-\epsilon^{ij}\tau_3)\gamma_i\mathcal D_j\Theta$,
with the doublet matrices understood between $\bar\Theta$ and $\Theta$. Here $h$ denotes the induced metric and the NS three-form and other RR strengths vanish.

For clarity, this convention can be recovered directly from [Cvetič, Lü, Pope and Stelle, §3.2, Eqs. (3.20), (3.25)](https://arxiv.org/pdf/hep-th/9907202v1#page=14). Use their two derivative couplings $\widetilde G,\widetilde B$, which contain the sum and the difference, respectively, of the two diagonal bilinears. The difference is required already in flat space for opposite worldsheet chiralities. Use a real pair by absorbing the phase in the second spinor of the circle duality map, $\widetilde\theta^2=-i\Theta^2$, $\bar{\widetilde\theta}^2=i\bar\Theta^2$ in the corresponding barred convention. For a longitudinal index $n$ and transverse flux the matrix $S_n{}^{pqr}F_{pqr}$ reduces to $-\Gamma^{pqr}F_{pqr}\Gamma_n$. The metric coupling carries the factor $1/2$ from the area term and $1/12$ from $\widetilde Q^{(3)}$. On setting the two real spinors equal the two kinetic terms add. The ratio multiplying $F_{pqr}\Gamma^{pqr}$ inside the derivative is consequently $1/(2\cdot12\cdot2)=1/(8\cdot3!)$. This derivation uses the separate derivative couplings to fix the sign of the second kinetic term in the antisymmetric contraction.

On a straight string the local $\kappa$ transformations shift complementary $\Gamma_{01}$ projections of the two spinors. Their difference can be set to zero with no residual shift. In this gauge the terms with $\tau_3$ and $\tau_3\tau_1$ vanish between equal doublet entries. The surviving spinor has sixteen real components. The longitudinal spin connection vanishes since the warp factor is stationary. Using $\gamma_i=\sqrt{g_0}\Gamma_i$ for $i=0,1$, the contraction $\Gamma^i\mathcal F\Gamma_i=-2\mathcal F$ gives the mass matrix, with one choice of overall sign,
$$
 M=\frac{1}{2b}\left(\mathsf{T}_1\mathsf{T}_2\mathsf{T}_3+
       \frac13\sum_{\rm cyc} \mathsf{T}_a \mathsf{N}_{b'}\mathsf{N}_c\right).
$$
Here $\mathsf{T}_a,\mathsf{N}_a$ are Euclidean gamma matrices for the fibre and base directions, respectively. All six anticommute for unequal labels and square to one. The matrix $M$ is anti-Hermitian and anticommutes with $\Gamma_0,\Gamma_1$. Squaring the first-order equation $(\Gamma^i\partial_i+M)\Theta=0$ gives the positive mass square $-M^2$. A three-gamma product reverses ten-dimensional chirality, as does the kinetic term. It is $-M^2$ that may be restricted directly to the chiral spinors.

Factor out $\mathsf{T}_1\mathsf{T}_2\mathsf{T}_3$ and define $C_a=\mathsf{T}_{b'}\mathsf{T}_c\mathsf{N}_{b'}\mathsf{N}_c$ in cyclic order. The three $C_a$ are commuting involutions with $C_1C_2=C_3$. The mass factor left after the extraction is
$$
 1-\frac13(C_1+C_2+C_3).
$$
The stabilizer of the chosen point rotates the two three-frames together. Its Hermitian generators in this convention are $J_a=-i(\mathsf{T}_{b'}\mathsf{T}_c+\mathsf{N}_{b'}\mathsf{N}_c)/2$, so $J_a^2=(1-C_a)/2$. The all-plus sector is a singlet and has zero mass. The other three sign patterns give spin one and mass $m_F=2/(3b)$. For either longitudinal chirality at fixed ten-dimensional chirality the spinor dimension is eight. Each sign sector has dimension two, since the nonidentity $C_a$ have zero trace on this subspace. Equivalently, each copy of two spin doublets under the two frame rotations gives a singlet and a triplet under simultaneous rotation. Pairing the two directions of propagation gives two massless and six massive two-dimensional Majorana fields.

The massless singlets have the count appropriate to the four real supersymmetries broken by the straight electric string on the covering space. In particular a diagonal rotation by $2\pi$ acts by two spinor minus signs in the internal frame and is the identity on the physical components. The antiperiodic sign around the spatial circle is an additional choice. With this choice the constant supersymmetry parameters need not descend to the quotient. We use the eigenmasses derived locally and impose the spin boundary condition in the spectrum.

For a matrix check index the ordered pairs of gamma matrices by $a=0,\ldots,4$. In each pair take $a$ copies of $\sigma_3$, one of $\sigma_1$ or $\sigma_2$ respectively and $4-a$ identity factors in the tensor product. Multiply the first gamma matrix by $i$. Use the ordered product of all ten for chirality and the product of the first two for longitudinal chirality. Directions 4 through 6 are fibre and 7 through 9 are normal, starting at 0. On either simultaneous eigenspace the trace of a product of four distinct internal gammas vanishes by expanding the two commuting projectors.

An explicit calculation with ten $32$-dimensional Dirac matrices gives $b^2M^\dagger M=2J^2/9$ on each physical chirality. Dropping the mixed curvature term gives eight masses $1/(2b)$. Reversing only its sign gives two masses $1/b$ and six $1/(3b)$. This last list has exactly the same sum of squares as the physical answer,
$$
 3m_B^2=6m_F^2=\frac{8}{3b^2}.
$$
The presence of the massless singlets and their spin assignment make a sharper check of the relative sign. [Clifford calculation](code/flux.py) · [Projected spectra](results/flux.txt)

## 4. Spin structures and the energy of the fast modes

### 4.1. Tension and finite part

Consider first zero angular twist. Subtract the unwound vacuum in each spacetime spin structure and work on the same confining branch. At quadratic order the extensive part of the transverse vacuum energy shifts the classical tension by
$$
 \delta\sigma=\frac{1}{2\pi}\int_0^\infty dp\,
 \left[3p+3\sqrt{p^2+m_B^2}-6\sqrt{p^2+m_F^2}\right]
 =-\frac{\log 2}{3\pi b^2}.
$$
The factor $3p$ is the difference of five massless bosons and two massless Majorana fields. The common momentum integral includes the zero-point factor $1/2$ and both momentum signs. The leading and inverse-momentum terms cancel separately. Integrating with the primitive $[p\sqrt{p^2+m^2}+m^2\log((p+\sqrt{p^2+m^2})/m)]/2$ leaves $-3m_B^2\log(m_B^2/m_F^2)/(8\pi)$. As a sign check, concavity of the square root in $m^2$ makes the integrand negative at every finite $p$. Integrating the rationalized difference gives $b^2\delta\sigma=-0.0735452$. This is the one-loop fluctuation contribution in the specified background. It makes no determination of a change in the background parameters from a different ultraviolet matching prescription. The worldsheet has zero intrinsic curvature in this calculation.

For a real mode of mass $m$ and boundary phase $2\pi s$ introduce the magnitude with its cosine sign retained,
$$
 D_s(m)=\frac{m}{\pi}\sum_{w=1}^\infty
 \frac{\cos(2\pi ws)}{w}K_1(wmL).
$$
A generic phase here is shorthand for the average over the two eigenvalues of a real rotation pair. The modified Bessel function $K_1$ is unrelated to the stiffness. To see the normalization, insert the proper-time representation of the square root into half the sum over momenta $2\pi(n+s)/L$. Poisson summation leaves, for a boson,
$$
 -\frac{L}{8\pi}\sum_{w\ne0}e^{2\pi iws}
 \int_0^\infty\frac{dh}{h^2}
       \exp[-m^2h-w^2L^2/(4h)]=-D_s(m).
$$
The omitted term $w=0$ gives the extensive integral above. A Majorana field has the opposite sign. For $0\leq s\leq1$ the massless value is $D_s(0)=\pi(s^2-s+1/6)/L$ by the Fourier series of the quadratic polynomial. The spatially constant periodic scalar has contributed zero frequency. Its configuration volume and its quantized excitations are separate from this oscillator energy.

Let $E_s^{\rm osc}$ be the finite part above $(\sigma+\delta\sigma)L$, for $s=0$ (R) or $1/2$ (NS) on the fermions. The bosons are periodic. Then
$$
 E_s^{\rm osc}=-5D_0(0)-3D_0(m_B)+2D_s(0)+6D_s(m_F).
$$
In the regime $m_F L\gg1$ with weak coupling at momentum $1/L$, the massless contributions are $-\pi/(2L)$ in R and $-\pi/L$ in NS. Their difference, with the massive fields restored, is
$$
 E_0^{\rm osc}-E_{1/2}^{\rm osc}
 =\frac{\pi}{2L}+\frac{12m_F}{\pi}
      \sum_{w>0,\ w\ {\rm odd}}\frac{K_1(wm_F L)}{w}.
$$
Thus a spin difference alone could give the same leading coefficient as on the electric vortex of [QCDS-95/S1, §11](../1995-electric-string-corollary/paper.md). The absolute Casimir terms differ by the contribution of the three light angular oscillators. An independent measurement of those oscillators would resolve the ambiguity. The massive correction to the spin difference is positive. At $L=12b$ the dimensionless difference is $1.5755441$, compared with $\pi/2$ when the massive term is omitted.

### 4.2. A rotation with a fixed point

There is a direct check on which terms of the determinant must be kept in the angular problem. Choose the two group rotations to act by conjugation and place the string at the identity of the fibre in the regular gauge. It remains a constant classical embedding in the twisted space. For $\theta_L=\theta_R=\theta$, the vector rotation angle is $\phi=2\theta$. Choose the spin lift continuously from the NS condition at zero. Each triplet now contains a neutral component and a rotation pair with phases $\pm\phi$, with an additional factor $-1$ for fermions. No assumption about parallel transport along a moving orbit is needed for this particular embedding.

The angular pair, treated as two free massless fields, contributes the following change at $|\phi|\leq2\pi$,
$$
 -2[D_{\phi/(2\pi)}(0)-D_0(0)]
 =\frac{|\phi|}{L}-\frac{\phi^2}{2\pi L}.
$$
The entire cusp comes from two modes that had zero spatial momentum at zero twist. Their frequencies at this saddle are $|\phi|/L$. A small-oscillation ground state of either such coordinate would have mean square of order $1/(K|\phi|)$. For a twist of order $1/K$ this explores angles of order unity. The tangent-plane expansion leading to the cusp is then invalid for the two coordinates. Counting them in a determinant and also quantizing the uniform orientation would count the same motion twice.

Exclude these branches from the fast modes, and keep every momentum of the massive fields. In units $1/L$ the change of the fast NS vacuum at this fixed orientation is $c_{\rm NS}\phi^2+O(\phi^4)$ with
$$
 c_{\rm NS}=-\frac{1}{2\pi}+
 \frac L\pi\sum_{w=1}^\infty w\left[
 m_B K_1(wm_B L)-2(-1)^w m_F K_1(wm_F L)\right].
$$
The normal triplet supplies one charged pair, the two massive Majorana triplets supply two, and the massless singlets have no charge. The term $-1/(2\pi)$ is the finite response of the nonuniform angular modes with an invariant subtraction. Truncating the shifted momenta at fixed Fourier index in a massless sum can miss it. The numbers below use the Poisson sums through $w=300$ and the same extensive subtraction throughout. They refer to the branch used for the calculation even if another bulk saddle has lower energy at a short circumference.

| $L/b$ | $LE_0^{\rm osc}$ | $LE_{1/2}^{\rm osc}$ | $c_{\rm NS}$ |
|---:|---:|---:|---:|
| 3 | $-1.146933$ | $-3.789677$ | $0.039834$ |
| 6 | $-1.485415$ | $-3.246956$ | $-0.124599$ |
| 12 | $-1.568473$ | $-3.144017$ | $-0.158347$ |
| 24 | $-1.570795$ | $-3.141594$ | $-0.159155$ |

This is a fixed-point calculation of a contribution of order $1/(K^2L)$ at the twists of interest. For a general orientation the spatial gradient changes the fluctuation operator as well. The table cannot be used as the full next-order correction to a polar energy.

### 4.3. The fast vacuum over the sphere

At zero twist, with the ordinary centre-of-mass motion fixed and the uniform orientation retained, the smallest nonzero frequency is bounded below by $\min(\pi/L,m_B)$ in NS. The massive fermions have the same momentum restriction as the massless singlets. At fixed $L/b$ this scale exceeds $1/(KL)$ parametrically. The fast vacuum is nondegenerate. In particular there is no Clifford module of fermion zero modes to transport around the sphere. The R sector does have such modes, even though their energy in the oscillator sum is zero.

By symmetry the NS vacuum line at one orientation carries a one-dimensional unitary representation of the diagonal $SU(2)$. This representation is trivial. Transport by the two rotation groups therefore gives a global section, independent of the choice of group element taking the original point to the new one. In that section an invariant Berry connection would be an invariant one-form on the sphere. Its value at the identity would have to be a singlet in the tangent triplet, hence vanishes. The same argument excludes a scalar energy shift varying with orientation at zero twist. A constant shift, including one from projecting the kinetic energy, drops out of all the gaps.

Turning on the small rotations perturbs this gapped fast problem smoothly at fixed circumference. At zero twist the expectation of a single group current in the fast vacuum would transform as a stabilizer triplet, so it vanishes. The tree stiffness can multiply a term quadratic in the angles. In the fluctuation determinant the corresponding coefficient is of order $K^0$ at fixed $L/b$ after ordinary local matching, since each pair of normalized fluctuations costs one inverse stiffness. These observations explain why the slow Hamiltonian can use a scalar wavefunction and the classical stiffness to leading order. They do not determine the finite renormalization of that stiffness.

## 5. The competition between alignment and kinetic energy

### 5.1 A common scale for the two terms

Write a unit quaternion as $g=n_0{\bf 1}+i n_a\sigma_a$, and set

$$
 z_+=n_0+i n_3,\qquad z_-=n_1+i n_2,\qquad
 D=|z_+|^2-|z_-|^2.
$$

Our angles multiply Pauli matrices, with period $2\pi$. The boundary rotation in the two real planes has angles $\theta_L-\theta_R$ and $\pm(\theta_L+\theta_R)$, up to orientation. A sign change of just one of the applied angles interchanges the preferred planes. Use a frame obtained by undoing the two rotations continuously with distance $x$ along the string, starting at $x=0$. Fields in this frame are periodic. In their spatial derivative replace

$$
 \partial_x g\ \longrightarrow
 \partial_xg + i(\theta_L/L)\sigma_3g-i(\theta_R/L)g\sigma_3 .
$$

At constant $g$ in this frame the squared norm of the angular derivative is $(\theta_L^2+\theta_R^2-2\theta_L\theta_R D)/L^2$. At zero twist the kinetic term for slow rotation is fixed by the speed in the ambient metric. The induced area gives in Minkowski time

$$
 {\cal L}_{\rm uniform}=-\sigma L+
 \frac{KL}{2}|\dot n|^2-
 \frac{K}{2L}(\theta_L^2+\theta_R^2-2\theta_L\theta_R D)+\cdots .
$$

For a fixed orientation this path in the covering sphere need not be a geodesic. At the two extrema of $D$ it is a geodesic. The integrated equation for the orientation at other points is precisely the torque that must be retained. Varying a zero-average fluctuation about the uniform configuration in the periodic frame gives no linear source, because the local residual force has constant components in space. One should keep this distinction when using a constrained background in the path integral.

Quantization of an unconstrained particle of inertia $I=KL$ on the unit sphere gives eigenvalues of order $1/I$. In comparison, the torque term has size $K|\theta_L\theta_R|/L$. A useful limit is

$$
 h_L=K\theta_L,\qquad h_R=K\theta_R,\qquad q=h_Lh_R,
 \qquad K\to\infty\quad\text{at fixed }h_L,h_R,L/b .
$$

It resolves the rounding of the classical minimum. For either sign of $q$ we obtain the dimensionless operator

$$
 {\cal H}(q)=-\tfrac12\Delta_{S^3}-qD.
 \tag{1}
$$

Here $\Delta$ has nonpositive eigenvalues. In taking differences of energies at two different twists one must restore the constant $(h_L^2+h_R^2)/2$. For the lowest dimensionless eigenvalue $\epsilon_0(q)$ with $\epsilon_0(0)=0$ the prediction is

$$
 KL[E_{\rm tube}(\theta_L,\theta_R)-E_{\rm tube}(0,0)]
 =\tfrac12(h_L^2+h_R^2)+\epsilon_0(q)+o(1).
 \tag{2}
$$

The dimensionless common shift of the low levels at zero twist can be quite large. For instance the Casimir energy is of order $K$ in these units. It cancels in (2). For an excitation on a single quotient the answer is the appropriate difference of eigenvalues of (1). The coefficient multiplying the Laplacian follows either from the short-time propagation kernel with the invariant measure or from the quadratic Casimir of the rotation generators in the canonical kinetic energy. A scalar-curvature ordering term on the round sphere would be constant and would disappear from both comparisons.

### 5.2 Which effects can change (1)?

Remove the ordinary translation zero modes by fixing their momenta. We take zero transverse momentum and choose the mode constant along $x$ in the periodic frame for the collective motion. In a covering-space description a charged excitation can carry a small momentum along the string prescribed by the rotation. The quotient has a continuous screw translation, the translation accompanied by the interpolating angular action. Zero Fourier number refers to this generator. For a state with plane charges $m_+,m_-$ the corresponding shift of the ordinary covering momentum is a signed sum of $m_\pm(\theta_L\mp\theta_R)/L$, with signs set by the choice of azimuths. The longitudinal string constraint supplies this momentum through the internal motion. Its contribution from the square of the internal velocity times the square of the spatial slope in the area is subleading. Imposing zero *covering* momentum as an additional independent projection would discard some of the lines.

The singlet vacuum constructed in Section 4 supplies the scalar wave functions here. The following power counting explains why eliminating the fast fields commutes with the small-angle scaling at leading order.

A way to count the corrections is to work initially at a finite spatial regulator preserving the two rotations. Write the nonuniform angular displacement in a moving orthonormal frame as $\eta/\sqrt K$, with $\int dx\,\eta=0$. The linear spatial current of order $\sqrt K$ has integral proportional to $\int dx\,\partial_x\eta$, which vanishes. The next term in the integrated current is bilinear and of order one in oscillator variables. The normal coordinates can be chosen in the smooth gauge of Section 2. A displacement of the tip by an isometry stays on the tip. Hence there is no constant normal component of the Killing fields to give a further linear current. The fermion current in canonical variables is also of order one.

The expectation of a single current at fixed orientation vanishes. Under the diagonal stabilizer either left or right generator transforms as a triplet and the vacuum is a singlet. Two such currents with a fast intermediate excitation give order $\theta^2/L$ at fixed $L/b$, smaller by $1/K$ than the term retained. The expectation of the explicit quadratic source starts at order $K\theta^2/L$ and contractions of nonuniform fields cost a relative factor $1/K$. Equivalently, one can integrate out the fast modes after removing the uniform coordinates from every determinant. Their response at small twist is then regular. Including those coordinates in a Gaussian determinant about a preferred classical plane would produce an absolute value at the origin. That procedure presupposes localization in the plane.

An induced first-order term in the slow time derivative that is analytic and linear in the twist would shift a fixed angular momentum by order $1/K$. A classical term with coefficient $K\theta$ could evade this counting. The fundamental string in this frame has no NS two-form interaction and its metric area is even in time derivatives. The Ramond–Ramond flux acts through the fermions. A fast-mode contribution of order one to a two-derivative coefficient can be important for higher accuracy, especially if logarithms accumulate. We require that the changes of the stiffness and inertia from ultraviolet matching and from running to $1/L$ be $o(K)$ in dimensionless units. Fixed $L/b$ avoids a large infrared logarithm, and even a perturbative $\log K$ threshold satisfies this condition. The calculation does not determine the finite part of that matching.

The same counting applies to the change in transverse oscillator normalization at small twist. The first classical corrections from the exact area scale as $K b^2\theta^4/L^3$ for a static orientation, with corresponding powers of $b\dot n$ for motion. After multiplication by $KL$ these are of order $(b/L)^2/K^2$ at fixed rescaled angles and fixed momenta. The hierarchy collapses if the angles are fixed in the classical limit or if the excited angular momentum grows as fast as $K$. Equations (1) and (2) refer to low levels and bounded rescaled sources. Below we study large $q$ *after* obtaining this limiting problem.

### 5.3 A static consistency relation

In the invariant measure $D$ is uniform on $[-1,1]$. It is a traceless quadratic harmonic, with energy four at $q=0$. Its squared norm is $1/3$. Perturbing the constant state gives

$$
 \epsilon_0(q)=-q^2/12+O(q^4),\qquad
 \langle D\rangle_q=-\epsilon_0'(q)=q/6+O(q^3).
 \tag{3}
$$

The energy is even by exchange of the planes. The mixed fourth derivative of the physical energy at zero angles is consequently $-K^3/(3L)$ at leading order. One factor of $K$ beyond the two explicit insertions comes from the inverse gap. The large derivative gives a way of detecting a light quadrupole without observing a time-dependent signal. The ground energy is concave as a function of $q$ because it is an infimum of affine functions. Its curvature equals minus twice a sum of squared connected quadrupole matrix elements divided by positive gaps. The ground state is simple and strictly positive on the compact connected sphere, and $D$ is nonconstant, so that the curvature is strictly negative at finite $q$. Alignment increases continuously. The two bounds $-|q|\leq\epsilon_0(q)\leq0$ follow from the minimum of the potential and the constant trial function. Together they put (2) above the small-angle classical minimum and below the cost averaged over a uniform distribution.

## 6. Resolving the two doublets

### 6.1 A one-dimensional equation for each polarization

Introduce $t=D$ and angles $\phi_\pm$ through $z_\pm=\sqrt{(1\pm t)/2}\exp(i\phi_\pm)$. The metric and normalized measure are

$$
 ds^2=\frac{dt^2}{4(1-t^2)}+\frac{1+t}{2}d\phi_+^2+
                  \frac{1-t}{2}d\phi_-^2,\qquad
 d\mu=\frac{dt}{2}\frac{d\phi_+}{2\pi}\frac{d\phi_-}{2\pi}.
$$

Separate the two cyclic angles with integer momenta $m_+,m_-$. The remaining operator on the interval with flat measure is

$$
 {\cal H}_{m_+,m_-}=-2\frac{d}{dt}(1-t^2)\frac{d}{dt}
 +\frac{m_+^2}{1+t}+\frac{m_-^2}{1-t}-qt.
 \tag{4}
$$

The ends are regular points of the original sphere. A smooth wave function contains the factor $(1+t)^{|m_+|/2}(1-t)^{|m_-|/2}$ and a regular function of $t$. If an exponent is zero, a logarithmic branch has infinite gradient energy and is excluded. These boundary conditions fix the operator without an adjustable end interaction. The vacuum is in $(0,0)$, as follows also from positivity of the angular kinetic terms. A real component from one plane creates both signs of a unit of angular momentum in that plane and zero in the other. The pair is degenerate since only the squares enter (4). In the absence of twist all four components transform together.

Put $a=|m_-|$, $c=|m_+|$ and $w=(1-t)^a(1+t)^c$. Conjugate (4) by $w^{1/2}$ to obtain the operator on regular functions with measure $w\,dt/2$,

$$
 -\frac{2}{w}\frac{d}{dt}\left[(1-t^2)w\frac{d}{dt}\right]
     +\frac{(a+c)(a+c+2)}{2}-qt.
 \tag{5}
$$

At zero twist the successive polynomial eigenfunctions are Jacobi polynomials $P_j^{(a,c)}$. This follows by acting on powers of $t$ in ascending order. The operator preserves each space of polynomials of degree at most $j$ and its top coefficient is $\ell(\ell+2)/2$ with $\ell=2j+a+c$. Orthogonalizing in the stated measure diagonalizes it. Counting signs and allowed values of the momenta at fixed $\ell$ gives $(\ell+1)^2$. Equivalently the number of degree $\ell$ polynomials in four coordinates drops by the number of degree $\ell-2$ traces, giving the same dimension. The two charges and the radial index therefore account for every state at zero twist. Bounded multiplication by $-qt$ connects this basis at any finite twist.

Let $F$ be the positive, unit-normalized radial vacuum of (4), and $U_{sj}$ the real normalized radial eigenfunctions in the vector sector of plane $s=\pm1$, ordered from $j=0$. Write $\epsilon_{sj}$ for their eigenvalues. In the frame which undoes the twist, average a real Cartesian component of the unit sphere over the spatial string. Its leading Euclidean correlator, in the ground state at the prescribed twist, is

$$
 \begin{aligned}
 C_s(\tau)&=\sum_{j\geq0}W_{sj}
       \exp[-G_{sj}|\tau|/(KL)],\qquad
 G_{sj}=\epsilon_{sj}-\epsilon_0,\\
 W_{sj}&=\left|\int_{-1}^1\frac{dt}{2}\,
          U_{sj}(t)\sqrt{\frac{1+st}{4}}\,F(t)\right|^2 .
 \end{aligned}
 \tag{6}
$$

The azimuthal average of the squared cosine gives the factor $1/2$ beyond the squared radius of the circle. Equivalently, add the two equal squared overlaps with the positive and negative charge states. At zero twist the line has weight $1/4$ per real component, all at $G=3/2$. For comparison a normalized traceless quadratic strain $s_{AB}n_An_B$ with $\sum s_{AB}^2=1$ has weight $1/12$ at gap four. The fourth moment of the unit vector is the sum of the three Kronecker pairings divided by $4(4+2)$, from rotational invariance and two contractions. The corresponding physical gaps at $L=12b$ are $\pi/(4\lambda_t b)$ and $2\pi/(3\lambda_t b)$, with $\lambda_t=2\pi K$. The two predictions at zero angle fix the normalization for this paper.

### 6.2 Sum rules and a test for missing strength

For each plane put $B_s=\sum_j W_{sj}$. Completeness gives

$$
 B_s=\frac{1+s\langle D\rangle_q}{4},\qquad
 \sum_jG_{sj}W_{sj}=\frac{1-B_s}{2}.
 \tag{7}
$$

To derive the second equation insert energy eigenstates between the two identical real coordinates $n_A$ in the expectation of the double commutator $[n_A,[{\cal H},n_A]]$. The potential commutes with the coordinate. The kinetic term gives the pointwise squared tangent gradient $|\nabla n_A|^2=1-n_A^2$ because the normal projection of a Cartesian unit vector has length $|n_A|$. The spectral representation supplies the factor two. These sum rules concern the limiting angular theory. Differentiating a full microscopic correlator at coincident times may pick up ultraviolet contributions even from states of small total weight.

Two immediate tests follow. The sums of the weights in the two planes must add to $1/2$ for a pair of real components. Their difference must be $-\epsilon_0'(q)/2$, also obtainable from a *static* measurement. Moreover the lowest gap satisfies

$$
 G_{s0}\leq\frac{1-B_s}{2B_s}.
$$

Equality would require the coordinate acting on the vacuum to give an eigenstate. Acting on $n_A F$ with the shifted Hamiltonian gives $n_A(3F/2)-\nabla n_A\cdot\nabla F$. For a component in plane $s$, the second term is $-2(s-t)n_A F'(t)$. A constant ratio to $n_A F$ would require $(s-t)F'/F$ to be constant. At the regular endpoint $t=s$ this constant is zero. Then $F$ is constant throughout the interior, which solves the scalar equation only at $q=0$. Thus strength necessarily escapes the first line at every nonzero twist. A measurement that sees only the lowest state in each charge sector can test a strict inequality once the total strength is supplied independently.

### 6.3 Small angles and the satellite

A simple perturbation calculation gives the size of the deficit. With scalar product $dt/2$ denote the unperturbed vector radial state by $u_s=\sqrt{1+st}$. In its probability measure the mean of $t$ is $s/3$ and its variance is $2/9$. The orthogonal part $(t-s/3)u_s$ has degree three as a harmonic on the sphere, since multiplication by $t$ raises polynomial degree by two in the Cartesian coordinates and the original degree-one projection has been subtracted. Its excitation energy relative to the original vector is $15/2-3/2=6$. There are no other intermediate states in second order. Subtracting the ground shift (3) gives

$$
 G_{s0}=\frac32-\frac{s q}{3}
          +\left(\frac1{12}-\frac{2/9}{6}\right)q^2+O(q^3)
        =\frac32-\frac{s q}{3}+\frac5{108}q^2+O(q^3).
 \tag{8}
$$

The common positive quadratic term in the *gap* comes from a larger downward shift of the scalar. Fitting the two excited absolute energies with a common constant independent of the twists would get its sign wrong.

For the weight we need only first-order wave functions,

$$
 F=1+qt/4+O(q^2),\qquad
 U_{s0}=u_s[1+q(t-s/3)/6]+O(q^2).
$$

The source in (6) before multiplication by $F$ is $u_s/2$. The orthogonal part of the resulting state relative to the perturbed lowest vector is $q(1/4-1/6)(t-s/3)u_s/2$ to this accuracy. Hence

$$
 W_{s0}=\frac14+\frac{s q}{24}+O(q^2),\qquad
 B_s-W_{s0}=\frac{q^2}{2592}+O(q^3).
 \tag{9}
$$

All the leading lost strength goes to the first radial excitation whose gap tends to $15/2$. Exchange of the planes implies that the average of their two deficits has only even powers. The small coefficient is a consequence of two nearby but distinct mixing denominators. Keeping the wave function of the ground state fixed would remove one contribution and change the leading answer. As a check, (7) gives the energy-weighted excess over $G_{s0}B_s$ equal to $q^2/432$ through second order, six times the predicted deficit.

## 7. When a circle survives

For positive $q$ the potential favours $z_-=0$. A harmonic expansion at a single point on this circle would miss a compact direction of motion. Set $r=|z_-|$ and keep the angle $\phi_+$ around the preferred circle exact. The new $r$ is a scalar radial coordinate in the unfavoured plane. The measure is proportional to $r\,dr\,d\phi_-\,d\phi_+$ and the separated Hamiltonian is

$$
 {\cal H}+q=-\frac1{2r}\frac{d}{dr}r(1-r^2)\frac{d}{dr}
     +\frac{m_-^2}{2r^2}+\frac{m_+^2}{2(1-r^2)}+2qr^2 .
 \tag{10}
$$

With $\omega=2\sqrt q$, scale $r=\xi/\sqrt\omega$. The leading operator is $\omega$ times a unit two-dimensional oscillator. The interval ends at $\xi=\sqrt\omega$. For the low levels the remote endpoint is in the forbidden region. Trial functions obtained by cutting off the oscillator near fixed $r<1$ have energies of order $\omega$ above the minimum, whereas the potential at any fixed positive radius grows as $\omega^2$. The confining quadratic potential in the rescaled problem localizes these states. Regular perturbation of localized oscillator functions gives the first curvature correction. Equivalently one can work with an intermediate cutoff $1\ll \xi_{\rm cut}\ll\sqrt\omega$, taking it large enough for the Gaussian tail to be smaller than the power retained.

For the lowest radial state with $d=|m_-|$ the oscillator function is proportional to $\xi^d e^{-\xi^2/2}$. The term of order one from the radial derivative is $\partial_\xi(\xi^3\partial_\xi)/(2\xi)$. In the radial measure its expectation is $-\langle(d-\xi^2)^2\rangle/2=-(d+2)/2$. Here $\xi^2$ has mean and variance $d+1$. The motion along the circle contributes $m_+^2/2$ at this order. We find

$$
 \begin{aligned}
 \epsilon_0&=-q+\omega-1+O(\omega^{-1}),\\
 G_{+0}&=\tfrac12+\tfrac1{2\omega}+O(\omega^{-2}),\\
 G_{-0}&=\omega-\tfrac12+O(\omega^{-1}).
 \end{aligned}
 \tag{11}
$$

For the additional term shown in $G_{+0}$, the only difference at order $1/\omega$ is the expectation of $m_+^2\xi^2/(2\omega)$ in the $d=0$ oscillator. The radial second-order shifts agree between $m_+=0$ and $1$. A component in the preferred plane has first weight $1/2-1/(2\omega)+O(\omega^{-2})$, from the factor $\sqrt{1-r^2}$. A component in the orthogonal plane creates one oscillator quantum with weight $1/(2\omega)+O(\omega^{-2})$. Its total weight becomes small even though it carries a finite first moment. Negative $q$ interchanges the assignments.

For $h_L=h_R=h>0$ the two classical terms of order $h^2$ in (2) cancel at the preferred circle. The residual energy in the scaled problem begins at $2h-1$ for large $h$. In physical units the leading term is $2|\theta|/L$, precisely the contribution removed from the fixed-point determinant in Section 4. At small $h$ the same observable is instead $(h^2-h^4/12+\cdots)/(KL)$. The localized oscillator and the delocalized rotor therefore describe different parts of a single curve. The nonuniformity of the classical limit can be measured with equal applied angles, even though the classical minimum itself then has no dependence on the angle.

The preferred plane always admits a rotation commuting with the quotient. A further pinning potential varying around that circle would break the symmetry. A large twist product in this limit can raise two directions of motion at once, but it does not produce a string with only the two ordinary translational modes. The remaining low gap approaches one third of the original vector gap. This observation concerns finite-volume motion, and does not imply a spontaneously selected point in the infinite system.

## 8. Two solutions of the spectral problem

We solved (4) by two methods. For the first take the orthonormal Jacobi basis of (5). The diagonal entries of multiplication by $t$ are $(c^2-a^2)/[\ell(\ell+2)]$, taken as zero for the constant scalar. The entry joining $j$ and $j-1$ is

$$
 \frac{2}{\ell}
 \sqrt{\frac{j(j+a)(j+c)(j+a+c)}{\ell^2-1}} .
$$

These coefficients follow by matching the top two powers of successive Jacobi polynomials and then normalizing. All other entries follow by symmetry or vanish by orthogonality. We diagonalize the resulting real tridiagonal matrix and reconstruct the normalized radial functions. Ordinary Gauss integration suffices for (6) because the square root in the source pairs with the square root in the vector function. For $J$ retained functions in each sector the integrand is a polynomial of degree at most $2J-1$. We use $J+3$ points.

| $q$ | $\epsilon_0$ | $\langle D\rangle$ | $G_{+0}$ | $G_{-0}$ | $W_{+0}$ | $W_{-0}$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1.50000 | 1.50000 | 0.25000 | 0.25000 |
| 0.5 | −0.02075 | 0.08270 | 1.34504 | 1.67796 | 0.27058 | 0.22923 |
| 1 | −0.08210 | 0.16182 | 1.21342 | 1.87683 | 0.29009 | 0.20921 |
| 2 | −0.31533 | 0.29935 | 1.01419 | 2.32225 | 0.32363 | 0.17417 |
| 4 | −1.11457 | 0.48119 | 0.79637 | 3.28300 | 0.36770 | 0.12812 |
| 9 | −4.06057 | 0.66134 | 0.63671 | 5.34082 | 0.41267 | 0.08399 |
| 16 | −9.03982 | 0.74833 | 0.58630 | 7.40536 | 0.43530 | 0.06270 |

![The two vector lines in the large stiffness limit. The dotted line is the first rotational gap on the preferred circle. The upper energy and the smaller weight belong to the same polarization.](results/lines.png)

The second method puts equal cells on $[-1,1]$ in (5), takes the weight $w$ at their centres and evaluates $(1-t^2)w$ at their edges. Approximate the flux at each internal edge by the difference of adjacent regular functions divided by the cell width times the edge coefficient. The flux vanishes at the two external edges. Divide the difference of fluxes by the width and the weight at the centre, then conjugate by the square root of the cell weights to obtain a symmetric eigenproblem. Only the lowest eigenvector of each of the three sectors is needed. The missing strength follows by subtracting the first projection from the squared source norm in this representation. This provides a check on the sum over excited vectors of the first method.

At $q=0.1,1,4,16$ the largest discrepancy of a vector gap from the harmonic method is $0.00220$ or less with 128 cells, $0.000138$ with 512, $0.0000086$ with 2048 and $0.00000054$ with 8192. At the finest spacing the first weights agree to $5\times10^{-9}$. Raising the number of harmonics from 64 to 96 changes all entries by less than $10^{-9}$, including the additional large-$q$ checks. These are numerical sensitivities within the limiting Hamiltonian. For comparison, at $q=4$ the two-site calculation in Appendix A at $K=32$ still differs by about $0.011$ in the lower gap. Precision on the limiting eigenvalues and accuracy at a given stiffness are quite different questions.

We registered (8), (9) and the leading large-$q$ gaps before these integrations. At $q=0.002$ the half splitting divided by $q$ is $0.33333333$, the shift of the mean gap divided by $q^2$ is $0.04629629$ and the half difference of first weights divided by $q$ is $0.04166666$. Summing the higher states gives a mean deficit divided by $q^2$ of $0.0003858023$, compared with $1/2592$. At $q=10^4$ the gaps are $0.50253$ and $199.49747$, close to $0.50250$ and $199.5$ from (11). The calculation also exchanges the two sectors upon reversal of the product of angles, and checks both moment identities throughout. The [full numerical record](results/lines.txt) includes the optical quadratic form at a thousand radii. Its smallest sampled eigenvalue is positive, as required by the analytic contraction in Section 2.

## 9. Measurements and the four-dimensional question

### 9.1 A charge experiment without a local angular probe

One can resolve the two energies using only commuting twists. In addition to the spatial quotient impose a temporal identification by independent rotations $\alpha_+,\alpha_-$ of the two planes, on a Euclidean circle of duration $\beta$. Use the ordinary trace over the physical string states. This fixes the thermal fermion sign separately from the specified spatial lift. Continue the spin rotations from the identity. The two rotations on the angular coordinates are exact symmetries of the spatially twisted problem. In the slow sector the trace is

$$
 Z(\alpha_+,\alpha_-)=
  \sum_{m_+,m_-,j}
     e^{i(m_+\alpha_++m_-\alpha_-)}
     e^{-\beta E_{m_+,m_-,j}} .
$$

Here vacuum energies common to all sectors cancel in ratios. For the microscopic measurement first isolate the wound string, for example by factoring the disconnected bulk trace in the probe approximation. Project to the same ordinary centre-of-mass conditions. If a spin lift requires a doubled period in a full trace, take the Fourier integral over the full period. The singlet fast vacuum and the scalar wave functions give integer plane charges in the low sector.

For $Z_{mn}$ the corresponding Fourier coefficient, take $K$ large at fixed $u=\beta/(KL)>0$ and then increase $u$. The negative logarithmic slopes of $Z_{10}/Z_{00}$ and $Z_{01}/Z_{00}$ with respect to $u$ tend to $G_{+0}$ and $G_{-0}$. Higher radial states die out exponentially at large $u$, and fast excitations are already suppressed at fixed $u$ as $K$ increases. One sign of charge gives a single state at the head of each tower. Projection on both signs gives a factor two. Setting the two temporal angles equal and measuring only the total charge would sum the two lines and at long time retain just the lower gap. Independent control of the two angles avoids that loss of information.

### 9.2 A probe for the weights

For the weights suppose that an external strain changes $g_{11}$ by a fraction $\varepsilon f$ and $g_{22}$ by $-\varepsilon f$, evaluated in a frame following the imposed twist. The profile on the covering space is obtained by undoing the spatial rotations on its argument before evaluating $f$. Thus the perturbation descends to the quotient. Take it smooth in the normal coordinates and equal on the cap to a real component $n_A$ there. For a static string in the 1 direction the area derivative to leading order is $(\sigma L/2)\overline f$, where the bar denotes the spatial average in the periodic frame. The compensating strain in direction 2 does not enter the static area. Divide each insertion by $\sigma L/2$. Corrections from the spatial slope start at second order in the angles, while fast fluctuations renormalize the probe. For a fixed number of low states their relative effect vanishes at leading weak curvature under the matching assumptions of Section 5.

This prescription defines an insertion in the probe action. A physical boundary metric source propagated through the entire throat may have a different normalization, tensor mixing or radial form factor. Obtaining the absolute residue for a specified four-dimensional local operator requires solving that propagation problem. Even a successful charge projection alone cannot verify the weights. Conversely, an apparatus that fixes the angle at an endpoint changes the uniform boundary condition and is outside this calculation. A direct simulation can implement the spatial average of the coordinate with precisely the normalization used here. Its spectral decomposition at times of order $KL$ tests (6). Estimating the small total weight above the first line by subtracting two independently measured larger quantities requires a correlated determination of the normalization and the ground overlap.

For a boundary experiment first continue the desired harmonic to the full space in its rotation representation. Impose a unit boundary tensor source in that representation, vanishing sources for the other polarizations, and regularity at the cap in a specified ultraviolet completion. Solve the coupled linearized equations, including any forms required by the constraints. Pull back the resulting solution to the string and expand its action to first order. The coefficient of the selected harmonic relative to the stipulated strain is the transfer factor, evaluated at the frequency of the line. The measured weight contains its squared modulus and any interference from other induced insertions. These steps require new physical input at the remote boundary.

### 9.3 A finite-stiffness test

Take a sequence of backgrounds with $N g_0$ increasing, $g_0$ decreasing and $L/b=12$. Calibrate $b$ from the background parameters and $K=Ng_0/(2\pi)$ from the classical area. Separately extract the physical tension from the slope of the untwisted winding energy at several longer lengths after subtracting the empty sector at each length and fitting the inverse-length correction. Check the relative difference between $\sigma_{\rm phys}b^2$ and $K$ tends to zero. A stiffness obtained by fitting the vector line would remove one test. Impose $h_L=h_R=2$ and the NS lift. At each stiffness remove the spatial and temporal regulators with the probe normalization fixed, retaining the nonuniform angles, translations, normals and physical fermions. Subtract the unwound vacuum with the same boundary conditions and isolate the connected, zero screw-momentum matrix element in the single-string ground state. In scaled time $\tau/(KL)$ the logarithmic slope and the exponential prefactor of the first positive-plane line should approach $0.79637$ and $0.36770$. Compare the negative plane as well, and repeat at zero twists to recover the fourfold line. A slope agreeing with the charge projection alongside a different extrapolated weight would specifically challenge the source matching. This test remains to be done.

### 9.4 Which construction has been reached?

The same three-form that permits disappearance of $N$ fundamental charges fixes a chiral spinor mass matrix. The same three-sphere that carries the flux gives the rotational kinetic energy. These shared inputs allow three distinct experiments. At zero twist the spin difference tests the massless singlets, while the absolute Casimir coefficient is sensitive to additional bosons. At equal twists the classical cost vanishes yet a finite quantum cost appears. At two independent temporal angles the separate gaps can be measured without assuming the strain normalization. The coefficients of the static energy, the two positions of the lines and their redistribution of strength cannot all be changed by varying a single common tension.

This reaches the classical minimization and the leading finite-volume predictions of P38 in the stated probe expansion. The chain checks the slow reduction with one active spatial degree of freedom per tangent direction. The complete spatial and fermionic test of P36 remains open. In particular our use of real oscillator spectra at zero twist and a fixed-point determinant at equal twist does not constitute a measurement of both microscopic strain correlators. Their leading coefficients can be tested by retaining the spatially varying angular field, the three normals and the physical fermions in the same transfer calculation, extrapolating at fixed $L/b$ and independently determined tension.

The attempt to remove the internal states by a spatial twist is narrowed. The obstruction in this experiment is the surviving circle and the range of validity of the semiclassical solution. A compact three-sphere of proper radius much greater than the string length is precisely what makes the calculation reliable. The bulk scale $1/b$ and the vector gap $1/(KL)$ are then both small in tension units. Changing temporal or spatial identifications does not by itself decouple these states. A local deformation of the cap giving isolated minima of the fundamental string tension could evade the circle argument. One must still check the transverse Hessian, the fate of the light fermions and the extra bulk spectrum. An alternative is to find an observable carried by the unbroken electric charge that has a controlled continuation toward small $Ng_0$. An unprotected rotational energy has no such guarantee. A natural next comparison keeps the flux integer fixed and changes how several fundamental strings distribute it over the compact cycle.

## Appendix A. A spatial test with two coupled orientations

A test of the collective coordinate can retain a relative coordinate all the way through the diagonalization. Take two sites $u,v\in S^3$ spaced by $a=L/2$ and couple them by both links of the circle. Use kinetic energy $-\Delta_i/(2Ka)$ and link energy $K(1-u\cdot Rv)/a$ with $R$ the rotation by half the two angles. On the second link interchange $u$ and $v$, keeping $R$ fixed. This is the gauge with the twist distributed uniformly. For $h_L=h_R=\sqrt q$, $q\ge0$, addition of the oriented bonds gives the following Hamiltonian in units $1/(KL)$,
$$
 {\cal H}_2=-\Delta_u-\Delta_v+
 4K^2\left[1-u_+\cdot v_+-\cos(\sqrt q/K)\,u_-\cdot v_-\right].
$$
Subscripts project on the two real planes. The probes are the components of $(u+v)/2$ in this same gauge. This regulator keeps a dynamical spatial fluctuation, with finite energy in units $1/L$. Its two links exactly cancel the sine terms even away from a uniform configuration. Longer rings have additional currents.

### The first correction at this regulator

Set $u=c n+s m$, $v=c n-s m$, with $c=\cos\chi$, $s=\sin\chi$ and $m$ a unit tangent to $S^3$ at $n$. The relative angle is $2\chi$. At $q=0$ the potential is $8K^2s^2$. The metric $du^2+dv^2$ is
$$
 2\left[d\chi^2+c^2dn^2+s^2(m\cdot dn)^2+s^2|\nabla m|^2\right],
$$
where $\nabla m$ is the tangent covariant differential. Its measure contains $c^2s^2\,d\chi$ and the two invariant angular measures. Near the diagonal the relative motion is a three-dimensional oscillator of frequency $4K$ in the scaled Hamiltonian. Hence $\langle \chi^2\rangle=3/(8K)+O(K^{-2})$.

For a function of $n$ only, the inverse metric in the kinetic quadratic form gives a factor $1/2$ along $m$ and $1/(2c^2)$ in each of the two perpendicular directions. The isotropic average therefore multiplies the usual rotor kinetic energy by $1+1/(4K)$ to first order. The twist perturbation is $2q\,u_-\cdot v_-+O(K^{-2})$. Its orientation-dependent part is $-q[c^2D(n)-s^2D(m)]$. Since $\langle D(m)\mid n\rangle=-D(n)/3$, the potential becomes weaker as the kinetic energy grows. Dropping constants, the projected Hamiltonian and averaged probe are
$$
 \begin{aligned}
 {\cal H}_{\rm slow}&=-\tfrac12\left(1+\tfrac1{4K}\right)\Delta_n
       -q\left(1-\tfrac1{4K}\right)D(n)+O(K^{-2}),\\
 {\cal O}_A&=\left(1-\tfrac3{16K}\right)n_A+O(K^{-2}).
 \end{aligned}
$$
This expansion is for fixed $q$ and low levels. In the covariant frame the horizontal derivative transports an isotropic relative ground state into itself. Its first orientation-dependent couplings to other oscillator states contain $s^2$, and the excitation denominators grow as $K$. Corrections to the radial wave function from the measure and oscillator anharmonicity enter the displayed averages only at the next order. At zero twist the predicted gap is thus $3/2+3/(8K)$ and the first weight $1/4-3/(32K)$ to this accuracy. The coefficients of $1/K$ are specific to two sites.

### Solving the full two-site problem

Use normalized $SU(2)$ matrix elements $\sqrt{2j+1}\,D^j_{mp}$ on each site. A coordinate $g_{st}$ is a spin-half matrix element with row and column weights $s/2,t/2$, $s,t=\pm1$. In the product the two allowed output spins $j\pm1/2$ have coefficients
$$
 \frac{\sqrt{(j+1+sm)(j+1+tp)}}{\sqrt{(2j+1)(2j+2)}},
 \qquad
 st\frac{\sqrt{(j-sm)(j-tp)}}{\sqrt{(2j+1)2j}},
$$
respectively, from adding a spin half in the two indices. Omit the lower branch at $j=0$. Each plane dot product is the real part of $g_{+t}(u)g_{+t}(v)^*$ for the appropriate $t$. Diagonalize at total weights $(0,0)$ and $(1/2,\pm1/2)$, cutting each $2j$ off at $N_c$. The complex coordinate connects the first block to one of the latter. Half its squared matrix element gives the weight of a real component by charge conjugation. Subtract the first weight from half the squared norm of the entire projected source to measure the strength outside that line.

At $q=4$ the results of [the sparse calculation](code/chain.py) are as follows. The last two columns give the strength outside the first line.

| $K$ | $N_c$ | gap $+$ | gap $-$ | $W_+$ | $W_-$ | rest $+$ | rest $-$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 12 | 0.90856 | 3.22767 | 0.32256 | 0.12515 | 0.002623 | 0.001573 |
| 8 | 16 | 0.84441 | 3.26017 | 0.34591 | 0.12646 | 0.002495 | 0.001549 |
| 16 | 22 | 0.81883 | 3.27315 | 0.35696 | 0.12723 | 0.002517 | 0.001557 |
| 24 | 26 | 0.81103 | 3.27681 | 0.36057 | 0.12751 | 0.002538 | 0.001564 |
| 32 | 30 | 0.80726 | 3.27850 | 0.36236 | 0.12766 | 0.002550 | 0.001568 |

Raising $N_c$ by four changes the printed gaps by less than $4\times10^{-9}$ at every $K$ here. At $K=32$ and $q=0$ the calculated gap and weight are 1.51195 and 0.24706, compared with 1.51172 and 0.24707 at first subleading order. Quadratic interpolation in $1/K$ through the last three rows at $q=4$ gives limiting gaps 0.79641 and 3.28302. Cubic interpolation through the last four gives 0.79637 and 3.28299, with limiting total weights above the first line of 0.00259871 and 0.00158239. The single rotor gives 0.79637 and 3.28300 with corresponding totals 0.00259871 and 0.00158241. The variation with polynomial order indicates the extrapolation sensitivity. Small negative extrapolations of the missing strength at zero twist illustrate this uncertainty. The [full printout](results/chain.txt) includes $q=1$, the cutoff changes and eigenvector residuals. Convergence of this particular chain tests the projection with an active relative coordinate. The spatial continuum limit and the other fields of the string require separate calculations.

## Appendix B. Memory, chronology and sources

**Remembered and derived.** The wrapped fivebrane construction, its tension and its scale conflict are historical inputs. Sections 2 and 3 recover the charge, normalization and local masses. The complete quadratic mass list is known in the actual literature. The oscillator sums use the method of QCDS-86/1 and QCDS-99/S1. The untwisted vector and tensor and the mixed fourth derivative of the vacuum energy were obtained in earlier working calculations in this repository. We have given their derivations here so that the nonlinear continuation has a fixed normalization.

**Used to select the problem.** The expectation that four-dimensional pure gauge theory should have a tube with just the two positional fields motivates the comparison. No measured Yang–Mills energy, assumed angular mass or value of a hadron tension has entered the solution. Knowledge of finite-volume sigma models suggests retaining the orientation as a coordinate. This choice must be checked against the fast vacuum, and fails without further analysis in the periodic spin sector.

**Results to scrutinize independently.** We had no specific remembered value for the global contraction bound in the wrapped geometry, the joint redistribution of gaps and strain strength at fixed $K\theta_i$, or the weight outside the first line. The one-coordinate differential equation belongs to a familiar class of rotors in quadratic potentials. We claim no priority for that problem. The proposed physical test is its normalization and realization in the charged string sector. Appendix A concerns the regulator defined there. Its first corrections need not be shared by other discretizations.

### Sources available at the historical date

- E. Witten, [Baryons and Branes in Anti de Sitter Space](https://arxiv.org/abs/hep-th/9805112), 1998. Flux and string endpoints on a compact brane.
- M. Cvetič, H. Lü, C. N. Pope and K. S. Stelle, [T-Duality in the Green-Schwarz Formalism, and the Massless/Massive IIA Duality Map](https://arxiv.org/abs/hep-th/9907202v1), 1999. Separate kinetic and three-form couplings in the original preprint.
- J. Maldacena and C. Núñez, [Towards the large N limit of pure N=1 super Yang Mills](https://arxiv.org/abs/hep-th/0008001v3), September 2000 version. The regular solution and its D5 description.
- In this series, [QCDS-86/1](../1986-fermionic-flux-tube/paper.md), [QCDS-95/S1](../1995-electric-string-corollary/paper.md), [QCDS-98/1](../1998-colour-across-dualities/paper.md) and [QCDS-99/S1](../1999-string-at-the-tip/paper.md). The common questions are the carrier of flux, the boundary condition of the fermions and the additional bosonic fields.

### Actual chronology, outside the historical argument

[Aharony and Karzbrun, §5.3](https://arxiv.org/pdf/0903.1927#page=39) give the quadratic masses. [Ahn et al., §3](https://arxiv.org/pdf/1108.4914#page=9) study the twisted principal chiral field. These comparisons limit any novelty claim. The contemporary [angular calculation](../../ideas/wrapped-fivebrane-spectrum.md) and [holonomy study](../../ideas/wrapped-fivebrane-holonomy/holonomy-observables.md) predate this manuscript. The [P38 record](https://github.com/arivero/qcdstring/commit/3b0d9e8) precedes the numerical tests of the split vector spectrum. All historical dates in this series describe a counterfactual research sequence.
