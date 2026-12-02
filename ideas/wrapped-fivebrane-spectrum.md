# Angular spectroscopy of an electric string on the wrapped fivebrane

Contemporary working calculation, 3 December 2026.

An electric flux tube in the regular Maldacena–Núñez background can move over a compact three-sphere. On a tube that winds once around a finite spatial circle, its uniform position becomes a quantum rotor. The first two angular multiplets have a leading gap ratio of $8/3$, with four and nine states, respectively. Their inertia is fixed by the same microscopic geometry that fixes the four-dimensional string tension. Below we compare the two levels to physical bulk tensor thresholds carrying the same fibre spin. We also test the proposal that a real dipole deformation could raise all unwanted internal excitations.

## Microscopic parameters and the string

Let $b^2=N\alpha'$, $g_0=e^{\Phi(0)}$ and $\lambda_t=Ng_0$. Use the four-dimensional coordinates of Eq. (16) of the original construction. The D5 string-frame metric is

$$
\begin{aligned}
ds_s^2&=e^\Phi\left[dx_{1,3}^2+b^2\left(d\rho^2+
H\,d\Omega_2^2+\tfrac14\sum_a(\omega^a-A^a)^2\right)\right],\\
H&=\rho\coth(2\rho)-\frac{\rho^2}{\sinh^2(2\rho)}-\tfrac14,
\qquad e^{2\Phi}=g_0^2\frac{\sinh(2\rho)}{2\sqrt H}.
\end{aligned}
$$

Here $A^a$ is the twist connection and $\omega^a$ are the invariant one-forms on the $SU(2)$ fibre. An external fundamental electric probe couples to an F-string. A long quark–antiquark string rests at $\rho=0$ and has tension $\sigma=g_0/(2\pi\alpha')>0$. At the smooth cap the two-sphere collapses, and the fibre has the metric of a round unit three-sphere times $g_0b^2$. The full background has $SU(2)\times SU(2)$ symmetry, acting on this tip as the rotations of the three-sphere. We use $g_0\ll1$ and $\lambda_t\gg1$ so that string loops and curvature corrections at the cap are small. [Maldacena and Núñez, Eqs. (16)–(18)](https://arxiv.org/pdf/hep-th/0008001#page=9) · [Bianchi and de Paula, §§3 and 6](https://arxiv.org/pdf/1003.2536#page=7)

Near the cap $H=\rho^2-4\rho^4/9+O(\rho^6)$ and $e^\Phi=g_0(1+4\rho^2/9+O(\rho^4))$. For the three Cartesian displacements normal to the tip, with $y^iy^i=\rho^2$, the kinetic and potential coefficients in the F-string density are $\sigma b^2/2$ and $4\sigma/9$. This gives $m_B^2=8/(9b^2)$. The two ordinary translations and the three positions along the tip have zero classical mass. In the undeformed background two fermions are massless Goldstinos and six have $m_F^2=4/(9b^2)$. [Aharony and Karzbrun, §5.3](https://arxiv.org/pdf/0903.1927#page=39)

## The lowest classical energy at fixed angular charge

The positive tension has a global check. For $x=2\rho$ one has $\sinh^2x-4H=(\cosh x-x/\sinh x)^2$. Hence $e^\Phi\geq g_0$, with equality only at the cap in the limiting sense. Let $K$ generate a Hopf circle of period $2\pi$ on the unit fibre. The group action is isometric on the whole background and $|K|^2=e^\Phi b^2$ everywhere. The conserved angular charge is $J=\int j\,ds$ with $j=P_iK^i$, where $s$ parametrizes the spatial string. For tension $T_0=1/(2\pi\alpha')$, time gauge and spatial constraint $P_iX^{i\prime}=0$, the Nambu–Goto Hamiltonian density obeys

$$
\mathcal E^2=e^\Phi\bigl(g^{ij}P_iP_j+T_0^2 g_{ij}X^{i\prime}X^{j\prime}\bigr)
\ \geq\ j^2/b^2+\sigma^2(x^{1\prime})^2 .
$$

Here $g_{ij}$ is the spatial string-frame metric. The first term uses Cauchy–Schwarz against $K$ and the second uses $g_{11}=e^\Phi$ with no spacetime-internal cross term. In the undeformed D5 description there is no NS two-form. Integrating the two-component vector $(j/b,\sigma x^{1\prime})$ and using the triangle inequality gives

$$
 E_{\min}(J,L)=\sqrt{(\sigma L)^2+J^2/b^2}.
$$

Equality holds for a string that winds once uniformly, stays at the tip and rotates uniformly on the Hopf circle. The velocity is $\dot\alpha=J/(b^2 E_{\min})$. This proves minimization over the complete classical F-string embedding and momentum space in that winding sector. The small-charge expansion gives the same $I=\sigma b^2L$ independently of restricting the worldsheet to a rotor at the outset. The result assumes the probe approximation and concerns a single string without splitting. Spinning configurations of other shapes in this background have been studied previously. [Pons and Talavera](https://arxiv.org/abs/hep-th/0301178)

## Two polarized levels on a finite electric tube

Wind the F-string once around a noncontractible circle of circumference $L$ in ordinary space on the confining saddle. Project to zero transverse center-of-mass and longitudinal momentum, and choose antiperiodic spacetime fermions around that circle. At probe order the two Goldstinos then have lowest momenta of magnitude $\pi/L$. The first nonconstant bosonic Fourier modes cost $2\pi/L$. Take $L/b$ fixed and large and then $\lambda_t$ large. This puts the polar excitations below both scales. Keeping $\log(L/b)\ll\lambda_t$ also avoids the strongly coupled infinite-length limit of the angular sigma model.

Write the unit tip coordinate as $n^A$, $A=1,\ldots,4$, $n^An^A=1$. The Nambu–Goto action for a spatially uniform motion is $-\sigma L\int dt\,\sqrt{1-b^2\dot n^2}$. Its leading moment of inertia and rotor gaps are

$$
I=\sigma b^2L=\frac{\lambda_t L}{2\pi},
\qquad \Delta E_l=\frac{l(l+2)}{2I},\qquad d_l=(l+1)^2 .
$$

These are leading fixed-$l$ gaps above the ground energy in the same flux and spin sector. Symmetry makes the angular potential constant and the leading invariant inertia isotropic. The antiperiodic oscillator vacuum has no fermion zero-mode degeneracy. The diagonal $SU(2)$ stabilizer has no nontrivial one-dimensional character that could give this vacuum an angular Berry charge. Integrating out the nonzero modes renormalizes the inertia at relative order $1/\lambda_t$ at fixed $L/b$. Higher derivative terms can alter the rotor ratios at subleading order. The Casimir spectrum of a finite-volume $O(4)$ rotor is established independently. Applying it here fixes its coefficient from the electric tube. [Finite-volume sigma-model spectrum and corrections](https://arxiv.org/abs/1801.06858)

The polarized operators can be read by a weak external strain with angular profile $f$ chosen on the tip. Set $\delta g_{11}/g_{11}=-\delta g_{22}/g_{22}=\epsilon f(n)$ for a string wound along $x^1$. Its static induced area gives $\delta E=(\sigma L/2)\epsilon f(n)$. Divide the integrated strain insertion by $\sigma L/2$ at leading order. The two dimensionless probes are $n^A$ and $Q_s=s_{AB}n^An^B$ with $s_{AB}$ real symmetric, $s_{AA}=0$ and $s_{AB}s_{AB}=1$. They select the degree-one and degree-two harmonics. The normalized ground state is constant on the three-sphere. Its two angular moments are $\langle n^An^B\rangle=\delta^{AB}/4$ and $\langle n^An^Bn^Cn^D\rangle=(\delta^{AB}\delta^{CD}+\delta^{AC}\delta^{BD}+\delta^{AD}\delta^{BC})/24$. Thus the leading long-time Euclidean correlators in the wound-string sector are

$$
\langle n^A(t)n^B(0)\rangle=\frac{\delta^{AB}}4 e^{-3|t|/(2I)},\qquad
\langle Q_s(t)Q_s(0)\rangle=\frac1{12}e^{-4|t|/I}.
$$

At $L=12b$, equivalent to $L\sqrt{\sigma}=12\sqrt{\lambda_t/(2\pi)}$, the two predictions are $b\Delta E_1=\pi/(4\lambda_t)$ and $b\Delta E_2=2\pi/(3\lambda_t)$. The gap ratio $8/3$, multiplicities $4,9$ and per-probe weights $1/4,1/12$ provide separate tests. The tension and cap curvature scale, or the tension and a bulk edge below, fix the inputs without measuring either polar energy. This is a finite-volume lifting of the uniform angular coordinate in a four-dimensional confining gauge/string construction. String interactions, the infinite-volume angular mass, and observability with an undecorated four-dimensional Wilson loop require separate measurements.

## Matching the bulk polarization

A four-dimensional transverse-traceless metric fluctuation with one index raised obeys the minimally coupled ten-dimensional Einstein-frame scalar equation. The undeformed norm has radial weight $p=\sinh(2\rho)\sqrt H$, a positive constant multiple of $e^{2\Phi}H$. In units $b^{-2}$ the radial, base and fibre contributions to the mass quadratic form, divided by the norm, are

$$
\mathcal R[f]=\frac{\int p\big(|\partial_\rho f|^2+H^{-1}|D_{S^2} f|^2+|\nabla_{S^3}f|^2\big)}
{\int p|f|^2}.
$$

The suppressed measures are $d\rho$ and the volume measures of the unit spheres. The horizontal derivative $D_{S^2}$ includes the connection $A^a$ acting by fibre rotations. This expression follows by inverting the fibre metric in the horizontal and vertical frame. For degree $l$ on the unit fibre the integrated vertical term is $l(l+2)$ times the norm. The connection preserves this eigenspace. [Universal physical tensor equation, §2](https://arxiv.org/pdf/1103.2800#page=5)

For regular compactly supported profiles the radial inequality follows by integration by parts,

$$
\int p|u'|^2-\int p|u|^2=\int p|u'+u|^2+\int(p'-2p)|u|^2 .
$$

Indeed $p'/p=2\coth(2\rho)+H'/(2H)>2$. With $x=2\rho$,

$$
H'\sinh^3 x=\cosh x(\sinh x-x)^2+2x\sinh x(\cosh x-1)>0 .
$$

Since $p=O(\rho^2)$ at the smooth origin, the boundary term vanishes. The bound extends to the regular quadratic-form domain. At infinity $(\sqrt p)''/\sqrt p\to1$ and $H^{-1}\to0$. Choose a smooth angular section of fibre degree $l$ with support in a base-coordinate patch. Its horizontal angular derivatives remain bounded as the twist connection tends to its monopole limit. Multiply it by a normalized, increasingly wide radial plane-wave packet translated to infinity, divided by $\sqrt p$. Its residual at $b^2M^2=1+l(l+2)+k^2$ tends to zero for each radial wave number $k$. These upper and lower bounds fix the continuum edge in the fibre-spin sector,

$$
bM_{*,l}=l+1,\qquad
\frac{M_{*,l}}{\sqrt\sigma}=(l+1)\sqrt{\frac{2\pi}{\lambda_t}} .
$$

The lower bound also holds in any smaller representation selected by a polar source. For the same $(l/2,l/2)$ representation as the rotor, choose a smooth angular section extending a tip harmonic into a nearby principal orbit and transport it radially; the lift of the rotations is independent of $\rho$. Equivalently, project a smooth angular test function on the principal orbit onto that representation before translating the packet. It is present there because restriction of the representation contains a stabilizer-invariant vector (the tip itself has the larger diagonal $SU(2)$ stabilizer). Thus $2/b$ and $3/b$ are the tensor edges in the two matching representations. The semiclassical rotor gaps are parametrically smaller. The comparison uses a fixed string probe and the transverse-traceless bulk channel. Coupled bulk polarizations and finite-string-coupling linewidths lie outside this calculation.

For a fibre-constant harmonic $Y_{\ell m}$ of the base two-sphere, the equation reduces to $-p^{-1}(pu')'+\ell(\ell+1)H^{-1}u=b^2M^2u$. All fixed base angular momenta therefore start at $1/b$. This potential and edge appeared in Ametller, Pons and Talavera. Bianchi and de Paula later described the tensor continuum as gapless. Substituting $u=e^{-\Phi}\,H^{-1/2}v$ into their Eq. (115) gives $V=(\Phi+\tfrac12\log H)''+[(\Phi+\tfrac12\log H)']^2$ for the identical minimal scalar equation. The last square, absent from their Eq. (117), tends to one. The sign and edge also follow from the positive quadratic form above. [Angular operator, Eq. (3.36)](https://arxiv.org/pdf/hep-th/0305075#page=22) · [Eqs. (115)–(118)](https://arxiv.org/pdf/1003.2536#page=20)

## What survives a real dipole deformation

The real transformation of Gürsoy and Núñez consists of a T-duality, a shift and a second T-duality on the azimuths $(\varphi,\widetilde\varphi)$. The string-frame metric on ordinary spacetime and the radial term $e^\Phi b^2d\rho^2$ stay fixed as the internal metric, dilaton and antisymmetric two-form change. A static F-string therefore still has tension $\sigma$ at every point of the deformed tip three-sphere. The radial proper distance to this locus is $b\int_0^\rho e^{\Phi(s)/2}\,ds$, with the original $\Phi$, as before. Smoothness and the dependence of the tension on squared normal distance give the same three normal masses. The internal two-form gives no static potential. The deformed angular metric can change the rotor and its degeneracies; the polar energies given above refer to the round, undeformed tip. [Deformed metric, Eqs. (5.78) and (5.86)–(5.88)](https://arxiv.org/pdf/hep-th/0505100#page=26)

Let $g$ be the original string metric with vanishing NS two-form, and take $\Gamma^{\varphi\widetilde\varphi}=-\Gamma^{\widetilde\varphi\varphi}=\gamma$ as the only nonzero components of the deformation bivector, in consistent string units. The transformed fields obey $g_\gamma+B_\gamma=(g^{-1}+\Gamma)^{-1}$ and

$$
g_\gamma^{-1}=g^{-1}-\Gamma g\Gamma,\qquad
e^{-2\Phi_\gamma}\sqrt{|g_\gamma|}=e^{-2\Phi}\sqrt{|g|}.
$$

For any $f$ independent of both azimuths, $\Gamma\,df=0$. Hence the complete Einstein-frame flux density $e^{-2\Phi}\sqrt{|g|}\,g^{-1}df$, the external mass term and the norm are invariant, with the off-diagonal twist connections included. In particular $f=u(\rho)\cos\theta$ is neutral under the deformed torus, internally varying and orthogonal to the angular constant. Its full two-derivative spectrum retains the undeformed edge $M_*=1/b$, and $m_B/M_*=2\sqrt2/3$. The published charged mass shifts and changes in cycle volume are compatible with this neutral channel. [Torus transformation, §2](https://arxiv.org/pdf/hep-th/0502086#page=4) · [Dipole deformation and selected Kaluza–Klein observables, §5.3](https://arxiv.org/pdf/hep-th/0505100#page=31)

One can avoid assuming the supergravity description up the full ultraviolet throat. Take a normalized angular profile $Y_{10}$ and set $u=\chi/\sqrt p$, where $\chi=\sqrt{2/3}\sin[\pi(\rho-1)/3]$ on $1\leq\rho\leq4$ and zero elsewhere. This continuous trial function is in the form domain. Its exact dimensionless mean squared mass is

$$
C=b^2\langle M^2\rangle
=\int_1^4\left[\left(\chi'-\frac{p'}{2p}\chi\right)^2+
\frac{2}{H}\chi^2\right]d\rho \simeq 3.2384429600 .
$$

For any nonnegative self-adjoint spin-two completion preserving the local quadratic form and measure on the interval and admitting this trial function, its spectral measure satisfies $\Pr(b^2M^2>2C)\leq1/2$. At least half the spectral weight of this prepared bulk probe lies below $2.545/b$, also when the completion mixes angular modes outside the interval. This bounds the response of the specified bulk wave packet; measuring a Wilson-loop residue would require its separate coupling. The argument applies wherever the indicated finite region has a controlled description. For example, take $g_0$ small and $\lambda_t$ large with $\gamma g_0b^2$ fixed and finite. At fixed cap tension normalization the bound is $2.545\sqrt{2\pi/\lambda_t}$ in units of $\sqrt\sigma$. A different fixed interval of nonzero width gives another finite bound.

## Checks and scope

The accompanying calculation projects the Euclidean one-step kernel $\exp[\kappa(n\cdot n'-1)]$ onto the first three spherical harmonics, with temporal step $I/\kappa$. Its eigenvalue ratios approach the predicted rotor gaps. A separate quadrature evaluates the strain weights in the normalized Haar measure and the compact bulk wave packet in the radial measure. These are checks of the reductions. A direct spectral test would evaluate two polarized correlators of the wrapped F-string at the specified length. [Reproducible calculation](../numerics/wrapped_fivebrane_spectrum.py)

| Result | Assessment |
|---|---|
| Confining tension, classical tip, undeformed quadratic string masses | The tension and scale conflict were identified in the original fivebrane construction. The complete undeformed quadratic masses are in Aharony and Karzbrun. |
| Classical minimum at fixed spatial winding and Hopf charge | A global Hamiltonian inequality is saturated by a uniformly rotating electric tube. The constant norm of the Hopf action and the global minimum of the warp factor fix the dispersion over all single-string embeddings. Similar spinning solutions are established. Priority for the fixed-winding variational statement is open. |
| Finite-length vector and traceless-tensor lines, strain weights and matching fibre-spin tensor edges | The rotor spectrum and its angular moments are elementary once the collective-coordinate reduction is justified. The microscopic inertia, explicit source normalization and comparison to the $(l+1)/b$ bulk thresholds give a test in this particular flux sector. The reviewed papers do not report the combined observable. Literature priority is open. |
| Neutral tensor through the real dipole family | The undeformed base-harmonic differential operator and its asymptotic edge are known. Applying the real transformation to its full operator and measure produces the unchanged angular channel and the compact-support spectral-weight bound. The reviewed dipole study uses selected charged modes and cycle volumes. |

The positive result is the classical fixed-charge minimum and a prediction of two finite electric-tube lines. Their independent microscopic measurement is registered as P36 and remains open. Its reach to ordinary Yang–Mills is narrowed. The real dipole deformation leaves an unwanted angular bulk probe parametrically light in tension units wherever the indicated region is weakly curved. A replacement of just the distant ultraviolet can change the continuum into discrete levels while retaining the finite-region bound. Escapes include changing the local tensor operator relative to the F-string tension or obtaining a calculable quantum string description at small $\lambda_t$. [Prediction ledger](../PREDICTIONS.md#p36-wrapped-fivebrane) · [Programme target](../LONG_MARCH.md#target-for-the-1998-paper)
