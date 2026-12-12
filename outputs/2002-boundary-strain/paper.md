# Seeing a wrapped electric string through the boundary

**QCDS-02/1 · December 2002 · Counterfactual QCD string series**

## Abstract

A source acting on an extended flux carrier can miss a rotational excitation even when the state exists. To find out whether such a measurement can be made from outside, we propagate a traceless metric strain through the regular wrapped fivebrane and compute the response of a charged D3-brane. Two independent even extensions of the same angular harmonic mix along the radius. Regularity selects a common value at the cap. A comparison argument shows that both massive groups of the brane can be reached from a finite outer surface. The ratio of their residues for charge $N/3$ divided by that for $N/4$ is $1/3$ at leading probe order at a fixed finite cutoff, using the same single tensor coupling and common masses on both branes, although the individual ratios change strongly with the position of the surface. A signed combination of boundary sources can suppress just one of the groups. We obtain the charge dependence at fixed electric displacement and in the magnetic description with integral flux. In the separate diagonal $SU(2)$ boundary conformal field theory we compute a finite-level correction to the ratio of reduced transition strengths. It gives $1/4$ at bosonic level ten in that angular theory alone. Transporting this correction to the complete string background would require additional matching. Our measurement uses a finite Dirichlet surface, the leading bosonic brane action and a scalar ground state for the fast degrees of freedom.

## 1. What can be measured from outside the core?

A long electric string of a given tension can carry its charge in more than one way. A collection of coincident filaments can move together. A brane carrying the same charge can wrap a compact surface. Suppose that a calculation on the straight string gives us the tension, and a calculation on a slowly turning string gives us its moment of inertia. Even agreement on these two numbers can leave the distribution of charge unresolved. In this paper we ask which part of that distribution a distant source can measure.

The [1998 article](../1998-colour-across-dualities/paper.md) in this series traced a unit of colour flux across a change of description. The comparison taught us to distinguish an allowed charge from its least costly carrier. The [1999 study](../1999-string-at-the-tip/paper.md) of the compactified four-brane showed how light internal motion can survive on a string even when other excitations are massive. In [QCDS-00/1](../2000-twisted-electric-string/paper.md) we followed this motion on the sphere of the regular fivebrane. Two spatial identifications let us resolve its vector excitations. The [2001 supplement](../2001-flux-sphere/paper.md) asked what would happen if the charge were a finite fraction of the number of colours. A two-sphere carrying integral flux has a particularly simple response to a quadrupole. At one third of the baryon charge its average of that harmonic is zero at *every* centre. A trace over states can still detect the angular excitation.

That comparison left out the apparatus. It prescribed a fractional variation of the metric right on the sphere where the charge resides. A four-dimensional gauge theory does not come with a dial at that point. A controlled intermediate experiment is to choose a finite outer surface on which the ten-dimensional equations are reliable, set the source there and let the equations determine what reaches the brane. Even this question has a difficulty. The compact space is fibred, and a rotation of the sphere over one point on the base need not give the right harmonic over another point. Treating the two spheres as an ordinary direct product would discard part of the transfer.

There is a second difficulty that remains even in a direct product. A measurement at a frequency $\omega_2$ and another at $\omega_6$ can have quite different radial attenuations. Consequently the ratio of the two weights on a *single* string is generally a poor test of the microscopic prediction unless the propagation is known. The way around this problem is to repeat the two measurements on a different charge in the same box. If the brane masses are common and the applied field reaches the cap through a single amplitude for each frequency, then the ratio of ratios loses both propagation factors. We will derive these conditions and exhibit choices of source for which an individual factor vanishes, making that quotient unusable.

Take $N$ divisible by twelve, and charges $k=N/3,N/4$, with $N/6$ as a further test. We hold fixed the four-dimensional coordinates, the background flux, the coupling at the tip, the length of one spatial period and the boundary conditions of all fields other than the varied source. The chosen carrier winds once along this spatial period. The higher charge is on its internal surface. We subtract the vacuum response in the same box. No dynamical fundamental matter, change in brane number, moving endpoint or comparison of vacuum pressures enters. We work to leading order in which the field created by the probe itself can be neglected in computing transmission. This is the first variation in the probe action evaluated on the solution for the applied field, with the brane coordinates allowed to respond. It is the connected brane poles of the resulting quadratic response that we study.

The mechanism for expanding the charge is the one in [Herzog and Klebanov](https://arxiv.org/abs/hep-th/0111078v4). The August version compares a trigonometric tension with the exact result for branes in a Wess–Zumino–Witten theory. That comparison suggests a sharper question. The tension is measured by a vacuum coupling. Does the equality extend to a disk with an excited boundary field? The two fast masses encountered here are precisely the first two nonconstant groups in the angular problem of [Bachas, Douglas and Schweigert](https://arxiv.org/abs/hep-th/0003037). The difference between measuring their positions and measuring their *excitation* will be central.

Sections 2 to 4 construct the source and its transfer. Sections 5 to 7 compute the brane response and a finite numerical comparison. Section 8 calculates the reduced disk amplitudes in the factorized conformal theory. Section 9 specifies what the measurements decide and what additional calculations the physical string requires. Dates in the main argument are those of this series. The last appendix gives the actual order of registration and checks.

## 2. Sending a quadrupole from the outer surface

### 2.1 Geometry and the experiment

Take the regular solution of [Maldacena and Núñez, Eqs. (8)–(11) and (16)](https://arxiv.org/pdf/hep-th/0008001v3#page=6) with $N$ units of three-form flux. We work first in the D5 description. Use the smooth internal frame of [QCDS-00/1, Section 2](../2000-twisted-electric-string/paper.md#2-the-charged-string-and-the-spatial-quotient). Write $b^2=N\alpha'$, $g_0=e^{\Phi(0)}$, and $y=\rho n$ for the three coordinates collapsing at the cap, where $n$ is a unit three-vector. A point on the fibre is a unit quaternion $g=X_0{\bf1}+i X_j\sigma_j$, with $dg\,g^{-1}=i\sigma_j w^j/2$. We use bold $\mathbf w$ for the triplet of one-forms to distinguish it from a constant vector $w$ below. In units of $b$ the internal metric $d\lambda^2$ and the ten-dimensional metrics are
$$
 \begin{aligned}
 ds_{\rm str}^2&=e^\Phi(dx_{1,3}^2+b^2d\lambda^2),\qquad
 ds_E^2=e^{\Phi/2}(dx_{1,3}^2+b^2d\lambda^2),\\
 d\lambda^2&=d\rho^2+H\,dn\cdot dn+
       \tfrac14|\mathbf w-{\cal A}|^2,\qquad
 {\cal A}=(a-1)n\times dn,\\
 H&=\rho\coth(2\rho)-\frac{\rho^2}{\sinh^2(2\rho)}-\frac14,
 \qquad a=\frac{2\rho}{\sinh(2\rho)},\qquad
 e^{2\Phi}=g_0^2\frac{\sinh(2\rho)}{2\sqrt H}.
 \end{aligned}
 \tag{2.1}
$$
In this frame $H=\rho^2+O(\rho^4)$ and $\mathcal A=(-2/3+O(\rho^2))y\times dy$. The fibre metric at $\rho=0$ is that of a round unit three-sphere before the overall scaling. The two isometries act as $g\mapsto U_L g U_R^\dagger$, $n\mapsto{\rm Ad}_{U_L}n$. Reflection of $y$ at fixed $g$ also preserves the metric and the three-form. We take an even source under this reflection. We will need this property of the extension away from the cap as well as the value on the sphere itself.

Put a surface at $\rho=\rho_c>0$ and prescribe a small fractional change of its ordinary metric at zero ordinary spatial momentum. With $\mu=b^2\omega^2$, take the real part of
$$
 \frac{\delta G_{11}}{G_{11}}=-\frac{\delta G_{22}}{G_{22}}
 =\epsilon e^{-i\omega x^0}\Psi(\rho,n,g)
 \tag{2.2}
$$
with all other source components zero. The first direction runs along the wound string, the second is orthogonal to it. We use mostly positive signature. The strain is periodic on the ordinary spatial circle and is transverse and traceless in the four-dimensional block. The ordinary length and mass units in (2.1) refer to the unperturbed coordinates, including when comparing different $\rho_c$. A proper clock at the outer surface would need conversion to this convention.

The surface is the boundary of the region in which we solve the equations. We specify Dirichlet data there for the applied perturbation and regularity at $\rho=0$. Varying $\rho_c$ at fixed external amplitude compares distinct experiments. To keep curvature and string loops small in the region used, take $Ng_0\gg1$ and $e^{\Phi(\rho_c)}\ll1$ at each fixed cutoff. The latter is possible because the ratio $e^{\Phi(\rho_c)}/g_0$ is finite. We ignore the backreaction of the wound probe on the propagation of the source. It is essential for the comparison that both charges see the same undeformed background at this order. A measurement would isolate the extra connected response of the wound sector over the vacuum under the same strain. A calculation of a renormalized source at infinity would have to address the growing coupling up the D5 throat.

### 2.2 The tensor equation and the other fields

One can check the decoupling needed for this particular source directly. In the background the only matter fields with nonzero derivatives or strengths are the radial dilaton and a purely internal Ramond–Ramond three-form. In the Einstein frame the relevant terms of the two-derivative density, with the common normalization omitted, are
$$
 \sqrt{-G}\left({\cal R}-\tfrac12|\partial\Phi|^2
             -\frac{e^\Phi}{2\cdot 3!} F_{MNP}F^{MNP}\right).
$$
We use the IIB equations in the conventions of [Giddings, Kachru and Polchinski, Section 2.1](https://arxiv.org/pdf/hep-th/0105097v2#page=4). The Chern–Simons term has no metric dependence. The axion, the NS three-form and the five-form can remain zero. In fact (2.2) leaves the volume density and the inverse internal metric unchanged in first order, so the Hodge dual of the background three-form does not vary. The dilaton equation also has zero variation, including the term in divergence form, since its background gradient is internal. With the potentials held fixed on their respective patches the magnetic flux and all Bianchi identities are preserved.

Here is an explicit metric calculation. Write $G=e^{2A}\bar G$ with $A=\Phi/4$ and let $\bar G$ be the direct product in parentheses in (2.1) with ordinary perturbation $h_{\alpha\beta}$, where $\alpha,\beta$ run over the four ordinary coordinates. Denote the unperturbed internal block of $\bar G$ by $q_{mn}$. Raise ordinary indices of $h$ with $\eta$. The linearization of the Ricci tensor of the product is
$$
 \delta\bar R_{\alpha\beta}
  =-\tfrac12(\Box_4+\Delta_q)h_{\alpha\beta},
 \qquad
 \delta\bar R_{\alpha m}=\delta\bar R_{mn}=0.
$$
Indeed, the divergence terms contain $\partial^\alpha h_{\alpha\beta}$, the trace terms contain $h^\alpha{}_\alpha$, and the product curvature has no ordinary leg. For the ten-dimensional conformal rescaling use
$$
 R_{MN}=\bar R_{MN}-8\bar\nabla_M\partial_N A
    +8\partial_M A\,\partial_N A
    -\bar G_{MN}(\bar\Delta A+8|\partial A|_{\bar G}^2).
$$
The last parenthesis has zero variation. In the mixed tensor $R^\alpha{}_\beta$ the whole last term is proportional to the identity and stays fixed. The same holds for the external matter stress with one index raised. The only new derivative of $h$ comes from $\delta\bar\Gamma^m_{\alpha\beta}=-q^{mn}\partial_n h_{\alpha\beta}/2$. Neither an internal nor a mixed component of $\bar\nabla_M\partial_N A$ changes, because $\partial_\alpha A=0$ and the internal metric is fixed. The remaining equation is
$$
 \Box_4 h^\alpha{}_\beta+
 \frac{1}{e^{8A}\sqrt q}
   \partial_m\left(e^{8A}\sqrt q\, q^{mn}\partial_n
   h^\alpha{}_\beta\right)=0.
 \tag{2.3}
$$
This calculation includes the equations with a radial index. In particular we need no extra radial metric component to impose the constraints. The analogous reduction of a tensor polarization to a scalar equation on a soliton was useful in [Constable and Myers](https://arxiv.org/pdf/hep-th/9908175#page=18). Here the internal derivatives will retain the full twist connection.

The tensor source can be prepared with no independent homogeneous matter waves. In a time-dependent experiment one selects the driven solution by continuation from frequencies with positive imaginary part. Below the tensor spectrum the corresponding transfer on the real axis is regular. Additional independent boundary sources for the dilaton or forms could excite other sectors. When the solution is transformed by IIB electric–magnetic duality, the Einstein metric is invariant and the dilaton changes sign. Its fluctuation remains zero. The three-form becomes an internal NS strength and the same check applies. The fractional strain (2.2) agrees in the two string metrics because the conversion factor has zero fluctuation. This permits matching one boundary datum in the two descriptions without specifying two independent detectors.

### 2.3 Radial measure and a spectral margin

The volume element of $d\lambda^2$ is the product of the radial and two unit-sphere measures, multiplied by $H$. This follows by the triangular change from the fibre coframe to the shifted fibre coframe. Inverting the metric in that coframe gives a horizontal derivative on the base sphere and an ordinary vertical gradient on the fibre. With
$$
 p(\rho)=\sinh(2\rho)\sqrt H
$$
the Dirichlet quadratic form for (2.3) at $\mu$ is, up to a positive constant,
$$
 \int_0^{\rho_c}p\,d\rho
 \int d\nu_2\,d\nu_3\,
 \left[|\partial_\rho\Psi|^2+H^{-1}|\nabla_{\rm hor}\Psi|^2
          +|\nabla_3\Psi|^2-\mu|\Psi|^2\right].
 \tag{2.4}
$$
The measures $d\nu_2,d\nu_3$ on the unit spheres have total mass one. The radial weight is proportional to $e^{8A}H=e^{2\Phi}H$. In particular the factor from the dilaton in this expression is fixed by the conformal derivative term of (2.3). Using just the string-frame area would change the transfer. Solutions with specified boundary data make (2.4) stationary under variations vanishing at $\rho_c$. For homogeneous data it supplies an energy estimate.

A traceless quadratic in $X$ has fibre eigenvalue eight for $-\Delta_3$, as is seen by separating the flat four-dimensional Laplacian on homogeneous polynomials of degree two. Horizontal transport acts on the fibre by rotations and preserves this eigenspace. The gradient terms of (2.4) already give a positive margin for $\mu=0,2,6$ within it. A useful sharper lower bound follows from completing a radial square. For regular $f$ with zero outer value,
$$
 \int p(|f'|^2-|f|^2)\,d\rho
 =\int \left[p|f'+f|^2+(p'-2p)|f|^2\right]\,d\rho .
$$
The inner boundary term vanishes since $p\sim2\rho^2$. For $x=2\rho>0$,
$$
 H'\sinh^3 x=\cosh x(\sinh x-x)^2+2x\sinh x(\cosh x-1)>0,
$$
so $p'/p=2\coth(2\rho)+H'/(2H)>2$. The quadratic fibre sector therefore has $b^2\omega^2\ge9$ for the unforced Dirichlet problem, and the same lower bound holds on the unmodified infinite throat by closure of the compactly supported form. In particular the inverse with zero boundary value exists at both fast frequencies. This leaves a separate question. Can the regular solution from a nonzero boundary strain have *zero* cap value? To answer we need the angular dependence and the regularity conditions at the shrinking sphere.

## 3. Two ways to transmit the same harmonic

### 3.1 The closed angular system

In the next two sections $n$ is the direction in the collapsing three-space. The moving centre of a wrapped brane on the noncollapsing sphere will be a separate collective variable. Write $D(g)={\rm Ad}_g$ in the real Cartesian frame of $i\sigma_a/2$ and fix two real unit vectors $v,w$. Use
$$
 \Psi(\rho,n,g)=\tfrac12 U(\rho,n)\cdot D(g)w,\qquad
 U=t[v-n(n\cdot v)]+s\, n(n\cdot v).
 \tag{3.1}
$$
The functions $t,s$ here are radial coefficients of the tangential and normal parts with respect to the base unit sphere. Their boundary values are denoted by $(t_c,s_c)$. In particular $(1,1)$ excites a function constant along the base in the chosen frame. For $v=w=(0,0,1)$ the corresponding fibre function is
$$
 \tfrac12 v\cdot D(g)w=(X_0^2-X_1^2-X_2^2+X_3^2)/2.
$$
This has precisely the unit traceless-matrix normalization of [QCDS-01/S1, Section 7](../2001-flux-sphere/paper.md#7-a-detector-sensitive-to-the-size-of-the-carrier). Independent left and right rotations span the nine-dimensional space of degree-two harmonics. In particular the cap normalization of the *amplitude* on (3.1) matters. The unmultiplied rotation entry would double the amplitude and quadruple the weight.

We give two arguments for using only these angular functions. Under the right action on the fibre the wave transforms as spin one. The three functions of the left index of $D(g)w$ therefore carry a vector index available for contraction with a function of $n$. To obtain left spin one in total, the base harmonic coupled to this vector may have degree zero, one or two by angular momentum addition. Reflection removes degree one. Equivalently a rotationally covariant linear map from $v$ to $U$ at fixed $n$ must commute with rotations about $n$. On the perpendicular plane it can be a multiple of the identity plus a multiple of rotation by a right angle, and on the axis it is scalar. Reflection removes precisely the term $n\times v$. This leaves the two coefficients of (3.1). Equivariance of the Laplacian and the reflection symmetry then give closure, independent of the radial wavelength. In the second argument closure on the fibre follows directly because the horizontal derivative differentiates $D(g)$ by a rotation generator and the vertical Laplacian acts by a scalar.

The sign of this rotation determines how the two radial functions communicate. A horizontal path has $\mathbf w={\cal A}$. With the Lie brackets $[i\sigma_a/2,i\sigma_b/2]=-\epsilon_{abc}i\sigma_c/2$ it follows that $d(D(g)w)=-{\cal A}\times D(g)w$. Thus $\nabla_{\rm hor}\Psi$ uses $dU+{\cal A}\times U$. On a unit tangent $e$ to the base at $n$ one obtains
$$
 \nabla_e U=(as-t)(n\cdot v)e+(s-at)(e\cdot v)n .
 \tag{3.2}
$$
For example $\partial_e U=(s-t)[(n\cdot v)e+(e\cdot v)n]$, and the connection contributes $(a-1)[s(n\cdot v)e-t(e\cdot v)n]$. At $a=1$ the base-constant field $t=s$ then has zero gradient. At $a=0$ the pure radial vector $n$ is covariantly constant, while the scalar coefficient $n\cdot v$ on it still varies over the sphere.

Using the two perpendicular unit tangents, the mean $\langle(n\cdot v)^2\rangle=1/3$ and the fibre second moment $\langle(D(g)w)_i(D(g)w)_j\rangle=\delta_{ij}/3$ gives
$$
 \begin{aligned}
 \int\Psi^2\,d\nu_2 d\nu_3&=(2t^2+s^2)/36,\\
 \int|\nabla_{\rm hor}\Psi|^2\,d\nu_2 d\nu_3
     &=2[(as-t)^2+(s-at)^2]/36 .
 \end{aligned}
$$
In particular at $t=s=1$ the first entry is $1/12$. Put $q_\mu=8-\mu$ and denote by $\mathcal L_\mu$ the operator acting on $(t,s)^t$ after removing the constant from the form. It is
$$
 \mathcal L_\mu=
 -\frac1p\frac{d}{d\rho}\left(p\frac{d}{d\rho}\right)
 +q_\mu{\bf1}+
 \frac1H\begin{pmatrix}
 1+a^2&-2a\\
 -4a&2(1+a^2)
 \end{pmatrix}.
 \tag{3.3}
$$
The apparent asymmetry records the factor of two in the tangential measure. The matrix is symmetric in the metric $\operatorname{diag}(2,1)$. The angular term is nonnegative in this metric. Even with equal outer data, setting $t=s$ throughout would leave different potentials in the two equations wherever $a\ne1$.

### 3.2 The smooth end of the interval

The cap value in (3.1) must be independent of $n$ at fixed $g$. In smooth variables $y$ the second tensor structure is $(s-t)y(y\cdot v)/\rho^2$. Thus $t,s$ are regular even functions of $\rho$ and $t-s=O(\rho^2)$. Put $m=(2t+s)/3$, $d=t-s$ and $B_0=(1-a)^2/H$. In these variables (3.3) with zero right side reads
$$
 \begin{aligned}
 \frac1p(pm')'&=(q_\mu+4B_0/3)m-2B_0 d/9,\\
 \frac1p(pd')'&=-B_0 m+
 \left[q_\mu+\frac{5(1+a^2)+8a}{3H}\right]d .
 \end{aligned}
 \tag{3.4}
$$
In particular $B_0=4\rho^2/9+O(\rho^4)$ and $p'/p=2/\rho+O(\rho)$. The leading centrifugal coefficient in the second equation is $6/\rho^2$. The indicial exponents are $0,-1$ for $m$ and $2,-3$ for $d$. The singular solutions have divergent gradient norm. The two regular coefficients are free since the forcing of $d$ from $m$ starts at order $\rho^2$, past the possible resonance at order zero on the right of that equation. The regular series begin
$$
 m=Z(1+q_\mu\rho^2/6)+O(\rho^4),\qquad
 d=d_2\rho^2+O(\rho^4).
 \tag{3.5}
$$
One can construct both regular solutions by substituting even series in (3.4). The next divisors for powers $\rho^j$ are $j(j+1)$ and $j(j+1)-6$ with even $j\ge4$. The regular singular system has analytic coefficients after removing the displayed powers, so these Frobenius series converge locally.

Let column 0 have $(Z,d_2)=(1,0)$ and column 2 have $(Z,d_2)=(0,3)$. Extend them by the regular equations at every positive radius and write the resulting matrix as
$$
 U_\mu(\rho)=
 \begin{pmatrix}t_0&t_2\\s_0&s_2\end{pmatrix}.
$$
The subscripts on these columns refer to the leading degrees at the collapsing sphere. At no positive radius can its determinant vanish for $\mu<8$. Otherwise a nonzero regular combination would have zero Dirichlet data there, contradicting (2.4) by positivity. Near zero the determinant starts at $-3\rho^2$ and hence stays negative. The unique solution with given data is obtained by multiplying the regular columns by $U_\mu(\rho_c)^{-1}(t_c,s_c)^t$. Its cap profile is
$$
 \Psi(0,g)= Z_\mu(t_c,s_c)\,\tfrac12 v\cdot D(g)w,\qquad
 Z_\mu(t_c,s_c)=\frac{s_2(\rho_c)t_c-t_2(\rho_c)s_c}
                       {\det U_\mu(\rho_c)} .
 \tag{3.6}
$$
There is no linear normal derivative at the cap. A brane displacement in the three collapsing directions therefore has no direct first-order coupling from sampling the profile. For every fixed finite cutoff the two regular columns and their inverse there are analytic in $\mu$ near both frequencies. The resulting frequency dependence has to be retained when comparing *different* peaks of a given charge.

### 3.3 Positivity and the cost of moving the boundary

Take $0\le\mu<8$. Denote the transfer (3.6) for the respective pairs
$$
 A=(1,1),\qquad B=(1,0),\qquad C=(0,1)
$$
by $Z_A,Z_B,Z_C$ with the dependence on frequency and cutoff implicit. These letters label source profiles only. In column 2 the signed pair $(t_2,-s_2)$ starts as $(1,2)\rho^2$. All coefficients on the right in its equation $(pU')'=p M U$ are positive for $\rho>0$, since the sign change makes both off-diagonal entries positive. Both components and their derivatives therefore remain positive. By (3.6) and the sign of the determinant, $Z_B$ and $Z_C$ are positive. Linearity gives $Z_A=Z_B+Z_C$.

A useful comparison is available also away from the cap. If $\mathcal L_\mu F$ and the boundary data are componentwise nonnegative, the regular solution is nonnegative. Pair the inequality with the componentwise negative part $F_-=\max(-F,0)$ in the weighted measure. The cross term between $F_-$ and $F_+$ in the quadratic form is nonpositive because only the off-diagonal entries can contribute. Thus the nonnegative pairing is at most minus the positive form on $F_-$. The origin gives no boundary term and the negative part vanishes at the outer boundary. Standard truncation of the negative part, or piecewise differentiation at zero crossings, justifies the pairing. Hence $F_-=0$. On a positive-radius open interval each component of a nonzero solution with these signs is strictly positive by the scalar strong minimum principle with the other component moved to the right. The coupling $a$ is positive at all finite radii.

For A, introduce regular scalar solutions $\phi_j$ with unit outer value, $j=1,2$, of
$$
 \frac1p(p\phi_j')'=(q_\mu+jB_0)\phi_j .
$$
Each such function starts positive and increases to one. This follows by starting with unit cap value and integrating the equation before dividing by the outer value. The row sums of (3.3) then give
$$
 0<\phi_2(0)\le Z_A\le\phi_1(0)<1 .
 \tag{3.7}
$$
Indeed $(\phi_2,\phi_2)$ is a lower solution and $(\phi_1,\phi_1)$ an upper one everywhere. At any inner radius a solution with equal unit data at a more distant surface is strictly below one in both components. The positive response to either component of data at that inner radius proves that $Z_A$ decreases strictly with $\rho_c$.

For any of A, B and C, increasing $\mu$ from $\mu_1$ to $\mu_2$ yields a difference of solutions with zero boundary value. Applying $\mathcal L_{\mu_2}$ to the difference gives $(\mu_2-\mu_1)F_{\mu_1}>0$ in the interior. This time positivity extends strictly to the cap. If the common cap value of the difference were zero, its mean $m$ would begin at $-(\mu_2-\mu_1)Z(\mu_1)\rho^2/6$ by the inhomogeneous version of (3.4). That contradicts nonnegativity. Thus each of the three transfers increases strictly with squared frequency on the indicated interval.

## 4. A source that removes just one line

### 4.1 The ratio of transfers

The separate positive solutions allow a useful control involving signed data. At one frequency a linear combination of B and C can cancel the response at the cap. Could the very same combination suppress the second frequency as well? Positivity of each transfer alone says little about this question.

By (3.6), $Z_B/Z_C=r_\mu(\rho_c)$ with $r_\mu=-s_2/t_2$. Taking a Wronskian of the two component equations of column 2 gives
$$
 (p t_2^2 r_\mu')'=\frac{p t_2^2}{H}
 \left[4a+(1+a^2)r_\mu-2a r_\mu^2\right].
 \tag{4.1}
$$
This has a simple sign test. The positive root of the bracket starts at 2 and increases strictly as $\rho$ grows, since after division by $a$ the linear coefficient is $a+1/a$ and $a$ decreases from one. The regular solution starts below that root. In fact at $r_\mu=2$ the bracket is $2(1-a)^2$, so the root is $2+4\rho^4/27+O(\rho^6)$. In the solution $p t_2^2\sim2\rho^6$ and (4.1) gives $r_\mu=2+4\rho^4/189+O(\rho^6)$.

Let the positive root be $r_*$ and put $J=-s_2-r_*t_2$. The root is a convex increasing function of $\rho$. Indeed with $A_*=a+1/a$ it is $(A_*+\sqrt{A_*^2+32})/4$, convex and increasing in $A_*$. Also $b_*=1/a=\sinh(2\rho)/(2\rho)$ has a positive even series and $A_*=b_*+1/b_*$ is a convex increasing function of $b_*\ge1$. Using the defining quadratic for $r_*$ gives
$$
 \frac1p(pJ')'=
 \left[q_\mu+\frac{2(1+a^2)-2ar_*}{H}\right]J
 -\left[r_*''+\frac{p'}p r_*'\right]t_2-2r_*'t_2'.
$$
The angular part of the coefficient of $J$ is the smaller eigenvalue of the angular matrix in (3.3). The larger one has eigenvector $(1,r_*)^t$ in the sign-reversed problem. Both eigenvalues are nonnegative by the angular squares. The last two terms are negative, and $J$ starts negative with negative derivative by the displayed small-radius series. It follows by integration that $J$ stays negative. Therefore the bracket in (4.1) is positive, $r_\mu'>0$, and every finite surface gives
$$
 Z_B>2Z_C,\qquad 0<Z_C<Z_A/3<Z_B<Z_A<1 .
 \tag{4.2}
$$

### 4.2 Changing the driving frequency

We can also prove the strict frequency ordering of $r_\mu$. The coefficient $q_\mu$ has dropped out of the bracket in (4.1), but it still occurs in $t_2$. The following argument keeps that dependence. In the two-dimensional Euclidean space with coordinates $(\sqrt2\,t,-s)$ write the second column as $R e$, where $e=(\cos\varphi,\sin\varphi)^t$, $R>0$ for $\rho>0$. Thus $r_\mu=\sqrt2\tan\varphi$ and $\varphi'>0$. Denote the symmetric angular matrix after this change of coordinates by $M$. Its diagonal entries are $(1+a^2)/H$ and $2(1+a^2)/H$ and its off-diagonal entry is $2\sqrt2 a/H$. Define $f=e_\perp^t M e$, $e_\perp=\partial_\varphi e$, and $P=pR^2$. The two projections of the vector equation are
$$
 (\log R)''+[(\log R)']^2+\frac{p'}p(\log R)'
 =q_\mu+e^t M e+(\varphi')^2,\qquad
 (P\varphi')'=P f .
$$

Write $X_*=\partial_\mu\log R$ and $Y=\partial_\mu\varphi$. The derivative of the first equation, multiplied by $P$, gives
$$
 (P X_*')'=-P+2P(fY+\varphi' Y')
          =-P+2(P\varphi'Y)'.
$$
Since $P$ starts as a constant times $\rho^6$ and the leading column data stay fixed,
$$
 X_*'=-\tau+2\varphi'Y,\qquad
 \tau=P^{-1}\int_0^\rho P(u)\,du .
$$
Use this derivative in the variation of the second equation to obtain
$$
 Y''+\frac{P'}{P}Y'+
       [4(\varphi')^2-\partial_\varphi f]Y=2\tau\varphi' .
 \tag{4.3}
$$
The right hand side is positive. We still need to control the zeroth order term before inferring the sign of $Y$.

A homogeneous solution $Y_h$ of (4.3) comes from varying the second column at fixed $\mu$ by adding an infinitesimal multiple of *minus* column 0. For that variation the $-P$ in the equation for $X_*'$ before integration is absent. The constant of integration still vanishes, since even variations of order $\rho^{-2}$ and derivatives of order $\rho^{-3}$ give vanishing boundary terms after multiplication by $P$. The angular variation is the determinant of the second column and its variation in the Euclidean frame, divided by $R^2$. It is positive for every $\rho>0$ by the sign of $\det U_\mu$, and behaves as a positive constant times $\rho^{-2}$ at the origin. Reduction of order now gives
$$
 \left[P Y_h^2 (Y/Y_h)'\right]'=2P Y_h\tau\varphi'>0 .
$$
For precision about the endpoint, the map to the Euclidean frame reverses orientation with determinant $-\sqrt2$. If the original columns are ordered $0,2$, interchanging them and negating column 0 leaves their determinant unchanged. Hence
$$
 Y_h=\frac{-\sqrt2\det U_\mu}{R^2}\sim\frac1{\sqrt2\,\rho^2},
 \qquad P\sim12\rho^6 .
$$
The vector variation is a smooth regular solution. Only its angular parametrization is singular, because the column about which we vary vanishes at the origin. Differentiate first on a punctured interval and take the inner limit in the integrated identity. The coefficient $4/189$ of $\rho^4$ in $r_\mu-2$ is independent of frequency. The analytic regular columns therefore give $Y=O(\rho^6)$, $Y'=O(\rho^5)$, $Y/Y_h=O(\rho^8)$ and $P Y_h^2(Y/Y_h)'=O(\rho^9)$. More explicitly,
$$
 \tau\sim\rho/7,\qquad
 \varphi'\sim\frac{16}{567\sqrt2}\rho^3,\qquad
 2P Y_h\tau\varphi'\sim\frac{192}{3969}\rho^8 .
$$
The integration constant at zero vanishes. The weighted derivative begins with $192\rho^9/35721$ and stays positive. A second integration gives $Y\sim4\rho^6/(35721\sqrt2)$ and $Y>0$ throughout. This proves strict ordering with $\mu$ and cutoff for the smooth even problem of (3.3) at any finite positive outer radius and $0\le\mu<8$.

With $r_j$ evaluated at the outer surface for $\mu=j$, impose the signed boundary pattern $B-r_2 C$. Its cap value at general $\mu$ is
$$
 Z_\mu(1,-r_2)=Z_C(\mu)(r_\mu-r_2).
 \tag{4.4}
$$
It is negative at zero frequency, zero at the lower fast group and positive at the upper one. This statement concerns the strain amplitude. A spectral intensity loses the overall sign. The cancellation cannot be generated by simply rescaling the base-constant source. It uses two independent components of a boundary field with precisely the same unbroken rotation labels. It would suppress the same frequency for every probe seeing only that value of the strain at the cap. This supplies a separate control on interpreting a missing line as a property of the charge carrier.

### 4.3 Computing the response

The [radial program](code/bulk.py) uses two approaches. First integrate (3.4) outward for the two columns using (3.5) and its derivative at $\rho=10^{-4}$. Set the omitted terms to zero at the starting point. Use an eighth-order integration with relative tolerance $3\times10^{-12}$, absolute tolerance a thousandth of this and maximum step 0.05. Integrate the comparison solutions of (3.7) with unit inner normalization and obtain the cap bounds by taking their reciprocals at the boundary. Invert the two by two matrix of regular values at each chosen cutoff. Repeating the calculation at starting radius $4\times10^{-4}$ with relative tolerance $10^{-11}$ changes each transfer by less than $10^{-12}$ in relative terms. The overall scale of the second column cancels from the transfer.

For a separate calculation minimize (2.4) with continuous piecewise linear $t,s$ over a uniform radial mesh. Share just one central value and prescribe both outer values. Assemble the gradients and both positive squares of (3.2) with two Gaussian points in each element. The factor $p/H$ has a finite limit at zero, and this calculation uses neither $p'$ nor any series for (3.4). The inner derivative is determined by the minimization. A sparse linear solve gives the response directly at the shared node. For 128, 512 and 2048 elements the largest relative discrepancies against shooting over all three profiles, cutoffs and frequencies are $2.56\times10^{-3}$, $1.81\times10^{-4}$ and $1.27\times10^{-5}$ or less. This resolves the registered $10^{-4}$ comparison. An angular check follows a great circle of the base and rotates the fibre by the connection along it. A centred difference of the transported profile with angular step $2\times10^{-5}$ gives the mean gradient square of $U$ within $8\times10^{-10}$ in absolute value for the four test radii and four choices of $(t,s)$. These calculations share the same background geometry.

| $\rho_c$ | $\mu$ | $Z_A$ | $Z_B$ | $Z_C$ | $Z_B/Z_C$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.351373 | 0.234823 | 0.116550 | 2.014790 |
| 1 | 2 | 0.441222 | 0.294888 | 0.146334 | 2.015174 |
| 1 | 6 | 0.732660 | 0.489740 | 0.242920 | 2.016052 |
| 2 | 0 | 0.053072 | 0.035994 | 0.017079 | 2.107514 |
| 2 | 2 | 0.093400 | 0.063413 | 0.029987 | 2.114674 |
| 2 | 6 | 0.357296 | 0.243336 | 0.113960 | 2.135278 |
| 3 | 0 | 0.007160 | 0.004946 | 0.002214 | 2.234483 |
| 3 | 2 | 0.017686 | 0.012255 | 0.005431 | 2.256319 |
| 3 | 6 | 0.158042 | 0.110586 | 0.047456 | 2.330315 |

At the largest cutoff the $A$ amplitude of the upper group is almost nine times that of the lower group. Even the relative weights of two peaks of a *single* probe can therefore be substantially distorted by propagation. The scalar brackets for that cutoff give $0.016027<Z_A(2)<0.018532$ and $0.138042<Z_A(6)<0.168411$. The [complete printout](results/bulk.txt) includes the brackets at all cutoffs. The [shooting data](results/bulk.csv) and [element comparisons](results/bulk-elements.csv) retain the separate transfers.

In the order of increasing cutoff, $r_6-r_2$ is 0.00087757, 0.02060395 and 0.07399616. The absolute changes under the independent radial calculation are less than $1.4\times10^{-9}$, $3.9\times10^{-8}$ and $2.0\times10^{-7}$. Fix $r_2$ from shooting alone and use it in the element calculation as the coefficient of the subtraction in (4.4). The absolute lower-line amplitude is below $4\times10^{-9}$ at all three surfaces. The remaining upper-line amplitudes are 0.00021318, 0.00234803 and 0.00351153. The smallest cutoff makes the separation difficult in a noisy experiment. Moving the source farther out improves the angular discrimination in this range while reducing the absolute transmission of the positive sources. These accuracies refer to the classical boundary problem. They furnish no bound of the same size on corrections to the two-derivative geometry or to the probe action.
## 5. The electric experiment and its magnetic description

### 5.1 The quantity held fixed

We now ask what the strain obtained in Section 4 does to the charged surface. To avoid confusing a point of the collapsed base with a point of the orbit of brane centres, in the rest of the paper use $n$ for a *four*-component unit vector giving a centre on the tip. Use $r$ for a unit vector in the three-space perpendicular to $n$ and write
$$
 X=n\cos\psi+r\sin\psi,\qquad
 \kappa=\frac{\pi k}{N},\qquad s=\sin\kappa,\qquad c=\cos\kappa .
 \tag{5.1}
$$
Neither $s$ nor $c$ in (5.1) denotes a radial unknown or a cutoff. At equilibrium $\psi=\kappa$. The brane spans ordinary time, the wound direction $x^1$ and the two angles of $r$. Write $\Omega$ for the unit area form of $r$ and $d\nu=\Omega/(4\pi)$.

The applied profile at the tip is $Z_\mu f(X)$, with $f(X)=X^t S X$ for a real symmetric traceless $S$ of squared norm $\mathrm{tr}\,S^2=1$. The case $v=w=e_3$ of the source above has
$$
 f(X)=\tfrac12(X_0^2+X_3^2-X_1^2-X_2^2).
$$
All nine tensor components are in the same representation. In fact the nine functions $(\mathrm{Ad}_g)_{ij}/2$ are orthogonal with squared mean $1/12$ on the sphere. They are quadratic, have zero trace and span the nine-dimensional space by orthogonality. An independent choice of external quadrupole is therefore possible without changing the radial problem. For a fixed frequency we prescribe the *same* radial extension for all components being combined. We do not allow an apparatus chosen separately for each brane.

In the electric description use the D5 frame of Section 2. Denote the unit fundamental tension by $\sigma=g_0/(2\pi\alpha')$ and introduce the energy per unit length
$$
 {\cal A}_0=4\pi\mu_3 g_0 b^2=N\sigma/\pi,\qquad
 \mu_3=\frac{1}{(2\pi)^3\alpha'^2}.
$$
The three-form period in magnitude is $4\pi^2 b^2$. A gauge regular at one pole gives the potential $b^2 h(\psi)\Omega$, where $h=\psi-\sin\psi\cos\psi$. This is an integral of $2\sin^2\psi$, the normalized density in a polar chart. The electric action has an area part and the Wess–Zumino coupling to this two-form. For a static patch with dimensionless electric field $e=2\pi\alpha' F_{01}/g_0$, the Lagrangian in units of $\mathcal A_0$ per normalized solid angle is
$$
 {\cal L}_e=-\sin^2\psi\sqrt{1+\epsilon Z_\mu f-e^2}+e h(\psi).
 \tag{5.2}
$$
We suppress the oscillating time factor in a linear variation. In particular $e$ here is defined with the *unperturbed* coordinate metric. Legendre transformation removes any dependence on whether the external field is first expressed in a varying orthonormal frame. An angular graph with spatial gradient but with no angular gauge field strength replaces the first factor $\sin^2\psi$ by $B=(\sin^4\psi+\sin^2\psi\,|\nabla\psi|^2)^{1/2}$ by the determinant lemma. The derivative here uses the unit metric of $r$.

Let $\kappa+p$ be the electric displacement in these units. Its angular average is fixed by the integer $k$ since $\mathcal A_0/\sigma=N/\pi$. The fluctuation obeys $\int p\,d\nu=0$. Deriving with respect to the field and eliminating it gives
$$
 \begin{aligned}
 \kappa+p-h&=\frac{B e}{\sqrt{1+\epsilon Z_\mu f-e^2}},\\
 {\cal H}_e&=\sqrt{1+\epsilon Z_\mu f}\,
                  \sqrt{B^2+(\kappa+p-h)^2}.
 \end{aligned}
 \tag{5.3}
$$
The correction to the electric field under the metric change cancels in the first variation at fixed displacement. Holding $e$ fixed in the *energy* instead would give a different derivative. In the other polar patch $h$ changes by $-\pi$ and $\kappa$ by $-\pi$ through a shift of the integer by $-N$. The angular displacement perturbation is unchanged. The charge is defined modulo $N$ by the baryon vertex. We follow one carrier on a definite branch of that charge.

For the uniform surface the derivative of the unstrained squared energy with respect to $\psi$ is $4\sin^2\psi(\psi-\kappa)$. It gives the minimum in (5.1), $e=c$ and $T_k={\cal A}_0 s$. The result holds for fractions of charge bounded away from zero and one in the limit used here. The proper squared radius of the two-sphere in string units is $Ng_0s^2$. The probe calculation is controlled by choosing this large while keeping the coupling in the portion of the geometry in use small. The comparison does not infer a correction of relative order $1/N^2$ to the tension of a single string from the extrapolated small sphere.

### 5.2 Moving flux

A displacement field $p$ cannot be assigned arbitrary time dependence at no cost. Set $\psi=\kappa+\chi$ and use $\tau=x^0/b$ for the time in the following dimensionless densities. For the zero spatial Fourier mode on the string, let $q$ be the change in the longitudinal potential in units such that $e=c+\dot q$ and its angular derivatives give the mixed field strengths in the same coordinates. First set the applied source to zero. The electric determinant through second order gives the Lagrangian
$$
 -\sin^2\psi\sqrt{1-e^2-\dot\chi^2+
       \frac{1-e^2}{\sin^2\psi}|\nabla\chi|^2+
       \frac{|\nabla q|^2}{\sin^2\psi}}+e h(\psi)+O(3).
$$
The angular block of the induced metric changes by $\partial_i\chi\,\partial_j\chi$. Its determinant therefore multiplies $1-e^2$ in front of this gradient. The antisymmetric field with one longitudinal and one angular index adds a term to the longitudinal block after eliminating the two angular rows. This term multiplies the time entry of the ordinary block, which accounts for the different factor on $|\nabla q|^2$. Terms involving $\dot\chi\,\partial_i\chi$ multiplied by a gauge gradient are at least cubic. The remaining gauge modes do not mix at quadratic order with this sector at zero momentum along the string. One may see this by expanding the determinant around its block diagonal background. A cross term between the angular gradient of $q$ and an electric angular component contracts with an antisymmetric inverse on the ordinary block and a symmetric quadratic variation, and vanishes. The potential $h(\psi)\Omega$ in this chart couples only to $F_{01}$.

Drop the total derivative $\kappa\dot q$ and divide by $s$. With $Q=q/s$ and in one real normalized harmonic $Y$ satisfying $-\Delta_{S^2}Y=\lambda Y$, $\lambda=j(j+1)$, the result is
$$
 {\cal L}^{(2)}=\tfrac12\left[\dot\chi^2-(\lambda-2)\chi^2+
                    \dot Q^2-\lambda Q^2\right]+2\chi\dot Q.
$$
The coefficient of $\dot Q$ in the momentum is one. The mixed derivative of (5.2) with respect to $\psi,e$ at the background is $2sc(c/s)+2s^2=2$. The canonical momentum is precisely $p=\dot Q+2\chi$ in the displacement convention of (5.3). The Hamiltonian in units of the equilibrium tension is
$$
 {\cal H}^{(2)}=\tfrac12\left[p_\chi^2+(\lambda-2)\chi^2+
                        (p-2\chi)^2+\lambda Q^2\right].
 \tag{5.4}
$$
At $j=0$ the constraint fixes $p=0$. This gives a breathing mode of dimensionless squared mass 2. At $j>0$ the pair $(p/\sqrt\lambda,-\sqrt\lambda Q)$ is a canonical coordinate and momentum. For the two coordinates $(\chi,p/\sqrt\lambda)$ the kinetic matrix is the identity and the restoring matrix is
$$
 \begin{pmatrix}\lambda+2&-2\sqrt\lambda\\-2\sqrt\lambda&\lambda\end{pmatrix}.
 \tag{5.5}
$$
A useful check is the angular stiffness of $\chi$. In (5.3) its gradient multiplies $\sin^2\psi$ under the second square root and leaves a unit gradient coefficient after normalization at the minimum. Multiplying the *whole* squared energy by the factor $1+|\nabla\chi|^2/s^2$ would give $1/s^2$ instead. It would lift the zero of the rotational mode at $j=1$ except at the equator. This check also tests the numerical implementation of the Legendre transformation.

### 5.3 What duality changes in the detector

Under the exchange of fundamental and Dirichlet strings the three-form becomes a Neveu–Schwarz field. The Einstein metric is fixed. With zero axion in the background and no scalar perturbation, the same fractional shear (2.2) acts on the string metrics in the two descriptions. The unperturbed inverse string coupling in the magnetic description equals $g_0$ at the cap. Units of the ordinary and angular metric in this description are respectively one and $b^2$. A brane connection carrying $-k$ flux units has
$$
 (P[B]+2\pi\alpha' F)/b^2=(h-\kappa+u)\,\Omega
$$
in its angular part. With the convention $d *_2 dY=-\lambda Y\Omega$, a perturbation $-v *_2 dY/\sqrt\lambda$ has $u=\sqrt\lambda\,vY$. The integrated change is exactly zero for any smooth global perturbation. For $j>0$ this exhausts the angular curl up to gauge. An exact one-form has been removed and the two-sphere has no harmonic one-form.

The static magnetic area density is $\sqrt{B^2+(h-\kappa+u)^2}$ in the notation of (5.3). The symmetric part of the inverse angular block $(s^2{\bf1}-sc\,\varepsilon)^{-1}$ is the identity, where $\varepsilon$ is the alternating tensor in a unit frame. Thus the mixed electric components from $\dot v$ give a unit kinetic norm for the normalized mode, and the graph velocity gives the same for $\chi$. The Schur complement contracts each of these quadratic changes with the unperturbed ordinary inverse. The electric constraint on the angular potential is obeyed because $*_2 dY$ is divergence free. The orthogonal gauge sectors and the translational zero modes have no linear coupling to this homogeneous strain. In particular the trace-free condition uses direction 2, transverse to the string, which has zero unperturbed tangent. Its pullback starts with two derivatives of a transverse displacement. A single normal field $y^i$ also cannot be excited directly. The smooth extension in Sections 2–4 is even, and neither the background nor this external field has a term linear in $y^i$. This last condition would be lost if we specified only the value of the strain on the sphere.

For fixed displacement the Hamiltonian derivative with respect to an external source equals the negative Lagrangian derivative at the stationary field. Thus the linear insertion can be found from (5.3) even for a harmonic drive. Additional terms quadratic in velocities or spatial gradients have no linear variation in the oscillators at the resting solution. Divide the integrated strain insertion by $T_k L/2$. For the harmonic define
$$
 F_Y=\int d\nu\,Y f(X),\qquad
 F'_Y=\int d\nu\,Y\,\partial_\psi f(X)
$$
at fixed $n,r$ and $\psi=\kappa$. In the electric description the source acting on $(\chi,p/\sqrt\lambda)$ has coefficients
$$
 Z_\mu\left(F'_Y,\ \frac{c}{s}\sqrt\lambda F_Y\right) .
$$
The displacement term comes from $(\kappa-h)/s^2=c/s$. In magnetic variables $v=-p/\sqrt\lambda$ the off-diagonal entries in (5.5) change sign and the second source component acquires the opposite sign. The canonical transformation includes the corresponding change of momentum. For the common breathing mode only the first entry exists. The agreement therefore concerns a signed pair of couplings, including their interference, and does not follow from the eigenvalues alone. The comparison uses the classical duality of the D3 actions. When the original coupling is small the transformed one is large. Two independent semiclassical expansions in string loops have not been obtained.

## 6. The observable at the outer surface

### 6.1 Resolving the fast modes

It is convenient to project in the magnetic basis. The orthonormal lower and upper vectors at $j\geq1$ and their dimensionless mass squares are
$$
 \begin{aligned}
 e_-&=(\sqrt j,-\sqrt{j+1})^t/\sqrt{2j+1},
   &\mu_-&=j(j-1),\\
 e_+&=(\sqrt{j+1},\sqrt j)^t/\sqrt{2j+1},
   &\mu_+&=(j+1)(j+2).
 \end{aligned}
 \tag{6.1}
$$
This follows by changing the off-diagonal sign in (5.5) and using $1+4j(j+1)=(2j+1)^2$. The group at $\mu=2$ contains the uniform breathing of the sphere and the lower $j=2$ multiplet. The group at $\mu=6$ contains the upper $j=1$ and the lower $j=3$ multiplets. The quadrupole has no $j=3$ projection. A zero in this calculation means that the specified source does not excite the state at linear order. Additional spin and momentum sectors can contain states of the same mass.

The lower $j=1$ mode is different. It shifts the centre of the sphere. At fixed $X$ on the unperturbed surface an infinitesimal motion of the centre has $\chi=dn\cdot r$ by differentiating $n\cdot X=c$. Its electric displacement is $p=2\chi$, so the squared norm of the tangent in (5.5) is three times the norm of the shape component at $\lambda=2$. Averaging $(dn\cdot r)^2$ gives $|dn|^2/3$. Thus the inertia in ordinary time of the spatially uniform motion of the centre is
$$
 I_k=T_k b^2 L .
 \tag{6.2}
$$
Discarding the flux motion would change this answer by a factor three. Quantization of the leading collective coordinate gives gaps $\ell(\ell+2)/(2I_k)$ for the spherical harmonics of degree $\ell$ on the orbit $S^3$. We choose the rotation-invariant scalar state on this orbit. Its probability measure $dn$ is normalized to one. The nonuniform modes of the string have frequencies of order $1/L$ or higher. At fixed $L/b$ the ratio $I_k/b$ grows with the tension in cap units, so rotation becomes slow compared with both the travelling waves and the massive homogeneous modes. We assume the isolated bosonic ground sector of [QCDS-01/S1, Section 6](../2001-flux-sphere/paper.md#6-the-inertia-and-the-first-finite-length-lines). Possible fermionic degeneracies are discussed below.

For the slow insertion itself, use the angular mean of the detector. At fixed $n$, put $A=n^t S n$, $w=(1-nn^t)Sn$ and let $U$ be the traceless projection of $S$ into the tangent three-space, so that its full restriction is $U-A{\bf1}/3$. In this subsection $A,w$ are angular coefficients. We have
$$
 f(X)=(c^2-s^2/3)A+2cs\,w\cdot r+s^2 r^t U r .
 \tag{6.3}
$$
The three terms have respectively $j=0,1,2$. The squared mean of $A$ over centres is $1/12$, from contracting two traceless tensors with the quartic moment of the unit four-vector. The lowest rotational line coupled to this detector has gap $4/I_k$ and its leading time weight is therefore
$$
 W_{\rm slow}=Z_0^2\,(4c^2-1)^2/108 .
 \tag{6.4}
$$
The exact argument of the radial transfer on this line is $16b^2/I_k^2$ in the leading rotor, which tends to zero. At $k=N/3$ the factor which vanished at the cap remains zero in the external experiment, since the transfer stays finite. This is different from the signed source of Section 4, which cancels a frequency on the way to the cap. A charge projection in a temporal trace would still give the slow $\ell=2$ states at one third charge.

For the fast response we give the squared local matrix elements before inserting $Z_\mu$. In addition to $\langle A^2\rangle=1/12$, the needed averages are $\langle |w|^2\rangle=1/6$ and $\langle\mathrm{tr}\,U^2\rangle=5/9$. The first follows by subtracting $\langle A^2\rangle$ from $\langle n^t S^2 n\rangle=1/4$. The second follows by subtracting $(4/3)A^2+2|w|^2$ from the full squared norm. Different spherical harmonics are orthogonal even when their energies coincide.

For breathing, differentiation of the first term of (6.3) gives $-8sc A/3$. Its squared mean is $16s^2 c^2/27$. For the term quadratic in $r$ the magnetic source vector is $sc(2,-\sqrt6)^t r^t U r$. It is entirely on the lower $j=2$ vector. Since $\int (r^t U r)^2d\nu=2\,\mathrm{tr}\,U^2/15$, this gives another $20s^2 c^2/27$ in the same mass group. The upper branch at $\mu=12$ is absent. Finally the $j=1$ vector is
$$
 \big(2(c^2-s^2),-2\sqrt2\,c^2\big)^t w\cdot r .
$$
Its projection on the upper branch is $-2\sqrt{2/3}\,s^2 w\cdot r$. The lower projection is $2(4c^2-1) w\cdot r/\sqrt3$. The latter gives the squared gradient along the orbit, eight times the zero-frequency weight before transfer. The gradient should not be counted again as a fast line. The sums for the two nonzero groups are
$$
 R_2(k)=\frac43 s^2 c^2,\qquad
 R_6(k)=\frac4{27}s^4 .
 \tag{6.5}
$$
The ratio of breathing to quadrupolar deformation in the first group is $4:5$. The signed projections test more of the brane coupling than either this ratio or the two masses alone.

### 6.2 How a transfer function appears in a residue

The physical comparison can be defined by the term quadratic in the prescribed external perturbation in the Euclidean generating functional. Isolate the winding sector and subtract the vacuum functional at identical boundary data. Normalize each insertion to the static fractional tension response $T_k L/2$. This normalization will itself cancel. Terms quadratic in the strain at fixed brane coordinates contribute a direct response. They have no intermediate brane oscillator. Their frequency dependence through the bulk solution is analytic near the two masses by Section 3. In the probe expansion, variations of the bulk action through the first displacement of the background vanish by its stationary equations at fixed boundary data. Thus, to first order in the probe action, one can vary that action on the externally driven bulk solution. Corrections from exchange through the perturbation produced by the brane itself involve another order in backreaction. This distinction matters near a pole. We extract the coefficient at the first response order, before resolving a small self-energy shift by repeated exchange.

For a normalized real oscillator $Q$ of the shape and gauge system, in ordinary Euclidean time $t_E$ the action of the spatial average is
$$
 \frac{I_k}{2}\int dt_E\,[ (\partial_{t_E}Q)^2+m_\mu^2 Q^2],
 \qquad m_\mu=\sqrt{\mu}/b .
$$
First keep $n$ fixed over times of order $b$. The applied real field supplies a linear force proportional to the projected coefficient of Section 5 times $Z$. In Euclidean frequency $\omega_E$ the transfer at each end is evaluated at radial parameter $-b^2\omega_E^2$. The inverse oscillator kernel has denominator $I_k(\omega_E^2+m_\mu^2)$. Expanding both analytic transfers around $\omega_E^2=-m_\mu^2$ leaves the value $Z_\mu^2$ in the residue. Terms containing a derivative of the transfer can cancel the denominator and so are regular there. For complex boundary data use conjugate profiles on the two external legs. For the real choices here the transfers are real below the radial thresholds.

In the full angular quantum mechanics a fast excitation is accompanied by a small rotational splitting. Summing the transitions within that group before taking the large-inertia limit gives the integral over the original uniform measure. To see the normalization, the external insertion acting on the constant ground wave function is a section of the fast eigenspace over the centres. The sum of its squared overlaps with a complete angular basis of that space is the integral of its pointwise squared norm. This is independent of a choice of basis at degeneracies. At leading order the angular dependence in (6.3) belongs to a finite rotation representation. Its rotational splittings are of order $1/I_k$. Corrections to the radial amplitude from such splittings vanish at fixed cutoff. One must take a spectral window wide compared with these splittings and small compared with the separation of the two groups and the margin to the next bulk singularity.

Define $W_\mu$ as the grouped pole coefficient in the variable $\omega_E^2$ of the normalized connected two-point function. In this ordering of limits,
$$
 W_\mu(k)=\frac{Z_\mu^2}{I_k}R_\mu(k),\qquad
 C^{\rm fast}(t_E)=\sum_{\mu=2,6}
        \frac{W_\mu(k)}{2m_\mu}e^{-m_\mu|t_E|}.
 \tag{6.6}
$$
The second equality denotes the contribution of the two groups alone. Modes with nonzero longitudinal momentum have no linear matrix element for a spatially uniform drive. Multi-particle states contribute at higher order in the fluctuation expansion. Additional analytic terms and other sectors of the boundary experiment have not been identified with these two poles. The fast time weights have order $b/I_k$. In particular the slow line, where present, can dominate the correlator even in a time range used for the fast transitions. One can use the calibrated slow form factor and its gap to separate it or perform a fit resolving both scales.

### 6.3 Two comparisons that cancel unknown factors

Let the same profile at the same surface be used on two charges. Provided neither frequency is extinguished and no new frequency-dependent brane vertex is present, (6.5)–(6.6) give
$$
 \begin{aligned}
 {\cal R}(k)&=\frac{W_2(k)}{W_6(k)}
           =9\cot^2\kappa\,\frac{Z_2^2}{Z_6^2},\\
 {\cal D}&=\frac{{\cal R}(N/3)}{{\cal R}(N/4)}=\frac13,\qquad
 \frac{{\cal R}(N/6)}{{\cal R}(N/4)}=3 .
 \end{aligned}
 \tag{6.7}
$$
The same double ratios hold for Euclidean amplitudes. Each single ratio then contains a further $\sqrt3$. If the strain derivatives are used without dividing out the static area factors, each $W_\mu(k)$ acquires $(T_k L/2)^2$. These factors also cancel. Any calibration depending only on frequency cancels, as does a calibration depending only on the charge. The product form in (6.6) follows from the solution and the detector, and could fail for an operator containing an additional coupling to an independent field.

A complementary experiment uses a signed combination of the two outer profiles B and C of Section 3. At the combination in (4.4) the lower group is absent at all three charges. The upper group has nonzero weight at every interior fraction. If the slow quadrupole is removed by working at $N/3$, the signed measurement has only the upper of these three contributions at leading order. One should then quote the separate strengths. Dividing by a vanished member to try to form a calibrated double ratio would discard the information. This experiment distinguishes cancellation in transmission from a zero of a local surface average. Varying the relative boundary amplitude distinguishes the two even in the presence of a small residual signal.

## 7. A calculation with two independent radial methods and two charge conventions

We test (6.7) with finite angular variations of the electric Hamiltonian and with signed magnetic matrix elements. The [program](code/strain.py) reads the [regular solutions](results/bulk.csv) and [linear elements](results/bulk-elements.csv) of Section 4. We pair the electric result with the first file and the magnetic result with the second. These are complementary calculations within one action and a common harmonic truncation. No independent lattice spectrum or full string amplitude enters the comparison.

### 7.1 Finite electric variations

Divide the positive Legendre density of (5.3) at zero strain by $s$. For independent dimensionless perturbations $x=\chi,d=p$ and angular gradient magnitude $G$ it is
$$
 {\cal E}(x,d,G)
 =\frac{1}{s}\sqrt{\sin^4(\kappa+x)+\sin^2(\kappa+x)G^2+
            [\kappa+d-h(\kappa+x)]^2}.
$$
At zero perturbation it equals one. Compute its Hessian in $x,d$ by centred differences. For its gradient coefficient take twice the change from zero to a small $G$ divided by $G^2$. Combine these numbers with the known harmonic eigenvalue and the canonical kinetic pair of (5.4). The resulting matrix contains all sixteen real harmonics of the graph through $j=3$ and fifteen fluctuating displacement components, omitting precisely the constant flux change. Diagonalize the full matrix without assigning polarizations to its eigenvectors. Differentiate $\mathcal E(x,d,0) f(X)$ in the same variables, project onto the eigenvectors with the momentum coordinate rescaled as in (5.5), and group the squares within $10^{-3}$ in mass square of $0,2,6$. Compare the sum outside these windows separately with zero.

The first version of the check placed the displacement square inside the angular area multiplier. It failed the rotation test of Section 5.2. At one third charge the graph gradient coefficient was $4/3$ in place of one and the first eigenvalue was about 0.206. The Legendre transform in (5.3) fixes this error without changing the registered target. In the magnetic calculation we differentiate the pullback with the integral of $u$ held fixed and project directly using (6.1). The source is formed by differentiating the density with respect to the local curl and then eliminating its constant harmonic. This provides a check of the relative sign of the curl and displacement. Their coefficient vectors have opposite second components after rescaling, to within $10^{-9}$ in the calculations.

For angular integration take $n_z$ Gauss points on the interval in the cosine of colatitude and $2n_z$ equispaced azimuths. The centre average uses the 24 unit four-vectors with two components independently equal to $\pm1/\sqrt2$ and the others zero. At each centre a quaternion multiplication maps a fixed tangent basis into the required frame. The quadrature for the centres integrates the required fourth moments exactly. Reflection eliminates any odd coordinate, and the mean of a fourth power is $1/8$ while that of a product of two distinct squares is $1/24$. These are the fourth moments of the sphere. To see why no higher degree is needed even though tangent bases occur in the calculation, the position $X$ is linear in the centre quaternion for fixed tangent labels. A differentiated source is quadratic in that quaternion. The mass matrix in the transported frame is centre independent. Squaring the projections introduces only four factors.

At $n_z=6$ and step $2\,10^{-4}$ the maximum absolute difference in a local group strength from the spherical projection, including the comparison to the other charge convention, is below $8\,10^{-9}$. Taking $n_z=10$ and step $5\,10^{-5}$ gives less than $3\,10^{-9}$. The largest remaining strength outside the three groups is below $10^{-9}$ in both runs. The following numbers use the finer calculation. The gradient of the zero mode and its slow line are listed separately to distinguish their normalizations.

| Charge | Slow weight before transfer | Zero-mode gradient square | $R_2$ | $R_6$ |
|---|---:|---:|---:|---:|
| $N/3$ | 0.000000 | 0.000000 | 0.250000 | 0.083333 |
| $N/4$ | 0.009259 | 0.074074 | 0.333333 | 0.037037 |
| $N/6$ | 0.037037 | 0.296296 | 0.250000 | 0.009259 |

### 7.2 Response of the prescribed source

The table gives the actual ratios of the frequency-space residues seen at three outer surfaces. We retain the variation between extensions of the harmonic, as the radial solution should account for it. The last column uses the first two charges.

| $\rho_c$ | Data | $\mathcal R(N/3)$ | $\mathcal R(N/4)$ | $\mathcal R(N/6)$ | $\mathcal D$ |
|---:|---|---:|---:|---:|---:|
| 1 | A | 1.088005 | 3.264014 | 9.792043 | 0.333333 |
| 1 | B | 1.087690 | 3.263071 | 9.789216 | 0.333333 |
| 1 | C | 1.088638 | 3.265914 | 9.797744 | 0.333333 |
| 2 | A | 0.205003 | 0.615009 | 1.845028 | 0.333333 |
| 2 | B | 0.203735 | 0.611205 | 1.833614 | 0.333333 |
| 2 | C | 0.207724 | 0.623173 | 1.869519 | 0.333333 |
| 3 | A | 0.037571 | 0.112714 | 0.338143 | 0.333333 |
| 3 | B | 0.036842 | 0.110527 | 0.331580 | 0.333333 |
| 3 | C | 0.039298 | 0.117895 | 0.353685 | 0.333333 |

![Transmission and the charged response for data A. The higher frequency reaches the cap more efficiently. The three ratios in the right panel have different normalizations and the same radial dependence.](results/strain.png)

For example, at $\rho_c=3$ and charge $N/3$, data A give $I_k W_2=0.00007820$ and $I_k W_6=0.00208143$. The upper peak dominates even though the local residue of the lower group is three times as large. In contrast, the slow quadrupole at $N/4$ has a time weight about $4.75\,10^{-7}$ at this surface. It still has to be compared with the factor $b/I_k$ in the time weights of the fast groups. In the large-inertia limit at fixed outer radius that factor tends to zero. A choice of charge that removes the slow contribution can be useful experimentally.

The [absolute strengths](results/strain.csv) from the electric calculation agree within $10^{-4}$ relatively with the magnetic calculation using the element transfers for all the nonzero measurements. The slow zero passes the separate absolute tolerance of $10^{-8}$. The double ratio on the finer electric calculation is $0.3333333575$ to the shown precision. Since a common $Z_\mu$ cancels algebraically, several identical double ratios in the table are correlated checks. The nonzero radial solutions, agreement of absolute strengths and the signed subtraction supply the tests that are lost in a comparison of double ratios alone. [Projection record](results/strain.txt)

## 8. What survives at finite level in the group theory?

### 8.1 A separate experiment on the disk

We can perform a related comparison in a theory where a sphere of finite radius is described exactly by a current algebra. Use the diagonal $SU(2)$ Wess–Zumino–Witten theory at bosonic level $K=N-2$, with a boundary preserving a diagonal current algebra and Cardy label of spin $a=(k-1)/2$. The shift by two is the one appropriate to separating the bosonic currents and the three fermions of the supersymmetric group factor. It fixes the identification of flux used for this comparison. The label $a$ in this section has no relation to the radial gauge function in (2.1). We work with this angular factor only. Establishing a physical disk amplitude in the full background would require the other factors and their physical-state constraints.

The one-point amplitude of a diagonal bulk primary of spin $i$ has a factor $S_{ia}/\sqrt{S_{i0}}$, with
$$
 S_{ia}=\sqrt{\frac{2}{N}}\sin\frac{(2i+1)(2a+1)\pi}{N}.
$$
Here $S$ denotes the modular matrix. Dividing by the coupling to the identity removes the common brane mass factor. The charge dependence for $i=1$ is then proportional to $\sin(3\kappa)/\sin\kappa=4c^2-1$. Thus the absence of the static quadrupole at one third charge is exact within this boundary theory. The factor involving the bulk normalization is independent of the boundary. This calculation alone says nothing about the fast peaks. It couples a closed insertion to the identity at the boundary, whereas a fast peak requires an excited open state.

For the comparison we need the disk with one bulk primary $i=1$ and one boundary insertion. The chiral labels of the bulk field are the two spins $(1,1)$, corresponding to degree two on the group. They couple to open primaries of spins $J=0,1,2$ whenever allowed by fusion of the boundary label with itself. We now use $J$ for the primary and retain $j$ for the spin under the diagonal spatial rotations used in Section 6. The open modules have conformal weights $J(J+1)/N$. Their internal vector excitations have spins in $1\otimes J$. The transverse branches $j=J-1,J+1$ for $J>0$ have just the pattern of (6.1), at mass groups $J(J+1)$ in the angular units. The spin $J$ component contains the longitudinal descendant. The $J=0$ module has only the vector at this grade. This identification of the groups follows [Bachas, Douglas and Schweigert, Sections 3–4](https://arxiv.org/pdf/hep-th/0003037#page=10). For $J=1$ the first group contains the breathing mode and a five-component field. For $J=2$ only $j=1$ can couple to the quadrupole, since $1\otimes1$ at the bulk insertion contains no spin three. In particular we need the response in two distinct modules even for a single tensor source.

We will compute the charge dependence of their **reduced disk coefficients**. Factors common to the two charges for a given module, and factors common to the two modules for a given charge, drop out in the comparison. The fusion rule $J\le\min(2a,K-2a)$ requires $3\le k\le N-3$ for both nontrivial modules. This holds for $N/3$ and $N/4$ at every positive multiple of twelve. At $N=12$, $k=N/6=2$ fails this test. The additional classical comparison in (6.7) cannot be carried down to that charge and level with both modules present.

### 8.2 From a linked pair to a normalized transition

We detail the normalization because a rescaling of the open field independently on each brane could otherwise imitate a correction to (6.7). The input is the diagonal disk sewing construction in [Felder, Fröhlich, Fuchs and Schweigert, Sections 2.2, 4.1 and 4.3–4.4](https://arxiv.org/pdf/hep-th/9912239#page=30). It represents the one bulk and one boundary insertion by two linked lines with a trivalent attachment on each. Cutting the link views the double braid as an endomorphism of $i\otimes a$. We use unitary trivalent maps and the positive quantum trace inner product. Write
$$
 x=\pi/N,\qquad [m]=\frac{\sin(mx)}{\sin x},\qquad d_j=[2j+1],
 \qquad C_j=j(j+1).
$$
All dimensions appearing in the allowed channels are positive. Denote the intermediate spin in $1\otimes a$ by $b'=a+\delta$ with $\delta=-1,0,1$. The normalized spectral projectors $P_{b'}/\sqrt{d_{b'}}$ form one orthonormal basis, since the partial product decomposes with multiplicity one. The double braid acts on each projector by
$$
 m_{b'}=\exp[2ix(C_{b'}-C_1-C_a)].
$$
This follows by transporting the two fields around each other using the difference of chiral weights. Reversing the orientation conjugates the phase, which leaves the strengths unchanged here.

Another orthonormal basis, denoted $E_J$, connects the two equal bulk labels to the two equal boundary labels by an exchange line of spin $J$. To normalize it, join isometric inclusions of $J$ and its dual into $i\otimes i^*$ and $a\otimes a^*$ with the invariant pair of norm $\sqrt{d_J}$, and divide by $\sqrt{d_J}$. Bending the two dual lines gives the endomorphism above. In particular $E_0={\bf1}/\sqrt{d_i d_a}$. The change of basis is a unitary fusing matrix $F$. Choose column phases with $F_{0b'}=\sqrt{d_{b'}/(d_i d_a)}$ when using the positive projectors. If the Racah convention attaches signs to the columns one must retain them in *both* rows of the following expression,
$$
 U_{J0}=\sum_{b'}F_{Jb'}\,m_{b'}\,F_{0b'}^* .
 \tag{8.1}
$$
In the positive-projector convention the scalar product of $E_J$ with the double braid is $\sqrt{d_i d_a}\,U_{J0}$. Closure with the external trivalent vertex and the choice of chiral block contribute only a factor depending on $i,J$ with the open normalization fixed.

To track the factors explicitly, take the trivalent basis of Felder et al. Equation (3) of their Section 2.2 says that two dual vertices closed across an incoming label $j$ give $\mathbf1_j/d_j$. Thus a map on that leg is an isometry divided by $\sqrt{d_j}$ in a unitary gauge. On the tree $((i i^*)_J a)_a$ the two such denominators are $\sqrt{d_J d_a}$. On $(i(i^*a)_{b'})_a$ they are $\sqrt{d_{b'}d_a}$. In expanding the first tree in the second, the unitary fusing entry is multiplied by $\sqrt{d_{b'}/d_J}$. In the projector gauge above the final sum in their Section 4.4, before normalizing the two-point functions, gives the following coefficient of their three-point block, up to a phase,
$$
 B^{\rm raw}_{iJ}(a)
   =\sum_{b'}\sqrt{\frac{d_{b'}}{d_J}}\,F_{Jb'}m_{b'}
   =\sqrt{\frac{d_i d_a}{d_J}}\,U_{J0}.
 \tag{8.1a}
$$
The opposite twist convention complex conjugates the sum. In a Racah gauge the first sum must contain the compensating phases conjugate to those of the zeroth row, as in (8.1).

Section 4.1 of the same reference gives the raw boundary two-point coefficient $1/d_J$ and the raw bulk sphere coefficient $1/S_{i0}$. Its equation (9) makes both coefficients one. Thus the disk coefficient with that normalization is $\sqrt{S_{i0}d_J}\,B^{\rm raw}_{iJ}(a)$. For clarity we also normalize the expectation on each disk to have vacuum value one. With no insertions the boundary loop evaluates to $d_a$ in the convention in which the empty disk is one for $a=0$. Dividing all disk correlators by $d_a$ then requires multiplying each boundary field by $\sqrt{d_a}$ to keep its two-point function unit normalized. The bulk field keeps its sphere normalization. The final coefficient is
$$
 B^{\rm rel}_{iJ}(a)=
     \sqrt{\frac{S_{i0}d_J}{d_a}}\, B^{\rm raw}_{iJ}(a)
        =\sqrt{S_{i0}d_i}\,U_{J0}.
 \tag{8.1b}
$$
The angular transition result is conditional on this sewing convention and on using a fixed conversion of the chiral block to ordinary spin tensors independent of the boundary label. The matrix test in Section 8.4 checks the algebra after this input. It cannot independently verify the sewing prescription.

Changing the disk vacuum to the boundary entropy $S_{0a}/\sqrt{S_{00}}=\sqrt{S_{00}}d_a$ changes the overall convention by a factor independent of $a$. Such a change has to be made also in the two-point functions.

A check on the identity insertion uses both external legs. At $J=0$ the trivalent boundary vector before division by the disk vacuum corresponds to $\mathbf1_a/\sqrt{d_a}$. The closed trivalent block with a unit leg is the ordinary two-point cup divided by $\sqrt{d_i}$. To recover the one-point formula before dividing by $d_a$, multiply the two-point-normalized disk coefficient by $\sqrt{d_a/d_i}$. The result is $\sqrt{S_{i0}}d_a U_{00}=S_{ia}/\sqrt{S_{i0}}$, using $U_{00}=S_{ia}/(S_{00}d_i d_a)$. In the relative prescription the same expression is divided by $d_a$. This comparison keeps the distinction between an identity operator and a trivalent basis element with identity label. For higher $J$ any conversion from the specified three-point block to a fixed ordinary spin intertwiner depends on $i,J,K$ alone. The following comparison keeps only the coefficient relative to that common block.

### 8.3 A short Racah sum

Take the real orthogonal Racah convention for (8.1). Up to row and column signs its entries are
$$
 F_{Jb'}=\sqrt{[2J+1][2b'+1]}\,
  \left\{\begin{matrix}1&1&J\\ a&a&b'\end{matrix}\right\}_{\!x}.
 \tag{8.2}
$$
The braces denote the ordinary unitary quantum six-spin recoupling coefficient with the dimension prefactors displayed outside. For clarity we specify the finite sum used in our calculation. Denote the six labels in row order by $A,B,C,D,E,F'$ and define
$$
 \Delta(A,B,C)^2=
 \frac{[A+B-C]![A+C-B]![B+C-A]!}{[A+B+C+1]!},
 \qquad [m]!=\prod_{p=1}^m[p].
$$
The four triples are $(A,B,C),(A,E,F'),(D,B,F'),(D,E,C)$. Call their sums $l_\alpha$ and let $u_\beta$ be $A+B+D+E$, $A+C+D+F'$, $B+C+E+F'$. The symbol is the product of the four positive $\Delta$ factors times
$$
 \sum_{z=\max l_\alpha}^{\min u_\beta}
 \frac{(-1)^z[z+1]!}{\prod_\alpha[z-l_\alpha]!\prod_\beta[u_\beta-z]!}.
 \tag{8.3}
$$
For the spins used here all factorial arguments lie in the regular range. The zero-spin row has squared entries $[k+2\delta]/([3][k])$. Summing the three phases in this row reproduces the normalized character $U_{00}=(3-4\sin^2\kappa)/[3]$. This is an independent normalization check on the linked diagram.

In the row $J=2$ the triangle $(1,1,2)$ is saturated. There is only the term $z=k+1$. The triangle factors needed to simplify it are
$$
 \begin{aligned}
 \Delta(1,1,2)^2 &= [2]^2/[5]!,\\
 \Delta(a,a,2)^2 &= [k-3]![2]^2/[k+2]!,\\
 \Delta(1,a,a+\delta)^2 &=
 \frac{[1-\delta]![1+\delta]![k-2+\delta]!}{[k+1+\delta]!}.
 \end{aligned}
$$
The last triple occurs twice. Dividing the two outer products $F_{2b'} F_{0b'}^*$ by the middle one gives $-[k+1]/([2][k])$ for $\delta=-1$ and $-[k-1]/([2][k])$ for $\delta=1$. Their sum is $-1$ as required by orthogonality. The magnitude of the middle product is
$$
 \sqrt{\frac{[5]}{[3]}}\frac{[2]^2}{\sqrt{[5]!}}\,
 \sqrt{\frac{[k-2][k+2]}{[k-1][k+1]}} .
$$
The three phases in the same order are $e^{-2i(k+1)x},e^{-4ix},e^{2i(k-1)x}$. After extracting the middle phase, the combination multiplying the middle product becomes
$$
 1-\frac{[k+1]e^{-2i(k-1)x}+[k-1]e^{2i(k+1)x}}{[2][k]}
   =\frac{2e^{ix}}{\cos x}\big(\sin^2\kappa-\sin^2 x\big).
$$
Both the phase and the modulus follow by adding the two exponentials. With $y=\sin^2\kappa$, $c_1=\sin^2x$ and $c_2=\sin^2(2x)$ we obtain
$$
 \begin{aligned}
 |U_{00}|^2&=\frac{(3-4y)^2}{[3]^2},\\
 |U_{20}|^2&=\frac{8(y-c_1)(y-c_2)}{[3]^2\cos(2x)},\\
 |U_{10}|^2&=\frac{8(1-y)(y-c_1)}{[3]\cos(2x)} .
 \end{aligned}
 \tag{8.4}
$$
The last equality follows by subtracting the first two weights from one using unitarity, with $[3]=1+2\cos(2x)$. In the large-level limit at fixed fraction the two massive weights have factors $y(1-y)$ and $y^2$, respectively, as in (6.5). The ratio within one charge can still contain a module-dependent normalization. It is the double ratio that the group calculation fixes independently of such factors.

### 8.4 From a primary to a current excitation

There is a specific reason to check this step. A disk with a primary inserted on the boundary and one with a vector excitation of that primary implement different projections. In the doubled description put the boundary insertion at zero and the two spin-one fields at $i,-i$ in the complex coordinate plane. Moving the contour of the current at level one from the origin to these two points acts, up to a common phase and normalization, by
$$
 D^a=T_1^a-T_2^a
$$
on the two spin-one spaces. The minus sign follows from the opposite positions in the simple-pole current Ward identity. This is a calculation with the bosonic affine current on the angular factors. Its generator algebra is the ordinary zero-mode $SU(2)$ algebra. The affine level enters the norm of the resulting descendant.

The difference is odd under exchange of the two spins. It connects the antisymmetric $J=1$ to the even $j=0,2$ subspaces, and $J=2$ only to $j=1$. The sum of its squared components is $8-J(J+1)$ on an initial spin $J$. For $J=0$ all eight units go to spin one. Hermiticity and the trace over the two spaces therefore give $8/3$ from an averaged spin one to spin zero. Of the six units available at spin one the other $10/3$ go to spin two. This yields exactly the split $4:5$ of Section 6 before the affine descendant norms. For $J=2$ the two units all go to spin one. Averaging the rotated fixed bulk quadrupole is equivalent to taking the trace on its nine-dimensional space divided by nine. Thus the relevant nonzero reduced coefficients enter the grouped response.

In the convention $[J^a_m,J^b_n]=i\epsilon_{abc}J^c_{m+n}+(K/2)m\delta^{ab}\delta_{m+n,0}$ the Gram matrix at grade one is $(K/2){\bf1}-\mathbf L\cdot\mathbf T_J$, where $\mathbf L$ is the vector generator. Contract the commutator with states in $1\otimes J$ and use the quadratic Casimir to obtain eigenvalues $K/2+J+1$ at $j=J-1$ and $K/2-J$ at $j=J+1$. These numbers are positive for the levels used in our comparison. They are independent of $a$. They can reweight the individual transitions *inside* the first group, yet after summation the whole contribution of the module retains the same dependence on $a$. The Ward and Gram calculations establish this statement for the affine descendants with the specified closed primary. They do not determine the normalization of a physical superstring vertex with ghost factors, a radial dressing or extra fermion insertions.

In detail, for a unit vector $|J,m\rangle$ in the primary multiplet take the descendants
$$
 |J;j,M\rangle_{\rm norm}=
    G_{Jj}^{-1/2}\sum_{\alpha,m}
       \langle 1,\alpha;J,m|j,M\rangle
            J^\alpha_{-1}|J,m\rangle,\qquad
 G_{Jj}=\frac K2+\frac{2+J(J+1)-j(j+1)}{2}.
$$
The sum uses spherical vector components and the unitary Clebsch–Gordan convention. At an affine null state this expression would be unavailable. The labels above are away from null boundaries. The spin $J$ projection, which contains the worldsheet derivative of the primary, has zero matrix element for this difference of generators by exchange symmetry and is left out of the transverse comparison. Let $\mathcal I_J$ be a unit isometric inclusion of spin $J$ in the product of the two spin-one spaces. Choose the coefficient relative to the primary intertwiner $\mathcal I_J$; denote any fixed conversion of the chiral block to this tensor by $b_{iJ}$. At boundary coordinate zero and bulk coordinates $\pm i$ the three-point position factor has modulus $2^{h_J-2h_i}$, with $h_j=j(j+1)/N$. The distances to the boundary point are unity. The current kernel there is $1/z$ at the two bulk insertions, giving the relative minus sign and an overall phase of modulus one. Thus the amplitude as a vector in the two bulk indices is proportional, with only this phase omitted, to
$$
 \frac{2^{h_J-2h_i}\, b_{iJ} B^{\rm rel}_{iJ}(a)}
      {\sqrt{G_{Jj}}}
 \sum_{\alpha,m}\langle 1,\alpha;J,m|j,M\rangle
       D^\alpha\mathcal I_J|J,m\rangle ,
$$
with vector indices paired by the invariant metric. Equivalently project the array of matrix elements of the three Cartesian $D^a$ onto total spin $j$. For an isotropic average of the bulk indices, the sum of absolute squares in module $J$ is
$$
 \mathcal W_J(a)=
 |B^{\rm rel}_{iJ}(a)|^2\,|b_{iJ}|^2\,2^{2(h_J-2h_i)}
 \frac{2J+1}{9}\sum_{j=J\pm1}\frac{d_{Jj}}{G_{Jj}} .
 \tag{8.4a}
$$
Here $d_{10}=8/3,d_{12}=10/3,d_{21}=2,d_{23}=0$ denote the Ward strengths averaged over the primary, distinct from the single-index quantum dimensions. This formula exhibits the inverse Gram matrix of the excited states. In particular the ratio inside $J=1$ becomes $(4/5)(K/2-1)/(K/2+2)$ for these normalized bosonic descendants. Only its large-level limit is $4/5$. All factors in (8.4a) other than the squared braid entry are independent of charge. We may set $b_{iJ}=1$ for the reduced comparison, without fixing any absolute vertex in an embedding. The [matrix calculation](code/ward.py) constructs spin projectors and Gram eigenvalues independently and retains these factors up to the last division. [Normalized comparison](results/ward.txt)

### 8.5 A finite-level alternative to the classical ratio

From (8.4) the reduced ratio for one charge is proportional to $[3](1-y)/(y-c_2)$. The proportionality factor may depend on the level, the fixed external labels and the two modules. In the double ratio it cancels. In the angular disk comparison we find
$$
 \boxed{\displaystyle
 {\cal D}_{\rm disk}(N)=\frac{1-2\sin^2(2\pi/N)}{3-4\sin^2(2\pi/N)}
 =\frac13-\frac{8\pi^2}{9N^2}+O(N^{-4}).}
 \tag{8.5}
$$
The finite-level answer approaches the classical value from below. There is no comparable shift of the zero at $k=N/3$ in the one-point angular function. This difference is possible even though both coefficients follow from the same boundary condition.

We tested (8.5) by computing the entire matrix (8.2) with (8.3), including the unsimplified row $J=1$. The [recoupling program](code/disk.py) uses sixty-decimal arithmetic, checks orthogonality and sums the complex phases before taking absolute squares. The finite-level comparison was registered after the transfer and local calculations but before this recoupling check.

| $N$ | $K$ | $\mathcal D_{\rm disk}$ | $N^2(1/3-\mathcal D_{\rm disk})$ |
|---:|---:|---:|---:|
| 12 | 10 | 0.2500000000 | 12.0000 |
| 24 | 22 | 0.3169872981 | 9.4153 |
| 48 | 46 | 0.3294593113 | 8.9257 |
| 96 | 94 | 0.3323773098 | 8.8107 |

The direct sums agree with (8.5) within the relative target $10^{-9}$. The one-point square at one third and the spin-one exchange square at half charge are below $10^{-45}$ in the numerical evaluation, consistent with the exact zeros. The latter is a useful check on the row phases. A calculation that discards their relative signs before the braid sum need not reproduce either zero. [Full weights](results/disk.txt)

The exact object here is a group-factor amplitude with diagonal boundary conditions. In a factorized realization a common external sector independent of the boundary label can change the relative strength of two modules without changing (8.5). But the regular wrapped fivebrane has a connection varying over the collapsing directions. The three-form has mixed components there. A worldsheet ending on the sphere can fluctuate into these directions. The radial path integral need not factorize at finite level, nor is the magnetic description at weak string coupling when the original D5 description is controlled. Agreement of the leading double ratio is encouraging evidence for this comparison. Equating the coefficient of $1/N^2$ in (8.5) with the physical correction in the full background would require an additional argument.

## 9. What the apparatus determines

### An operational test

One can now specify the external comparison without sampling the field on the brane. Fix an outer surface where both the geometry and the linear response are under control. Apply the same small tensor strain, with data A, in three winding experiments of fractions $1/3,1/4,1/6$ in the same background and with identical ordinary circumference. At each fraction take the difference of the response with and without the charged carrier. Measure the tension from longer strings in the same sector. Fix $b$ by the background data, independently of the two peaks. Isolate the slow angular line in a time range of order $I_k$ or by temporal charge projection, and form the two fast groups on the scale $b$. The gap between their central energies is $(\sqrt6-\sqrt2)/b$. The two group integrals should be stable against varying the window within the resolution conditions of Section 6.

Several outcomes separate distinct parts of the construction.

- An order-one normalized quadrupole matrix element onto the slow orbit at one third charge with positive data A would contradict the uniform surface mean at that charge. If the trace also lost the states, the orbit and its quantization would need investigation first.
- A zero slow matrix element with a different fast double ratio would test the distribution of moving displacement, the rank of the source coupling or a correction to the angular dynamics. An uncalibrated overall tension factor cannot change the double ratio.
- A change of outer profile can be especially decisive. At the signed ratio (4.4) the lower group should disappear for *every* charge even when the upper one is visible. A charge-dependent position of that cancellation would reveal failure of a common transmission or the presence of a second independent source at the cap.

Finite resolution is important even in the leading theory. For the signed source write the imposed combination as $B-(r_2+\delta r)C$. The lower residue immediately acquires a contribution proportional to $Z_C(2)^2(\delta r)^2$ and the upper residue is proportional to $Z_C(6)^2(r_6-r_2-\delta r)^2$, each with its own local strength and inertia. Useful suppression therefore needs a relative calibration of the two signed amplitudes on a scale set by the *difference* of the two transfer ratios. The numerical separation at $\rho_c=1$ is much smaller than at $\rho_c=3$. The choice of surface balances calibration against attenuation.

The finite outer surface is part of the observable. For a response measured instead by an operator of the four-dimensional theory, one needs boundary conditions in the large-radius region, subtraction of contact terms and normalization of the operator. Even a very small common propagation at both frequencies can in principle cancel in a double ratio, but taking the surface to infinity when both amplitudes disappear is a limiting problem. Equalities of formal zero-over-zero expressions would give no experiment.

### Corrections that can be isolated

Write the actual mass squares in units of $1/b^2$ as $\mu+\delta\mu_k$. For an isolated pole a shift alone produces the relative change $2\delta\mu_k\,\partial_\mu\log|Z_\mu|$ in its transferred strength. It contributes to the logarithm of the double ratio through the difference of the shifts between charges, taken once for each frequency with opposite signs. For split groups one uses the local strength-weighted mean shift at first order. This term is measurable by tracking the peak positions as the boundary profile varies. A calculation of a local vertex correction at fixed frequency must separate it from this propagation effect. The signed zero is a poor place to use a logarithmic expansion. There one should expand the amplitude directly.

The first microscopic question about the ground state concerns the fermions in the worldvolume electric background. The winding spin lift can be continued from the antiperiodic choice of QCDS-00/1. This removes a spatially constant free fermion on the wound circle but does not calculate the coupled spectrum on a flux-carrying sphere. The relevant operator must include the induced spin and normal connections, background three-form and the electric field in the physical projector. Determine the representation of the lowest fast multiplet under simultaneous rotations of the sphere. A degenerate ground space could require a covariant Laplacian acting on sections instead of the scalar angular states used here. If there is a nondegenerate bosonic vacuum, the next calculable targets are the charge differences of mass shifts and the response of the fermion determinant to the applied tensor. The energy and vertex corrections can have different signs.

A more basic limitation concerns the interpretation as a pure four-dimensional string. The large internal radius which makes the area calculation useful also carries angular bulk states. Neither the finite transmission nor the cancellation in (6.7) removes these states at the confinement scale. A map to a theory in which they are very heavy needs a controlled continuation, a protection argument for a specified response, or a new compactification. The exact disk comparison provides a test of what such a protection argument would have to preserve. The one-point zero can remain intact while the reduced dynamical ratio changes.

### Disposition

P45 reaches the finite-radius target in the two-derivative geometry and the leading oriented bosonic D3 theory. Keep the cutoff fixed, the driving profile common and the brane coupling to the single transmitted tensor as in (5.3). Take the large-inertia limit with a resolution broader than the rotational fine structure and narrower than the gaps between mass groups, before interpreting the common-frequency residues. The disk number at $N=12$ is an angular algebra result, with no assumption that the ten-dimensional approximation is reliable at that same $N$. One source excites both mass groups and another removes the lower one, with a strict frequency ordering ensuring that the second preparation still sees the upper group. The strength ratio of the two charges is fixed after each individual ratio has been distorted by propagation. The electric and magnetic measurements agree at fixed total charge. For the isolated current algebra factor the corresponding double ratio has the level dependence (8.5). The physical finite-level correction, the fast fermion vacuum and the four-dimensional identification of the external strain remain open. The next useful comparison would use an internal label measurable through a current of the ordinary fields and determine the residue in addition to the charge it carries.

## Appendix. Memory, chronology and checks

**Remembered and rederived.** The regular fivebrane and its duality frames, the flux stabilization of a spherical brane, the angular spectrum and the Cardy disk rules are established inputs. We derive the tensor equation for the chosen field content and work out both radial components. The tension, coupled local branches and the on-sphere projections in (6.5) reproduce [the earlier calculation](../2001-flux-sphere/paper.md). Those local numbers are prior inputs to the registered double ratio. The full response requires more than the earlier static angular average.

**Remembered to choose the problem.** A proposed identification of the colour tube in several descriptions suggests testing a source that can resolve its extent. The possibility that an angular comparison on an exact group manifold may survive in a background with more fields motivates the disk calculation. We use no measured QCD tension, angular residue or assumed value of a four-dimensional bulk coupling to normalize this experiment.

**Calculations requiring independent scrutiny.** The two regular extensions of the driven tensor, the strict ordering which permits selective suppression, the cancellation of propagation in the double ratio and the finite-level angular alternative are the results for which we had no specific remembered numerical comparison. The disk calculation uses the quantum-group fusing prescription for the diagonal theory, as discussed in [Alekseev, Recknagel and Schomerus, Eq. (3.4) and following](https://arxiv.org/pdf/hep-th/9908040#page=9), together with the bulk and boundary normalization of Section 8. A claim of general protection of these amplitudes across backgrounds would go beyond the calculation. The bound on the radial spectrum and the local charge projections had already been studied. The full-connection transmission, selective suppression and finite-level reduced ratio are candidate contributions relative to the selected [source register](SOURCES.md). This comparison establishes neither priority nor an autonomous ultraviolet completion of the confining worldsheet.

**Order of work in the actual project.** The [first registration](https://github.com/arivero/qcdstring/commit/4a4f320) precedes the radial and surface tests. The [signed extension](https://github.com/arivero/qcdstring/commit/7c517a6) precedes the transfer comparison. We registered [the conformal calculation](https://github.com/arivero/qcdstring/commit/67e4d9f) separately before the six-spin sum. These are tests of the calculations in the stated theories. The registers do not establish historical priority. This paper is set in December 2002. The contemporary and later historical studies are separate from its evidence.
