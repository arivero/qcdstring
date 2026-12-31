# Where a tensor trajectory begins, and how the pion scatters at large angle

**QCDS-06/1 · 12 December 2006 · Counterfactual QCD string series**

## Abstract

We put a massless pion on two joined flavour intervals over a single slice of anti-de Sitter space. We keep its wavefunction, the position of the reflecting wall and the fundamental tension fixed. In the leading closed-string diffusion equation the forward exchange is a cut. Its convolution with the two pion vertices falls as $9/(128\sqrt\pi\,\tau^{3/2})$ after the leading power of energy is removed, with $\tau$ proportional to the logarithm of the energy squared. At positive momentum transfer a pole separates from the cut. In a region of width $\tau^{-1/2}$ about the point of separation we obtain a single function for the sum of continuum and pole contributions. The normalization is fixed by the overlap of the pion stress with the threshold wave. We recover the spin-two residue independently by prescribing a metric at the ultraviolet boundary with a reflecting condition at the infrared wall. The threshold result is an asymptotic law for continued transfer. Applying it to a leading string exchange requires $1\ll\tau\ll g$, where $g$ is the squared radius in string units, and suppression of multiple exchanges.

The same pion has a radial polarization in a local open-string scattering amplitude. At fixed angle its invariant amplitude is proportional to $s^{-2}$ and its differential cross section to $s^{-6}$ for a nonzero leading flavour ordering. We give a convergent reduced angular coefficient in a pole-free ordering. For the neutral sum the absorptive coefficient is nonzero at right angles and in a neighbourhood. We keep the upper endpoint away from local poles or average over an energy interval as specified in Section 10. The two high-energy limits use different terms in the string expansion. We state where each approximation is needed. A relation between the forward exponent, tensor mass and tension prevents independently fitting them in this model. The observed soft trajectory remains unexplained in the controlled large-radius regime.

## 1. One particle for two limits

The dual model faces two experimental demands which pull in different directions. At high energy with a small transverse momentum exchange the scattered hadrons can follow a rising Regge amplitude. At fixed angle a large deflection remains possible with only a power suppression. An extended object with a fixed local string tension can readily do the first. Its ordinary tree amplitude is exponentially small in the second experiment, away from poles. Making the tension depend on the energy of the experiment would remove much of the content of the model.

The calculation of Polchinski and Strassler [1] changes the question. A string tension fixed in proper units gives a range of local energies for a single collision specified by four-dimensional momenta. The tail of each external wavefunction enters the answer. In the new Regge construction of Brower, Polchinski, Strassler and Tan [2] the exchanged closed string can travel in the same radial direction. In particular there need be no isolated Regge pole at zero momentum transfer. If this is the mechanism of hadron scattering, the external wavefunctions used in the two calculations should agree.

The preceding article of this counterfactual series, QCDS-04/1 [3], gives a useful test particle. A gauge field on an interval with two independently rotatable ends has a normalizable pion. Its electric charge and axial matrix element follow from one kinetic term. The article compared a D4 flavour brane with a simpler pair of scale-invariant arms. The pion distribution at small radial coordinate was different in the two theories, even when the axial residue was the same. We choose the second theory here. It allows us to use the specific leading Regge operator of [2] without assuming its spectrum in the D4 geometry. Keeping the pion of one theory and the curvature of the other would give an extra adjustable parameter disguised as a mass conversion.

We will ask four questions.

* Where is the first physical tensor coupled to the pion stress? Measure its mass in electric string units and its residue by a boundary experiment.
* How far is that state in momentum transfer from the point where a discrete pole first exists? Determine what a finite-energy measurement would see in the intervening region.
* Which part of the four-pion fixed-angle integral has size of order one in proper string units? Can the coefficient of the putative power vanish after imposing gauge invariance or summing crossed orders?
* What, if anything, can be compared with the trajectory and counting rules in the prediction ledger without changing the state or fitting a second slope?

The compact direction of an internal space, an open-string end and the radial variable in which the closed string diffuses have different physical meanings. We give the actions and the identification of their sources before extracting an exponent. The model has a wall imposed as an infrared boundary condition. We know no derivation of the complete system, including this sharp wall and the chosen flavour action, as an exact critical string vacuum. We use it to isolate a set of common inputs to two well-defined high-energy prescriptions.

The observables will be distinguished by their colour and flavour. A closed exchange coupling through the stress has a flavour singlet on each end. A disk with four open legs carries a cyclic flavour trace. The two contribute to a common family of flavour amplitudes at different orders. Their leading powers do not establish crossing between a disk and a cylinder. We will examine crossing inside the disk prescription and factorization inside the exchange prescription independently.

## 2. Background, tension and the external state

### 2.1 Geometric data

Use coordinates $0<z\le z_0$ with boundary at zero, and four ordinary coordinates $x^\mu$. Write the metric and two dimensionless inputs as
$$
 ds^2=\frac{R_c^2}{z^2}(dz^2+\eta_{\mu\nu}dx^\mu dx^\nu),\qquad
 g=\frac{R_c^2}{\alpha'},\qquad {\cal N}=\frac{R_c}{g_5^2}.
                                                                    \tag{1}
$$
In a conformal example $g$ can be $\sqrt{\lambda}$ in a gauge convention. We will keep $g$ as a radius in string units. The flavour constant $g_5^2$ has dimensions of length. There is one tensor geometry and two probe gauge fields. At the wall their tangential connections agree in a common frame. Their outward fluxes add to zero. At the outer ends fix the right and left flavour sources independently. In the limit of interest $g$ is large, the probe action is classical, and the strength of the closed-string coupling is a separate small parameter. We suppress internal harmonics.

The world sheet of a long fundamental string pays the least energy per unit boundary length at the wall. For a connected static surface its area exceeds the projected area times $R_c^2/z_0^2$. A surface following the wall over all but two end regions attains this coefficient in the large-length limit. After subtracting the individual external energies one obtains
$$
 \sigma=\frac{g}{2\pi z_0^2},\qquad
 \alpha'_{\rm wall}=\frac{z_0^2}{g}=\frac1{2\pi\sigma}.             \tag{2}
$$
These statements require the wall to reflect the string or support its limiting surface, with no lighter channel which terminates the connected sheet. A different wall action allowing the string to end at finite cost could destroy this tension. We work before dynamical breaking, or with the connected large-colour saddle selected before going to large size. The four-dimensional string slope in (2) is the local open-string slope at the bottom of the space. The slope of a forward exchange is to be calculated.

For comparison the D4 cigar has $\sigma=2\lambda M_{\rm KK}^2/(27\pi)$ at classical order [4]. The one-loop correction [5] changes the conversion of masses to these units. Its existence gives no identification of $\lambda$ with $g^2$ in (1). The models have different ultraviolet radial equations. Even if their lowest tensor masses were adjusted to coincide, the spectrum of the operator continuing that tensor to complex angular momentum need not have the same continuous part.

### 2.2 The pion in the two gauge fields

Use the quadratic field-strength action on each arm
$$
 S_f=\frac{{\cal N}}2\sum_{b=L,R}\int d^4x\int_0^{z_0}
 \frac{dz}{z}\operatorname{tr}
 \left(F_{\mu\nu}^{(b)}F_{\mu\nu}^{(b)}
             +2 F_{\mu z}^{(b)}F_{\mu z}^{(b)}\right),            \tag{3}
$$
in Euclidean signature, with fundamental generators normalized by $\operatorname{tr}t^a t^b=\delta^{ab}/2$. The non-Abelian terms in the field strength fix the unit of gauge charge. We assume the parity-invariant identification of the two ends of the arms at $z_0$. An inflow term with the appropriate opposite orientations can carry the chiral anomalies. For the even two-pion tensor vertex and the four-radial-leg interaction specified below it supplies no additional local contact at the order used.

The signed coordinate $y$ of [3] runs from zero to one. In either arm $|dy|=z\,dz/z_0^2$. The linear pion wave in a gauge with unrotated outer sources is
$$
 A_z^{(b)}=\epsilon_b\frac{2z}{f_\pi z_0^2}\,\pi^a(x)t^a ,
 \quad A_\mu^{(b)}=0,\quad \partial^2\pi^a=0,
 \qquad f_\pi^2=\frac{4{\cal N}}{z_0^2},                          \tag{4}
$$
where $\epsilon_R=-\epsilon_L$ labels the orientation along the joined line. The linear equation requires $\partial_z(F_{\mu z}/z)=0$. The integral of the oriented connection gives $2\pi^a t^a/f_\pi$. Inserting (4) in (3) gives $\tfrac12\int(\partial\pi^a)^2$ summing the arms. These three conditions fix its shape, sign convention and magnitude. They also show that a gauge transformation setting $A_z=0$ at the expense of rotating one outer source changes the representation of the external leg. Keeping the same fixed data and simply setting $A_z=0$ would lose the pion.

Put $v=z/z_0$ and $u=-\log v$. The kinetic probability measured in both arms is
$$
 dP_\pi=2v\,dv=2e^{-2u}|du|,\qquad 0<v\le1.                       \tag{5}
$$
It is useful to specify what is elementary in this formula. It refers to the quadratic action per unit four-dimensional pion momentum squared. It is not a probability that the quark and antiquark have a specified spatial separation. In particular an observable with two incoming and two outgoing particles at one radial point will contain four wavefunctions and one bulk volume. Squaring (5) with a chosen coordinate measure would give a coordinate-dependent answer for such a process.

As a check, the transverse vector with unit source at zero and zero radial derivative at the wall has solution $Qz[K_1(Qz)+I_1(Qz)K_0(Qz_0)/I_0(Qz_0)]$. Integration against (5) gives [3,6]
$$
 F_\pi(Q)=\frac4{(Qz_0)^2}\left(1-\frac1{I_0(Qz_0)}\right).
$$
The vector fixes the charge $F_\pi(0)=1$. Its derivative in $Q^2$ is $-3z_0^2/16$ at zero. This supplies one way to determine the wall position without using either hadron scattering or a tensor mass. The axial pole then fixes ${\cal N}$, and the classical tension fixes $g$. Any application to data should state which three inputs were used.

### 2.3 The tensor vertex is a different measurement

Use a transverse-traceless metric perturbation, writing the four-dimensional part of the metric as $(R_c/z)^2(\eta_{\mu\nu}+h_{\mu\nu})$. Variation of (3) with (4) gives the tensor coupling of a canonically normalized scalar, distributed with exactly (5). The term from the volume vanishes for a traceless polarization. Only the single inverse four-metric in $F_{\mu z}F_{\nu z}g^{\mu\nu}g^{zz}$ contributes to this polarization. The variation of the external solution at fixed boundary sources drops out by stationarity on the pion pole. We assume no independent brane curvature term carrying pion stress.

Let $T=t z_0^2$, with $t$ positive for timelike exchange. Write the scalar part of the transverse-traceless bulk solution for a unit boundary strain as $H(v,T)$. The corresponding pion form factor is
$$
 \Theta(T)=2\int_0^1 v H(v,T)dv.                                  \tag{6}
$$
In the elastic stress matrix element the convention is to divide out $2P_\mu P_\nu$ contracted with the transverse-traceless polarization, where $P=(p'+p)/2$. Terms proportional to the trace or the transfer are removed by this projection. In particular this experiment does not determine the coefficient of a conserved scalar improvement of the stress tensor. It fixes the momentum-carrying form factor. For unit strain constant along the radius, (6) is one. The coupling is diagonal in the pion flavour in a real orthonormal basis.

This elementary observation will allow an absolute check of a relative normalization. We can compute the residue at the first tensor mass by imposing a metric on the boundary. We can also couple the pion to a properly normalized interior tensor mode. A separate constant multiplying the full closed action would enter the pion coupling inversely and the vacuum-to-tensor current directly. Their product in (6) can be checked without setting this constant by an exchange fit.

## 3. The physical tensor and its pole

### 3.1 Boundary conditions at spin two

For the transverse-traceless fluctuation take the leading two-derivative metric action. The linearized Einstein equation on the slice for a polarization with one index raised is the massless minimally coupled scalar equation. In detail the radial kinetic functional is proportional to $\int dz\,z^{-3}[(\partial_z H)^2-t H^2]$. The power follows from the volume $z^{-5}$ and one inverse metric, with the warp factor already removed from the perturbation. Background curvature terms in the tensor equation cancel for this variable because a constant traceless strain at $t=0$ is a linear change of coordinates. We choose the wall variation with no independent localized kinetic or mass term for this field. Thus
$$
 (v^{-3}H')'+T v^{-3}H=0,\qquad H(0,T)=1,\quad H'(1,T)=0 .         \tag{7}
$$
A prime denotes the $v$ derivative here. The homogeneous spectral problem instead requires $\int_0^1 v^{-3}|H|^2dv<\infty$ at zero. At $T=0$ its two solutions are $1,v^4$. Only the second is normalizable, and its derivative is nonzero at the wall. The physical spectrum has no zero mode. A constant nonnormalizable source is nevertheless indispensable to $\Theta(0)=1$.

The independent solutions for timelike $T=x^2$ are $v^2J_2(xv)$ and $v^2Y_2(xv)$. The first is normalizable. The derivative formula $(v^2J_2(xv))'=xv^2J_1(xv)$ gives
$$
 J_1(x_n)=0,\qquad m_n=x_n/z_0,\qquad
 \phi_n(v)=\sqrt2\,v^2 J_2(x_n v)/J_2(x_n).                      \tag{8}
$$
Here $x_n$ are the ordered positive zeros and the phases are chosen with positive wall value. The norm in $v^{-3}dv$ is one, from the integral of $vJ_2^2$. Simplicity and the sign of the eigenvalues follow by the Sturm equation and its positive derivative form. The inverse at zero has finite trace on this finite radial interval. For example its kernel in the weighted measure is $\min(v,w)^4/4$, with trace $\int_0^1 v\,dv/4=1/8$. This also checks $\sum_n x_n^{-2}=1/8$. The eigenvalues of (8) are masses of ordinary four-dimensional states. A different Hilbert space will arise in the angular-momentum problem.

### 3.2 A direct boundary reading

At $T=-X^2$ the unit solution is
$$
 H(v,-X^2)=\frac{(Xv)^2}{2}\left[K_2(Xv)
                   +\frac{K_1(X)}{I_1(X)}I_2(Xv)\right].           \tag{9}
$$
The derivative vanishes at one. Use the primitives of $t^3 K_2(t)$ and $t^3 I_2(t)$ in (6). The lower term is eight and the upper term is $X^3[-K_3(X)+K_1(X) I_3(X)/I_1(X)]$. The recurrence relations $K_3=K_1+4K_2/X$, $I_3=I_1-4I_2/X$ reduce the latter to $-4X/I_1(X)$. We obtain
$$
 \Theta(-X^2)=\frac8{X^2}\left[1-\frac{X}{2I_1(X)}\right],
 \qquad \Theta(T)=1+\frac{T}{12}+O(T^2).                           \tag{10}
$$
The slope can also be found by solving (7) for the term linear in $T$. Its profile is $v^2/4-v^4/8$. Averaging with (5) gives $1/8-1/24=1/12$. The stress and electric squared radii, in a convention taking six times the timelike derivative, have ratio $4/9$. This is an independent way to determine whether the pion distribution chosen for the scattering calculation survives a change of external source. The large spacelike limit gives $\Theta/F_\pi\to2$ in the two-derivative model.

In the timelike variable (10) continues to $8[x/(2J_1(x))-1]/x^2$. Near $T=x_n^2$ one has $J_1'(x_n)=J_0(x_n)=-J_2(x_n)$. Hence
$$
 \Theta(T)=\frac{8/J_2(x_n)}{x_n^2-T}+\hbox{regular terms}.         \tag{11}
$$
This sign is sensitive to the definition of the residue. We use $1/(m^2-t)$, so an extra $1/z_0^2$ multiplies the displayed coefficient when $t$ is dimensionful. The alternating signs do not require a negative-norm mode. A form factor multiplies two different vertices.

### 3.3 Factorization of the same residue

Coupling (8) directly to the pion gives the dimensionless overlap
$$
 b_n=\int dP_\pi\,\phi_n=
 \frac{2\sqrt2 J_3(x_n)}{x_nJ_2(x_n)}
 =\frac{8\sqrt2}{x_n^2}.
$$
The boundary flux for the mode is $c_n=\lim_{v\downarrow0}v^{-3}\phi_n'(v)=x_n^2/(\sqrt2 J_2(x_n))$. Applying the Green identity to $\phi_n$ and a unit source in (7) gives $(x_n^2-T)\int v^{-3}\phi_n H\,dv=c_n$. At the pole $b_n c_n=8/J_2(x_n)$, proving (11) in the normalizable basis. The boundary source itself has infinite norm. This pole argument takes the finite overlap with one normalizable mode and does not expand the constant in an unweighted, term-by-term boundary series.

To see the normalization of a two-pion exchange, write the physical kinetic term for a single polarization as
$$
 \frac{{\cal C}}{2z_0^2}\int d^4x\int_0^1\frac{dv}{v^3}
 \left[(\partial_\mu h)^2+z_0^{-2}(\partial_v h)^2\right]
$$
in Euclidean signature. Then its canonical mode expansion carries $z_0/\sqrt{\cal C}$ multiplying each $\phi_n$. The squared coupling of the reduced stress vertices is $z_0^2 b_n^2/{\cal C}$, with the universal factors from the definition of the metric variation understood. The boundary measurement has lost ${\cal C}$, whereas a physical hadron scattering residue retains it. One may determine ${\cal C}$ independently from a stress two-point function. In what follows we strip this overall strength and the polarization polynomial. Every relative weight in the reduced kernel remains fixed.

## 4. Continuing the exchanged tensor

### 4.1 The dynamical input

The tensor spectrum does not determine an analytic continuation in spin. We adopt the leading large-radius, even-signature closed-string prescription of [2, §§2 and 5]. At fixed local momentum transfer the flat closed string has trajectory $2+\alpha' t_{\rm local}/2$. On the slice, $R_c^2 t_{\rm local}=T v^2$. The leading continuation replaces this local invariant by the full dimensionless momentum operator acting on a transverse spin-two field, including radial motion. This prescription reduces to the covariant spin-two equation for $j=2$. Effects of varying the spin in the dimensionless operator by $O(1/g)$ are of higher order in the intercept calculation, provided the variation is regular. These assumptions can be checked in a specific string construction. They do not follow from the five-dimensional gauge action.

Put $h(v)=v^2\psi(u)$, with $u=-\log v\ge0$. Equation (7) for a normalizable mode then reads
$$
 (-\partial_u^2+4-T e^{-2u})\psi=0,\qquad
 \psi'(0)=2\psi(0).                                               \tag{12}
$$
From now on a prime on a wave in $u$ denotes the inward derivative toward the ultraviolet. The sign of the wall condition can be fixed without Regge theory. For the constant strain the rescaled solution is $e^{2u}$ and obeys (12) at the wall. The other zero-energy solution at $T=0$, $e^{-2u}$, has the opposite derivative. A free Neumann condition on $\psi$ would fail this strain test.

In the continued equation the coefficient of $\partial_u^2$ is constant. Use the self-adjoint operator on $L^2([0,\infty),du)$
$$
 H_T=-\partial_u^2-T e^{-2u},\qquad
 {\cal H}_T=4+H_T,\qquad
 j=2-\frac{{\cal H}_T}{2g}.
                                                                    \tag{13}
$$
The last expression denotes the map of spectral values. At spin two the radial norm of the physical mode is $\int e^{-2u}|\psi|^2du$, which differs from this norm. In fact (12) is a generalized eigenvalue problem with eigenvalue $T$ and weight $e^{-2u}$. In (13) $T$ is the strength of the potential and the eigenvalue is a function of $j$. Reversing them would yield a discrete set of intercepts even at $T=0$.

Specify a fixed energy unit $s_0$ and define
$$
 Y=\log(s/s_0),\qquad \tau=Y/(2g),\qquad j_c=2-2/g .
$$
For example one may take $s_0=g/z_0^2$. The boost dependence of the reduced exchange is $e^{j_cY}$ times the heat kernel of $H_T$ at time $\tau$. The full even-signature amplitude includes its signature factor, a coupling and impact factors. We use the absorptive diffusion kernel with a real normalization, so the signature pole is not counted twice at $j=2$. A real part obtained by a dispersion relation would also involve subtractions. This distinction matters near a physical timelike particle.

The leading diffusion law takes the spin-two vertices at their spin-two values. For fixed $u,u'$ the local geometric choice of the energy scale would replace $Y$ by $Y-u-u'$ in the Regge correction after factoring out the kinematic powers at $j=2$. Its change of the diffusion time is of order $(u+u')/g$. Factors such as $v^{j-2}$ have a similar expansion in the end vertices. Our convolution has exponentially decreasing external weights and finite moments of $u$ of all orders. We define a definite leading model by using the common $Y$ and the vertices in Section 3. Analytic variations of relative order $1/g$ in these vertices can change finite constants at subleading order. We have no uniform continuation of this approximation to arbitrary spin or to hard transfer.

### 4.2 Fixing the impact factor

The probe coupling to one tensor is $\int dP_\pi\,h$ from (6). Inserting the rescaled field in (12) gives
$$
 I(u)=2e^{-4u},\qquad
 {\cal K}(\tau,T)=\langle I,e^{-\tau H_T}I\rangle .                \tag{14}
$$
The measure in the inner product is $du$. Two powers of $v$ come from the normalized pion kinetic term and two come from the exchanged metric. The integral of $I$ is one half. Renormalizing it to one would change the spin-two residue. A forward charge sum rule holds for $h=1$, for which $\psi=e^{2u}$, giving $\int I e^{2u}du=1$.

For $\operatorname{Re} p$ to the right of any growing exponential in $\tau$ define
$$
 {\cal G}(p,T)=\int_0^\infty e^{-p\tau}{\cal K}(\tau,T)d\tau
               =\langle I,(p+H_T)^{-1}I\rangle .                   \tag{15}
$$
Here $p=2g(j-j_c)$ in a Mellin transform with respect to $Y$, whose measure supplies an additional $2g$. At $j=2$ one needs $p=4$, by continuation if necessary. At $T=x_n^2$ the null vector of $4+H_T$ is $\psi_n=\phi_n/v^2$. The coefficient of $x_n^2-T$ in its unnormalized quadratic form is $\int e^{-2u}\psi_n^2du=1$. The pole of (15) in $T$ therefore has coefficient $\langle I,\psi_n\rangle^2=b_n^2$. Using unit norm in $du$ in the numerator but omitting the variation of the eigenvalue in the denominator would give an extra factor of $\int\psi_n^2du$. The boundary result (11) fixes the corresponding one-pion coupling independently.

This is the sense in which we fix the reduced impact factor. Matching all pole residues alone would not exclude arbitrary $j$ dependence away from two. The hypothesis of leading spin-two continuation is substantive. In particular a zero of a continued vertex at the edge would alter the power of the logarithm calculated below. For (14) the edge overlap can be determined directly.

### 4.3 The large-radius and high-energy limits

There are two expansions. In the first we solve (13) and (14) at fixed real $T$ for any positive $\tau$. In the second one may try to use this result as an approximation to string scattering. In that interpretation the dimensionless spectral variable sampled at the edge must be of order one or smaller, the transfer in wall units satisfies $|T|/g\ll1$, and the nonlocal radial diffusion must be retained for $Y$ of order $g$ or larger. An uncertainty of order $1/g^2$ in $j$ exponentiates over $Y$. Even a correct first intercept correction therefore need not control a formula at $Y\to\infty$ with fixed $g$.

One useful formal hierarchy is $1\ll\tau\ll g$ with $g$ tending to infinity. In it a bounded next correction of order $1/g^2$ gives a small relative exponent. A shift of a threshold location by order $1/g$ is smaller than the threshold width $1/\sqrt\tau$ considered below. The hierarchy also needs a sufficiently large number of colours to suppress rescattering at the chosen energy. For example, a growing single exchange at fixed colour eventually violates unitarity at some impact parameters. In an expansion at small string coupling one may compute its coefficient before taking the large-$Y$ limit. We give no assertion about the ultimate growth of a total cross section at finite colour.

## 5. Forward exchange, its slope and the absence of a free intercept

### 5.1 The forward spectral measure

The wall contributes $+2|\psi(0)|^2$ to the quadratic form of $-\partial_u^2$. For $T\le0$ every potential term is nonnegative. There is no negative eigenvalue. The potential is exponentially decreasing at large $u$, allowing plane waves of arbitrarily small wavenumber there. The bottom of the continuum is zero in $H_T$. Thus the rightmost singularity sampled by a nonvanishing threshold overlap is $j_c$ for all these transfers.

At $T=0$ the delta-normalized real waves and their pion overlaps are
$$
 \begin{aligned}
 \psi_k(u)&=\sqrt{\frac2\pi}\,
       \frac{k\cos(ku)+2\sin(ku)}{\sqrt{k^2+4}},\qquad k>0,\\
 \langle I,\psi_k\rangle&=\sqrt{\frac2\pi}\,
       \frac{12k}{(k^2+16)\sqrt{k^2+4}} .
 \end{aligned}                                                    \tag{16}
$$
The continuum normalization follows from unit amplitude at infinity in half-line sine-transform units. Orthogonality at unequal $k$ uses the common Robin condition. There is no missing surface bound state since a decaying exponential has negative logarithmic derivative. In the convention of an incident wave $e^{-iku}$ the reflection factor is $(k-2i)/(k+2i)$, as in (5.6) of [2]. Its value at zero is minus one. The incoming and reflected constant parts cancel at a fixed point in the interior.

The heat kernel convolution is consequently
$$
 {\cal K}(\tau,0)=\frac{288}{\pi}\int_0^\infty
        \frac{k^2 e^{-\tau k^2}}{(k^2+16)^2(k^2+4)}\,dk.           \tag{17}
$$
It equals $\|I\|^2=1/2$ at zero time. At long time the numerator is quadratic at the origin. Put $k=x/\sqrt\tau$ and use the finite moments of $e^{-x^2}$ to find
$$
 \boxed{{\cal K}(\tau,0)=
  \frac9{128\sqrt\pi\,\tau^{3/2}}
   \left(1-\frac9{16\tau}+O(\tau^{-2})\right).}                    \tag{18}
$$
The inverse product of the three denominator factors divided by its zero value has expansion $1-3k^2/8+O(k^4)$. On a fixed small interval the remainder has a uniform constant, and outside it the positive-time Gaussian supplies the error estimate. The ratio of the fourth and second Gaussian moments gives $3/(2\tau)$. This verifies both the coefficient and the first finite-rapidity correction.

An independent check uses the resolvent at zero transfer. Set $a=\sqrt p$ with positive real part. Its Green kernel is
$$
 G_a(u,v)=\frac{e^{-a|u-v|}+(a-2)(a+2)^{-1}e^{-a(u+v)}}{2a}.
$$
The variable $v$ in this kernel is a second logarithmic position. For a profile $c e^{-b u}$ the direct integral of $e^{-a|u-v|}$ is $c^2/[b(a+b)]$ and the image term without the reflection factor gives $c^2/(a+b)^2$. Thus
$$
 {\cal G}(p,0)=\frac{c^2(a+2+2b)}
 {2b(a+2)(a+b)^2},\qquad c=2,\quad b=4.                          \tag{19}
$$
The constant term at $a=0$ is $5/32$ and the term linear in $a$ is $-9a/64$. The square-root discontinuity gives (18) since the inverse Laplace transform of $\sqrt p$ away from $\tau=0$ is $-1/(2\sqrt\pi\,\tau^{3/2})$. At large $p$ the answer tends to $1/(2p)$. Both endpoint normalizations in this resolvent are checked without summing a tensor tower.

For a general localized impact the coefficient in (18) is the square of the integral against $u+1/2$, divided by $2\sqrt\pi$. This follows by taking $k\downarrow0$ in (16) after division by $k$. A signed preparation which has vanishing first moment against this function would reveal a faster decrease. With identical preparations and a nonzero next odd moment, each overlap starts at $k^3$, giving $\tau^{-7/2}$. The positive kinetic measure rules out that cancellation for the pion.

### 5.2 The small-transfer shape

A flat intercept in the spacelike region need not imply a flat differential cross section. To separate the two effects define $f_T$ to be the zero-energy wave with the wall condition and unit derivative at infinity,
$$
 -f_T''-T e^{-2u}f_T=0,\qquad
 f_T'(0)=2f_T(0),\qquad f_T(u)=u+a(T)+o(1).
$$
It exists for $T$ near zero since the slope of the wall-normalized wave is then nonzero. We will give the normalized scattering construction for arbitrary subthreshold $T$ in Section 6. Near zero, analyticity of the ordinary differential equation and exponential decay of the potential imply, with one $T$ derivative as well,
$$
 {\cal K}(\tau,T)=\frac{\langle I,f_T\rangle^2}{2\sqrt{\pi}\,\tau^{3/2}}
       +O(\tau^{-5/2}).                                           \tag{20}
$$
An expansion first in $T$ at fixed $u$ must keep the normalization at infinity. At zero $f_0=u+1/2$. For $\dot f=\partial_T f_T|_0$ the derivative is determined by
$$
 \dot f''=-e^{-2u}(u+1/2),\qquad \dot f'(\infty)=0,\qquad
 \dot f'(0)=2\dot f(0).
$$
Integration gives
$$
 \dot f'(u)=\tfrac12(u+1)e^{-2u},\qquad
 \dot f(u)=\tfrac58-\left(\tfrac u4+\tfrac38\right)e^{-2u}.
$$
The overlap at zero is $3/8$ and its derivative is $25/144$. For example, the constant term in $\dot f$ contributes $5/16$ and the remaining exponential contributes $-1/72-1/8$. Define the reduced diffraction slope from the square of the exchange with its kinematic and signature factors stripped. We find
$$
 B_{\rm red}(Y)=
 \left.\partial_t\log|e^{j_cY}{\cal K}(\tau,tz_0^2)|^2\right|_{t=0}
 =\frac{50}{27}z_0^2+O(z_0^2/\tau).                              \tag{21}
$$
For this observable the ratio to the squared elastic charge radius is $400/243$ at leading order. A charge radius obtained with a different wall kinetic term would have to be recomputed together with the impact factor.

If a single Regge pole with trajectory $\alpha(t)$ dominated, its contribution to this slope would contain $2\alpha'(0)Y$. The term is absent in (21). A fit over a finite rapidity interval could still give an apparent shrinkage. Indeed the forward effective exponent in (18) is
$$
 \partial_Y\log\big(e^{j_c Y}{\cal K}(\tau,0)\big)
       =j_c-\frac{3}{2Y}+O(g/Y^2).
$$
The derivative of the error follows either from (17) with an additional $k^2$ or from its convergent moment estimates. Finite-energy exponents, the endpoint of a cut and the slope of a physical timelike trajectory are three distinct readings. Only the second is fixed by the constant potential at the ultraviolet end.

## 6. The first state below the continuum

### 6.1 Existence and location

For $T=x^2>0$ the well in (13) is attractive. A negative eigenvalue $-\nu^2$ requires the solution decaying at infinity, proportional to $J_\nu(x e^{-u})$ for $\nu>0$. The wall condition gives
$$
 {\cal B}(\nu,x)=2J_\nu(x)+xJ_\nu'(x)=0,\qquad
 j(T)=j_c+\frac{\nu^2}{2g}.                                       \tag{22}
$$
The derivative on a Bessel function denotes the derivative in its argument. As $\nu$ decreases to zero the decaying solution tends to a bounded one. Set $x_c$ equal to the first positive solution of
$$
 2J_0(x_c)-x_c J_1(x_c)=0,\qquad T_c=x_c^2 .
$$
It lies before the first zero of $J_0$. For instance on the first positive branch of $J_0$ the function $-xJ_0'/J_0$ increases from zero to infinity. Its derivative is $x+(-xJ_0'/J_0)^2/x$. Thus
$$
 h(u)=J_0(x_c e^{-u})
$$
is strictly positive and tends to one at infinity, with derivative vanishing there. It solves the wall condition and has no node. It lies outside $L^2(du)$. This is a threshold resonance of the radial equation. It is not a massless tensor in four dimensions.

For any compact test function in the form domain, integration by parts gives
$$
 \langle\psi,H_T\psi\rangle_{\rm form}
  =\int_0^\infty h^2|(\psi/h)'|^2du
       +(T_c-T)\int_0^\infty e^{-2u}|\psi|^2du.                   \tag{23}
$$
The boundary term at zero is exactly the Robin contribution. By closing the form the identity extends to the energy domain. It proves absence of a negative eigenvalue for $T\le T_c$. For $T>T_c$ cut $h$ off linearly between $U$ and $2U$. The first integral is $O(1/U)$ and the second tends to a strictly negative number. Since the decaying potential does not move the essential spectrum, a discrete eigenvalue exists. The positive ground wave is simple and the initial branch in (22) is the leading one.

The threshold lies at a positive transfer despite the one-dimensional radial problem. On the full line an arbitrarily weak, integrable attraction can create a bound state. Here the energy of the wave at the reflecting end includes the surface term. Changing that term can move the threshold all the way to zero. A treatment of the reflecting boundary as an adjustable additive Regge intercept would miss this change of spectral type.

### 6.2 A determinant with unit tail normalization

For complex $a$ near zero let $d_a(u,T)$ solve
$$
 (H_T+a^2)d_a=0,\qquad d_a\sim e^{-au}
 \quad\hbox{at infinity}.
$$
For positive $T$ it is $\Gamma(1+a)(2/x)^a J_a(x e^{-u})$. Its series
$$
 d_a=e^{-au}\sum_{n=0}^\infty
 \frac{(-T e^{-2u}/4)^n}{n!(1+a)(2+a)\cdots(n+a)}                 \tag{24}
$$
with the empty product one also covers negative $T$. It is analytic for $a$ near zero and $T$ on bounded sets. The determinant for the boundary condition is
$$
 {\cal D}(a,T)=2d_a(0,T)-d_a'(0,T).
$$
Here the prime denotes the $u$ derivative. For the wall solution $r_a$ with $r_a(0)=1,r_a'(0)=2$, the resolvent kernel at energy $-a^2$ is $r_a(u_<)d_a(u_>)/{\cal D}(a,T)$. Indeed the derivative jumps by minus one across the source. Normalizing the decaying wave at infinity fixes both numerator and denominator.

At threshold $d_0=h$ and $r_0=h/h(0)$. Differentiate the equation for $d_a$ first in $a$ and then, separately, in $T$. The first variation at zero solves the homogeneous equation and has asymptotic $-u+o(1)$. Its Wronskian with $h$ tends to $-1$. The independent first variation with respect to $T$ has vanishing tail, and the derivative of its Wronskian with $h$ is $-e^{-2u}h^2$. Evaluating at the wall gives
$$
 \begin{aligned}
 {\cal D}(a,T)&=\frac{a-\beta(T-T_c)}{h(0)}
             +O\big((|a|+|T-T_c|)^2\big),\\
 \beta&=\int_0^\infty e^{-2u} h^2du
       =\tfrac12[J_0(x_c)^2+J_1(x_c)^2]>0 .
 \end{aligned}                                                    \tag{25}
$$
The sign can be checked by increasing the attractive potential. Its zero moves to positive $a$ and the energy becomes more negative. In terms of the trajectory this gives
$$
 j(T)=j_c+\frac{\beta^2}{2g}(T-T_c)^2+
         O\big((T-T_c)^3/g\big),\qquad T\downarrow T_c .
                                                                    \tag{26}
$$
The first derivative vanishes where the pole appears. The continuation of the zero to negative $a$ is on the other sheet of the square root. It cannot be used as a discrete contribution to the physical heat kernel at $T<T_c$.

For $T$ near but distinct from $T_c$ put $\nu(T)$ equal to this analytic root in $a$, allowing both signs. The implicit function theorem factors ${\cal D}=(a-\nu(T))d_*(a,T)$ with $d_*(0,T_c)=1/h(0)$. In the numerator of (15) the two integrations of $r_a d_a$ against $I$ converge in a complex neighbourhood of zero. Equation (24) and the representation by the two independent tail waves bound the solutions by a constant times $(1+u)e^{|\operatorname{Re}a|u}$ there. Near coincidence of the two waves their difference is divided by $a$, giving the extra polynomial. The reduced resolvent has singular part
$$
 \frac{c_*^2}{\sqrt p-\nu(T)},\qquad
 c_*=\int_0^\infty I h\,du
     =2\int_0^1 v^3 J_0(x_c v)\,dv,                               \tag{27}
$$
to leading order in the numerator. In particular $c_*>0$. We now recover the finite-rapidity consequence without assuming that analytic remainder terms can be inverted uniformly at a moving branch point.

## 7. A finite-energy measurement at the threshold

### 7.1 Continuum strength

For $k>0$ the two solutions $d_{\pm ik}$ are complex conjugate. Resolve the real wall wave $r_{ik}$ into this pair. Since $W(r_{ik},d_{ik})=-{\cal D}(ik,T)$ and $W(d_{-ik},d_{ik})=-2ik$, the coefficient of $d_{-ik}$ is ${\cal D}(ik,T)/(2ik)$. The real standing wave has amplitude $|{\cal D}|/k$ at infinity. Therefore its delta-normalized contribution to (14) is
$$
 {\cal K}_{\rm cont}=
 \frac2\pi\int_0^\infty e^{-k^2\tau}
   \frac{k^2\,|\langle I,r_{ik}\rangle|^2}{|{\cal D}(ik,T)|^2}\,dk .
                                                                    \tag{28}
$$
This spectral resolution follows also by taking the difference of the two boundary values of the Green kernel. There is no positive-energy square integrable wave since the two tail amplitudes would both have to vanish. Their Wronskian is nonzero at $k>0$, so a nonzero solution cannot have that property. The explicit kernel is analytic through each positive interval in the two local continuations and has no singular measure there. At zero the resonance produces an integrable density in energy.

For transfer below threshold, $r_0$ has tail $a_0+b_0 u+o(1)$ where $b_0={\cal D}(0,T)$, by the Wronskian with $d_0$. Thus $r_0/b_0=f_T$ in (20). The small-$k$ integrand divided by $e^{-k^2\tau}$ is $(2/\pi)k^2\langle I,f_T\rangle^2+O(k^4)$ locally uniformly away from threshold. The same differentiation is valid near $T=0$. For example, on any compact positive $k$ interval the Wronskian is bounded away from zero uniformly there, and at large $k$ the integral equation with kernel $\sin(k(u-v))/k$ gives bounded wave amplitudes and bounded first variations with integrable potential $e^{-2u}$. Hence the remaining Gaussian tail and its derivative are negligible. This proves the differentiable form of (20).

Take the limit $\tau\to\infty$ while keeping
$$
 y=\beta(T-T_c)\sqrt\tau
$$
in a fixed compact interval. The root expansion gives $\sqrt\tau\,\nu(T)\to y$ along any sequence with limiting $y$. In (28) put $k=b/\sqrt\tau$. On a sufficiently small fixed $k$ interval the integrand after this change and multiplication by $\sqrt\tau$ is bounded by a constant times $e^{-b^2}$. Indeed the exact denominator factor is $(k^2+\nu^2)|d_*(ik,T)|^2$, and the numerator apart from $k^2$ is bounded by the exponential localization of $I$. For $k$ outside that interval the positive spectral measure has total mass bounded by $\|I\|^2$. Pointwise convergence for $b>0$ therefore gives
$$
 \frac{\sqrt\tau\,{\cal K}_{\rm cont}}{c_*^2}
 \ \longrightarrow\
 \frac2\pi\int_0^\infty e^{-b^2}\frac{b^2}{b^2+y^2}\,db
 =\frac1{\sqrt\pi}-|y|e^{y^2}\operatorname{erfc}(|y|).             \tag{29}
$$
To perform the integral insert $\int_0^\infty e^{-r(b^2+y^2)}dr$ for the denominator after writing the fraction as one minus its complement. The answer at zero is the continuous extension. Convergence uniform on compact $y$ intervals follows by applying the same argument to convergent subsequences. The absolute value in (29) is a real effect of normalizing a scattering wave. It will disappear from the total result.

### 7.2 The state that leaves the continuum

In a neighbourhood of $T_c$ there is exactly one bound state on the positive side and none on the other. The simple root in (25) accounts for all roots near zero. No deeper level can be present as $T\to T_c$, since the potential changes in operator norm by at most $|T-T_c|$ and (23) is nonnegative at $T_c$. For $\nu>0$ its wave before normalization is $d_\nu$. From (24),
$$
 \int_0^\infty d_\nu^2 du=\frac1{2\nu}+O(1),
 \qquad
 \langle I,d_\nu\rangle=c_*+O(|T-T_c|+\nu).
$$
The first estimate follows by subtracting $e^{-2\nu u}$ and bounding the remainder by a constant times $e^{-2u}$. The normalized weight therefore vanishes linearly in $\nu$, while the energy approaches the cut quadratically. Its contribution to the scaled kernel is $2y e^{y^2}$ for $y>0$ and zero otherwise. Counting the discrete energy with a residue held fixed at its value for the first physical tensor would miss this effect entirely.

Adding the two measurements gives the registered law
$$
 \boxed{\lim\frac{\sqrt\tau\,{\cal K}(\tau,T)}{c_*^2}
      ={\cal S}(y)=\frac{1}{\sqrt\pi}+y e^{y^2}
               \operatorname{erfc}(-y).}                         \tag{30}
$$
This derivation uses the wave normalization and the tail of the shallow bound state separately. The prediction from (27) can be checked by the Laplace transform
$$
 \int_0^\infty e^{-p\tau}\!
 \left[\frac1{\sqrt{\pi\tau}}+
       \nu e^{\nu^2\tau}\operatorname{erfc}(-\nu\sqrt\tau)\right]d\tau
 =\frac1{\sqrt p-\nu}.
$$
For real $p>\nu^2$ it follows by integrating the derivative of the complementary error function. Together they fix the sign of the pole term. With the opposite sign the two half limits would have different derivatives at zero.

For $y$ large and negative the integral (29) gives ${\cal S}(y)\sim 1/(2\sqrt\pi\,y^2)$. At the point of separation ${\cal S}(0)=1/\sqrt\pi$. For large positive $y$ the discrete term dominates with ${\cal S}(y)\sim2y e^{y^2}$. These are matching limits of the scaling function. A uniform relative error at fixed nonzero $T-T_c$ does not follow by inserting $y$ of order $\sqrt{\tau}$ in (30). There one should use (28) or the full root of (22).

A ratio formed at finite energy cancels the undetermined residue in its large-rapidity limit. Choose transfer values $T_\pm=T_c\pm y/(\beta\sqrt\tau)$ with fixed $y>0$, evaluate the two reduced amplitudes and subtract. Since $\operatorname{erfc}(y)+\operatorname{erfc}(-y)=2$,
$$
 \frac{{\cal K}(\tau,T_+)-{\cal K}(\tau,T_-)}
      {{\cal K}(\tau,T_c)}
       \ \longrightarrow\ 2\sqrt\pi\,y e^{y^2}.                   \tag{31}
$$
The continuum is even at this order, so the difference counts the weight of the state which has left it. The comparison uses the same rapidity on the three contours in transfer. Timelike $t>0$ is outside physical elastic scattering at high $s$. This is a prediction for the continued kernel, accessible in a spectral solution or by a controlled reconstruction in the crossed channel. A detector at a small physical scattering angle cannot scan through $T_c$ by changing that angle. Equation (31) does not give a numerical error bar at a selected finite rapidity.

One can give the order of the error for the specified operator. For $|y|\le Y_*$ fixed, the smooth numerator in (28) divided by $|d_*|^2$ differs from $c_*^2$ by $O_{Y_*}(\tau^{-1/2}+k^2)$ in the small-$k$ interval. The ratio $k^2/(k^2+\nu^2)$ is bounded by one. Replacing $\sqrt\tau\,\nu$ by $y$ in the resulting integral costs $O_{Y_*}(\tau^{-1/2})$ because the last function in (29) is Lipschitz on compact intervals, including at the cusp. The pole estimate has the same accuracy after scaling since $2y_+ e^{y^2}$ is locally Lipschitz, with $y_+=\max(y,0)$. Thus the scaled error in (30), and the ratio error in (31) for large enough $\tau$, are $O_{Y_*}(\tau^{-1/2})$. The constants involve the radial determinant and the normalization of the sources. The estimate does not include errors in the string prescription.

### 7.3 Stability of the result

The derivation reveals the role of the assumptions. A uniformly short-range radial potential with a single simple threshold resonance and a positive overlap gives the same function after recalculating the coefficients. To justify that extension one needs a pair of tail solutions analytic near zero, their Wronskian normalization, a bounded continuation of the impact factors there and an isolated root like (25). A longer ranged radial interaction can alter the order of the singularity. A second channel at threshold can replace the scalar Wronskian by a singular matrix. The explicit Bessel solutions justify all the steps for the selected wall.

A localized perturbation of the wall condition illustrates the sensitivity. Set the logarithmic derivative to $2+\eta$ temporarily. At fixed $T_c$ the determinant changes by $\eta h(0)$. Thus to first order the shift of the root is $-\eta h(0)^2$ and the threshold moves by $\eta h(0)^2/\beta$. A constant $\eta$ would spoil the unit strain at $T=0$ and is excluded in our model. A transfer-dependent surface kinetic term proportional to $T$ would respect that strain and still move the threshold. In particular (30) with an incorrectly chosen centre can have a large error in a very narrow window. The measured pole mass and a boundary form factor help test the choice of wall before attempting the comparison.

## 8. From the edge to a massive particle

### 8.1 A slope at the spin-two point

At $\nu=2$ the equation $2J_2+xJ_2'=0$ is $xJ_1=0$. The first physical tensor belongs to the branch descending from (23). Indeed $J_2$ is positive up to $x_1$, the first zero of $J_1$, by the ordering of the first zeros or by $(x^2J_2)'=x^2J_1$. Hence its radial wave has no node. Differentiating the simple bound state energy gives
$$
 \frac{dj}{dt}=\frac{z_0^2}{2g}
    \frac{\int_0^\infty e^{-2u}|\psi|^2du}
         {\int_0^\infty |\psi|^2du}.
                                                                    \tag{32}
$$
This slope is strictly between zero and $1/(4\pi\sigma)$. The numerator is the physical norm at spin two. The denominator grows without bound in the unit-tail normalization as the state approaches $T_c$. The derivative from (32) agrees with (26) since the numerator then tends to $\beta$.

At the first spin-two point take the unnormalized wave $J_2(x_1e^{-u})$. Its numerator is $J_2(x_1)^2/2$. For the denominator use
$$
 \frac{d}{dx}\big[J_0(x)^2+2J_1(x)^2+J_2(x)^2\big]
       =-\frac{4J_2(x)^2}{x}.
$$
The expression in brackets goes from one to $2J_2(x_1)^2$. Thus
$$
 \left.\frac{dj}{dt}\right|_{m_1^2}
  =\frac1{4\pi\sigma}\,
       \frac{2J_2(x_1)^2}{1-2J_2(x_1)^2}.                        \tag{33}
$$
This is a way of measuring the effect of radial motion on the trajectory slope with no fit of the intercept. The familiar ratio one half of the open slope in a flat background would correspond to support entirely at $v=1$. The physical mode here extends away from it. Its slope also differs from the rate of shrinkage of the spacelike diffraction cone in (21).

The function $-\inf\operatorname{spec}H_T$ is convex, being a supremum of affine functions of $T$ over normalized states. It is zero below threshold and strictly increasing above it. Away from the edge the curvature is positive for the simple ground state. The second derivative involves twice the positive reduced inverse of $H_T-E_0$ on the complement of the ground wave, applied to the orthogonal part of $e^{-2u}\psi$. That part cannot vanish since multiplication by $e^{-2u}$ has no normalizable eigenfunction. Thus even a linear extrapolation using the exact *local* slope of the first tensor misses the behaviour at the edge.

### 8.2 A joint test of the units

The dimensionless data from this one geometry satisfy
$$
 \frac{m_1^2}{\sigma}=\frac{2\pi x_1^2}{g}
                 =\pi x_1^2(2-j_c),\qquad
 \frac{t_c}{m_1^2}=\frac{x_c^2}{x_1^2},\qquad
 m_1^2\left.\frac{d\Theta}{dt}\right|_0=\frac{x_1^2}{12}.         \tag{34}
$$
The first equality uses the classical area and leading spin operator. The last two also require the chosen boundary conditions. Only the last uses the pion profile. These tests are overdetermined as soon as the wall has been calibrated by $F_\pi$. In particular $f_\pi$ alone cannot be used to predict $m_1$ without the flavour normalization ${\cal N}$.

A coarse analytic bracket suffices for comparison with the ledger. The alternating expansions
$$
 J_0(x)=\sum_{n\ge0}\frac{(-x^2/4)^n}{(n!)^2},
 \qquad \frac{2J_1(x)}{x}=\sum_{n\ge0}
       \frac{(-x^2/4)^n}{n!(n+1)!}
$$
give $1<x_c<2$ and $3.8<x_1<3.9$. For the first bracket, $J_0$ is positive up to two by grouping the terms after $1-x^2/4$ in positive pairs, and the threshold expression changes sign between one and two. For the second, truncating the series for $2J_1/x$ after $n=9$ gives a positive value above $1/200$ at $19/5$. Truncating after $n=8$ gives a negative value below $-1/100$ at $39/10$. The omitted tails alternate with decreasing magnitude. To exclude an earlier pair of zeros, $\sqrt{x}J_1(x)$ obeys a normal-form equation with coefficient $1-3/(4x^2)<1$. Its first positive zero and the distance between successive zeros are each at least $\pi$ by comparison with the sine, or by integrating the Dirichlet energy identity on the interval between zeros. The behaviour $x^{3/2}$ at the origin justifies this use of the first interval.

The soft fits of [10] motivate the exponent target. P05 asks for a forward intercept between $1.06$ and $1.10$ and a positive trajectory slope. P08 asks, among other things, for a tensor mass between $4.8$ and $5.0$ in tension units. The first interval for the exponent would require $2-j_c\ge0.90$. By (34) the squared mass in tension units would exceed $0.90\pi(3.8)^2>40$, whereas P08 would require at most 25. Conversely the tensor range requires $2-j_c\le25/[\pi(3.8)^2]<0.56$. Even the formal continuation of the leading relations cannot fit both. The slope of the spacelike edge is zero. This discriminates a definite choice of kernel and wall. The discrepancy at the phenomenological values does not measure a controlled small correction, since the curvature needed for the observed intercept is outside the expansion.

The D4 number $m_1/M_{\rm KK}$ cannot be substituted for $x_1$ in (34). The D4 radial kinetic term, local string slope and ultraviolet growth of the dilaton change the continuation problem. A numerical similarity between a coupling deduced from a conformal cut and a coupling deduced from the D4 glueball would combine two different spectral problems. We leave the spin continuation of the D4 background open. It is the same-background requirement which permits a comparison as strong as (34) for the slice.

## 9. The large-angle experiment

### 9.1 What scatters locally?

At fixed angle we take $s>0$ large with $t=-a s$, $u_{\rm M}=-b s$, where $a+b=1$ and both are positive. We write $u_{\rm M}$ for the third Mandelstam variable to distinguish it from the logarithmic position. All momenta in the cyclic vertices are incoming. The pion mass is zero. Define
$$
 S=\frac{s z_0^2}{g}=\frac{s}{2\pi\sigma},\qquad
 X=\alpha' s_{\rm local}=S v^2 .                                  \tag{35}
$$
This $X$ is a local energy squared in string units. In Section 3 the argument of a Euclidean Bessel function was denoted by $X$ only in the discussion of (9)–(10).

The local scattering prescription of [1] evaluates a flat amplitude in an orthonormal frame and integrates it with the proper volume and four external legs. We state precisely the extension we will use for a gauge field. At the interaction point keep the tangential four-momenta $k_{\hat\mu}=(z/R_c)k_\mu$ and set the radial momentum of each local plane wave to zero at leading order in the inverse radius. For a radial gauge polarization each local transverse field strength is proportional to $k_{\hat\mu}A_{\hat z}$. A change of gauge on the external pion can instead make $A_z$ vanish and produce a gradient in $A_\mu$. In that gauge one must retain the radial derivative of the gradient to recover the same field strength. Applying the zero radial momentum rule separately to gauge potentials in that gauge would make an entire amplitude vanish.

An invariant formulation at linear order is to specify $F_{\hat\mu\hat z}$ for each external leg by (4) and $F_{\hat\mu\hat\nu}=0$. This gives
$$
 A_{\hat z}^{(b)}\ \hbox{per unit pion field}
   =\epsilon_b\,\frac{2 z^2}{f_\pi R_c z_0^2},\qquad
 F_{\hat\mu\hat z}=i k_{\hat\mu} A_{\hat z}^{(b)},                 \tag{36}
$$
in the representative with purely radial polarization. It is transverse to the local momentum. The extra factor $z/R_c$ in the first equation converts a one-form component to the local frame. Treating $A_z\propto z$ as if it were already a scalar wavefunction would change the counting power. Treating the pion as a bulk scalar dual only to a dimension-three quark bilinear would make a different mistake. Here both the distribution (5) and the factors in (36) follow from one gauge field.

The approximation assumes a locally flat patch larger than a string and smaller than the curvature radius. At $X$ of order one local tangential momenta are of order $1/\sqrt{\alpha'}$ while radial derivatives of a fixed power of $z$ in the local frame have scale $1/R_c$. Their ratio is $O(g^{-1/2})$. Large boundary energy need not force large proper energy at the contributing position. The region with $X$ extremely small requires additional care, since there the exchange of a massless open string can probe a large proper distance. We will give a measure estimate within the prescription and state the extra uniformity needed to apply it to a full amplitude.

### 9.2 A definite colour ordering

For a fixed trace order write $s_1,s_2$ for the two adjacent invariants and $s_3=-s_1-s_2$. We use the tree open-superstring four-vector factor [7]
$$
 {\cal V}(x_1,x_2)=
 \frac{\Gamma(1-x_1)\Gamma(1-x_2)}{\Gamma(1-x_1-x_2)},\qquad
 x_i=\alpha' (s_i)_{\rm local}.
                                                                    \tag{37}
$$
It multiplies the massless gauge partial amplitude. To fix conventions we remove the cyclic flavour trace, the common phase of the scattering operator and any overall constant in the definition of a colour-ordered partial. We normalize the remaining local gauge factor by
$$
 Y_{12}=\frac{s_1^2+s_2^2+s_3^2}{s_1s_2}.                         \tag{38}
$$
This choice can be checked before invoking the string form factor. For four equal internal polarizations the commutator potential of a single scalar vanishes. The two ordered gauge exchanges have numerators proportional to $(k_1-k_2)\cdot(k_3-k_4)$ and its cyclic rotation. With signs defined by the common cyclic order the sum is $(s_3-s_2)/s_1+(s_3-s_1)/s_2=-Y_{12}$. We choose the overall sign so the spacelike pair has positive $Y_{12}$. This assignment preserves the relative signs on crossing. The result also follows from the flat four-vector kinematic factor by choosing the same polarization perpendicular to every momentum. As all the invariants have the same redshift, $Y_{12}$ is independent of the interaction point.

The restriction to one polarization does not assert a new massless adjoint scalar in five dimensions. It specifies external polarizations of the local gauge amplitude. Globally, the radial wave in (4) is the mode which transports one boundary frame into the other. The signs in (36) cancel for four legs on a common arm. We include a local disk on either arm with the same gauge normalization. Possible interactions concentrated exactly at the join and processes extending between arms are outside the local prescription. Their suppression would require a microscopic embedding.

With these conventions the dimensionless reduced partial is
$$
 \begin{aligned}
 {\cal A}_{12}
 &=\frac{2}{g_5^2}\int_0^{z_0}\!\!dz
    \left(\frac{R_c}{z}\right)^5
    \left(\frac{2z^2}{f_\pi R_c z_0^2}\right)^4
                  Y_{12}\,{\cal V}(x_1,x_2)\\
 &=\frac{Y_{12}}{{\cal N} S^2}\int_0^S X\,{\cal V}(x_1,x_2)dX .
 \end{aligned}                                                    \tag{39}
$$
In the last line $x_i=Xs_i/s$. The first factor two counts the two arms. Indeed the coefficient of $\int z^3 dz$ before including $Y_{12}{\cal V}$ is $32{\cal N}/(f_\pi^4 z_0^8)$. Using $z^3 dz=z_0^4 X\,dX/(2S^2)$ and (4) gives the displayed $1/{\cal N}$. A different trace convention multiplies all partials by the same conversion. The coefficient is not determined by the tensor constant ${\cal C}$. Both kinetic constants have been specified at the beginning, and only the flavour constant occurs in (39).

The power of the energy will follow if the upper limit can be removed with a finite, nonzero result. Flat-space softness is sufficient for the integral in one ordering. In the crossed orders the poles on the integration path carry part of the answer and need a prescription before speaking of convergence.

### 9.3 A positive coefficient with two spacelike channels

Choose adjacent channels $t,u_{\rm M}$. Then
$$
 V_a(X)={\cal V}(-aX,-bX)=
     (1+X)\int_0^1 e^{-X d_a(w)}dw,\qquad
 d_a(w)=-a\log w-b\log(1-w).                                      \tag{40}
$$
This is the beta integral with both arguments positive. The minimum of $d_a$ is at $w=a$, with value $H(a)=-a\log a-b\log b>0$. All integrands are positive. Changing the order of the integrals proves
$$
 \begin{aligned}
 J(a)&=\int_0^\infty X V_a(X)dX
      =\int_0^1\left[\frac1{d_a(w)^2}+\frac2{d_a(w)^3}\right]dw,\\
 {\cal A}_{tu_{\rm M}}&\sim
    \frac{1+a^2+b^2}{ab}\,\frac{J(a)}{{\cal N}S^2}.
 \end{aligned}                                                    \tag{41}
$$
The error in $J$ at finite $S$ is bounded above by
$$
 e^{-H S}
 \left[\frac{S^2+S}{H}+\frac{2S+1}{H^2}+\frac{2}{H^3}\right],
 \qquad H=H(a).
$$
Hence convergence is uniform on every closed angular interval inside $(0,1)$. No steepest-descent estimate at a large value of the local string energy has been used. In particular replacing (37) by a large-energy exponential at all $X$ would generally keep the power and change the coefficient.

The coefficient has angular structure even after the elementary exchange factor in (38) has been divided out. It is symmetric in $a,b$. The function $d\mapsto d^{-2}+2d^{-3}$ has strictly positive second derivative on $d>0$, and $d_a$ is affine in $a$ for each $w$. Thus $J$ has a strict minimum at $a=1/2$. This gives a prediction for the reduced shape independent of $\sigma$, $f_\pi$ and a common disk normalization. No lower bound uniform down to $a=0$ on $d_a$ was used. In fact as $a\to0$, a layer of width of order $a|\log a|$ near $w=0$ already gives an increasing contribution. The fixed-angle limit cannot simply be continued to the forward intercept.

A single cyclic trace can be isolated in a flavour tensor with sufficiently many distinct flavours. For example take four matrix units $E_{12},E_{23},E_{34},E_{41}$, with $\operatorname{tr}E_{ij}E_{kl}=\delta_{il}\delta_{jk}$. Their product has nonzero trace in just the displayed cyclic order, up to cyclic shifts. Use complex linear combinations of physical Hermitian generators and divide by their known factors. Assign the external momenta so that this order has the two negative adjacent invariants. This tests a nonzero channel without a cancellation among trace structures. A singlet exchange between two identical pion species would have a different flavour projection. We address that comparison next.

## 10. Timelike orders and a common external channel

### 10.1 Continuing the string integral

For the order $(s,t)$ use $X+i0$ on the path through the poles, keeping the angle fixed. The reflection identity for gamma functions yields
$$
 {\cal V}(X,-aX)=
 V_a(X)\frac{\sin(\pi b X)}{b\sin(\pi X)} .                      \tag{42}
$$
Swapping $a,b$ gives the third order. The ratios are understood by continuity at removable zeros. For example a zero of $\sin(\pi bX)$ can eliminate the pole of a particular intermediate level at a particular angle. The factor $1/b$ is fixed by the small-$X$ limit. Omitting it would spoil the sum of gauge amplitudes in an Abelian channel.

Consider an upper limit $S$ between consecutive levels, always separated by a fixed positive distance from the integers, and take the distributional limit in $X$ before sending $S$ to infinity. The integral has a principal value and a sum of imaginary residues. The denominator near integer $n$ behaves as $\pi(-1)^n(X-n+i0)$. Thus the imaginary part of the angular integral in (39), with the factor $Y_{st}$ still outside, tends to
$$
 {\cal I}(a)=\frac{1}{b}\sum_{n=1}^\infty
        (-1)^{n+1} n V_a(n)\sin(\pi b n).                         \tag{43}
$$
At $X=0$ the two sines have a finite ratio. The exponential estimate from (40) proves absolute convergence of (43). The principal value converges too. Split into cells $[n-1/2,n+1/2]$. Subtract the value of the smooth numerator at $n$ inside each cell. The subtracted constant integrates to zero against the odd translated cosecant. The remainder is bounded by the supremum of the first derivative times an integrable function of the distance from the pole. Equation (40) bounds the derivative of the beta factor by a polynomial times an exponential at fixed angle. For example $d_a e^{-X d_a}\le C e^{-X H/2}$ for $X\ge1$. This gives a summable majorant. Partial edge cells at the high end disappear under the stated separation assumption.

These operations concern the radial average of a tree amplitude, not a physical decay width of a tensor eigenmode. At finite $S$ the upper endpoint passing a pole can cause a logarithmic singularity. An average over a unit interval of $S$ with bounded smooth weight also removes the exceptional endpoints since the integral of the absolute logarithm over a cell is finite. Identifying the smoothed expression with a pointwise finite-colour exclusive cross section would require further information about resonance widths, rescattering and the applicability of the local approximation near a pole.

Here is a precise averaging statement for the model. Let $J_S$ denote the coherently integrated complex coefficient in any of the three orders, with $Y_{12}$ and $1/({\cal N} S^2)$ removed. Denote the infinite prescription by $J_\infty$. Average $S$ over $[N-1/2,N+1/2]$ for an integer $N\to\infty$ with a nonnegative weight of integral one bounded by a constant independent of $N$. Put $h=H(a)/2>0$. For fixed angle the complete omitted cells are bounded in sum by $C(1+N)^m e^{-hN}$ for a fixed integer $m$ by the derivative estimate above. In the cut cell the constant subtraction leaves the primitive of a translated cosecant, proportional to $\log|\tan(\pi(S-N)/2)|$. Its imaginary step is bounded. Thus for almost every $S$ in the cell
$$
 |J_S-J_\infty|\le C'(1+N)^m e^{-hN}
                     (1+|\log|S-N||).
$$
Both the first and second powers of the last factor are integrable uniformly over the cells. The mean square of the error tends to zero, so the average of $|J_S|^2$ tends to $|J_\infty|^2$ by Cauchy–Schwarz. This is stronger than convergence of the averaged amplitude. The same argument applies to fixed sums of the orders and tolerates the uniformly vanishing relative variation of $S^{-2}$ across one cell. It does not justify weights concentrating without bound on an exceptional endpoint.

The order of continuation has physical content. In (42) all invariants scaled with $X$ until the boundary value was taken. Moving $s$ off the real axis at fixed real $t$ gives the same sign of the physical poles on returning to these kinematics, since $t<0$ and the remaining factors are regular there. Taking an absolute square of the *local* simple poles before radial integration gives a divergent integral. Equation (39) adds amplitudes coherently and is squared only after the end prescription.

### 10.2 A residue sum at ninety degrees

At $a=b=1/2$ the ratio in (42) reduces to $1/\cos(\pi X/2)$. Only odd poles contribute. The beta coefficients at these poles are
$$
 V_{1/2}(2k+1)=\frac{\pi(2k+1)}{4}
                    \frac{\binom{2k}{k}}{16^k}.
$$
This follows by applying $\Gamma(z+1)=z\Gamma(z)$ to the two half-integer numerator factors. We can do the complete sum before specifying a radial energy cutoff. With $D_x=2x\partial_x+1$,
$$
 D_x^2(1-4x)^{-1/2}
       =(1+8x)(1-4x)^{-5/2}.
$$
Inserting $x=-1/16$ gives the signed sum in (43),
$$
 {\cal I}(1/2)=2\sum_{k\ge0}(-1)^k(2k+1)V_{1/2}(2k+1)
              =\frac{\pi}{4}\left(\frac45\right)^{5/2}.           \tag{44}
$$
The first two terms alone would give a negative answer. In units of the first term their sum is $1-9/8$. The higher poles are needed even for the sign of this particular interference effect.

An independent integration of the same imaginary part starts from (40). Since $(-1)^{n+1}\sin(\pi b n)=\sin(\pi a n)$, the sum is a geometric derivative under the beta integral. For $r=w^a(1-w)^b$,
$$
 {\cal I}(a)=\frac{2}{b}\operatorname{Im}\int_0^1
             \frac{r e^{i\pi a}}{(1-r e^{i\pi a})^3}\,dw .         \tag{45}
$$
The interchange holds because $r\le e^{-H}<1$. At right angles this is $4\int_0^1 r(1-3r^2)/(1+r^2)^3\,dw$ with $r^2=w(1-w)\le1/4$. The integrand has strictly positive sign throughout the interior. This route verifies the noncancellation even without evaluating the binomial sum. In a sufficiently small angular neighbourhood of a right angle the sign persists by continuity. The imaginary sign throughout uses the common choice of phase in (38) and the upper boundary value in (42).

### 10.3 A pion that sees both exchanges

Take four external neutral pions in the same nonsinglet direction $t^a$ with nonzero $\operatorname{tr}[(t^a)^4]$. All three inequivalent partials have equal trace weights in the crossing sum. Divide by the common trace, including the reversal multiplicity. For these commuting generators the zero-order local massless partials sum to zero. Indeed
$$
 Y_{tu_{\rm M}}+Y_{st}+Y_{su_{\rm M}}
  =(1+a^2+b^2)\left(\frac1{ab}-\frac1a-\frac1b\right)=0 .
$$
A calculation which kept only the massless exchanges would predict a vanishing local amplitude. The beta functions in (37) give a term of higher order in the local momenta. At fixed boundary angle the proper momenta are large enough in the contributing layer that it is essential to retain those functions.

At right angles the three coefficients are $6,-3,-3$. The full scalar multiplier of the radial integrand is $6V_{1/2}(X)[1-1/\cos(\pi X/2)]$. Its imaginary coefficient in units ${\cal N}^{-1}S^{-2}$ is
$$
 -6{\cal I}(1/2)=-\frac{3\pi}{2}\left(\frac45\right)^{5/2}.       \tag{46}
$$
It cannot be removed by cancellation against the real, negative-invariant ordering. An overall convention for $i{\cal A}$ or the opposite continuation flips how this sign is quoted. The magnitude and the failure of the cancellation are invariant. The pion in this example also has a nonzero diagonal stress matrix element, and thus couples to the exchanged tensor studied in Sections 3–8.

In the same channel exchanging an even tensor is allowed by symmetry. Its leading vacuum contribution and the leading planar disk contribution have different colour orders. A vanishing two-derivative four-neutral-pion contact is consistent with the leading local string correction in (46). It is also consistent with the four-dimensional soft theorem. Equation (39) involves proper invariants of order one, and has not been used as a low-energy continuation to a chiral scattering length. The integral at a large boundary energy can receive its leading power from an interaction which would be subleading in a low-energy expansion. This is one reason the elastic form factor alone cannot establish hard scattering.

## 11. Where the collision takes place

### 11.1 A quantitative statement about the radial range

In the positive order of Section 9 the local variable $X$ has limiting density $X V_a(X)/J(a)$ for the reduced amplitude. The cumulative weight below $X=\varepsilon$ is at most $\varepsilon^2/(2J(a))$, because the beta ratio is at most one. For example, the latter bound follows by differentiating its logarithm and using the increasing digamma function on the positive real axis. The other end of the distribution has the explicit exponential bound following (41). For any fixed angle both fractions can be made small with cutoffs independent of $S$. Thus the bulk of the integral has
$$
 z=z_0\sqrt{X/S},\qquad \frac{z}{z_0}=O(S^{-1/2}),\qquad
 u=\tfrac12\log S-\tfrac12\log X .                               \tag{47}
$$
In the inverse radial coordinate $r=R_c^2/z$ this region goes to **large** $r$. With $X$ of order one its scale is $R_c\sqrt{\alpha' s}$. The proper interaction scale remains of string size. There is no increasing boundary size of the pion implied by the logarithmic shift in $u$.

More information can be obtained without choosing a saddle. Define for $m>-2$ the moments of $X$ with the above density. Using (40) gives
$$
 \langle X^m\rangle_a=
 \frac{1}{J(a)}\int_0^1\left[
   \frac{\Gamma(m+2)}{d_a^{m+2}}+
   \frac{\Gamma(m+3)}{d_a^{m+3}}\right]dw .                       \tag{48}
$$
Here $d_a=d_a(w)$. The transform and its first two derivatives at $m=0$ exist by the endpoint bounds. Consequently the mean logarithmic position in (47) has coefficient $1/2$ in front of $\log S$, and its variance approaches a constant fixed by the angle. A deformation of the external profile confined to $v_1<v<1$ for any $v_1>0$ has exponentially small effect on the unnormalized positive integral at large energy, provided the normalization and tail at zero are held fixed. The same deformation can change the coefficient of (18) by a finite amount. The two measurements use the same state but need not sample the same part of it.

To estimate a limitation of the local prescription take the region $X<1/g$, in which the tangential momentum can be of curvature size or smaller. Its relative weight in (41) is at most $1/(2g^2 J(a))$. This gives control inside the positive local integral only. It would also control a replacement kernel uniformly bounded there by a fixed multiple of the ordered gauge amplitude. It would fail for a new contribution localized at the boundary with an independently growing coefficient. On a fixed compact interval of positive $X$ the relative size of a radial derivative at a single pion leg is of order $1/\sqrt{gX}$. Away from local poles, a smooth large-radius expansion with an integrable majorant would allow the limits to be taken in this order. A uniform estimate at the crossed-channel poles does not follow from the spacelike estimate. The exact coefficient (44) refers to the prescribed local continuation.

### 11.2 What counts as a constituent power?

For a relativistically normalized invariant amplitude at large energy with fixed massless kinematics the differential cross section, up to identical-state and flavour conventions, is
$$
 \frac{d\sigma_{\rm scatt}}{dt}=\frac{|{\cal A}(s,t)|^2}{16\pi s^2}.
                                                                    \tag{49}
$$
For four external mesons with a quark and antiquark each, the total leading constituent number is $n=8$. Inserting (41) or the nonvanishing right-angle sum (46) gives ${\cal A}=O(s^{-2})$ with a nonzero leading term and $d\sigma_{\rm scatt}/dt$ proportional to $s^{-6}$. The constituent rule [9] gives $2-n$ for the power in the differential cross section. That in the invariant amplitude is $2-n/2$. This answers a specific ambiguity in the early ledger. The literal amplitude statement of P09 fails in this calculation. Its intended cross-section rule is reproduced in the stated disk model.

For a general set of external tangent-frame factors $z^{\Delta_i}$ and no extra explicit energy dependence in the dimensionless local amplitude at fixed angle, changing variables in the proper volume gives a factor $s^{2-\sum_i\Delta_i/2}$. The coefficient is a Mellin integral of the local amplitude with weight $X^{\sum_i\Delta_i/2-3}$. Its convergence at zero and at infinity, and the absence of a zero in the desired channel, must be checked. For physical polarizations with boundary derivatives it is the net power after extracting the fixed kinematic convention which enters. Section 9 gives a case where this is two on each leg by actual gauge transport. The abstract rule of replacing a dimension by a constituent count is insufficient to fix it.

The other example of [3] is a useful warning. In the D4 geometry the pion kinetic measure close to an optical endpoint varies as its squared optical distance. On the slice it is linear in that distance. Even the elastic powers differ. Transferring (35) and (36) to the D4 example without deriving the local metric and the brane volume there would introduce a second wavefunction assumption. We have kept the same arms through all the calculations of this article.

### 11.3 Crossing and the relation between the two experiments

For the disk term, permuting the trace order permutes the adjacent arguments of one function (37). With all momenta incoming the same radial measure and external factors multiply each permutation. In a complex domain away from pole rays the integral to a finite $S$ can equally be written with real $v$ and complex invariants. The trace sum is permutation covariant there. Taking its boundary values gives (42)–(43) and the corresponding crossed expressions. The radial average changes the analytic structure of the flat amplitude. For instance the integral of a simple local pole over $0<v<1$ generally has a logarithmic branch point when the pole enters at $v=1$. At an integer $n$ the coefficient depends on the on-shell numerator at $X=n$, as in (43). A truly confining planar theory with stable isolated mesons would instead have a sequence of narrow poles. The radial local approximation has discarded the propagation that resolves these levels. It should be compared to sufficiently averaged scattering, with that loss of information borne in mind.

For the closed exchange, the resolution in (28) and the individual real bound waves give factorized contributions for two different external sources $I_1,I_2$. Each squared overlap is replaced by the product of the corresponding overlaps. The pole of the metric is checked independently by (11) and (15). A nonzero normalizable massless tensor with universal long-range coupling would require a pole at $t=0$ in this measurement. In the present slice the strain at zero is a source and the particle spectrum starts at $x_1/z_0$. Regge continuation does not convert the nonnormalizable source into a dynamical graviton.

The two calculations have a common limitation. A full nonplanar open-string amplitude should also account for the tensor in its crossed channel. Here the local open disk and the leading vacuum exchange have been specified at separate orders. The calculation does not derive the entire nonplanar amplitude or its continuation to fixed angle. Conversely the disk power has not been extracted by extrapolating the small-$t$ kernel to $|T|$ of order $g S$. In that region the spin expansion used in (13) would be invalid. A construction interpolating through both regions with crossing and unitarity at each order remains a sharper microscopic target.

## 12. What can be tested without fitting an exchange?

One possible order of measurement is as follows. In the massless theory determine the vector radius and $f_\pi$ at fixed flavour normalization. Determine the connected fundamental tension independently. These fix $z_0,{\cal N},g$ through (2)–(5). Use the momentum sum rule to normalize the pion stress. Measure its derivative, its first tensor pole and the first pole coefficient. Their predicted combinations are (10), (11) and (34). Failure of the spin-two comparison at this stage would concern the low-energy geometry and wall condition before any analytic continuation in $j$.

Keep those inputs fixed. Choose one energy unit for the reduced absorptive kernel and test the logarithmic factor in (18), first at zero and then at several small spacelike transfers. A constant normalization of the exchange drops out of a ratio of two energies, and (21) supplies a second comparison. If a crossed spectral calculation is available, determine the first transfer with a threshold resonance. The coefficient $\beta$ is then fixed by the normalized zero-energy solution without measuring a shallow pole. The two sides of the comparison (31) provide a stringent test of the continued kernel. An error in the prescribed threshold location can mimic a growing signal as $\tau$ increases.

For the fixed-angle comparison use a trace projection with a resolved ordering or a specified sum such as the equal neutral channel. The symmetry and strict minimum of $J(a)$ apply only to the indicated reduced ordering. The signed coefficient (46) requires retaining the absorptive contributions. Neither numerical trajectory fits nor the observation that the exclusive cross section decreases rapidly would establish these angular statements. The ratio of two fixed-angle coefficients can first be tested independently of the absolute disk coupling.

There is also a comparison of slopes with no string parameter. Define $r_V^2=-6\,dF_\pi/dQ^2|_0$ and $r_T^2=-6\,d\Theta/dQ^2|_0$. In the stated regime
$$
 \frac{r_T^2}{r_V^2}=\frac49,\qquad
 \frac{B_{\rm red}(\infty)}{r_T^2}=\frac{100}{27},\qquad
 \lim_{Q\to\infty}\frac{\Theta(-Q^2 z_0^2)}{F_\pi(Q)}=2 .          \tag{50}
$$
Here the notation $B_{\rm red}(\infty)$ means the long diffusion-time limit of the leading kernel, with the qualifications of Section 4.3. The second relation tests the continuation of the impact even when the stress coupling at zero is fixed. The third uses the two-derivative source propagation and should first be tested in a range where appropriate corrections to both form factors are small.

## 13. Conclusions

For a fixed pion, wall and tension one can calculate a normalizable tensor, the beginning of a trajectory and a hard angular integral. The leading forward singularity of the model is the end of a continuum with a definite suppression by powers of rapidity. The trajectory which contains the first massive tensor joins this cut with zero first derivative at a positive transfer. The appearance of the pole has a measurable consequence for the continued kernel. With increasing rapidity the transfer interval that resolves its emergence shrinks as the inverse square root of that rapidity. A one-sided treatment keeping only the pole or only the continuum misses part of the leading answer on the positive side of this interval. The comparison is a limit at continued timelike transfer. It applies to the stipulated operator, with the hierarchy $1\ll\tau\ll g$ and suppression of multiple exchanges needed for a leading string interpretation. No finite-energy accuracy is assigned to the physical continuation.

The fixed-angle calculation has a nonzero coefficient in a channel which also couples to the tensor. It requires the tangent-frame radial gauge polarization and, in that channel, the crossed string poles. The nonzero absorptive result is established near a right angle with the separated-endpoint or bounded averaging prescription of Section 10. Four such pions give the constituent power in the differential cross section in this regime. This supplies a derivation of the intended power in P09 for a specified model while correcting its wording. The P50 normalization, threshold and integral tests are reached within the two leading prescriptions. They use no observed Pomeron intercept as an input.

P05 and the tensor part of P08 are not jointly reproduced by the slice. The leading geometry predicts the dimensionless relation (34) and the absence of a moving forward pole. The full empirical questions and the scalar and pseudoscalar glueballs stay open. A different radial potential, running at small $z$, or a wall with its own kinetic response would have to pass the same stress comparison before it was used to explain a different shape at high energy. Establishing these inputs for the smooth D4 cap, or obtaining both scattering limits from a single microscopic world sheet, would improve on the present construction.

## Appendix. What the memory contributed

**Available and rederived.** The radial folding of a flat amplitude and the distinction between spin and dimension come from [1]. The operator, reflection condition, continuum edge and Bessel trajectories are in [2]. The flavour action and the use of its normalized pion are in [3,6]. We have used the open-string four-vector factor [7,8] with a specified choice of external polarizations. These ingredients have independent historical sources.

**Used to select the questions.** The effective soft exponent, slope and tensor interval entered only as targets after the parameters were related. The comparison with a rotating closed string motivated following the trajectory to $j=2$. No remembered timelike mass fixed the threshold. In particular there has been no assumption that the conformal formula for the intercept continues unchanged into the D4 background.

**Claims to scrutinize separately.** The normalization of the edge contribution for this pion, its forward diffraction slope, the calculation of the scaled difference through the threshold, and the signed right-angle sum are the quantitative comparisons for which we used the derivations above. Square-root threshold singularities and the complementary error function are familiar in one-dimensional scattering and diffusion. The content of the threshold test lies in its wall condition, the coefficient measured from the zero-energy wave, and the overlap with a fixed particle.

**Editorial comparison beyond the cutoff.** Later studies construct pion scattering with warped gauge polarizations and analyze the branch cuts of local radial integration. These establish direct precedents in the actual literature for parts of the hard calculation. They cannot supply a historical priority claim for the counterfactual line. See the [source record](SOURCES.md) for the comparison with the open-string pole tower and with phenomenological Reggeization. The small-angle calculation here uses the reflected diffusion operator of the March 2006 preprint. The matching of the two limits to an exact theory remains open.

## References available in December 2006

1. J. Polchinski and M. J. Strassler, [Hard scattering and gauge/string duality](https://arxiv.org/abs/hep-th/0109174), September 2001.
2. R. C. Brower, J. Polchinski, M. J. Strassler and C.-I. Tan, [The Pomeron and gauge/string duality](https://arxiv.org/pdf/hep-th/0603115v1), 14 March 2006 preprint.
3. QCDS-04/1, [Three measurements of a pion on a joined flavour brane](../2004-pion-transmission/paper.md), December 2004, in particular §9.
4. QCDS-99/S1, [What does the string at the tip carry?](../1999-string-at-the-tip/paper.md), October 1999, and E. Witten, [hep-th/9803131](https://arxiv.org/abs/hep-th/9803131).
5. F. Bigazzi, A. L. Cotrone, L. Martucci and L. A. Pando Zayas, [Wilson loop, Regge trajectory and hadron masses in a Yang–Mills theory from semiclassical strings](https://arxiv.org/abs/hep-th/0409205), October 2004 revision.
6. J. Hirn and V. Sanz, [Interpolating between low and high energy QCD via a 5D Yang–Mills model](https://arxiv.org/abs/hep-ph/0507049), January 2006 revision.
7. R. Medina, F. T. Brandt and F. R. Machado, [The open superstring 5-point amplitude revisited](https://arxiv.org/abs/hep-th/0208121), §3.2, 2002.
8. S. Stieberger and T. R. Taylor, [Multi-gluon scattering in open superstring theory](https://arxiv.org/abs/hep-th/0609175), October 2006 revision.
9. S. J. Brodsky and G. R. Farrar, [Scaling laws at large transverse momentum](https://doi.org/10.1103/PhysRevLett.31.1153), 1973.
10. A. Donnachie and P. V. Landshoff, [Total cross sections](https://arxiv.org/abs/hep-ph/9209205), 1992.
