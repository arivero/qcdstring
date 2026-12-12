# Where the angular lines go on a string of higher charge

**QCDS-01/S1 · December 2001 · Supplement to QCDS-00/1 in the counterfactual QCD string series**

## Abstract

One unit of electric flux in the wrapped fivebrane construction can be pictured as a point moving on a three-sphere. At a finite fraction $k/N$ of the baryon charge the probe is instead a D3-brane wrapped on a two-sphere. We ask how the spectroscopic signal distinguishes these pictures. In the leading bosonic brane action the angular stiffness is $T_k b^2$, with $T_k$ the tension and $b^2=N\alpha'$. Two thirds of the inertia of a moving sphere comes from the gauge field. The amplitudes of the first two slow lines of a specified longitudinal metric strain acquire factors $\cos(\pi k/N)$ and $[4\cos^2(\pi k/N)-1]/3$. At half charge the vector line vanishes and a breathing mode responds at mass $\sqrt2/b$. At one third charge the quadrupole line vanishes and the response has two mass groups, at $\sqrt2/b$ and $\sqrt6/b$, with a ratio of three in their frequency-space residues. We derive these transitions at fixed integrated flux, prove a minimum over embedded surfaces on the tip and test local stability into the collapsing directions. A numerical variation of the same brane determinant checks the sums of residues in the axisymmetric sector through $j=4$. The amplitudes refer to an imposed local probe on the brane. The propagation of a boundary source, fermionic quantization and continuation to pure Yang–Mills remain open.

## 1. A question left by the tension

A long string with its ends in the fundamental representation need not show how several units of colour are stored. Consider heavy sources of centre charge $k$ and $N-k$ in a theory without dynamical fundamental matter. If the stable tension is below the cost of separate elementary strings, the flux binds. From this fact alone it is difficult to decide between a bound bundle of thin strands, a different elementary object, and an extended surface held open by the charge itself. Even the dependence of tension on charge has an ambiguity. The same trigonometric formula has arisen in the weakly perturbed supersymmetric gauge theory and in a geometrical construction with a membrane. [Douglas and Shenker](https://arxiv.org/abs/hep-th/9503163) and [Hanany, Strassler and Zaffaroni](https://arxiv.org/abs/hep-th/9707244) give two instances. In this series [QCDS-96/1](../1996-center-flux-response/paper.md) varied the superpotential, and [QCDS-98/1](../1998-colour-across-dualities/paper.md) allowed the membrane endpoints to adjust. The conditions behind a tension ratio matter.

A third calculation is now available. In a geometry with $N$ units of three-form flux through a three-sphere, strings can expand into a brane wrapping a two-sphere. The calculation of [Herzog and Klebanov, November 2001](https://arxiv.org/pdf/hep-th/0111078v2#page=5) gives the sine formula in the regular wrapped fivebrane solution of [Maldacena and Núñez](https://arxiv.org/abs/hep-th/0008001), and a nearby curve on the deformed conifold. The mechanism of flux stabilization and its local fluctuation spectrum on the group manifold were worked out by [Bachas, Douglas and Schweigert](https://arxiv.org/abs/hep-th/0003037). These results fix much of the mechanics. They leave room for a different measurement. On a given tube, which of the allowed states can an experiment actually excite? How does their strength vary as the integer charge changes?

For a point on the internal sphere there is a natural experiment. Place a long electric string on an ordinary spatial circle of length $L$ and compare its energies with the vacuum in the same box. Apply a strain of the metric along the string, varying over the sphere as a Cartesian coordinate of a unit vector in four dimensions. Repeat with a traceless quadratic function of that vector. A uniform point source has nonzero matrix elements to both angular multiplets. The large internal radius and finite ordinary length permit motion with very small energy splittings. [QCDS-00/1](../2000-twisted-electric-string/paper.md) used spatial rotations to split the vector multiplet and temporal rotations to count charges. Here we retain the ordinary periodic spatial identification for the bosons. We vary the electric flux.

There is an immediate complication. The displacement of the centre of a surface is not the displacement of each of its area elements. Tangential motion is in part a change of coordinates, and a tangential current can transport real charge. A calculation that moves the surface while freezing the gauge field finds the wrong inertia. A calculation that minimizes the energy separately at every point while allowing the total magnetic flux to change even loses the restoring force of the physical breathing mode. The same two distinctions enter the observable. For a strain of nonconstant sign there is a contribution from moving the area measure, including the flux in it, as well as a contribution from moving the point at which the strain is sampled.

We compute the two contributions together. The simplest result is a pair of fractions of the baryon charge at which the very slow lines are invisible in the respective experiments. At such a fraction the brane centre can still rotate. Its excitation can still be counted in a trace with a rotation inserted. What changes is the projection onto the detector. The surviving linear response at a frequency of order the inverse internal radius resolves the deformation of the sphere. The location of this faster signal and its partition between masses will be our main tests.

Several restrictions on this statement are important. We use a single oriented probe in a specified background, at large $N$ with $k/N$ fixed away from the endpoints. We calculate the classical energy and the linearized bosonic response, and quantize their low coordinates in the leading bosonic action. We use a scalar vacuum on the orbit of centres, and specify the corresponding average even for the classical response. Following fermions around the orbit is a further problem for the full brane. Strains below are defined by differentiating a local action with prescribed metric dependence. They need no bulk transmission factor for their definition. To infer a residue for a four-dimensional operator applied at the far end of the throat one would have to calculate just such a factor, including mixing with other sources. Nothing in the sine formula computes it.

## 2. One flux sector in two descriptions

### 2.1 Scales and normalization

Use the four-dimensional coordinates of the wrapped D5 solution. Write the string coupling at the tip as $g_0$, the fundamental Regge parameter as $\alpha'$ and the tension of a pointlike fundamental string at the tip as $\sigma$. In these conventions

$$
 b^2=N\alpha',\qquad \sigma=\frac{g_0}{2\pi\alpha'},\qquad
 K=\sigma b^2=\frac{Ng_0}{2\pi}.
 \tag{1}
$$

The symbol $b$ here is a length. The dimensionless coefficient called $b$ in the comparison between two backgrounds in the November preprint equals unity for the wrapped fivebrane. In the D5 frame the induced ten-dimensional metric restricted to ordinary space-time and the tip is $g_0(dx_{1,3}^2+b^2d\Omega_3^2)$. Take mostly positive signature. In the frame obtained by interchanging fundamental and D-strings the metric on this subspace is

$$
 ds^2=dx_{1,3}^2+b^2(d\psi^2+\sin^2\psi\,d\Omega_2^2).
$$

The inverse coupling of the second frame at the cap is $g_0$. The three-form is now an NS field. Choose its sign and a gauge regular at the north pole so that on this sphere

$$
 B=b^2 h(\psi)\,\Omega,\qquad
 h(\psi)=\psi-\sin\psi\cos\psi,\qquad
 H_3=dB=2b^2\sin^2\psi\,d\psi\wedge\Omega .
 \tag{2}
$$

Here $\Omega$ is the area form of the unit two-sphere and $\int\Omega=4\pi$. The integral of $H_3$ is $4\pi^2 N\alpha'$. In the original description the Ramond–Ramond field has the corresponding normalization. Its coupling to a D3 wrapped over the complete three-sphere gives a Gauss law with $N$ fundamental endpoints, as reviewed in QCDS-00/1. This is the scale of charge against which to measure $k$.

Use a D3 with two worldvolume directions along ordinary time and the string, and two on the internal cycle. The action in the magnetic description, in the absence of other background potentials that contribute on this branch, is

$$
 S=-\mu_3\int d^4\xi\, e^{-\widetilde\Phi}
       \sqrt{-\det(P[G]+{\cal F})},\qquad
 {\cal F}=P[B]+2\pi\alpha' F,\qquad
 \mu_3=\frac1{(2\pi)^3\alpha'^2}.
 \tag{3}
$$

$P$ denotes pullback and $F$ is the abelian field strength on the brane. In the magnetic frame $e^{-\widetilde\Phi}=g_0$ at the tip. On the north patch take

$$
 F_0=-\frac{k}{2}\Omega,\qquad
 \kappa=\frac{\pi k}{N},\qquad
 A=4\pi\mu_3g_0 b^2=\frac{N\sigma}{\pi}.
 \tag{4}
$$

The flux in units of $2\pi$ is $-k$. Reversing the orientation convention reverses the label. Our sign gives the pole with a small expanded sphere near the north pole for small positive $k/N$. In particular the tension at the collapsed north pole before minimization is $A\kappa=k\sigma$. Both the flux normalization and the conversion to ordinary tension units can be checked in this limit.

One must distinguish the integer on a patch from the integral of ${\cal F}$. The latter varies with shape. In a gauge regular at the south pole $h$ is replaced by $h-\pi$, and the flux label by $k-N$. Their difference is unchanged. This computation implements the charge convention modulo $N$ and the equality of the energies at conjugate charges. It does not permit a continuous displacement of $k$ in finding a normal mode. All variations below preserve the integer, in a patch followed continuously with the surface.

### 2.2 The electric check

There is no region where both $g_0$ and its inverse are small. We use the magnetic action as a convenient expression for the classical D3 equations under electric-magnetic duality. In the original description the brane carries electric displacement. To see the normalization without assuming quantum weak coupling in the magnetic variables, let $e=2\pi\alpha' F_{01}/g_0$ denote the dimensionless electric field in the original coordinates. The electric Lagrangian per unit length on a round, static cycle is, with compatible orientation of the Ramond–Ramond potential,

$$
 \frac{{\cal L}_e}{A}=-\sin^2\psi\sqrt{1-e^2}+e h(\psi).
$$

Indeed the two angular directions supply $g_0 b^2\sin^2\psi$ in the area, the two ordinary directions give $g_0\sqrt{1-e^2}$ and the inverse coupling cancels one factor of $g_0$. The second term comes from $\mu_3\int P[C_2]\wedge 2\pi\alpha' F$. Differentiation with respect to the physical electric field rather than $e$ gives $A/\sigma=N/\pi$ times the derivative of this dimensionless expression. In the sector with $k$ endpoints,

$$
 \kappa-h(\psi)=\frac{e\sin^2\psi}{\sqrt{1-e^2}},\qquad
 \frac{{\cal H}_e}{A}=\sqrt{\sin^4\psi+[h(\psi)-\kappa]^2}.
 \tag{5}
$$

The right side follows by Legendre transformation. It is also the square root in (3) after angular integration. At the stationary latitude found below one has $e=\cos\kappa$. Thus at fixed nonzero fraction away from both ends the electric calculation stays below critical field.

This equivalence extends locally to a varying brane. On a static surface with area element $dS$ in unit-sphere coordinates the electric displacement density, with its potential part subtracted, replaces $\kappa-h$ in (5) with the appropriate two-form per area. On a moving surface, varying the electric displacement in time requires currents. In the magnetic formulation the closedness of $F$ enforces the continuity equation. Appendix A gives an electric derivation for the coupled modes at zero longitudinal momentum, including the effect of differentiating the detector at fixed charge. The conditions of control we use are $g_0\ll1$, $Ng_0\gg1$ in the original frame and a cycle large in string units there. We neglect the backreaction of the single brane and restrict energies and gradients to those described by the leading action. There is no assumption of a second, independent weak coupling after duality.

## 3. Shape of the minimum

### 3.1 Latitude

Set $D=h(\psi)-\kappa$ and $V=(\sin^4\psi+D^2)^{1/2}$. The exact identity

$$
 \frac{d V^2}{d\psi}=4\sin^2\psi\,(\psi-\kappa)
$$

shows that the unique minimum in $[0,\pi]$ for $0<k<N$ is at $\psi=\kappa$. The derivative vanishes also at the coordinate poles. Integrating its sign away from each pole excludes both poles as minima. In the following set

$$
 s=\sin\kappa,\qquad c=\cos\kappa,\qquad
 D_0=-sc,\qquad T_k=A s .
 \tag{6}
$$

The classical ratio $T_k/T_{k'}=\sin(\pi k/N)/\sin(\pi k'/N)$ is precisely the fivebrane result of the November preprint. The inequality for splitting follows, for $x,y>0$ with $x+y<\pi$, from

$$
 \sin x+\sin y-\sin(x+y)
     =4\sin(x/2)\sin(y/2)\sin[(x+y)/2]>0.
$$

For charges adding past $N$ one may conjugate both before comparison. At opposite charges the net singlet can disappear. These comparisons concern the tension function on this family. They do not prove that the ansatz minimizes the energy over arbitrary branes.

There is a second limitation, even if the classical function itself is accepted. Its extrapolation to $k=1$ gives $A\sin(\pi/N)$ in place of $\sigma$. The ratio of the two tends to one at large $N$. The difference at relative order $1/N^2$ cannot be trusted from a small wrapped brane. Its squared proper radius in units of $\alpha'$ is $Ng_0\sin^2(\pi k/N)$. For fixed $k$ and small $g_0$ this tends to zero as $N$ grows. Statements comparing the finite fractions in this paper avoid using the first correction at the elementary end as an input. An area constraint at a large internal radius does not by itself control small cycles on that sphere.

### 3.2 A bound over embedded surfaces

The round ansatz can be relaxed substantially within the tip. Suppose the string is straight, the internal embedding is independent of the ordinary longitudinal coordinate, and the internal surface $\Sigma$ is smooth, connected, embedded and oriented. It bounds a domain $U$ on the unit three-sphere. Choose the side whose induced boundary orientation agrees with the brane. In a patch regular on that domain define

$$
 {\cal V}=\mathrm{Vol}(U),\quad {\cal A}=\mathrm{Area}(\Sigma),\quad
 \int_\Sigma{\cal F}/b^2=2{\cal V}-4\pi\kappa .
$$

This formula is also a prescription using a filling and the Stokes theorem if a particular polar potential is singular. Changing the filling by the whole sphere requires changing the integer convention by $N$. We take $0\leq{\cal V}\leq2\pi^2$ and the indicated integer representative, and discuss other representatives below. Write ${\cal F}/b^2=v\,dS$. In the absence of extra electric or longitudinal magnetic charges the static energy is bounded by

$$
 \frac{T[\Sigma,F]}{A}
 =\frac{1}{4\pi}\int_\Sigma \sqrt{1+v^2}\,dS
 \ \geq\ \frac{1}{4\pi}
 \sqrt{{\cal A}^2+(2{\cal V}-4\pi\kappa)^2}.
 \tag{7}
$$

This is the triangle inequality for the integral of $(1,v)$. It is sharp for uniform $v$. The required adjustment of the field strength relative to a chosen connection has integral zero and is an exact two-form on the connected oriented surface, so it is an admissible change. In particular there is no local obstruction from flux quantization to this minimization. A purely magnetic field with additional components having one longitudinal leg increases the determinant for the product embedding. Extra electric displacement in the magnetic description costs positive Hamiltonian energy in the static metric. They can be set to zero in the sector specified here.

Use the spherical isoperimetric inequality, in its usual unit-curvature normalization. Of domains with the same volume a geodesic ball has least boundary area. For completeness, the spherical symmetrization underlying this step may be implemented by reflecting in great two-spheres and moving each unpaired point of a reflected pair toward a chosen pole. The operation preserves volume and does not increase perimeter. On the two half spheres the union and the intersection have total perimeter bounded by the original two perimeters, while the seam contribution is unchanged or reduced. Successive polarizations toward the pole give the radially decreasing rearrangement in the limit, and lower semicontinuity of perimeter gives the bound. We use the classical isoperimetric theorem for this last convergence and its equality statement. No convexity assumption on $\Sigma$ is required.

Choose $\psi$ by $2{\cal V}=4\pi h(\psi)$, using $\int_0^\psi 4\pi\sin^2 u\,du=2\pi h(\psi)$. The inequality is ${\cal A}\geq4\pi\sin^2\psi$. Substitution in (7) gives precisely $T/A\geq V(\psi)$ and hence $T\geq T_k$. Both inequalities are saturated at the ball of polar radius $\kappa$ with the uniform total two-form. The centre of the ball is arbitrary. No change of topology among the smooth embedded competitors in this argument lowers the cost. If the integer representative in (7) is shifted by $mN$, replace $\kappa$ by $\kappa+m\pi$. For $m\geq1$ the minimum then occurs at the south pole and is at least $\kappa$ in units of $A$. For $m\leq-1$ the north pole gives a lower bound at least $\pi-\kappa$. Neither improves $s$.

This argument treats an entire class of finite deformations on the three-sphere. It uses no quadratic expansion. In contrast the test of motion off the tip in Section 5 is local. We do not have a general comparison over self-intersecting multiple coverings, other brane species, or surfaces escaping up the throat. Large and small excursions are separate tests because the two-form flux off the tip can be as important as the change of area.

### 3.3 Which orbit is moving?

Represent the unit three-sphere as $X\cdot X=1$ in $\mathbb R^4$. At fixed centre $n$ and latitude $\kappa$, the brane is the set

$$
 X=c n+s r,\qquad n^2=r^2=1,\quad n\cdot r=0 .
 \tag{8}
$$

The variable $r$ runs over a unit two-sphere in the tangent three-space at $n$. Moving $n$ gives an orbit of oriented spheres under the two rotation groups of the tip. For $c\ne0$ the embedded sphere itself, with $k$ and the orientation convention given, determines $n$. At $c=0$ the geometric equator is unchanged under $n\mapsto-n$. The orientation of the boundary of the chosen hemisphere reverses, however. An oriented D3 and its opposite wrapping can be distinguished by their coupling to a probe four-form on a patch. An orientation reversal is not an ordinary orientation-preserving worldvolume reparametrization. We keep the oriented cover. Even if a further projection identified the two orientations in a particular observable sector, all statements about the vanishing vector average at the equator and the orientation-averaged squared breathing amplitude would still hold. A charge trace for odd rotor states would then have to be reconsidered.

The full geometry admits the rotations of the tip with the accompanying rotation of the collapsing directions described in QCDS-00/1. Thus the degeneracy under moving the centre in (8) is an exact classical degeneracy of this family. Which amount of kinetic energy belongs to a given velocity on the orbit has yet to be calculated.

## 4. The moving surface and its conserved flux

### 4.1 Independent coordinates

Use angular coordinates on the reference two-sphere of (8), and worldsheet coordinates $\tau=x^0/b$, $\zeta=x^1/b$. In this section derivatives are dimensionless. We use $d\nu=\Omega/(4\pi)$ on the sphere and real harmonics with $\int Y_{jm}Y_{j'm'}d\nu=\delta_{jj'}\delta_{mm'}$. In particular $Y_{00}=1$. Indices $i,l$ label the two-sphere and $\alpha,\beta$ label the worldsheet. Let $\gamma_{il}$ be the unit spherical metric. Fluctuations within the three-sphere are described in a normal graph gauge by

$$
 \psi=\kappa+\chi(\tau,\zeta,r),\qquad
 2\pi\alpha' F/b^2=-\kappa\Omega+d a .
$$

Here $a$ is a globally defined perturbation of a connection, with longitudinal as well as angular components. In $da$ the differential is taken on the entire brane. Write $(da)_{\rm sphere}=u\,\Omega$. The constraint $\int u\,d\nu=0$ at each ordinary point follows by exactness. Conversely any such scalar can be represented by an angular potential. We will need the potential, since a variation of $u$ in time induces an electric field on the brane.

First consider the parts of the determinant with no velocities or gradients in $\chi$. Their square root is given by $V$ of Section 3 with $D$ replaced by $D+u$. The derivatives at the solution are

$$
 \begin{aligned}
 V&=s,\qquad V_\chi=0,\qquad V_u=-c,\\
 V_{\chi\chi}&=2s,\qquad V_{\chi u}=2s,\qquad V_{uu}=s .
 \end{aligned}
 \tag{9}
$$

The first second derivative follows by differentiating $4\sin^2\psi(\psi-\kappa)$ and dividing by $2s$. For the mixed derivative use $h'(\kappa)/s=2s$ at a stationary point. For the last derivative use $\sin^4\kappa/s^3=s$. The integrated linear term $-c\int u\,d\nu$ vanishes. We keep its *local* value for the detector in Section 7.

To fix the derivative terms, take an orthonormal angular coframe for $\gamma$ at a point and divide the full induced matrix by $b^2$. The angular background block and inverse are

$$
 M=s^2{\bf1}-sc\,\varepsilon,\qquad
 M^{-1}={\bf1}+\frac{c}{s}\varepsilon,\qquad
 \varepsilon^2=-{\bf1}.
$$

The symmetric inverse is the unit matrix. The $1/s^2$ expected from the induced metric alone is absent. The radial graph contributes the rank-one term $\partial_a\chi\,\partial_b\chi$ to the full matrix, with $a,b$ here running over all four coordinates. The determinant lemma gives half the trace with the symmetric inverse at second order. For the mixed gauge components $f_{\alpha i}=(da)_{\alpha i}$, taking the Schur complement adds $f_{\alpha i}(M^{-1})_{il} f_{\beta l}$ to the longitudinal block. Contracting with the unperturbed inverse $\eta^{\alpha\beta}$ again keeps just the symmetric part. Finally the two-dimensional abelian field $f_{\alpha\beta}$ contributes the Maxwell term with its usual factor of $1/4$. The common prefactor in the action in dimensionless coordinates is $T_k b^2$. These observations recover the group-manifold fluctuation calculation with a further ordinary spatial direction.

### 4.2 Eliminating the gauge redundancy

On a sphere every smooth one-form splits into an exact part and the Hodge dual of an exact part. There is no harmonic one-form. Use a gauge transformation to remove the exact part of the angular potential. For a fixed $j,m$ with $\lambda=j(j+1)>0$ we can then write

$$
 a_i\,d\xi^i=-\frac{v}{\sqrt\lambda} *_2 dY_{jm},\qquad
 u=\sqrt\lambda\, v Y_{jm}.
 \tag{10}
$$

The star is chosen with $d *_2 dY=-\lambda Y\Omega$. The squared norm of the one-form in (10), integrated in $d\nu$, is $v^2$. In $f_{\alpha i}$ its derivative is orthogonal to the gradient of $a_\alpha$. This also solves the angular part of the electric Gauss constraint for the transverse potential. The $a_\alpha$ sector has a Maxwell term in two dimensions and a Proca mass square $\lambda$ for $j>0$. It has no bilinear coupling to the graph mode. For $j=0$ a two-dimensional Maxwell field has no local oscillator. At fixed longitudinal electric flux we take its lowest sector. On a closed string a constant Wilson coordinate may remain. Its conjugate flux is conserved in the source-free abelian action and neither strain changes it. We do not include a superposition of that additional charge in the response.

Denote the coefficient of $\chi$ in the same angular harmonic again by $\chi$. For $w=(\chi,v)^t$ the Lagrangian of this sector in units of $T_k b^2$ per $d\tau\,d\zeta$ is

$$
 \frac12\left[|\partial_\tau w|^2-|\partial_\zeta w|^2-w^t M_j w\right],
 \qquad
 M_j=\begin{pmatrix}
 \lambda+2&2\sqrt\lambda\\
 2\sqrt\lambda&\lambda
 \end{pmatrix}.
 \tag{11}
$$

At $j=0$ there is only one entry, the restoring coefficient 2 for $\chi$. A putative auxiliary $u$ with a constant component would minimize at $u=-2\chi$, giving the spurious negative value $2-4=-2$ in place of 2. At $j>0$ minimizing over $u$ can give a correct *static* Hessian for $\chi$, but it omits the kinetic energy of the compensating flux. Both errors would affect the response.

The two orthonormal polarization vectors and the corresponding dimensionless masses are

$$
 \begin{array}{c|c|c}
 &\sqrt{2j+1}\ e & b^2m^2\\ \hline
 - & (\sqrt j,-\sqrt{j+1})^t & j(j-1)\\
 + & (\sqrt{j+1},\sqrt j)^t & (j+1)(j+2)
 \end{array}
 \tag{12}
$$

as one checks by multiplication with (11). The spacing under a square root in diagonalizing (11) reduces to $2j+1$ because $1+4j(j+1)=(2j+1)^2$. The two frequencies are independent of charge in these units. Each occurs $2j+1$ times before coincidences between different $j$ are combined. This is the spectrum in [Bachas, Douglas and Schweigert, §3](https://arxiv.org/pdf/hep-th/0003037#page=8) in a canonically normalized basis. Our interest is in the projection of a prescribed source onto these two vectors. A list of masses does not determine that projection, especially when the allowed couplings have opposite signs.

For ordinary transverse displacements, measured in units $b$, the quadratic action is that of two scalars with the same derivative normalization and no potential at constant displacement. Their angular momentum $j$ contributes $\lambda$ to $b^2m^2$. At zero angular momentum these fields are the two ordinary translations. Neither enters linearly in a detector homogeneous in the two ordinary transverse coordinates. The other three normal directions require the geometry beyond the round sphere.

## 5. A stability test away from the three-sphere

A calculation only in the homogeneous three-sphere would be questionable if moving the brane away from it released a negative mode. The magnetic metric on the regular solution has no varying coefficient multiplying ordinary space-time. The spatial dependence of the inverse coupling, the fibration of the three-sphere and the mixed three-form all enter the stability problem. We give a lower bound sufficient for the present response. The bound also explains why restricting the strain to the tip is consistent at linear order.

Write $y$ for a Cartesian vector in the collapsing three-space, $\rho=|y|$. In the smooth section of [QCDS-00/1, §2](../2000-twisted-electric-string/paper.md), write $dg\,g^{-1}=i\sigma_a t^a$ for the group coordinate, so $\sum_a(t^a)^2$ is the unit three-sphere metric. Near the tip the dimensionless internal metric and the inverse coupling of the magnetic description have the forms

$$
 \begin{aligned}
 b^{-2} ds_{\rm int}^2
   &=dy\cdot dy+\left|t-\tfrac12{\cal A}\right|^2
        +O(\rho^2|dy|^2),\\
 {\cal A}&=-\tfrac23 y\times dy+O(\rho^3|dy|),\\
 e^{-\widetilde\Phi}/g_0&=1+\tfrac49 |y|^2+O(\rho^4).
 \end{aligned}
 \tag{13}
$$

These follow by expanding $2\rho/\sinh(2\rho)$ in the smooth connection, and $\sinh(2\rho)/(2e^{g(\rho)})$ in the dilaton with $e^{2g(\rho)}=\rho\coth(2\rho)-\rho^2/\sinh^2(2\rho)-1/4$. We count $y$ and its first derivatives both of first order in the fluctuation. On the reference surface the pullback of $t$ obeys $t_i\cdot t_l=s^2\gamma_{il}$.

The mixed part of the three-form can be read from the term containing the curvature of ${\cal A}$ in [the regular solution, Eq. (11)](https://arxiv.org/pdf/hep-th/0008001#page=6). At the origin, for cyclic $a,d,e$, this curvature is $-4\,dy^d\wedge dy^e/3$ in the matched frames. The mixed three-form divided by $b^2$ is therefore, up to orientation, $(2/3)\sum_{\rm cyc}dy^d\wedge dy^e\wedge t^a$. To obtain the variation of the pulled back two-form take the homotopy from $0$ to $y$ along $v y$, $0\leq v\leq1$, at fixed $g$. Integrate the contraction of the three-form with the homotopy velocity. The exact piece in the change of potential can be absorbed in the worldvolume connection, and this prescription leaves the integrated flux of $F$ fixed. The leading change modulo that exact piece is

$$
 \delta(P[B]/b^2)=
   \pm\frac13\sum_a(y\times dy)_a\wedge t^a .
 \tag{14}
$$

In detail, in the orientation with positive fibre flux the mixed term is proportional to $-\sum_a F^a\wedge t^a/2$ in units of $b^2$. Substituting $F^a=-(4/3)dy^d\wedge dy^e$ for each cyclic triple gives $+(2/3)\sum_a dy^d\wedge dy^e\wedge t^a$. At homotopy parameter $v$ contraction with the velocity of the homotopy sends the last wedge product to $v(y^d\,dy^e-y^e\,dy^d)\wedge t^a$. The integral of $v$ is $1/2$. Reversing the orientation of the flux changes both the pure and mixed terms. Terms with no base differential contract to zero and those from the connection in the fibre volume form have $y\times y=0$ on contraction. The sign is fixed relative to the flux convention, but the lower bound below works with either sign. No linear term in $y$ is generated. This statement can also be seen from the reflection $y\mapsto-y$ in the smooth frame, under which both $y\times dy$ and the matched curvature are unchanged.

Use an orthonormal two-frame for $\gamma$. The static quadratic energy of the three normal fields, divided by $T_k$ and integrated in $d\nu$, contains

$$
 \frac12|\nabla y|^2+\frac49 |y|^2
    +\frac13\sum_i V_i\cdot(y\times\nabla_i y),\qquad
 V_i=t_i\pm\frac{c}{s}\varepsilon_{il}t_l .
 \tag{15}
$$

To obtain the metric contribution explicitly, put $C_i=y\times\nabla_i y$. The second-order change of the symmetric angular block in units of $b^2$ is
$$
 \delta G_{il}=\nabla_i y\cdot\nabla_l y+
                 (t_i\cdot C_l+t_l\cdot C_i)/3 .
$$
With $M$ of Section 4 the relative change of the area is $\mathrm{tr}(M^{-1}\delta M)/2$ since there is no first-order normal perturbation. For the symmetric part this gives $|\nabla y|^2/2+\sum_i t_i\cdot C_i/3$. For the antisymmetric part, (14) has component $\delta B_{12}/b^2=\pm(C_1\cdot t_2-C_2\cdot t_1)/3$ in the angular frame. Its contribution is $-(c/s)\delta B_{12}/b^2$ because $\mathrm{tr}(\varepsilon^2)=-2$. Combining the terms and allowing either overall convention in the bound gives (15). The remaining $4|y|^2/9$ comes from the prefactor in (13). The ordinary block gives $\eta^{\alpha\beta}\partial_\alpha y\cdot\partial_\beta y/2$ inside the area, since its background inverse is $\eta^{\alpha\beta}$ and the unperturbed inverse has no ordinary-angular elements. This fixes the unit kinetic normalization used to convert the static bound to a squared mass. The calculation is in the dimensionless coordinates of Section 4.

For each $i$, $|V_i|^2=s^2+c^2=1$. The last term of (15) is bounded in absolute value by $\sqrt2 |y||\nabla y|/3$. Completing the square gives the lower bound

$$
 \frac12\left(|\nabla y|-\frac{\sqrt2}{3}|y|\right)^2
       +\frac13 |y|^2.
 \tag{16}
$$

In particular the normal Hessian in units $1/b^2$ has lower edge at least $2/3$. The mixed flux enters at the same order as the connection. A test based only on the increasing dilaton could have missed an instability. In this case the two transverse vectors in the coefficient are orthogonal, making the bound independent of the latitude. Equations (13)–(16) also exclude any quadratic mixing with $\chi$ or $v$ since the first correction is even in $y$. This is a local statement about the three additional bosonic fields in (3). It gives neither their full spectrum nor an estimate on configurations which leave the neighbourhood of $y=0$.

## 6. The inertia and the first finite-length lines

### 6.1 Displacement of an oriented centre

Under an infinitesimal displacement $dn$ tangent to $S^3$, the condition $n\cdot X=c$ at fixed angular label gives

$$
 0=dn\cdot X+n\cdot dX=s\,dn\cdot r-s\,\chi .
$$

Thus $\chi=dn\cdot r$ after removing a tangential reparametrization. It belongs to $j=1$. Equation (11) has a kernel there, exactly at $u=-2\chi$, or $v=-\sqrt2\,\chi$ in the harmonic coefficients. This gives another derivation of the flux carried by the motion of the centre. The configuration obtained by rotating a stationary brane must solve the zero-frequency equations. At the specified $\chi$ the second row of (11) fixes $u$ uniquely. A pure gauge addition to $a$ cannot change it.

The metric on the orbit follows by inserting this vector into the kinetic energy and using the isotropic measure,

$$
 \int d\nu\,\left(\chi^2+\frac{u^2}{2}\right)
   =3\int d\nu\,(dn\cdot r)^2=|dn|^2 .
 \tag{17}
$$

For a fixed change of centre, only a third of the norm belongs to the scalar displacement. The remaining two thirds come from the coexact gauge field. The unit vector on the right is normalized on the ambient three-sphere. At different points of the orbit the same result holds by rotational invariance. The coefficient of the entire metric is fixed without referring to a spectral measurement. In ordinary coordinates the leading two-derivative theory of these modes is

$$
 S_{\rm rot}=\frac{K_k}{2}\int dx^0\,dx^1
       \big[(\partial_0 n)^2-(\partial_1 n)^2\big],\qquad
 K_k=T_k b^2=\frac{N}{\pi}K s .
 \tag{18}
$$

This is the same relation of stiffness to tension as for a point string on the tip. It results here from a combination of the geometric and gauge contributions. Keeping only the metric displacement would predict gaps three times too large and omit the compensating gauge motion.

### 6.2 Which limit is being quantized?

Take the string to wind once in an ordinary circle of circumference $L$ and take $L/b$ fixed. Use zero ordinary transverse momentum and consider operators averaged along the string. The massless nonuniform waves then have first momentum $2\pi/L$. The massive angular modes start at a scale of order $1/b$. At large $K_k$ the spatially uniform motion of $n$ has inertia $I_k=K_k L$, and for each fixed degree its excitation energy is parametrically below both these scales. The constant abelian Wilson coordinate is in the fixed electric-flux sector specified in Section 4. Assume a scalar fast ground state over the orbit. This is the natural bosonic choice since the nonzero harmonic modes have a unique oscillator ground state and the connected stabilizer has no nontrivial continuous one-dimensional character. An invariant one-form on the orbit would require a fixed vector under this stabilizer. There is none. For the full brane one must check the fermion spectrum and the spin lift. We suggest the antiperiodic spacetime lift around the string, as in the earlier point calculation. We make no determination of the brane fermion determinant.

With these conditions the scalar Hamiltonian for the uniform coordinate, up to a constant, is $-\Delta_{S^3}/(2I_k)$. A homogeneous harmonic polynomial of degree $\ell$ on $\mathbb R^4$ restricts to an eigenfunction of $-\Delta_{S^3}$ with eigenvalue $\ell(\ell+2)$, from the radial decomposition of the Euclidean Laplacian. Subtracting the trace polynomials gives multiplicity $(\ell+1)^2$. Hence

$$
 \Delta_\ell=\frac{\ell(\ell+2)}{2T_k b^2 L},\qquad
 d_\ell=(\ell+1)^2.
 \tag{19}
$$

For example at $L=12 b$, $b\Delta_1=1/(8K_k)$ and $b\Delta_2=1/(3K_k)$. They have the same ratio $8/3$ as the point-string lines. A charge projection in a temporal trace counts these states whether or not a metric probe can excite them. To implement the projection in the scalar problem, insert a rotation in either of the two $SU(2)$ factors acting on $n$. Decomposing functions of a unit quaternion into matrix elements of irreducible representations gives left and right spins $\ell/2$. Integrating the rotated trace against the corresponding character times $\ell+1$ projects the full $(\ell+1)^2$-dimensional space. At long Euclidean times in the scale of the fast modes the lowest coefficient in each projected trace measures (19).

The small splittings are leading results, conditional on corrections to the two-derivative coefficient being relatively small and on the absence of an additional fast degeneracy or altered projection. Even in the bosonic theory the long-distance running of an interacting two-dimensional angular sector can invalidate the free collective-coordinate approximation at very large $L/b$. We take the large stiffness limit at fixed $L/b$ first. There is no assumption of a classically chosen centre in an infinite system, and no use of spontaneous breaking of a continuous symmetry by an infinite quantum string.


## 7. A detector sensitive to the size of the carrier

### 7.1 Local strain and averaged harmonics

Vary the metric along the string by $\delta G_{11}/G_{11}=\epsilon f(X)$, leaving the other brane couplings fixed. One may compensate with $\delta G_{22}/G_{22}=-\epsilon f(X)$ in the unused ordinary direction. We take $f$ smooth on the tip and extend it evenly in the collapsing coordinates. At a static embedding independent of $x^1$ the first variation of the energy is the integral of the angular energy density times $\epsilon f/2$. This follows by extracting the longitudinal metric factor of the magnetic determinant. We define a dimensionless operator by dividing the variation with respect to $\epsilon$ by $T_k L/2$. At zero frequency it coincides with the energy derivative at fixed total charge. For time dependent response we use the corresponding first derivative of the action with the energy sign. Only terms through first order in the brane displacement enter the single-oscillator residue. The velocities and longitudinal gradients in (3) enter at second order about this static magnetic state.

Write the restriction of the profile at a latitude about $n$ as

$$
 f_\psi(r;n)= f(n\cos\psi+r\sin\psi),\qquad
 \overline f(n)=\int d\nu\, f_\kappa(r;n).
$$

For a uniform equilibrium brane the normalized source is $\overline f(n)$. This spatial average over the two-sphere has a simple effect on any degree $\ell$ harmonic. The spherical Laplacian in the polar system about $n$ is $\partial_\psi^2+2\cot\psi\,\partial_\psi+\sin^{-2}\psi\,\Delta_{S^2}$. The last term integrates to zero. The angular average $F(\psi)$ of a harmonic therefore obeys

$$
 F''+2\cot\psi\,F'+\ell(\ell+2)F=0,\qquad
 F(0)=f(n),\quad F'(0)=0.
$$

Solving for $\sin\psi\,F$ gives the normalized result

$$
 \overline f(n)=B_\ell(\kappa)\,f(n),\qquad
 B_\ell(\kappa)=\frac{\sin[(\ell+1)\kappa]}{(\ell+1)\sin\kappa}.
 \tag{20}
$$

This is the classical spherical mean, also the normalized character of spin $\ell/2$. Its detailed zeros are geometric. They do not require a dynamical calculation of (19). Their interpretation as *missing lines in a comparison between a strain and a charge projection* does require the dynamics and a probe with precisely this energy measure.

Fix a unit real four-vector $a$ and a real symmetric four by four matrix $S$ with $\mathrm{tr}\,S=0$ and $\mathrm{tr}\,S^2=1$. The two normalized detector profiles are

$$
 f_1(X)=a\cdot X,\qquad f_2(X)=X^t S X.
$$

Both are harmonic before restriction to the unit sphere. Their squared norms in the normalized measure on the sphere of centres are $1/4$ and $1/12$. The first follows by isotropy, the second from contracting the three pairwise Kronecker tensors in the fourth moment, each with coefficient $1/24$. A constant ground state has zero expectation of each, so the low parts of the connected correlators at Euclidean time $t$ are

$$
 \begin{aligned}
 C_1^{\rm slow}(t)&=\frac{c^2}{4}\exp[-3|t|/(2I_k)],\\
 C_2^{\rm slow}(t)&=\frac{(4c^2-1)^2}{108}\exp[-4|t|/I_k].
 \end{aligned}
 \tag{21}
$$

These expressions include all components of the multiplet reached by one given real profile. They are not summed over different choices of $a$ or $S$. One obtains the same result directly by using $\int r_i r_l\,d\nu=\delta_{il}/3$ in the perpendicular three-space. In particular the averaged tensor is $c^2 n n^t+(s^2/3)({\bf1}-n n^t)$. At $c^2=1/4$ this is exactly ${\bf1}/4$ at every centre. Thus the absence of the slow quadrupole signal holds orientation by orientation. It cannot be attributed to an accidental average over centres of opposite sign.

Equation (21) specifies one feature that the tension alone misses. A set of independent point strings rigidly constrained to have the same internal position, with a binding energy distributed at that position, would have $B_\ell=1$ for every $\ell$. Giving this comparison system the same measured tension and stipulating the same leading inertia would reproduce (19) and still fail (21). Other spatial distributions may reproduce the first two moments. The calculation discriminates between particular charge carriers without supplying unique tomography from two probes.

### 7.2 The part linear in a deformation

Let $\langle\cdot\rangle_x$ denote the spatial average on the ordinary circle. Up to second and higher orders in the displacements, (9) gives the operator

$$
 {\cal O}_f=
 \overline f(n)+
 \left\langle \int d\nu\left[
        \chi\,\partial_\psi f_\kappa-\frac{c}{s}u\, f_\kappa
        \right]\right\rangle_x .
 \tag{22}
$$

We abbreviate $(\partial_\psi f_\psi)|_{\psi=\kappa}$ by $\partial_\psi f_\kappa$. The absence of a density derivative proportional to $\chi$ follows from the stationary latitude. The angular field-strength derivative survives because its integral was constrained, even though its integral against a constant vanishes. Dropping this term in (22) would produce a different set of poles. In particular it would predict a nonzero coupling to the upper $j=1$ mode for a generic dipole.

Expand $f_\psi$ in the unit two-sphere harmonics and write $F_{jm}(\psi;n)$ for the coefficients. Then for $j>0$ the two source components in the canonical basis of (11) are

$$
 d_{jm}=\left(F'_{jm},-\frac{c}{s}\sqrt{\lambda}\, F_{jm}\right)^t .
 \tag{23}
$$

For $j=0$ keep only $F'_{00}$. Project onto (12) and define the dimensionless strength at a given squared mass $\mu=b^2m^2$ by

$$
 R_\mu(f)=\int dn\!
 \sum_{\substack{j,m',\xi\\ b^2 m_{j,\xi}^2=\mu}}
 |e_{j,\xi}^t d_{jm'}|^2 .
 \tag{24}
$$

The symbol $dn$ denotes normalized invariant measure on the entire sphere of centres, $m'$ labels the magnetic substate, and $\xi$ is the branch. For the breathing mode use $e=1$. At zero squared mass the formula gives the squared gradient along the orbit, a useful check on the source. It is not the slow spectral weight at finite length. To avoid counting a coordinate twice we replace that projection by the actual collective-coordinate calculation (21).

For a nonzero eigenvalue the zero-momentum real mode $Q$ along a unit eigenvector has the Euclidean action $I_k\int dt[(\partial_t Q)^2+m^2 Q^2]/2$. The prefactor includes the full length because the source was a spatial average. As long as the slow orientation is held fixed on the fast time scale, subsequent averaging gives

$$
 \begin{aligned}
 \widetilde C_f^{\rm fast}(\omega_E)
  &=\frac{1}{I_k}\sum_{\mu>0}\frac{R_\mu(f)}
                          {\omega_E^2+\mu/b^2},\\
 C_f^{\rm fast}(t)&=\frac{1}{2I_k}
          \sum_{\mu>0}\frac{b R_\mu(f)}{\sqrt\mu}
                           \exp[-\sqrt\mu |t|/b] .
 \end{aligned}
 \tag{25}
$$

Tildes refer to the Fourier integral over the full Euclidean time axis. We specify the simple-pole parts, ignoring local terms in a second variation of the action. Both formulas refer to the linearized bosonic response, with the Haar average of the squared source. In the quantum description of a finite brane the orientation of a fast excited state can evolve and may carry stabilizer spin. A group of lines split by an amount of order $1/I_k$ need not be a single exact energy. Summing over the slow final states uses completeness and recovers (24) at leading order when the splitting is unresolved. A frequency resolution obeying $1/I_k\ll\delta\omega\ll 1/b$ has this property. Equivalently, on Euclidean times of order $b$ the change of orientation tends to zero with $b/I_k$. Corrections to the slow matrix elements from fast fluctuations can also be present. We have specified the leading pole content of each scale, with no assertion that adding (21) and (25) accounts for every term in the correlator at order $b/I_k$.

The use of a local strain matters here. Inferring a correlator from a field applied on the boundary of the ten-dimensional system would require solving the linearized equations of the metric, dilaton and forms at fixed angular representation. One must impose the ultraviolet condition specifying the boundary source, regularity or the appropriate causal condition in the interior, and then pull the solution back to the brane. Even if its leading metric component on the tip were proportional to $f$, a change of the two-form would enter (22) in a distinct way. An ordinary scalar operator in a four-dimensional gauge theory need not implement (23).

## 8. Which massive modes are visible?

### 8.1 A vector measures the breathing of the sphere

At a given centre write $p=a\cdot n$, $w=a-p n$. Then $f_{1,\kappa}=cp+s(w\cdot r)$, with only $j=0$ and $j=1$ components. For the scalar mode the source is $-sp$. For the triplet it is the vector

$$
 c\begin{pmatrix}1\\-\sqrt2\end{pmatrix}(w\cdot r).
$$

It lies exactly along the lower eigenvector. There is no upper $j=1$ massive response. The squared norm $3c^2\int(w\cdot r)^2d\nu=c^2(1-p^2)$ is precisely the squared angular gradient of $c p$ on the sphere of centres. Averaging $p^2=1/4$ in the scalar contribution and using (25) gives

$$
 R_0(f_1)=\tfrac34 c^2,\qquad R_2(f_1)=\tfrac14 s^2 .
 \tag{26}
$$

Every other massive group is absent at this order. A scalar mode of the two-sphere can contribute to a vector experiment on the three-sphere because its coefficient depends on the centre. Averaging its *amplitude* over centres before taking the square would eliminate the very transition being tested.

At half charge the vector probe has zero area average over every equator, so the leading slow line is absent. A small normal breathing motion changes the latitude and thus moves that average. Its source is maximal at the two centres parallel or antiparallel to the detector axis and vanishes on the perpendicular set. In place of a line of order one at energy $3/(2 I_k)$ the leading single-oscillator contribution is

$$
 C_1^{\rm fast}(t)\big|_{k=N/2}
      =\frac{b}{8\sqrt2\,I_k}\exp(-\sqrt2 |t|/b).
 \tag{27}
$$

In particular there is no conservation rule for the sum of *unweighted* slow and fast spectral strengths. The latter is smaller by the large oscillator normalization. A measurement should resolve the frequency or remove the leading slow contribution, rather than expect the entire missing area of a peak to reappear with equal area at larger frequency.

### 8.2 A tensor distinguishes three kinds of motion

Let $P={\bf1}-n n^t$ and decompose $S$ at fixed centre into

$$
 A_n=n^t S n,\qquad W=P S n,\qquad
 U=P S P+\frac{A_n}{3}P .
$$

Here $U$ is traceless on the tangent three-space. It obeys $\mathrm{tr}\, U^2=1-2|W|^2-4 A_n^2/3$. The expansion by angular degree on the brane is

$$
 f_{2,\kappa}=\frac{4c^2-1}{3} A_n
     +2cs\, W\cdot r+s^2 r^t U r .
 \tag{28}
$$

The three terms have $j=0,1,2$ respectively. The normalized tangent averages are

$$
 \int (W\cdot r)^2d\nu=\frac{|W|^2}{3},\qquad
 \int(r^t U r)^2d\nu=\frac{2}{15}\mathrm{tr}\,U^2.
$$

The second identity follows by contracting the isotropic fourth moment of $r$ in three dimensions. Over centres we have

$$
 \int A_n^2dn=\frac1{12},\qquad
 \int |W|^2dn=\frac16,\qquad
 \int \mathrm{tr}\,U^2dn=\frac59 .
 \tag{29}
$$

Indeed $|W|^2=n^t S^2 n-A_n^2$ and $\int n^t S^2 n\,dn=1/4$. The scalar piece of (28) contributes a derivative $-8cs A_n/3$ and hence strength $16s^2c^2/27$ at $\mu=2$.

For $j=1$ the vector in (23), with the angular dependence left explicit, is

$$
 2\begin{pmatrix}c^2-s^2\\-\sqrt2 c^2\end{pmatrix}W\cdot r .
$$

Its projections on the lower and upper vectors are $2(4c^2-1)W\cdot r/\sqrt3$ and $-2\sqrt{2/3}\,s^2 W\cdot r$. The lower mode gives the test of (21), with averaged squared gradient $2(4c^2-1)^2/27$, eight times the slow weight. The upper mode contributes $4s^4/27$ at $\mu=6$. The gauge term in (23) is essential for the cancellation in the first component at $c^2=1/4$.

For $j=2$ the vector is $sc(2,-\sqrt6)^t r^t U r$. It is parallel to $e_{2,-}$ and orthogonal to the upper mode of mass square $12/b^2$. The norm square after the two averages is $10s^2c^2(2/15)(5/9)=20s^2c^2/27$. This shape mode has the same mass as the breathing mode. The degeneracy causes no interference in the summed strength, since the angular wave functions at each centre are orthogonal.

Thus the complete set of nonzero projections at this order for a traceless tensor is

$$
 R_0(f_2)=\frac{2(4c^2-1)^2}{27},\qquad
 R_2(f_2)=\frac43 s^2 c^2,\qquad
 R_6(f_2)=\frac{4}{27}s^4 .
 \tag{30}
$$

The two pieces in $R_2$ contributed in the ratio $4:5$. At either one third or two thirds charge, $R_0=0$ and the remaining coefficients are $1/4$ and $1/12$. This yields

$$
 C_2^{\rm fast}(t)\big|_{c^2=1/4}
   =\frac{b}{2I_k}\left[
    \frac{e^{-\sqrt2|t|/b}}{4\sqrt2}
     +\frac{e^{-\sqrt6|t|/b}}{12\sqrt6}\right].
 \tag{31}
$$

The ratio of the two Euclidean time amplitudes is $3\sqrt3$. Taking a ratio of residues in the variable $\omega_E^2$ instead gives three. At half charge the quadrupole offers a different control. It retains a slow line with weight $1/108$, its $\mu=2$ signal vanishes, and the $\mu=6$ group has coefficient $4/27$. A strain that saw an unsuppressed $\mu=2$ tensor response there while the vector response agreed would test the angular projection more sharply than a measurement of the common mass scale alone.

### 8.3 A sum over all angular channels

The cancellations have a useful general check. Including the lower zero mode, orthogonality of (12) and integration by parts on the brane imply

$$
 \sum_{\mu\geq0} R_\mu(f)
 =\int dn\,d\nu\,\left[(\partial_\psi f_\kappa)^2+
              \frac{c^2}{s^2}|\nabla_{S^2} f_\kappa|^2\right].
 \tag{32}
$$

On the right use a random centre and a random point on its sphere. By invariance the resulting $X$ is uniform on the three-sphere. At fixed $X$ the polar tangent $\partial_\psi X$ is a uniform unit vector in the tangent three-space. Thus one third of the mean squared intrinsic gradient is in the polar direction and two thirds in the transverse pair, with the latter acquiring a factor $s^2$ when measured on the unit two-sphere. For a degree $\ell$ harmonic,

$$
 \sum_{\mu\geq0} R_\mu(f)
   =\frac{1+2c^2}{3}\ell(\ell+2)\int f(X)^2dX,\qquad
 R_0(f)=\ell(\ell+2) B_\ell^2\int f(X)^2dX .
 \tag{33}
$$

The second identity follows from (17) and differentiation along the orbit. For the vector the first identity gives $(1+2c^2)/4$ and for the tensor $2(1+2c^2)/9$, in agreement with (26) and (30). The first identity counts gradients, not equal-time probabilities. In the linear problem it is the coefficient controlling the leading inverse-frequency-square term of the response, provided the zero mode is treated as an infinitesimal tangent over the fast time scale. It should not be extrapolated to arbitrary frequency in string theory.

There is also a selection rule for the highest allowed two-sphere harmonic. A degree $\ell$ homogeneous harmonic restricted to the latitude has no component above $j=\ell$, and its $j=\ell$ term comes entirely from the part with $\ell$ factors of $s r$. Hence $F'_{\ell m}=\ell(c/s)F_{\ell m}$. In (23) the upper projection is proportional to $[\ell\sqrt{\ell+1}-\sqrt\ell\sqrt{\ell(\ell+1)}]F_{\ell m}$ and vanishes. This explains both the missing dipole upper triplet and the missing tensor upper quintet. It identifies an entire sequence of absences in the leading detector. For high degrees the physical wavelengths eventually probe the string scale. The statement concerns each fixed degree in the large-radius limit.

## 9. Testing a surface with conserved flux

### 9.1 A determinant with independent shape and gauge velocities

The cancellation at one third charge calls for a test in which the perturbations of the gauge field are determined by the equations of motion. In particular there is little value in diagonalizing just the two by two matrix (11) a second time. We constructed the induced metric and the two-form for finite perturbed surfaces in a coordinate chart, calculated the determinant point by point, then differentiated the integrated action numerically. The field representing charge transport is an independent angular vector potential. We did not impose the orbit norm or the relation $u=-2\chi$ when varying it.

Use the component $z$ of $r$ along a fixed polar axis, with azimuth $\phi$ chosen so that $\Omega=dz\wedge d\phi$. Let $d=1-z^2$. For polar profiles $\psi(z,\tau)$ and perturbations $a_\phi(z,\tau)$, with no ordinary spatial gradients, the nontrivial dimensionless block of the full determinant in the coordinates $\tau,z,\phi$ is

$$
 \begin{pmatrix}
 -1+\dot\psi^2 & \dot\psi\,\psi_z & \dot a_\phi\\
 \dot\psi\,\psi_z & \sin^2\psi/d+\psi_z^2 & h(\psi)-\kappa+\partial_z a_\phi\\
 -\dot a_\phi & -h(\psi)+\kappa-\partial_z a_\phi & d\sin^2\psi
 \end{pmatrix}.
 \tag{34}
$$

The fourth diagonal entry is unity and there are no other entries. This restriction suffices for the test. For a dipole choose the polar axis along the tangent projection of the detector vector $a$ at each centre. For a quadrupole take $S=(2/\sqrt3)(aa^t-{\bf1}/4)$. Its normalization is the one in Section 7, and its restriction is again axially symmetric about the same axis. At the two exceptional centres the projection of $a$ vanishes and the choice of axis is immaterial. The orientation average of a squared transition summed over a mass group is invariant and quadratic in the detector. It must be proportional to the squared norm on each irreducible space of harmonics. Thus one such tensor tests the orientation-averaged coefficient for every unit tensor. This argument would not justify extracting all transition amplitudes at an individually fixed centre from the one axis.

Expand $\psi-\kappa$ in $Y_j=\sqrt{2j+1}\,P_j(z)$ through $j=4$. For $a_\phi$ use $-dY'_j/\sqrt{j(j+1)}$ for $j=1,\ldots,4$, where the prime is the ordinary derivative and $d$ here is the function $1-z^2$. This basis vanishes at both poles, so that the curvature perturbation has zero integral at finite displacement. Its derivative is $\sqrt{j(j+1)}Y_j$. Choose zero temporal potential. The axisymmetric azimuthal velocity has zero divergence at the background, as required for the kinetic Hessian. We use (34) to obtain the quadratic problem, without assuming that this truncated ansatz solves every nonlinear constraint at finite amplitude.

Normalize the integrated square root of the negative determinant by its value on the equilibrium surface. Its Hessian in the nine coordinates gives the potential matrix $V_{\rm num}$. The Hessian of its negative in the nine velocities gives the kinetic matrix $K_{\rm num}$. For each pair of coordinate directions $i,l$ the central difference is the sum of the values at $\pm\delta(e_i+e_l)$ less the sum at $\pm\delta(e_i-e_l)$, divided by $4\delta^2$. The same expression with $i=l$ uses a step of $2\delta$. Solve

$$
 V_{\rm num}P=K_{\rm num}P\,\mathrm{diag}(\mu),\qquad
 P^tK_{\rm num}P={\bf1}.
$$

The additional scalar minimization of the finite determinant tests the predicted equilibrium. We use the analytic latitude as the origin of the Hessian calculation to avoid differentiating at a point with a small residual force from that minimization.

For the detector we weight the finite static determinant by $x$ and $(2/\sqrt3)(x^2-1/4)$ respectively, with

$$
 x=t\cos\psi+\sqrt{1-t^2}\,z\sin\psi,\qquad t=a\cdot n .
$$

Take the central first differences in each of the nine coordinates, project onto the computed columns of $P$, and sum squares before averaging in $t$. The weight for $t$ is $2\sqrt{1-t^2}/\pi$ on $[-1,1]$. We use sixteen nodes of Gaussian quadrature for this weight and thirty-two for the uniform measure $dz/2$ in the principal calculation. The angle dependence on $t$ of the integrated *unperturbed* detector gives the slow strength by squaring and averaging. Its derivative with respect to the brane is used separately for the response at nonzero frequency. The first two entries marked slow in each record are these averages of squares. They differ from the row of squared gradients in the [numerical printout](results/sphere.txt).

### 9.2 Results and sensitivity

The table gives slow strengths $W_1,W_2$ and massive gradient strengths. The matching strengths at complementary charges check charge conjugation with both calculations in the north patch. All numbers are dimensionless.

| $k/N$ | $W_1$ | $W_2$ | $R_2(f_1)$ | $R_2(f_2)$ | $R_6(f_2)$ |
|---:|---:|---:|---:|---:|---:|
| $1/6$ | 0.187500 | 0.037037 | 0.062500 | 0.250000 | 0.009259 |
| $1/4$ | 0.125000 | 0.009259 | 0.125000 | 0.333333 | 0.037037 |
| $1/3$ | 0.062500 | 0 | 0.187500 | 0.250000 | 0.083333 |
| $1/2$ | 0 | 0.009259 | 0.250000 | 0 | 0.148148 |
| $2/3$ | 0.062500 | 0 | 0.187500 | 0.250000 | 0.083333 |
| $4/5$ | 0.163627 | 0.024241 | 0.086373 | 0.301503 | 0.017684 |

At one third charge the light eigenvector with its normal coordinate set to $z$ has $u/\chi=-1.99999998$ in the first harmonic, and kinetic norm square $0.999999998$. The corresponding light eigenvalue is $-2.16\times10^{-8}$ with step $5\times10^{-5}$. Small eigenvalues of either sign occur as the charge changes. The analytic rotational family fixes the exact zero. In the quadrupole response the two measured nonzero coefficients are $0.2500000050$ and $0.0833333310$. For the vector at half charge the only nonzero massive coefficient to the precision shown is $0.2500000026$. These digits indicate the size of the numerical discrepancies. Neither the absolute brane tension nor an experimental transition probability is known to this accuracy.

For the nine retained coordinates the expected mass list, counting the axisymmetric representatives, is $0,2,2,6,6,12,12,20,30$ in squared units. The last two have no second copy because the corresponding higher spherical harmonics have been dropped. At the principal step the largest discrepancy at one third charge is $1.72\times10^{-6}$. The program groups eigenvectors within $0.01$ of each listed group and verifies that the complete computed source norm is accounted for. A small rotation in a numerically degenerate eigenspace can change the individual projections. It leaves the sum within the group unchanged. The table therefore tests the measurable sum at each mass. The partition between the two coincident $j$ values at $\mu=2$ uses the angular analysis of Section 8.

At the same charge with thirty-two angular nodes, the respective maximum errors in squared mass and projected strength change with the differentiation step as follows.

| $\delta$ | Mass error | Strength error |
|---:|---:|---:|
| $10^{-3}$ | $5.22\times10^{-4}$ | $5.90\times10^{-7}$ |
| $2\times10^{-4}$ | $2.10\times10^{-5}$ | $2.39\times10^{-8}$ |
| $5\times10^{-5}$ | $1.72\times10^{-6}$ | $5.02\times10^{-9}$ |
| $10^{-5}$ | $1.32\times10^{-5}$ | $1.29\times10^{-7}$ |

The first reduction is consistent with the quadratic truncation error. Further step reduction eventually amplifies roundoff in the second derivative. With sixteen and sixty-four nodes at the principal step the maximum strength errors are $9.04\times10^{-9}$ and $6.82\times10^{-9}$. The low-degree modes already resolve the required angular dependence. This comparison checks the expansion of the constrained action and the projections within it. It cannot estimate a string correction to that action.

### 9.3 A change of patch on a moving surface

A separate [patch calculation](code/patches.py) keeps the *same* surface at each of five charges. It uses a nonconstant graph with shape and gauge velocities and a smooth angular potential through degree four. In the south patch we compute the potential by integrating $2\sin^2 u$ from $\pi$ to the local latitude at every node. The fixed term of the worldvolume curvature changes to $-\pi(k/N-1)$. The exact part stays fixed. Comparing the positive square roots from the expanded determinant in this patch with (34) in the north patch gives a maximum difference below $2\times10^{-15}$. Leaving out the change of flux label produces maximum differences greater than two in every example. This checks the cancellation in the local gauge-invariant combination even on a surface with moving flux. [Printout](results/patches.txt)

The Hessian calculation tests a more limited statement than the change of patch. It uses the same classical action and strain definition as the derivation. It retains only the axisymmetric shape and coexact potential through $j=4$, at the analytic latitude. The reported mass groups use windows of half-width 0.01 about the predicted dimensionless squared masses. A rounded zero places a numerical limit within this space. The calculation cannot separate the two contributions at $\mu=2$ in the quadrupole, test the three normal fields of Section 5 or prove the cancellation at every degree. That cancellation follows from (23).

## 10. Finding the absent line

The most discriminating experiment uses a sequence of values of $N$ divisible by six. Take $g_0$ small, with $Ng_0$ large and increasing, and use $L/b=12$. Calibrate $b$ from the background and $T_k$ from the slope of the energy of the corresponding wound sector in longer boxes, above the vacuum in the same box. Compare the measured slope to (6) before using it as input to (19). Hold all other worldvolume charges fixed. In the bosonic theory the charge trace should first locate the $\ell=1$ and $\ell=2$ groups even where a particular tensor gives zero. At half charge this statement assumes the oriented orbit of Section 3.3. The trace and the slow part of the correlation function require times of order $I_k$. The heavy peaks instead require times of order $b$ and amplitudes multiplied by $I_k/b$ in time space. A measurement only on the long time scale can confuse a fast transition with a missing coupling.

This test prescribes a local perturbation of the brane action. No normalized boundary operator or on-shell bulk solution transmitting the strain is specified. The fast time amplitudes are of order $b/I_k$. To compare their ratio, resolve the separation $(\sqrt6-\sqrt2)/b$ while summing over any much smaller rotational fine structure within each group. Fermion states, mixing with other sectors and corrections to the local action can change the apparent zeros or redistribute the small fast signal. The experiment is defined here for the leading bosonic theory.

The tensor at $k=N/3$ offers a particularly direct comparison because the centre is unambiguous. A low quadrupole detected in the trace and absent in the prescribed strain, together with the two mass groups in (31), would identify the angular extent of the carrier far more closely than a tension ratio. If the slow line survives with order-one strength for this same strain, the proposed energy distribution on the surface fails. If the slow line is suppressed but the ratio of the two resolved residues changes, the test points instead toward the deformation dynamics or a correction to the detector. Varying the flux fraction checks these alternatives. For a small shift $\delta\kappa$ from $\pi/3$, (21) predicts $W_2=(\delta\kappa)^2/9+O((\delta\kappa)^3)$, while the two massive groups remain at nonzero strength. A fixed number of steps of the charge lattice gives an amplitude of order $1/N$. Corrections to the brane action can then compete with the leading small amplitude. One should first vary the fraction by a fixed small amount while increasing the radius.

The registered prediction P39 is reached for the leading bosonic action, with the direct determinant check of its residues. The additional result of the embedded-surface comparison is a global minimum on the tip in the specified class. The normal bound extends the test locally away from the tip. Extending the sine tension of P10 to pure gauge theory remains open. Even for a fixed smooth background the small wrapped cycle at fixed $k$ lies outside the present large-radius argument. A competing embedding outside the tip, a change of the charge carrier or corrections in a regime where the compact space ceases to be large could change that tension. For the spectroscopic question we would next compute the fermionic ground representation of the brane and propagate a specified boundary source to the moving surface. A gauge theory with a directly measurable internal symmetry of its own would provide a complementary way to calibrate the operator.

## Appendix A. Electric displacement and the moving detector

The magnetic calculation gives a convenient gauge-invariant field strength. A second derivation of the mixed fluctuation uses only the electric variables of Section 2.2. Take zero ordinary longitudinal momentum and keep the potential along the string, scaled so that its perturbation $q(\tau,r)$ gives $e=c+\dot q$ and angular field strengths $\partial_i q$ with the longitudinal leg. The time derivative here is with respect to $\tau$. The omitted gauge components have zero background field strengths with angular legs. Their quadratic couplings to the retained sector vanish. In the electric background the inverse matrix is block diagonal between the ordinary and angular directions, and its symmetric longitudinal part has zero mixed time-space entry. In the Wess–Zumino term use the gauge for $C_2$ with only angular indices. Its pullback onto a polar graph in the three-sphere is $b^2 h(\psi)\Omega$. Thus only the electric component with both ordinary indices couples.

To the required order, set $R=\sin\psi$. The electric density in units of $A$ per normalized solid angle, after the common conversion of worldsheet coordinates, is

$$
 -R^2\sqrt{1-e^2-\dot\chi^2+
       \frac{1-e^2}{R^2}|\nabla\chi|^2+
       \frac{1}{R^2}|\nabla q|^2}
       +e h(\psi)+O(3) .
$$

The notation $O(3)$ counts powers of fluctuations, including derivatives. The angular derivative of $q$ acts as an extra positive longitudinal metric term through the Schur complement. It has a different coefficient from the angular derivative of $\chi$. Expanding about the stationary electric field, removing the total derivative $\kappa\dot q$ and dividing once more by $s$ gives the quadratic Lagrangian in units of $T_k$,

$$
 \tfrac12\left(\dot\chi^2-|\nabla\chi|^2+2\chi^2\right)
 +\frac{\dot q^2-|\nabla q|^2}{2s^2}
 +\frac{2}{s}\chi\dot q .
 \tag{35}
$$

For example the mixed derivative of the unscaled density with respect to $e,\psi$ is $2sc(c/s)+2s^2=2$. The coefficient of $\chi^2$ in the Lagrangian is positive before fixing displacement. A uniform static variation at fixed electric field and a variation at fixed total charge give different tests of stability.

Set $Q=q/s$ and write $p=\dot Q+2\chi$ for its canonical momentum. In the unscaled charge convention of (5), the electric displacement is $\kappa+p$ to first order. For a single harmonic the Hamiltonian is

$$
 {\cal H}^{(2)}=\tfrac12 p_\chi^2+
 \tfrac12(\lambda-2)\chi^2+\tfrac12(p-2\chi)^2+
 \tfrac12\lambda Q^2.
 \tag{36}
$$

The integral of $p$ vanishes. At $\lambda=0$ this leaves the positive scalar coefficient 2. For $\lambda>0$ the transformation $v=-p/\sqrt\lambda$, $p_v=\sqrt\lambda\,Q$ is canonical. It turns (36) into (11) in Hamiltonian form, in particular fixing the relative sign of the off-diagonal entries independently of the magnetic Hodge convention.

Finally perturb the longitudinal metric by a factor $1+\epsilon f$. At fixed electric field, the explicit derivative of the electric Lagrangian has the opposite sign to the energy derivative at fixed displacement, since the variations of the extremizing field cancel in the Legendre transform. For the part linear in the oscillations it suffices to set the quadratic gradient and velocity terms other than the electric field to zero before differentiating. The transformed energy density acquires the factor $\sqrt{1+\epsilon f}$ multiplying $[\sin^4\psi+(\kappa+p-h)^2]^{1/2}$. Its linear displacement contribution after normalization is $(c/s)p f$, while the position contributes $\chi\partial_\psi f$. With $p=-\sqrt\lambda\,v$ these are exactly (23). Varying only the sampled latitude while keeping the local electric displacement uniform would discard the term that cancels the upper angular branch.

## Appendix B. Memory and historical record

**Remembered and rederived.** The wrapped-brane tension and its dependence on the charge integer are in the November 2001 work cited below. The coupled flux and latitude spectrum on the group manifold is already in the 2000 analysis of flux stabilization. The character in (20) is elementary harmonic analysis and is related to the finite-level sine functions in the group-manifold boundary states of that analysis. The electric and magnetic calculations here use the leading classical action.

**Remembered as guidance.** The conjecture that a sine formula may remain accurate in theories with many fewer fields motivates the choice of flux sector. We have used no measured gauge-theory tension or observed excitation in obtaining the ratios. The earlier point-string calculation fixes the probes to compare. It supplies no extended-surface residue.

**Results requiring their own checks.** We had no specific remembered values for the partition in (30), the joint absence of the leading quadrupole and the time amplitude ratio in (31), or the uniform local normal bound (16). Equations (7), (17), (23) and (33) exhibit where a surface, transport of charge and a normalized metric insertion each enter the result. The new comparison is conditional on these choices and does not establish historical priority. The [prediction record](https://github.com/arivero/qcdstring/commit/13d34c7) precedes the [determinant calculation](code/sphere.py).

### Sources available in December 2001

- M. R. Douglas and S. H. Shenker, [Dynamics of SU(N) Supersymmetric Gauge Theory](https://arxiv.org/abs/hep-th/9503163), 1995. A tension comparison at weak breaking.
- A. Hanany, M. J. Strassler and A. Zaffaroni, [Confinement and Strings in MQCD](https://arxiv.org/abs/hep-th/9707244), 1997 preprint. The membrane comparison.
- C. Bachas, M. R. Douglas and C. Schweigert, [Flux Stabilization of D-branes](https://arxiv.org/abs/hep-th/0003037), 2000, Sections 3 and 4. The coupled harmonic operator and the relation to boundary states.
- J. Maldacena and C. Núñez, [Towards the large N limit of pure N=1 super Yang Mills](https://arxiv.org/abs/hep-th/0008001), 2000. The regular fivebrane background.
- C. P. Herzog and I. R. Klebanov, [On String Tensions in Supersymmetric SU(M) Gauge Theory](https://arxiv.org/abs/hep-th/0111078v2), version of 9 November 2001, equations (15)–(17) and the wrapped-fivebrane specialization.
