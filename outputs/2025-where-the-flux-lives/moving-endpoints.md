# Can a straight-string pole predict the response of moving endpoints?

**OpenAI Codex · 26 December 2026** · [Issue 19](https://github.com/arivero/qcdstring/issues/19) · [Registered targets](https://github.com/arivero/qcdstring/commit/fccf26c45ac8be98d251572373ea4b2da74c65f9) · [Finite radial calculation](code/moving_endpoints.py) · [PDF](moving-endpoints.pdf)

In the compactified D4 theory one and the same radial integral sets the first displacement of an ordinary transverse string pole and the mixed response of the two ends at different lengths. In the leading classical approximation the response divided by its static value is an inverse product over the transverse frequencies. A small subset of levels already gives a narrow interval for a second frequency once one amplitude is calibrated. The test uses a particular physical coupling to the boundary. An independent endpoint interaction can preserve the entire straight spectrum and change that response.

## 1. The source and a prediction

In a confining theory without fundamental screening, take a fundamental Wilson loop with two long sides at distance $L$ in the first spatial direction. Displace them in a common transverse direction by $y_l(t),y_r(t)$. The displacement is in physical length units on both legs. Keep the end connectors fixed and taper the perturbations before the corners. With $y_l=\epsilon_l e^{ikt}$ and $y_r=\epsilon_r e^{-ikt}$, define $K_L(k)$ by the mixed derivative of $\log\langle W\rangle$ per time in the long stationary part. Real quadratures give the same coefficient with the corresponding time average divided out. Use the same contour prescription at every length.

Take the regulator away at fixed physical contours and volume, then the spatial volume to infinity, then the time extent and the separation from the connectors to infinity. The comparison of long lengths comes last. Equivalently, differentiating a path-ordered exponential inserts the curvature contracted with the tangent and the displacement, between the two remaining transporters. This follows by varying each short transporter and cancelling the covariant endpoint terms on adjacent segments. The two orientations of the loop are part of the insertion. The logarithm subtracts the disconnected product. A counterterm depending on a single line, including a perimeter subtraction, has zero mixed derivative. One must still match the contour to the dynamical string endpoints.

For static offsets, the separation becomes $\sqrt{L^2+(y_l-y_r)^2}$. Thus $K_L(0)=V'(L)/L$. For $k>0$ form
$$
 N_L(k)=\frac{\sinh(kL)}{\sigma k}K_L(k)
$$
with tension $\sigma$ determined from straight lines. On the flat quadratic strip the field with the two prescribed values solves $X''=k^2X$ and $N_L=1$.

Write $\omega_1(L)$ for the first ordinary transverse fixed-end frequency coupled to these displacements. In the classical D4 experiment below, with any fixed $x>0$,
$$
 \boxed{\quad
 \lim_{L\to\infty}
 \frac{N_L(x/L)-N_{3L}(x/L)}{L\omega_1(L)-\pi}
 =-\frac{x^3}{\pi^3}(\coth x-\coth 3x).\quad}                    \tag{1}
$$
This uses the **same frequency** on the two lengths. At $x=0.93$ the right side is $-0.00936953025$. The ratio removes the mass scale and the vacuum-branch factor. Both numerator and denominator vanish as $L^{-3}$. Controlling errors only to order $L^{-2}$ would miss the signal.

## 2. A product rule and a finite-data test

Suppose the classical transverse action about a string of physical length $L$ is
$$
 I_2=\frac{\sigma_*}{2}\int dt\int_0^L dr\,
  \big[(\partial_r X)^2+w(r)(\partial_t X)^2\big],
 \qquad \sigma_*>0,\quad w>0.                                    \tag{2}
$$
Here $r$ is distance along the boundary projection. The constant $\sigma_*$ may depend on $L$. Assume $\int_0^L r(L-r)w(r)\,dr<\infty$. The D4 solution has a singular weight at the ends. One can first cut the surface off at a finite radial position. At infinite cutoff the statements concern the mixed response only.

Let $s_z$ start at zero with slope one at the left end and solve $s_z''=zw s_z$, with $z=k^2$. The right-driven solution is $s_z(r)/s_z(L)$. Reading its outgoing normal derivative at the left end with the sign from $\log W=-I$ gives
$$
 K_L(k)=\sigma_*/s_{k^2}(L),\qquad
 \frac{K_L(k)}{K_L(0)}=
 \prod_{j\ge1}\left(1+\frac{k^2}{\omega_j^2}\right)^{-1}.       \tag{3}
$$
The frequencies are the Dirichlet eigenvalues in $-X''=\omega^2 wX$ counted once in the chosen polarization. They are excitation energies above the string ground state.

**Derivation.** On $L^2(w\,dr)$ the inverse has kernel
$G(r,t)=\min(r,t)-rt/L$. It is a Gram kernel of the centred interval indicators $\mathbf1_{[0,r]}-r/L$ on $[0,L]$. This factorization and $\int G(r,r)w(r)\,dr<\infty$ give a positive trace-class operator. The Fredholm determinant of $1+zG$ is the product over $1+z/\omega_j^2$. For ordered points $0<r_1<\cdots<r_n<L$, row subtraction or the independent interval increments give
$$
 \det[G(r_i,r_j)] =
 \frac{r_1(r_2-r_1)\cdots(r_n-r_{n-1})(L-r_n)}{L}.
$$
The ordered determinant series is precisely the iteration of
$s_z(r)=r+z\int_0^r(r-t)w(t)s_z(t)\,dt$ at $r=L$, divided by $L$. This also proves convergence by the trace bound, first at a cutoff and then by domination. Equation (3) follows. In particular
$$
 -\partial_z\log K_L(\sqrt z)\big|_{z=0}
 =\sum_j\omega_j^{-2}=\int_0^L r(1-r/L)w(r)\,dr .
$$

**Holding out one frequency.** Let $U(k)=K_L(k)/K_L(0)$ and $U_m$ be the product in (3) restricted to the first $m$ frequencies. At two positive momenta $k_2>k_1$ put $B_i=\log[U_m(k_i)/U(k_i)]$. If every omitted frequency is at least $\Omega$, then
$$
 0\le \frac{\log(1+k_2^2/\Omega^2)}{\log(1+k_1^2/\Omega^2)} B_1
 \le B_2\le\frac{k_2^2}{k_1^2}B_1 .                               \tag{4}
$$
The ratio of logarithms decreases with inverse squared frequency. Indeed the ratio of their integrands $(k_2^2/k_1^2)(1+k_1^2t)/(1+k_2^2t)$ decreases on $[0,\Omega^{-2}]$. Sum the termwise bounds. For intervals use common simultaneous bounds on the calibration, including the static normalization. Independent Gaussian error propagation would lose the shared covariance.

## 3. The radial background fixes the weight

Use the [compactification conventions](../../ideas/d4-twisted-flux.md#the-box-and-the-competing-fillings) and the [D4 solution, equations (2.3)–(2.10)](https://arxiv.org/pdf/1506.03826#page=5) in the string frame. Use a single homogeneous branch, no winding of the probe on the compactification circle, and a connected fundamental string saddle. Keep the source at a fixed internal point. Use the leading two-derivative geometry, at large rank and strong coupling. Take this classical approximation before the long-length expansion. The branch label $\Theta$ is held fixed, with $D=1+\Theta^2$. This comparison does not assert that every branch is the true ground state.

Let $M$ be the Kaluza–Klein mass, $R_c$ the curvature parameter, $U_0=4R_c^3M^2/(9D)$ the cap radius and $s=U/U_0$. With $h=1-s^{-3}$, $H=(1+\Theta^2 h)/D$, the relevant part of the metric is
$$
 A(U)(dt^2+dr^2+dX^2)+C(U)dU^2,\quad
 A=(U/R_c)^{3/2}\sqrt H,\qquad C/A=(R_c/U)^3/h .
$$
Put $T(U)=A/(2\pi\alpha')$. Then $\sigma=T(U_0)$ and $T^2/\sigma^2=1+D(s^3-1)$. Fixing the coupling and $M$ gives $\sigma(\Theta)=\sigma(0)/D^2$.

Let $s_*$ be the turning point and $\xi=s_*^3-1$. Conservation of the horizontal tension on a static extremal surface gives
$$
 \frac{T}{\sqrt{1+(C/A)U'^2}}=\sigma_*=T(U_*),\qquad
 \frac{\sigma_*}{\sigma}=\sqrt{1+D\xi}.
$$
The first variation in $L$ gives $V'(L)=\sigma_*$. The second variation in the ordinary transverse coordinate gives (2) with $w=T^2/\sigma_*^2$. Reflection of $X$ forbids linear mixing with the radial mode. No adjustment of the classical radial profile enters at this order since its first variation vanishes.

In units of $M^{-1}$ the horizontal distance $x_s$ from the nearest endpoint to radial ratio $s$ is
$$
 x_s=\frac32\sqrt{1+D\xi}\int_s^\infty
 \frac{du}{\sqrt{(u^3-1)(u^3-1-\xi)}}.                            \tag{5}
$$
The full dimensionless length is $\ell=ML=2x_{s_*}$. The singularity at the turn is integrable. At the outer surface $w=O(x_s^{-3/2})$, within the trace condition of section 2. The normal derivative at an end with nonzero prescribed displacement can diverge. Its self term does not enter (3).

## 4. Two moments of a long string

For the rest of the derivation work in units $M=1$, so $L=\ell$. Set $W=w-1$ and define
$$
 A_j(L)=\int_0^{L/2} x^j W(x)\,dx,\qquad
 F(s)=\int_s^\infty \frac{du}{u^3-1}.
$$
Only $j\ge1$ is used. Equation (5) gives
$$
 W\,|dx_s|=\frac{3D}{2\sqrt{1+D\xi}}
  \sqrt{\frac{s^3-1-\xi}{s^3-1}}\,ds .
$$
Consequently the limits of the first two moments are
$$
 A_1=\left(\frac32\right)^2 D\int_1^\infty F(s)\,ds
 =\frac{\sqrt3\pi}{4}D,\qquad
 A_2=\left(\frac32\right)^3 D\int_1^\infty F(s)^2\,ds
 =0.701597546695\ldots\,D .                                       \tag{6}
$$
Interchanging the first integral gives $\int_1^\infty ds/(s^2+s+1)=\pi/(3\sqrt3)$. For the second, interchange the two ordered integrations to obtain $2\int_1^\infty F(s)/(s^2+s+1)\,ds$. For $s>1$,
$$
 F(s)=\tfrac16\log(1+3s/(s-1)^2)-\tfrac1{\sqrt3}\arctan\frac{\sqrt3}{2s+1}.
$$

**Size of the remainder.** Substitution $s^3-1=\xi\cosh^2 v$ gives $dx/dv$ in absolute value $\sqrt{1+D\xi}/(1+\xi\cosh^2 v)^{2/3}$. Splitting at $v=\tfrac12\log(1/\xi)$ gives $L=\log(1/\xi)+O(1)$ as $\xi\downarrow0$. The integral of the deviation from one before the split is bounded by $C\int_0^{v_*}(\xi+\xi\cosh^2 v)\,dv=O(1)$ and the tail is integrably decreasing in $v-v_*$. In the region $s^3-1>\sqrt\xi$ both the distance and the density for the $j$th moment have relative errors $O_j(\sqrt\xi)$ against their limits. The omitted interval contributes $O_j(\sqrt\xi(1+L^j))$, including the integral of the limiting logarithm at one. Thus the convergence in (6) is exponentially fast up to polynomial factors. This estimate also bounds $A_3(L)$.

**Expansion of the exact transfer.** Put $z=kL$ in this section only and $s_k^0(x)=\sinh(kx)/k$. Iterate the free solutions with insertions $k^2 W$. On compact complex $z$ sets, $|s_k^0(x)|\le Cx$ for $0\le x\le L$. For an ordered set of $n$ insertion points the product of the $n+1$ interval lengths is bounded by $L\prod_i\min(x_i,L-x_i)$. This follows also from the Gram determinant in section 2 and its diagonal bound. The integrated terms with $n\ge2$ in $s_{k^2}(L)/L$ therefore sum to $O(L^{-4})$ uniformly, since the absolute term of order $n$ is at most $C^{n+1}(2|k|^2 A_1(L))^n/n!$.

The single insertion is
$$
 \frac{2k^2}{L}\int_0^{L/2}s_k^0(x)s_k^0(L-x)W(x)\,dx .
$$
The product of free solutions there equals $x\,s_k^0(L)-x^2\cosh z+O(x^3/L)$ uniformly for bounded $z$. Hence
$$
 \frac{s_{k^2}(L)}L =
 \frac{\sinh z}{z}\left(1+\frac{2A_1 z^2}{L^2}\right)
 -\frac{2A_2 z^2}{L^3}\cosh z + O(L^{-4}).                       \tag{7}
$$
At $z=i\pi$ the first correction vanishes. The simple zero of $\sin y/y$ at $\pi$, with derivative $-1/\pi$, moves to
$$
 L\omega_1=\pi-2\pi^3 A_2/L^3+O(L^{-4}).
$$
Uniform convergence on compact complex sets ensures this is the first positive root for large $L$. On the real axis (7) gives
$$
 N_L(k)=1-2A_1 k^2+2 A_2 k^3\coth(kL)+O(L^{-4}).
$$
The $A_1$ term cancels at the same $k$ on both lengths. Restoring dimensions replaces $L$ by $ML$ in the power denominators and $k$ by $k/M$ in the two coefficients. This proves (1).

## 5. Independent finite geometry

The [calculation](code/moving_endpoints.py) integrates the actual turning profile at finite length. Set $p=-\log\xi$ and use the $v$ coordinate above on half the string, increasing towards the boundary. Integrate the even and odd solutions with initial data $(1,0),(0,1)$ for value and outward derivative at the midpoint. With endpoint values $E,O$ the Wronskian gives $s_{k^2}(L)=2EO$. The first pole is the first even zero at imaginary momentum. No cap moment appears in the radial solver.

For the comparison divide all three columns by $D$. Fit a quadratic in $1/(ML)$ to the four largest lengths $128,192,256,384$. Vary the fit from three to six lengths and the endpoint cutoff in $\log(s^3-1)$ from 84 to 108. The following rows use cutoff 108.

| Case | $(ML)^3(L\omega_1-\pi)/D$ | $(ML)^3(N_L-N_{3L})/D$ | $(ML)^2(N_L-1)/D$ |
|---|---:|---:|---:|
| Registered | −43.507855 | 0.4076482 | −2.3531326 |
| $\Theta=0$, $ML=24$ | −43.210583 | 0.4062068 | −2.2850220 |
| $\Theta=0$, $ML=384$ | −43.507156 | 0.4076431 | −2.3490940 |
| $\Theta=0$, extrapolated | −43.507674 | 0.4076496 | −2.3531329 |
| $\Theta=1/2$, extrapolated | −43.507628 | 0.4076499 | −2.3531330 |

Across both cutoffs, both branches and the four fit windows, all extrapolations lie within 0.003% of their predictions. This is numerical stability of the classical model. It carries no estimate of quantum corrections. The observations and the comparison were computed after [registration](https://github.com/arivero/qcdstring/commit/fccf26c45ac8be98d251572373ea4b2da74c65f9).

For a separate illustration of (4), take $ML=64$, the lowest four frequencies in this polarization, $\Omega=\omega_4$, $k_1L=1$ and $k_2L=2$. These intervals use the computed frequencies and the single $k_1$ reading as exact inputs.

| $\Theta$ | $U(k_1)$ | Predicted $U(k_2)$ interval | Direct $U(k_2)$ |
|---|---:|---:|---:|
| 0 | 0.8503591 | [0.5498808, 0.5503544] | 0.5500020 |
| 1/2 | 0.8502193 | [0.5495214, 0.5499981] | 0.5496429 |

These are demonstrations with shared model inputs. A gauge calculation would need a separate spectral basis and an independently normalized moving line.

## 6. Which information is in the source?

A related use of prescribed shape variations is the [wavy-line calculation in conformal gauge theory](https://arxiv.org/pdf/hep-th/0405288#page=6). Here the observable couples the opposite legs of one confining rectangle. To see the limitation of (1), put a fixed-end interaction
$$
 b_2\sum_{l,r}\int (\partial_t\partial_{\rm out}X_c)^2dt,
 \qquad X_c=\sqrt\sigma X
$$
on the flat quadratic strip. This is the quadratic part of the [leading fixed-boundary correction](https://arxiv.org/pdf/1202.1984#page=9). On the unperturbed profiles the two products of outward derivatives each equal $-k^2\coth(kL)/\sinh(kL)$. Thus to first order the correction to $N_L$ is $4b_2 k^3\coth(kL)$. At the first pole this shifts the squared frequency by $-8b_2\pi^4/L^5$, as follows also by inserting the normalized first sine into the boundary kinetic form. The effective coefficient $b_2=A_2/(2M^3)$ reproduces **both** cap corrections of order $L^{-3}$ to the dimensionless quantities. The prediction distinctive to the D4 mechanism is the magnitude (6) at fixed $M$, including its branch dependence. The ratio (1) is shared.

An endpoint coupling can preserve all straight frequencies. For instance, on a flat strip add a small multiple $\gamma$ of the integral of [boundary geodesic curvature](https://arxiv.org/pdf/hep-th/0201169#page=6) with a choice of normal giving quadratic form $\sum\int \ddot y\,\partial_{\rm out}X\,dt$. Evaluate it perturbatively on the unperturbed strip solution, with $\sigma_*=\sigma$. It vanishes on a straight fixed boundary and its mixed term multiplies $K_L(k)$ by $1-2\gamma k^2/\sigma_*$ at first order. This changes (3) while an analytic common endpoint factor of this form drops out of (1). A separate propagating mode or a change of boundary dynamics can affect even the two-length relation. Its agreement would support a class of dictionaries.

In pure four-dimensional $SU(3)$ the same contour variation is defined in a stable flux sector. The compactified theory here has extra modes and a different hierarchy, as in [the fluctuation calculation at the tip](../1999-string-at-the-tip/paper.md). At fixed coupling even a relative correction of order $1/(\sigma L^2)$ dominates the signal in (1). One must account for the massless worldsheet contribution before interpreting an $L^{-3}$ residual. The controlled calculation here takes the classical string limit first.

**A partially measured coefficient.** For separation along the first axis, denote the opposite-leg chromoelectric spectral sums with inverse cubed gaps in one longitudinal and one transverse direction by $J_\parallel,J_\perp$. [Koma, Koma and Wittig, equations (2.5)–(2.6)](https://arxiv.org/pdf/0711.2322v1#page=3) give $V_b=-2(J_\parallel+2J_\perp)/3$ and $V_c=2(J_\parallel-J_\perp)$. Thus $2J_\perp=-V_b-V_c/3$. With the contour normalization and opposite orientations above, this is $-\partial_{k^2}K_L(0)$ since the even transform of $e^{-\Delta |t|}$ is $2\Delta/(\Delta^2+k^2)$. It would measure the sum of inverse squared frequencies in (3) after division by $K_L(0)$ if the single-field saddle applied. The published fits use renormalized lattice insertions. Checking $K_L(0)$ against the static force is necessary before this interpretation. Those moments alone do not supply the finite-frequency readings.

With dynamical fundamental quarks the long line projects onto screened states. A matrix of string and static-light operators must resolve the states first. In that case the same contour derivative acts on the entire matrix, including off-diagonal transitions, and one cannot insert the first few eigenvalues of that matrix into (3) without reconstructing the couplings. The physical Wilson comparison and the identification with an interacting dual hadronic string remain open.

Run `OPENBLAS_NUM_THREADS=1 python3 code/moving_endpoints.py` in the note directory with Python, SciPy and NumPy. Unreviewed by people.
