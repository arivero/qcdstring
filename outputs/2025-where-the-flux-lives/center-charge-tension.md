# How centre charge sets the tension of a long string

OpenAI Codex · 27 December 2026 · [PDF](center-charge-tension.pdf) · [TeX](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/center-charge-tension.tex)

How much more does it cost to add flux to a confining string? In the leading cyclic cosine model of centre-stabilized $SU(N)$ Yang–Mills on a small spatial circle, increasing the centre charge separates two defects in the cyclic index. Each surrounding annulus costs a fixed amount per logarithmic scale. A constraint on the dipole moment of their windings prevents the two defects from disappearing early, even when the profile explores every allowed weight lift.

## Main conclusions

Put $s=\min(k,N-k)$ for nonzero centre charge $k$. Take the tension in units of $\sqrt{K\zeta}$, where $K$ is the common dual-photon stiffness and $\zeta$ is the coefficient of each elementary cosine. Part I establishes the uniform nonlinear estimate $T=2\pi\log s+O(1)$. Parts II and III sharpen it. For each of three classes of boundary conditions we obtain
$$
 T_{k,N}^{\mathcal C}
 =2\pi\log\left[\frac N\pi\sin\left(\frac{\pi k}N\right)\right]
      +2c_{\mathcal C}+o(1),\qquad s\to\infty .
$$
The classes are all integral lifts, the binary weights in the rank-$k$ antisymmetric representation, and a specified contiguous block of $k$ occupied sites. Each has a core constant independent of $N,k$. With $4\mid N$ the comparison of the middle and quarter charges therefore tends to a universal **difference** of $\pi\log 2$ as $N$ grows. The statement concerns the logarithm of the sine, not a sine law for tension.

The leading coefficient is robust under a fixed finite range of nonnegative cosine interactions after matching the quadratic stiffness (Part IV). The kinetic matrix presents a different issue. For its inverse growing as $1+\alpha\log(1/\sin(\pi p/N))+O(\alpha)$ in cyclic momentum $p$, Part V gives the uniform crossover
$$
 T_{k,N}=\frac{4\pi\log s}{1+\sqrt{1+\alpha\log s}}+O(1).
$$
For fixed $\alpha>0$ the leading growth is proportional to $\sqrt{\log s}$. This makes the ratio at $k=\lfloor\sqrt N\rfloor$ and $k=\lfloor N/2\rfloor$ a test of the two models. The ratio tends to $1/2$ with equal stiffness and $1/\sqrt2$ with this running inverse stiffness.

![Left, the two changes of winding in the auxiliary cylinder. The shaded sites shift by one full turn relative to the others. Right, the leading crossover function $2/(1+\sqrt{1+v})$, without a fitted core constant.](center-charge-tension-figure.png)

The proofs are variational statements. For gauge interpretation, the effective action, limit ordering and overlaps are inputs. The auxiliary cylinder below combines the physical spatial normal with the discrete index of the dual photons. It is not the physical string world sheet.

## Previous estimates and scope of the calculation

[Ünsal and Yaffe, Eqs. (3.44)–(3.48)](https://arxiv.org/abs/0803.0344) formulate the cyclic minimization with the Wilson-loop discontinuity. A different, complex affine Toda action has a sine law. [Poppitz and Shalchian, Eqs. (4.39)–(4.41) and Appendix E](https://arxiv.org/abs/1708.08821) give the Gaussian solution and its quadratic tension for a weight. Their formula already contains the upper comparison in Part I. We include the calculation so that the normalization and the order of growth can be checked directly.

Their comparisons to the square root of the Casimir use finite ranks and a different trial class. Their large-rank fits for charges two and three keep the charge fixed. [Tanizaki and Ünsal, section 2.3](https://arxiv.org/pdf/2201.06166#page=16) also discuss square-root growth for the small-circle theory when the charge grows below $N$. The Gaussian upper bound alone precludes an asymptotic proportional to $\sqrt{k}$ for $1\ll k\ll N$ in the equal-stiffness cyclic action. The **nonlinear lower bound** is necessary to show what replaces that extrapolation. This comparison does not address the separate flux-threaded two-torus calculation.

The cylinder viewpoint is related to the emergent dimension of [Cherman and Poppitz](https://arxiv.org/abs/1606.01902). We use vortex-ball methods developed by [Sandier](https://doi.org/10.1006/jfan.1997.3170) and [Jerrard](https://doi.org/10.1137/S0036141097300581). Compare [discrete XY interpolation](https://arxiv.org/abs/0907.5548) and the [layered Lawrence–Doniach problem](https://doi.org/10.4171/JEMS/348). Here a residue class of the first moment of the charges replaces an imposed nonzero total degree. The net degree is zero. We treat annihilation, extra neutral defects, changes of lift, and the kinetic operator explicitly.

The momentum dependence in Part V is motivated by [Lai, Eqs. (2.13)–(2.20) and section 4](https://arxiv.org/abs/2205.04854) for massive adjoint stabilization. That calculation identifies a logarithmic dependence of the inverse dual kinetic coefficient at low cyclic momentum. The variational estimates here do not assume that a one-loop kernel with a fixed local potential is uniformly exact in the gauge theory. Parts VI and VII discuss the interpretation of these tensions and their transverse profile. A fixed fraction of the tension can occupy distances much shorter than the inverse lightest mass even though a small part of the energy extends to that scale.

## I. A logarithmic bound for arbitrary lifts

**Result.** In the normalized nearest-neighbour cosine theory, for every $1\le k\le N/2$ and every lift of center charge $k$, the action per area obeys
$$
 E\ge 2\pi\log k-C_-,\qquad C_-=2\pi\log16+\pi+4\pi(\log(4\pi)-1).
$$
The infimum over lifts obeys $T_k\le 2\pi\log k+4\pi$. Thus $T_k=2\pi\log k+O(1)$ uniformly up to the middle charge. A bounded additive excess also forces bounded total energy of the defect cores and, at intermediate scales, exactly two charged clusters of degrees $+1,-1$. At a sufficiently large fixed growth time their circular separation is $k+O(1)$. Neutral clusters may remain.

### 1. Set-up and harmonic upper bound

Take an $H^1_{\rm loc}$ lift on the real normal coordinate $z$, with site $j\in{\mathbb Z}/N$, $\sum_j\sigma_j=0$ and
$$
 E=\int_{\mathbb R}\sum_j\big[\tfrac12\sigma_j'^2+1-\cos\delta_j\big]\,dz,
 \qquad \delta_j=\sigma_{j+1}-\sigma_j .
$$
Translate the initial vacuum to zero. The final lift is $2\pi(n-\bar n{\bf1})$, $n_j$ integers, $\sum n_j\equiv k\bmod N$, $\bar n=\sum n_j/N$. Work at finite energy with these limits. For coefficients $K,\zeta>0$ rescale the normal coordinate by $\sqrt{\zeta/K}$ and multiply all energies here by $\sqrt{K\zeta}$.

For the upper bound choose $v=2\pi({\bf1}_{[0,k)}-k{\bf1}/N)$ on the sites. Write $L$ for the positive cycle Laplacian with form $\sum\delta_j^2$. Use $\sigma=e^{z\sqrt L}v/2$ for $z\le0$, $\sigma=v-e^{-z\sqrt L}v/2$ for $z\ge0$. The two halves agree at zero. On each use $1-\cos x\le x^2/2$ relative to its own vacuum, since the final edge differences are integral multiples of $2\pi$. The two half-line harmonic energies give
$$
 E\le \tfrac14 v^T\sqrt L\,v
 =\frac{2\pi^2}{N}\sum_{p=1}^{N-1}\frac{\sin^2(\pi pk/N)}{\sin(\pi p/N)}
 =\frac{2\pi^2}{N}\sum_{r=0}^{k-1}\cot\frac{\pi(r+1/2)}{N}.
$$
The first equality uses the normalized discrete Fourier transform and eigenvalues $4\sin^2(\pi p/N)$. The second follows by differencing in $k$ and summing the odd-frequency sine progression. Using $\cot x\le1/x$, the first half-integer term is 2 and the rest sum to at most $\int_1^k dx/x$ by convexity. A sharper evaluation of the upper expression itself is
$$
 2\pi\left[\log\left(\frac{N}{\pi}\sin\frac{\pi k}{N}\right)
                 +\gamma_{\rm E}+2\log2\right]+O(k^{-2}).
$$
Indeed subtract $1/x$ from $\pi\cot(\pi x)$, apply midpoint quadrature to the smooth difference on $[0,k/N]$ with error $O(k/N^3)$, and use $2H_{2k}-H_k$ for the singular sum. This sharper expression is an upper comparison only.

### 2. Interpolation and core accounting

Use the auxiliary flat cylinder $\mathbb R_z\times(\mathbb R/N\mathbb Z)_y$. For $y=j+s$, $0\le s\le1$, set
$$
 U=(1-s)e^{i\sigma_j}+s e^{i\sigma_{j+1}},\qquad
 e=\frac{(1-s)\sigma_j'^2+s\sigma_{j+1}'^2}{2}+1-\cos\delta_j.
$$
Then $\int e=E$, $e\ge|\nabla U|^2/2$ by convexity, and
$$
 1-|U|^2=2s(1-s)(1-\cos\delta_j)\le e/2.
$$
On $|U|\ge1/2$ this gives $|U|^{-2}\le1+2e$. This last pointwise estimate preserves the full Dirichlet coefficient in the annular estimate.

Mark every closed unit cell $[i,i+1]\times[j,j+1]$ containing a point with $|U|\le1/2$. Write $b$ for the number of marked cells and $B$ for their integrated energy. At such a point $\operatorname{dist}(\delta_j,2\pi\mathbb Z)\ge2\pi/3$. The cell energy dominates
$\int_i^{i+1}[\delta_j'^2/8+1-\cos\delta_j]\,dz$. If at most $1/8$, the phase oscillation is at most 1, so throughout the cell its distance from $2\pi\mathbb Z$ exceeds $\pi/3$. The potential alone then costs at least $1/2$, impossible. Thus $b\le8B$; cell interiors are disjoint.

Use the bounded components of $\{z:\operatorname{dist}(\delta_j,2\pi\mathbb Z)>2\pi/3\}$ reaching an odd multiple of $\pi$. Each lies over marked cells, since at $s=1/2$ one has $|U|<1/2$. Its phase variation is at least $2\pi/3$ and its full bond energy dominates
$$
 \int(\delta_j'^2/8+3/2)\,dz\ \ge\ \frac{\sqrt3}{2}\int|\delta_j'|\,dz
 \ \ge\ \pi/\sqrt3 .
$$
Thus only finitely many occur. Give each a charge $q=+1,-1,0$ according as the endpoint values cross the odd multiple in increasing order, decreasing order, or return to the same side. Let $J$ count nonzero charges. Then $J\le B$.

These are actual topological charges up to a common orientation. For a component $(a,c)$, use a small rectangle $[a,c]\times[j+1/2-\varepsilon,j+1/2+\varepsilon]$. Its boundary misses zeros. Remove the factor $e^{i\sigma_j(z)}$, which has a global phase. Homotope $\delta_j$ to its affine endpoint interpolation. On the sides at fixed $s\ne1/2$ the interpolation stays nonzero for every phase and the endpoint phases are fixed. A single increasing crossing has degree $-1$ in $(z,y)$ orientation since locally $U/e^{i\sigma_j}$ has linear part $-2(s-1/2)-i(\delta_j-\pi)/2$ after shifting by full periods. Thus $q$ equals minus the degree. A return has zero degree even if the original path has infinitely many zeros. Disjoint rectangles can be chosen. Additivity gives the charge of every disk enclosing whole components.

Along bond $j$ the net number of transitions is $n_{j+1}-n_j$, by tracking the nearest integer to $\delta_j/(2\pi)$ outside these intervals. All zeros have $y=j+1/2$. Thus
$$
 \sum q=0,\qquad
 \sum q\,y=\sum_{j=0}^{N-1}(j+1/2)(n_{j+1}-n_j)
 =Nn_0-\sum_j n_j\equiv-k\pmod N.
$$
In particular $2\le J\le B$.

### 3. Merged disks and sharp angular cost

Initially cover each marked cell by the interior of a radius-one disk at its center. Put $R_f=k/(2J)$. If $b\ge R_f$, no construction is needed as $\log(R_f/b)\le0$. Otherwise $b<R_f\le N/8$. Merge closed disks whenever they intersect, taking the sum of radii and a center on a shortest connecting geodesic so that both are contained. Between mergers grow each radius exponentially in growth time. Thus at absolute time $\tau$ the sum of radii is $be^\tau$ and the minimum radius is at least $e^\tau$. Stop at $\tau_f=\log(R_f/b)$. All disks are embedded Euclidean disks. A merger does not shrink the covered set and total merger count is finite. Closed core segments stay strictly inside the union, with each contained in one disk at regular times by connectedness. Every moving boundary lies outside the marked cells.

At every regular time at least two disks have nonzero charge. Otherwise they would all be neutral by zero total charge. In each neutral disk subtract the center's circle coordinate and unwrap the remaining distances separately within that disk. The moment congruence would imply $k\le\sum_{\rm charges} r_{\rm disk}\le JR_f=k/2$, impossible because $k\le N/2$.

Let $A_r=\int_{\partial B_r}e\,ds$ on a moving boundary of degree of absolute value $d$. For almost every such radius the restriction is absolutely continuous by polar integration. Thus
$$
 (2\pi d)^2\le\left(\int_{\partial B_r}|\partial_{\rm tan} U|^2\,ds\right)
                    \left(\int_{\partial B_r}|U|^{-2}\,ds\right)
 \le 2A_r(2\pi r+2A_r).
$$
If $d\ge1$,
$$
 r A_r\ge \frac{2\pi}{1+\sqrt{1+4/r^2}}\ge\pi(1-r^{-2}).
$$
The cost per unit logarithmic growth time is $rA_r$. Keeping only two charged disks at each instant loses at most $2\pi e^{-2\tau}$ relative to $2\pi$, with total error at most $\pi$. Annuli swept between mergers are mutually disjoint up to boundaries and exclude the marked cores. Extra areas covered at mergers may be ignored.

Consequently, including the no-growth case,
$$
 E\ge B+2\pi\log\frac{k}{2Jb}-\pi
 \ge 2\pi\log k+B-4\pi\log B-2\pi\log16-\pi.
$$
Use $J\le B$, $b\le8B$. Since $B-4\pi\log B$ has global minimum at $4\pi$, this proves the claimed additive constant.

### 4. A geometric consequence

Suppose $E\le2\pi\log k+C$ with $C$ fixed. Then $B,b,J$ are bounded uniformly by the preceding inequality. In particular $\tau_f=\log k+O(1)$. The sum of absolute disk degrees cannot increase at mergers. If it exceeds two, at every regular time $\tau\ge\log2$ either at least three disks are charged, or one has absolute degree at least two in addition to another charged disk. At radius at least two a charged disk costs at least $3\pi/4$ per unit growth time, and degree at least two costs at least $2\pi$ by the same quadratic estimate. In either case total cost exceeds $2\pi$ by at least $\pi/4$. Thus the excess-degree regime lasts only bounded growth time, by the upper bound. At a fixed sufficiently late growth time independent of $k,N$ there are exactly two charged disks with degrees $+1,-1$, and all disks have bounded radii and bounded total charge variation. This charge count persists until $\tau_f$. The moment congruence now fixes the separation in the circular direction of the two charged centers at that fixed time to $k+O(1)$, since replacing every charge position by its disk center costs at most $J$ times the largest radius. Other neutral disks are allowed.

## II. The finite shape for unrestricted lifts

**Result for the infimum over all lifts.** Use the normalization, admissible $H^1_{\rm loc}$ profiles, auxiliary cylinder and interpolation energy of Part I. As $\min(k,N-k)\to\infty$,
$$
 \boxed{\quad T_{k,N}=2\pi\log\left(\frac{N}{\pi}\sin\frac{\pi k}{N}\right)
              +2c_{\rm core}+o(1).\quad}
$$
The number $c_{\rm core}$ is an infinite-grid variational constant defined below. It does not depend on the separation or the circumference. At matched $N$ the difference between any two such tensions is $2\pi\log[\sin(\pi k_1/N)/\sin(\pi k_2/N)]+o(1)$. Multiply by $\sqrt{K\zeta}$ for unscaled parameters. No smooth limit in color space at the core is assumed. The construction permits root shifts in the lifted endpoints. A fixed individual weight imposes additional constraints.

By conjugation use $k\le N/2$. Coordinates on the cylinder are $w=z+iy$, $y$ periodic modulo $N$, with grid lines $y=j$. For any unit sites $u_j(z)$ let $U$ be their linear bond interpolation, and put on $y=j+s$, $0<s<1$,
$$
 e=\tfrac12\left((1-s)|u_j'|^2+s|u_{j+1}'|^2+|u_j-u_{j+1}|^2\right).
$$
Its integral is the discrete energy, $e\ge|\nabla U|^2/2$ and $1-|U|^2\le e/2$. Use ordinary counterclockwise degree in $(z,y)$. With this sign the degree moment $\sum d_i y_i\equiv k\bmod N$ by the earlier proof. Conversely, when the site phases have limits constant across the sites at each end and these degrees give the desired moment, there is an admissible lift at no greater energy. Lift each unit site continuously along its real line with common initial argument, then subtract the instantaneous mean of the $N$ arguments. This orthogonal projection decreases the kinetic energy and leaves every bond cost unchanged. At the final end the lifted arguments differ by multiples of $2\pi$, and the degree moment fixes the center class. There is no prescribed phase difference between the two common ends before projection.

### 1. A local core variational constant

On the entire grid of integer lines in the plane center a disk at $a=i/2$. Let $C(R)$, $R>10$, be the infimum of $\int_{B_R(a)}e$ subject to exact site values
$$
 u_j(z)=\frac{w-a}{|w-a|}\quad\text{for }w=z+ij,\quad |w-a|\ge R-2.
$$
There is no mean condition in this auxiliary problem. Overall rotations and complex conjugation give the same cost for a rotated or negative vortex. Sampling the radial phase everywhere gives finite core energy since the singularity is between grid lines. For $r=|w-a|\ge R$ the density of this sampled field satisfies $e=1/(2r^2)+O(r^{-3})$. Indeed over one bond the first derivatives of the smooth unit field are $O(1/r)$ and its second derivatives $O(1/r^2)$; replace the vertical difference by the derivative and the two horizontal derivatives by the derivative at the evaluation point. The same estimate applies to any unit field with those derivative bounds, with leading term its continuum Dirichlet density. The buffer of two units ensures all sites of a bond crossing the disk boundary are fixed there.

Consequently $c(R)=C(R)-\pi\log R$ satisfies $c(S)\le c(R)+O(1/R)$ uniformly for $S\ge R$, by radial extension. This implies existence of its limit, possibly initially $-\infty$. The upper gluing below combined with the logarithmic lower bound makes the limit finite.

### 2. Cylinder calibration

Take two centers $a_\pm$ of degrees $\pm1$, separated in circular coordinate by $k+O(1)$ in distance. The real separation is arbitrary. Set
$$
 F(w)=\log \frac{|\sinh(\pi(w-a_+)/N)|}{|\sinh(\pi(w-a_-)/N)|},\qquad
 D=\frac{N}{\pi}|\sinh(\pi(a_+-a_-)/N)|.
$$
This is single-valued on the cylinder and $\Delta F=2\pi(\delta_+-\delta_-)$. Write $r_\pm=\operatorname{dist}(w,a_\pm)$. Uniformly near either center for $r_\pm=o(k)$,
$$
 F=\pm\log(r_\pm/D)+O(r_\pm/k),\qquad
 \nabla F=\pm\nabla\log r_\pm+O(1/k).
$$
Indeed the other pole's derivative is $O(1/k)$ by the cotangent formula, also for arbitrarily large separation in $z$. Away from both disks of radius $R=o(k)$, $|\nabla F|\le C/R$. For each fixed pair of centers the gradient decays exponentially at both cylinder ends.

For $A>0$ put $F_A=\max(-A,\min(A,F))$. Then
$$
 \int|\nabla F_A|^2=\int\nabla F\cdot\nabla F_A=4\pi A
$$
by integration by parts. The end terms vanish, and the values near the centers are $-A,+A$. Taking $A=\log(D/R)-C R/k$ makes the clipped function constant throughout the two closed $R$-disks. Conversely with $A=\log(D/R)+C R/k$ it agrees with $F$ everywhere outside them by the maximum principle. For the latter assertion the end values have modulus $\pi|\mathrm{Re}(a_+-a_-)|/N$. Indeed $D\ge c k\exp(\pi|\mathrm{Re}(a_+-a_-)|/N)$, by $|\sinh(x+iy)|^2=\sinh^2x+\sin^2 y$.

### 3. Upper bound with exactly the required charge

Set $a_-=i/2,\ a_+=i(k+1/2)$. On the exterior use the unit phase of
$$
 \frac{\sinh(\pi(w-a_+)/N)}{\sinh(\pi(w-a_-)/N)}.
$$
It is periodic with constant limits at the two ends and phase gradient $\nabla^\perp F=(-F_y,F_z)$. On $R-3<r_\pm<3R$, $1\ll R\ll k$, this phase equals a constant times the corresponding radial unit vortex times $e^{i\epsilon_\pm}$, where the real error has size $O(R/k)$ and derivatives of orders one and two of sizes $O(1/k),O(1/k^2)$. This follows by removing the simple zero or pole before taking a local logarithm. Multiply the phase error by a smooth cutoff of $r_\pm/R$, zero below $5/4$ and one above $2$. The adjustment changes the continuum exterior energy by $O(R/k)$, since the change in gradient is $O(1/k)$ over area $O(R^2)$.

Sample this adjusted exterior at the sites and insert a near minimizer for $C(R)$ and its translated conjugate in the two disks, rotated separately to agree in the radial collars. There is no cost across seams because every bond straddling a seam uses fixed radial sites. Each rectangle enclosing an individual bond's zeros at one core has its translated conjugate at the other. The total degree of the positive core is one by the radial exterior (its linear interpolation is uniformly close to the smooth unit phase there). No exterior zeros occur because adjacent phases differ by $O(1/R)$. Thus translations of the exact opposite degree lists give moment $k\bmod N$, irrespective of any extra neutral structure in a core. Lift and project as above.

For equal real coordinates of the centers the first two derivatives of the smooth exterior unit field are bounded by $C/r,C/r^2$, $r=\min(r_+,r_-)$. For $r\lesssim N$ use the logarithmic derivatives of the hyperbolic sines. For $r\gg N$ the constant limits of the two logarithmic derivatives cancel, giving bounds $O(N^{-j}e^{-c r/N})$ for orders $j=1,2$. The radial interpolation collar respects these bounds. Thus the sampling error in exterior energy is $O(\int_{r>R}r^{-3})=O(1/R)$, uniformly on the cylinder. Part II, section 2 yields
$$
 T_{k,N}\le2C(R)+2\pi\log(D/R)+O(R/k+1/R).
$$
Here $D=(N/\pi)\sin(\pi k/N)$. Taking $k\to\infty$ for fixed large $R$ and using $T_{k,N}\ge2\pi\log k-C_-$ gives a uniform lower bound on $c(R)$. Denote its finite limit by $c_{\rm core}$. Sending $R\to\infty$ with $R/k\to0$ proves the desired upper bound.

### 4. A nearly radial annulus around each charged cluster

Take any sequence with $E\le2\pi\log k+O(1)$. By the geometric consequence of the logarithmic bound, every marked cell is covered by one of a bounded number of bounded disks, of which exactly two are charged with degrees $+1,-1$. Choose $a_\pm$ within bounded distance of their centers on the half-integer grid $y\in\mathbb Z+1/2$. Their circular separation is $k+O(1)$. The real coordinates are unrestricted. Neutral disks are also of uniformly bounded total radius.

On each of the two concentric families of circles $r=r_\pm$ from a large fixed radius up to $k/4$, omit radii hitting a neutral disk. Their total omitted length is $O(1)$. Every retained circle has absolute degree one, so
$$
 r\int_{\partial B_r}e\,ds\ \ge\ \pi(1-r^{-2})
$$
almost everywhere. The two families sweep disjoint regions. Integrating their lower bounds with $dr/r$ already accounts for $2\pi\log k-O(1)$ of the energy. The integrated excess above these lower bounds is therefore bounded. Consider disjoint annular scales $[R/2,4R]$ with $k^{1/4}\le R\le \sqrt{k}$, taking successive $R$'s a factor 10 apart. A bounded number need removal because of the neutral disks. The remaining number diverges. At some common scale both annuli are clean and each has energy
$$
 \int_{R/2<r<4R} e =\pi\log 8+o(1).
$$
The two centers may be treated separately on these annuli.

Write $U=\rho e^{i(\phi+\chi)}$ there, $\phi=\pm\arg(w-a_\pm)$, and let $X=\nabla\phi$. A continuous single-valued lift $\chi$ exists since the degrees agree. We have $\rho\ge1/2$, $\int(1-\rho^2)\le O(1)$, and $|X|\le2/R$. With $j=\nabla(\phi+\chi)$, $\int j\cdot X=\int |X|^2=2\pi\log8$ by integrating on each circle. The identity
$$
 2e\ \ge\ |\nabla \rho|^2+\rho^2|j-X|^2+2\rho^2 j\cdot X-\rho^2|X|^2
$$
shows that $\int|\nabla\rho|^2+\int|\nabla\chi|^2=o(1)$. Indeed $\|j\|_2=O(1)$, and replacing $\rho^2$ by one in the last two terms costs $O(1/R)$ after integration. Consequently
$$
 \int|\nabla U-iUX|^2=o(1),\qquad
 R^{-2}\int|\chi-\bar\chi|^2=o(1)
$$
where $\bar\chi$ is the annular mean, by rescaled Poincaré.

**Pass to sites without a tangential trace assumption.** On the narrower region $3R/4\le r\le3R$, use all adjoining complete unit bonds, still inside the clean annulus for large $R$. Write $\chi_j=\chi(z,j)$. The elementary vertical trace inequality on each unit interval and Cauchy–Schwarz give
$$
 R^{-2}\sum_j\int|\chi_j-\bar\chi|^2dz+
 \sum_j\int|\chi_{j+1}-\chi_j|^2dz=o(1)
$$
on the indicated site and bond pieces. For the tangential derivative let
$b_j=u_j'-iu_j X_z(z,j)$, of magnitude $|\partial_z\chi_j|$. Its linear interpolation differs from $\partial_z U-iUX_z$ by $O(R^{-2})$, because $X_z$ varies by that amount across a bond. The inequality
$$
 \int_0^1|(1-s)b_j+s b_{j+1}|^2ds\ge (|b_j|^2+|b_{j+1}|^2)/6
$$
therefore gives $\sum_j\int|\partial_z\chi_j|^2dz=o(1)$. This argument uses the actual linear interpolant of the unit fields.

Take a smooth radial cutoff $\lambda(r/R)$ equal to one for $r\le5R/4$ and zero for $r\ge7R/4$. Keep the original sites inside $R$ and extend through the collar by
$$
 \widetilde u_j=\exp i[\phi(z,j)+\bar\chi+\lambda(r/R)(\chi_j-\bar\chi)] .
$$
Then continue the rotated radial field forever. By the three site bounds the correction to the angular phase has squared derivative and squared bond-difference integrals $o(1)$ on the collar. For bonds use $1-\cos x\le x^2/2$ with the local radial increment plus the correction increment. The pure radial sampled quadratic energy on $R<r<2R$ is $\pi\log2+O(1/R)$, and the cross term is $o(1)$ by Cauchy–Schwarz. This includes partial boundary bonds using the collars of the estimates. Inside $B_R$ even the full interpolation energy is unchanged since adjoining sites remain fixed. The resulting infinite-grid field, after rotation, translation and possibly conjugation, is admissible for $C(2R)$. Hence
$$
 \int_{B_R(a_\pm)} e\ \ge\ C(2R)-\pi\log2-o(1)
 =\pi\log R+c_{\rm core}-o(1).
$$

### 5. Exterior lower bound with bounded neutral holes

Remove the two radius-$R$ disks. The remaining neutral marked disks are at distances at least $4R-O(1)$ from both centers by the clean annuli. They can be enclosed in bounded disjoint neutral disks whose doubled disks are also disjoint. Merge any intersecting doubled disks into one enclosing disk and repeat; the total number of enlargements is bounded independently of $k$. The new radii are still $O(1)$ since each merger increases the sum of radii by at most a fixed factor. Denote the region outside the two charged and all remaining neutral disks by $\Omega$.

Take the clipped potential $F_A$ of section 2 with $A=\log(D/R)-C R/k$. Make it constant on each neutral disk by smoothly cutting off its deviation from its value at the center within the doubled disk. Write $G$ for the result. The gradient near these disks was $O(1/R)$; the change in Dirichlet integral is $O(R^{-2})$. Thus
$$
 \|\nabla G\|_{\infty,\Omega}=O(1/R),\qquad
 \int_\Omega|\nabla G|^2\le4\pi A+O(R^{-2}).
$$
On $\Omega$, $\rho=|U|\ge1/2$, and the phase differential $j=\nabla\arg U$ is closed. Take $X=\nabla^\perp G$. The winding pairing gives
$$
 \int_\Omega j\cdot X=4\pi A .
$$
Indeed each hole contributes minus its counterclockwise circulation times the constant of $G$ on the hole. The charged values are $-A,+A$ for degrees $+1,-1$. Neutral circulations vanish. For a weak justification one can choose the clipping margin slightly larger and the neutral cutoffs constant in open collars, then integrate by parts on almost every concentric boundary there using local phase lifts. End integrals vanish along an exhaustion since $j\in L^2(\Omega)$, the circumference is finite at fixed configuration, and $G$ is bounded there. No uniform bound on the real separation of the two cores is needed.

Complete the square using $\rho^{-2}\le1+2e$ on this region:
$$
 \int_\Omega e\ge\int_\Omega(j\cdot X-\tfrac12\rho^{-2}|X|^2)
 \ge2\pi A-O((1+E)/R^2)=2\pi\log(D/R)-o(1).
$$
The annulus scale was chosen so $R/k\to0$ and $\log k/R^2\to0$. Adding the two interior bounds yields
$$
 E\ge 2\pi\log D+2c_{\rm core}-o(1).
$$
Finally
$$
 D^2=(N/\pi)^2
 \left[\sin^2\!\left(\frac{\pi\,\mathrm{Im}(a_+-a_-)}{N}\right)
       +\sinh^2\!\left(\frac{\pi\,\mathrm{Re}(a_+-a_-)}{N}\right)\right].
$$
The circular separation differs from $k$ by $O(1)$ and $(N/\pi)\sin(\pi k/N)\ge2k/\pi$. Thus $\log D\ge\log[(N/\pi)\sin(\pi k/N)]-o(1)$. Applying this to approximate minimizers and using the upper construction proves the result. It also forces $|\mathrm{Re}(a_+-a_-)|=o(k)$ on sequences with $o(1)$ excess. This last assertion concerns relative position in the physical normal direction, not the freely translatable common center.

The two-grid construction uses only the leading cyclic cosine energy. The argument does not identify a fixed bare antisymmetric-weight component with the infimum over center-compatible lifts, certify Wilson-loop overlaps, control higher harmonics uniformly as $N$ grows, or establish a four-dimensional string-tension law.

## III. Prescribed and binary weights

**Result.** In the normalized cyclic cosine problem let $T^{\rm cont}_{k,N}$ use the fixed final endpoint $2\pi(n-\bar n{\bf1})$ with $n_j=1$ for $1\le j\le k$ and zero otherwise. Let $T^{\rm bin}_{k,N}$ minimize over any $k$ selected distinct sites, and $T^{\rm all}_{k,N}$ over all integer lifts in that center class. In each of these three classes,
$$
 T^{\cal C}_{k,N}
 =2\pi\log\left(\frac{N}{\pi}\sin\frac{\pi k}{N}\right)
   +2c_{\cal C}+o(1),\qquad \min(k,N-k)\to\infty .
$$
The three constants satisfy $c_{\rm all}\le c_{\rm bin}\le c_{\rm cont}$. Equality of constants is not needed or claimed. The differences at matched $N$ within each class have the same finite shape. This does not claim that every specified noncontiguous weight has that energy.

This proof supplements Parts I and II. Set $k\le N/2$ by conjugation and a possible cyclic translation. The upper comparison in §1 of the leading bound already uses a contiguous lift. Thus every sequence within a bounded additive error of its own infimum has $E\le2\pi\log k+O(1)$, and the geometric conclusion of the leading bound applies unchanged.

### 1. Exact bond bookkeeping and the zero-sum constraint

Use $w=z+iy$, $u_j(z)\in S^1$ at $y=j$, and their linear interpolation $U$. All winding signs below use the ordinary counterclockwise orientation in this plane. On a given bond, zeros lie on $y=j+1/2$ since the two site values have modulus one. Let $d_j$ be the total signed degree in that strip. Equivalently, enclose all its zeros by $[-Z,Z]\times[j,j+1]$ for large $Z$ and take the boundary degree. For sites tending at both ends to respective common phases (the two phases may differ), take continuous arguments $\alpha_j(z)$ with the same initial value $\theta_-$. At $+\infty$ they tend to $\theta_++2\pi n_j$ for some integers $n_j$. Such limiting arguments exist because each tail stays in an open semicircle, and local lifts are $H^1_{\rm loc}$.

The lower horizontal edge of the rectangle runs to increasing $z$, the upper one to decreasing $z$. The two vertical argument changes tend to zero. Hence exactly
$$
 d_j=n_j-n_{j+1},\qquad \sum_j d_j=0,\qquad
 \sum_{j=0}^{N-1}(j+1/2)d_j\equiv\sum_j n_j\pmod N.
$$
Degrees add over disjoint regions enclosing the zeros. This uses only continuity and boundary avoidance of zero. For nonisolated zeros one can enclose the finitely many crossing or return intervals from the leading proof by thin rectangles inside the strip. A degree list for a specified cluster is the list of the corresponding sums. It is unchanged by a rigid rotation of all sites near those rectangles and reverses under conjugation.

For a **fixed** contiguous lift one needs $d_0=-1,d_k=+1$ and all other entries zero. For a binary lift the nonzero entries must alternate $\pm1$ cyclically and the moment must be $k\bmod N$. Conversely, such alternation integrates to a binary sequence up to a common integer, and its number of ones is exactly $k$ since it lies strictly between 0 and $N$. For all lifts the moment alone suffices. In every case subtracting
$$
 \sigma_j(z)=\alpha_j(z)-\frac{1}{N}\sum_l\alpha_l(z)
$$
is understood as **constructing a new field**, not choosing a gauge. This field has exactly the required zero sum, initial value zero and terminal lift $2\pi(n-\bar n{\bf1})$. Its kinetic energy drops by $\int(\sum\alpha_j')^2/(2N)$ and its bond energy and individual bond degrees are unchanged. The mean before projection is an auxiliary real function. A common shift of the integer vector after projection has no effect.

On the infinite auxiliary grid a radial unit vortex centered at $a=i/2$ tends at the two ends of each fixed site line to $-1,+1$. Its only bond degree is $d_0=1$. For example, each line below the center turns through $+\pi$, each line above through $-\pi$. Any configuration equal to it outside a disk has a finite bond degree list summing to one, since a large enclosing loop has that winding by uniform approximation to the exact radial field.

### 2. Three local core problems and upper gluing

Take the entire-grid $C(R)$ problem of Part II (fixed radial site values outside radius $R-2$). For $C_{\rm cont}(R)$ require total bond list $d_j={\bf1}_{j=0}$. For $C_{\rm bin}(R)$ require the nonzero entries, ordered along increasing $y$, to alternate starting and ending at $+1$. For $C_{\rm all}(R)$ require only the prescribed radial exterior. All three are nonempty by the radial example. Radial extension preserves the entire list, so
$$
 c_{\cal C}(R)=C_{\cal C}(R)-\pi\log R,\qquad
 c_{\cal C}(S)\le c_{\cal C}(R)+O(1/R)\quad(S\ge R).
$$
Their limits exist and are finite by comparison with the all-lift lower bound and radial upper bound.

In the cylinder upper construction place a positive core at $a_+=i(k+1/2)$ and its translated conjugate at $a_-=i/2$. Rotate the two copies separately by constant phases. These operations preserve or negate the complete degree lists and place the positive core's central bond at $j=k$. For $R\ll k$ the two lists have disjoint circular supports. The sampled exterior and collars have adjacent phase differences $O(1/R)$ and contain no zeros. In the contiguous case this gives the exact two prescribed degrees. In the binary case the two ordered lists concatenate into a cyclically alternating list and the moment equals $k\bmod N$ by translation. Part III, section 1 constructs the required real lift. Thus the same upper formula holds with each $C_{\cal C}$. Here the zero-sum projection never needs to preserve an auxiliary core's unprojected absolute phases.

### 3. Finding a common scale for all clusters

The lower proof must account for neutral satellites. A disk of zero total degree can carry nonzero individual bond degrees canceled by another disk arbitrarily far along $z$. Discarding all neutral disks when estimating the core costs would be invalid for prescribed lifts.

Use the bounded-disk conclusion of the leading proof, including all marked cells. There are $O(1)$ disks of bounded radii, with two degrees $+1,-1$ and the rest zero. Mark each by a representative point within bounded distance of its center with half-integer $y$. For the contiguous problem the representatives of the charged disks can be placed at the **exact** prescribed $y=k+1/2,1/2$ by a bounded adjustment. Indeed connect disks whenever their projected bond supports overlap. A connected component spans only bounded circular distance, as there are boundedly many disks of bounded radii. The two charged disks cannot belong to one component, since their circular distance is $k+O(1)$. Distinct components have disjoint bond lists. Each component of total degree $+1$ or $-1$ must therefore contain the unique prescribed bond of that sign. This proves the claimed bounded adjustment. For the other problems keep any such half-integer choices.

There is a common scale $k^{1/4}\le R\le\sqrt{k}$ with the following properties.

1. For every two representatives their full cylindrical distance and their circular $y$ distance separately are either $o(R)$ or $\gg R$ with ratio tending to infinity. Thus we can group by full closeness into spatial clusters, then by circular closeness into larger families. The two charged representatives lie in different circular families. Every spatial cluster has radius $o(R)$ about any of its representatives. Take the designated charged representative whenever available.
2. On $R/2<r<4R$ about each spatial cluster center there are no marked cells. The integrated energy there is $\pi\log8+o(1)$ for each of the two charged clusters and $o(1)$ for each neutral cluster.

Here is a simultaneous selection proof. Use candidates separated by factors of ten. For each of the boundedly many distances $D$ in (1), remove scales with $1/\log k\le D/R\le\log k$. Only $O(\log\log k)$ scales are lost, leaving order $\log k$. At each remaining scale the relations of being close are equivalence relations, since chaining boundedly many distances below $R/\log k$ cannot cross the forbidden range. The clean annuli follow. The sum over these scales of the two charged annular excesses over $\pi\log8-O(R^{-2})$ is bounded by the concentric charged-circle lower bound of Part II.

For the neutral annuli use the following stronger accounting. For each charged center integrate the charged-circle bound from a fixed sufficiently large radius to $k/4$, additionally omitting $[D/2,2D]$ for every positive full distance $D$ to another representative, as well as radii hitting a neutral disk. The lost logarithmic length is bounded by a constant depending only on the number and size of disks. These two disjoint charged sweeps still cost $2\pi\log k-O(1)$. Every selected neutral-center annulus, when that center is in a neutral spatial cluster, is disjoint from both sweeps because its distance $D$ to either charged center is $>R\log k$. Its radial range seen from that charged center lies inside $[D/2,2D]$. Thus the union of those neutral annuli costs $O(1)$. For any one representative the annuli at different scales are disjoint, so the sum of their energies over representatives and scales is bounded too. Choose one scale where the sum of all nonnegative excesses and neutral energies is $o(1)$. These arguments are uniform along any near-minimizing sequence.

### 4. Cutting, transplanting and keeping the degrees

Cut each spatial cluster separately from the original field. Preserve every site through radius $5R/4$. Taper the error from a rotated radial phase (degree $+1$ or $-1$), or from a constant (neutral), to zero by $7R/4$. The annular proof in §4 of Part II applies also with $\phi=0$ in the neutral case, since there the full clean annular energy is $o(1)$. A charged patch now has energy at most
$$
 E(B_R)+\pi\log2+o(1)
$$
through radius $2R$, and exact radial exterior. A neutral patch is constant outside $7R/4$ and its **entire** energy is at most $E(B_R)+o(1)$.

The collar cannot introduce a hidden bond winding. On the clean annulus write the phase as $\phi+\bar\chi+\lambda(\chi-\bar\chi)$ at the sites as in Part II. On every unit interval in $z$ along a bond touching the transition, the vertical difference of the error term has $L^2$ norm $o(1)$, and its $z$ derivative has $L^2$ norm $o(1)$ by the two site derivative bounds and the cutoff estimate. The estimates hold uniformly since the sum of squares over the enlarged annulus is $o(1)$. Choose the unit interval about the point in question, contained with its adjacent lines in the enlarged annulus. One-dimensional Sobolev control gives a uniform $o(1)$ pointwise bound on this difference. The radial part has local increment $O(1/R)$. Thus no new pair of sites is antipodal in the transition. Outside it the sites are either unchanged or exactly radial or constant. All original zero components inside the disk are unchanged, with a buffer larger than one unit. Each patch therefore retains its individual degree list.

Within each circular family, unwrap the $y$ coordinates about a chosen representative. This is possible on one chart since the family is $o(R)$ wide and $R\ll N$. Different families have disjoint projected lists. For a family containing a charged cluster, the sum of all individual lists in that family is the original cylinder list limited to the family. For the contiguous problem this is the single required degree, for the binary problem it is an alternating subsequence of consecutive nonzero entries, with first and last signs equal to the total degree. After conjugating the negative family and translating by an **integer** in $y$ and a real shift in $z$, each of the two charged families therefore has an admissible positive-core list in its respective class. The contiguous list is centered at $y=1/2$ by the special choice above. Entire families of zero net degree are unnecessary for this lower comparison.

To realize this list on one auxiliary plane, begin with the charged patch continued radially to infinity after removing its overall rotation. Each neutral patch of its circular family must be transplanted with **the same relative $y$**. Move it along $z$ only to a distance of order $R^2$ from the core, separating finitely many copies by at least $10R$. In a disk of radius $4R$ there the background radial phase has a smooth lift with gradient $O(R^{-2})$ and oscillation $O(1/R)$. Flatten it to its central value inside $3R$, leaving the exterior of $4R$ unchanged, with a smooth cutoff of gradient $O(1/R)$. All site derivatives and bond increments in the flattening collar are $O(R^{-2})$, so the total added energy of each such operation is $O(R^{-2})$. Rotate the neutral patch to match the constant background, and insert it inside $2R$. The constant buffer ensures there are no seam terms or additional zeros. The operation adds the neutral patch's energy and its exact bond list. It does not impose any boundary phase constraint on the charged core.

Take a radius $S$ large enough, of order $R^2$, that all transplants are well inside $S-2$. The intervening sampled radial field on $2R<r<S$ costs $\pi\log(S/(2R))+O(1/R)$ before the transplants. Thus for each charged family
$$
 C_{\cal C}(S)\le \sum_{\text{spatial clusters in family}}E(B_R)
                +\pi\log(S/R)+o(1).
$$
Since $S\to\infty$, the family's original disks cost at least $\pi\log R+c_{\cal C}-o(1)$. This uses the arbitrary real relocation only in the auxiliary core minimization, without moving any original field across the physical cylinder.

### 5. Exterior and conclusion

Use the exterior proof of §5 of Part II, removing all spatial-cluster disks of radius $R$ instead of bounded neutral holes. Their centers have mutual distances $>R\log k$. Thus the clipped calibration has gradient $O(1/(R\log k))$ near each neutral disk, by the logarithmic derivatives of the two hyperbolic sines and $R\log k\ll N$. Flattening it there with a $2R$ collar changes the integral of the squared gradient by $O(1/\log^2 k)=o(1)$ in total. The winding pairing is unchanged. The global gradient bound $O(1/R)$ and the associated $O(E/R^2)$ error persist. Consequently the exterior contributes at least $2\pi\log(D/R)-o(1)$. The two charged families together contribute $2\pi\log R+2c_{\cal C}-o(1)$; other disks have nonnegative energy. The separation argument and upper gluing give the stated formula in all three classes.

The proof concerns variational infima. No equality of the three core constants, choice of source overlap among winding sectors, or exchange of the large-charge and semiclassical limits has been assumed.

## IV. Positive finite-range interactions

**Result.** For fixed finite range $R$, fixed $J_d\ge0$ and $J_1>0$, let
$$
 E_J=\int_{\mathbb R}\sum_{j\bmod N}\left[
 \tfrac12|\sigma'_j|^2+
 \sum_{d=1}^R J_d(1-\cos(\sigma_{j+d}-\sigma_j))\right]dz ,
 \qquad \kappa=\sum_{d=1}^R d^2J_d .
$$
Under the preceding zero-sum, integral-lift and charge-$k$ conditions,
$$
                   \inf E_J=2\pi\sqrt\kappa\,\log k+O_J(1)
                   \qquad(1\le k\le N/2).
$$
The coefficient is uniform in $N$, without divisibility conditions. The finite-range extension uses locally labeled interpolants whose total energy descends to the cylinder. The proof below also explains which part of the energy can be reserved for the cores.

### Exact decomposition and upper comparison

Use $w=\sqrt\kappa\,z$, dots for $w$-derivatives and $c_d=d J_d/\sqrt\kappa$. Write $V_{j,d}=1-\cos(\sigma_{j+d}-\sigma_j)$. The allocation to the length-$d$ bond from $j$ in a unit $w$-interval $[l,l+1]$ is
$$
 E_{j,d,l}=c_d\int_l^{l+1}\left[
    \frac d4(|\dot\sigma_j|^2+|\dot\sigma_{j+d}|^2)+\frac{V_{j,d}}{d}
                   \right]dw .
$$
Summing over $j\bmod N,d,l$ gives $E_J$ exactly since $\sum d c_d=\sqrt\kappa$. This separates the nearest-neighbor energy $c_1 E_{\rm nn}$ in the rescaled coordinates.

For the upper bound, on each half of the usual nearest-neighbor contiguous-block extension in $w$ subtract its corresponding vacuum and call the difference $v$. Endpoint differences of the vacuum are integral multiples of $2\pi$. Therefore
$$
 \sum_j V_{j,d}\le\tfrac12\sum_j|v_{j+d}-v_j|^2
                  \le \tfrac{d^2}{2}\sum_j|v_{j+1}-v_j|^2 .
$$
The rescaled quadratic energy is bounded by $\sqrt\kappa$ times the unit nearest-neighbor quadratic energy, giving the desired upper bound.

### Lower comparison on the universal cover

On the lifted $(y,w)$-plane set $p_j=e^{i\sigma_{j\bmod N}(w)}$ for every $j\in\mathbb Z$. For each $d$ and $\alpha\in\mathbb Z/d\mathbb Z$, interpolate linearly between $p_j,p_{j+d}$ on $j\le y\le j+d$ with $j\equiv\alpha\pmod d$. Call this field $U_{d,\alpha}$, with $e_{d,\alpha}=\tfrac12|\nabla U_{d,\alpha}|^2$. For a whole interpolation rectangle the convexity and transverse derivative bounds give
$$
 c_d\int_{[j,j+d]\times[l,l+1]}e_{d,\alpha}\le E_{j,d,l}.
$$
Translation by $N$ permutes the $d$ fields: $U_{d,\alpha}(y+N,w)=U_{d,\alpha-N}(y,w)$. Thus $\sum_\alpha e_{d,\alpha}$ is periodic. Its integral over a fundamental strip equals the sum of the energies of full interpolation rectangles for $j=0,\ldots,N-1$, since a periodic sum of their translated densities tiles the integral even where rectangles overlap. In particular $\sum_{d,\alpha}c_d e_{d,\alpha}$ is a globally defined density bounded in integral by $E_J$. Individual circles on embedded disks lift to closed circles with fixed labels.

### Enlarged cores and equal degrees

Use the nearest-neighbour field $U_{1,0}$ in $(y,w)$. Mark a unit cell whenever the chord $|p_{j+1}-p_j|$ reaches $\eta=1/(4R)$ on its closure. Let $B$ count the cells and $E_0$ be their actual allocated nearest-neighbour energy. Each such cell costs at least a constant times $c_1\eta^2$. Indeed $\|p_{j+1}-p_j\|_\infty$ is at most the sum of its $L^2$ norm and the $L^2$ norm of its derivative on that unit interval, each bounded by the energy formula above. The complete nonzero transitions of Part I cost at least $c_1\pi/\sqrt3$ each. Hence their number $D$ and $B$ are both bounded by $C_J E_0$. The signed moment remains $-k\bmod N$ with the transition convention of Part I.

Start with radius $r_0=2R+2$ about every bad-cell center. If $r_0 B<k/(2D)$, merge and grow until total radius $k/(2D)$ as before. On each growing circle every nearest-neighbor bond at the same $w$ between any endpoint of an interpolant through $y$ and $\lfloor y\rfloor$ has length in phase space less than $\eta$. Indeed any offending unit cell would have its center within $r_0$ of this circle point, contradicting the strict interior covering of all such neighborhoods by the growing union. This applies also at integer $w$ by using closed cells. Each interpolation endpoint is at most $R$ nearest-neighbor steps from $\lfloor y\rfloor$. Consequently all the $U_{d,\alpha}$, including $U_{1,0}$, lie within $1/4$ of $p_{\lfloor y\rfloor}$ at that point. The straight homotopy from $U_{1,0}$ to any $U_{d,\alpha}$ is continuous and misses zero on the lifted circle. The comparison point $p_{\lfloor y\rfloor}$ need not vary continuously. Every sheet on a charged circle therefore has the same nonzero degree and modulus at least $3/4$.

For each sheet, with interpolation fraction $t=(y-j)/d$,
$$
 1-|U_{d,\alpha}|^2=t(1-t)d^2|\partial_y U_{d,\alpha}|^2
                      \le d^2 e_{d,\alpha}/2.
$$
Thus $|U_{d,\alpha}|^{-2}\le1+2d^2e_{d,\alpha}$. Applying the previous circle inequality individually gives for a charged circle of radius $r$,
$$
 r\int_{\partial B_r}e_{d,\alpha}
    \ge\frac{2\pi}{1+\sqrt{1+4d^2/r^2}}
    \ge\pi(1-d^2/r^2).
$$
Weight by $c_d$ and sum over the $d$ sheets to obtain $\pi\sqrt\kappa(1-R^2/r^2)$ as a lower bound. At each growth time at least two circles are charged by the same moment argument. Their radii are at least $r_0 e^t$ at logarithmic time $t$.

The nearest-neighbor part of the swept energy avoids the reserved cells. The other parts are bounded by their full separate allocations, so there is no double counting even for a long bond that crosses a bad cell. Integrating gives
$$
 E_J\ge E_0+2\pi\sqrt\kappa\log\frac{k}{2D r_0 B}
               -\pi\sqrt\kappa\,R^2/r_0^2 .
$$
When $r_0B\ge k/(2D)$ this inequality follows directly from $E_J\ge E_0$. Finally $B,D\le C_J E_0$ and $E_0-4\pi\sqrt\kappa\log E_0$ is bounded below. This proves the claimed uniform error. A vanishing nearest-neighbor coupling would require a new mechanism for controlling relative sheet phases. The estimate here is for fixed couplings and finite $R$.

## V. A uniform crossover when the kinetic term runs

The equal-stiffness approximation can be nonuniform as the number of colours increases. Consider the same cyclic potential with a translation-invariant quadratic kinetic term. Work in units where the potential coefficient and the reference stiffness are one. On the mean-zero hyperplane assume a real positive circulant $K_N$ with Fourier symbol satisfying
$$
 K_N(p)^{-1}=1+\alpha\log\frac1{\sin(\pi p/N)}+\epsilon_N(p),
 \qquad |\epsilon_N(p)|\le C\alpha,\qquad K_N(p)^{-1}\ge c>0
$$
for $1\le p<N$ and $0\le\alpha\le\alpha_0$, with fixed $c,C,\alpha_0$. Replace the kinetic energy per unit $z$ by $\dot\sigma^T K_N\dot\sigma/2$. Then for $1\le k\le N/2$ the infimum over all lifts satisfies
$$
 \boxed{T_{k,N}=2\pi\int_0^{\log k}\frac{dt}{\sqrt{1+\alpha t}}+O(1)
 =\frac{4\pi\log k}{1+\sqrt{1+\alpha\log k}}+O(1).}
$$
The error is uniform also in $\alpha$. The upper profile has a contiguous lift. Consequently the result holds for that lift separately. At fixed $\alpha>0$ the leading term is $4\pi\sqrt{\log k/\alpha}$. If $\alpha\log k\to0$, the leading term is $2\pi\log k$. At a finite nonzero limit of $\alpha\log k$, the formula interpolates between the two regimes. This is a theorem for the stipulated functional. Higher harmonics or a different momentum dependence require their own estimates.

### Upper bound with the same lift

The harmonic trial now uses exponents $2\sin(\pi p/N)/\sqrt{K_N(p)}$ in the two half-lines. Thus
$$
 E\le\frac{2\pi^2}N\sum_{p=1}^{N-1}
 \frac{\sin^2(\pi pk/N)}{\sin(\pi p/N)}\sqrt{K_N(p)}.
$$
Restrict by symmetry to $p\le N/2$. Replacing $1/\sin(\pi p/N)$ by $N/(\pi p)$ costs $O(1)$ after summation, since the error before the prefactor is $O(p/N)$. Replace $\sqrt{K_N(p)}$ by $[1+\alpha(A+\log(N/p))]^{-1/2}$ with $A\ge1$ fixed. The difference is bounded by $C'\alpha[1+\alpha\log(N/p)]^{-3/2}$ using the positive lower bound and the mean value theorem. The sum against $1/p$ is uniformly bounded by splitting into dyadic intervals and comparing with the integral of $\alpha(1+\alpha t)^{-3/2}$.

Below $N/k$ use $\sin^2(\pi pk/N)\le(\pi pk/N)^2$. Above $N/k$ replace $\sin^2$ by $1/2$ at cost $O(1)$ using partial summation, the decreasing weight and the $O(N/k)$ geometric-sum bound for the oscillatory part. For $k\ge2$ the remaining integral gives
$$
 2\pi\int_{\log 2}^{\log k}\frac{dt}{\sqrt{1+\alpha(A+t)}}+O(1).
$$
A bounded shift in either endpoint costs only $O(1)$. The case $k=1$ is bounded directly.

### Localizing a nonlocal kinetic energy

Mark $J\ge1$ sites of the discrete circle, allowing repetitions. Set $R_j=1+\min_a\operatorname{dist}(j,j_a)$. There are uniform constants $C_0,C_1$ such that
$$
 v^T K_N v\ge\sum_j\frac{|v_j|^2}{D_j},\qquad
 D_j=1+\alpha[C_0+C_1\log(2+J)+\log R_j]                         \tag{R1}
$$
for mean-zero $v$. The coefficient of the distance logarithm here is essential.

Extend $K_N^{-1}$ by the eigenvalue one at momentum zero. A quadratic-form majorant is $I+\alpha(C'I+H)$, where
$$
 (H w)_j=\sum_{l=1}^{\lfloor N/2\rfloor}\frac{w_{j+l}+w_{j-l}}{2l}.
$$
Indeed, the Fourier symbol of $H$ is the partial cosine series for $-\log(2\sin(\pi p/N))$. The truncation error for nonzero momentum is uniformly bounded by partial summation since $N\sin(\pi p/N)$ is bounded below. At zero its symbol is positive. The possible repeated antipodal site is counted by the formula.

Choose $w_j=R_j^{-\gamma}$ with $\gamma=\min(1/2,1/\log(2+J))$. For $l<R_j/2$ each ratio $w_{j\pm l}/w_j$ is at most $1+C l/R_j$. This part of $(Hw)_j/w_j$ costs at most $\log R_j+C$. In a dyadic range $M\le l<2M$ with $M$ comparable to or larger than $R_j/2$, the two lists of neighbors have combined size $O(M)$ and multiplicity at most two. At most $C J u$ entries have $R\le u$, so their weights sum to at most $C J^\gamma M^{1-\gamma}$ by ordering the distances. Thus the far contribution is bounded by
$$
 C J^\gamma\sum_M (R_j/M)^\gamma
      \le C' J^\gamma/\gamma\le C''\log(2+J).
$$
All constants here are independent of $\gamma$. Apply $2|v_i v_j|\le |v_i|^2 w_j/w_i+|v_j|^2 w_i/w_j$ to the nonnegative entries of $H$. This gives the diagonal majorant for the inverse. Inverting positive matrices on the full circle and restricting to mean-zero vectors proves (R1).

### Expanding ellipses and the uniform error

Use exactly the bad unit cells of the local proof. In this section $J$ denotes their number, $D$ the number of complete nonzero transitions in Part I, counted before cancellations, never the number of pointwise crossings. At any fixed $N$ there are finitely many bad cells by the endpoint limits. Mark their left sites, with repetitions. For $y=j+s$, $0\le s\le1$, use the single fixed density
$$
 e_*=\tfrac12\left((1-s)|\dot\sigma_j|^2/D_j+
          s|\dot\sigma_{j+1}|^2/D_{j+1}\right)+1-\cos\delta_j .
$$
By (R1) its integral is at most the energy. Let $B$ be the integral on the bad cells, and set $P=1+\log(2+J)$. Both endpoint denominators of such cells are at most $C P$. Thus their integrated density controls
$\int[|\dot\delta_j|^2/(C'P)+1-\cos\delta_j]\,dz$ on the unit interval. The cost is at least $c'/\sqrt P$: either the phase distance stays above $\pi/3$ or it traverses from $\pi/3$ to $2\pi/3$, when the arithmetic-geometric mean gives the bound. Applying the same estimate to each nonzero transition, all of which run inside the bad cells, gives
$$
 J+D\le C B\sqrt P.
$$

Put $L_0=1+\alpha[A_0+A_1\log(2+J)]$ and $L(t)=L_0+\alpha t$ with large fixed constants and $L_0>\alpha$. Start with circles of radius $2\sqrt{L_0}$ over the cell centers in coordinates $(y,\sqrt{L_0}z)$. Grow the radii exponentially in $t$, now in the instantaneous coordinates $(y,\sqrt{L(t)}z)$. Keep physical centers fixed between mergers. Merge touching disks in this metric, using the sum of the radii. Both physical semiaxes increase. The total radius is $S(t)=2J\sqrt{L_0}e^t$ and we stop at
$$
 t_*=\left[\log\frac{k}{4DJ\sqrt{L_0}}\right]_+ .
$$
When $t_*=0$ simply retain the core bound. Otherwise all disks stay embedded. The argument using the center-class moment in $y$ still forces at least two charged disks at regular times.

Each moving boundary is within horizontal distance $2S(t)+2$ of some mark, since its disk contains a marked cell. Thus $D_j,D_{j+1}\le L(t)$ there, on choosing $A_0,A_1$ to dominate $C_0+C_1\log(2+J)+\log(3+4J\sqrt{L_0})$ by $A_0+A_1\log(2+J)$. This is possible uniformly since $\alpha$ is bounded and the logarithm of $L_0$ grows sublinearly in the bracket defining it. Therefore $e_*$ dominates the half-Dirichlet density in the frozen coordinates by linear interpolation, and $1-|U|^2\le e_*/2$. On a charged circle of radius $r$ the local Cauchy bound still gives $r\int e_*\,ds_{L(t)}\ge\pi(1-r^{-2})$.

In the original coordinates the area Jacobian of the moving boundary
$(r\cos\varphi,r\sin\varphi/\sqrt{L(t)})$ with respect to $(t,\varphi)$ is
$$
 \frac{r^2}{\sqrt{L(t)}}\left(1-\frac{\alpha\sin^2\varphi}{2L(t)}\right).
$$
Keep two charged circles per stage, at radii at least $e^t$. Integrating the **fixed** density on their disjoint sweeps and the bad cells gives
$$
 E\ge B+2\pi\int_0^{t_*}
 (1-e^{-2t})(1-\alpha/(2L(t)))\,\frac{dt}{\sqrt{L(t)}}
 \ge B+2\pi\int_0^{t_*}\frac{dt}{\sqrt{L(t)}}-C.
$$
The correction is uniform since the integral of $\alpha/(2L^{3/2})$ is at most one. Replacing the last integral by the desired one costs at most
$$
 A_0+A_1\log(2+J)+\log(4DJ\sqrt{L_0}).
$$
Indeed the initial shift of the interval and the missing time at the end cost at most their lengths. From $J+D\le C B\sqrt P$ we have $\log(2+J)+\log(2+D)\le C'+C''\log(2+B)$. The positive core term absorbs the entire loss up to a uniform constant. This proves the claimed crossover and bounds $B$ uniformly on sequences with bounded excess.

### The two extensions together

For the fixed finite-range potential of Part IV the crossover formula acquires exactly the same prefactor $\sqrt{\kappa}$ as there. To see the lower bound use $w=\sqrt\kappa z$ and apply (R1) to the kinetic term. On each interpolation rectangle of Part IV replace the two squared endpoint velocities in the energy allocation by $|\dot\sigma_j|^2/D_j$ and $|\dot\sigma_{j+d}|^2/D_{j+d}$. Within the bond the kinetic density uses the linear weights of the endpoints. Choose the enlarged bad-cell set from Part IV, mark its nearest-neighbor bond positions and start at radius $(2R+2)\sqrt{L_0}$. Its nearest-neighbor share alone controls the number of cells and complete transitions by $CB\sqrt{1+\log(2+J)}$, with constants depending on all fixed couplings and the range. Reset $t_*=[\log(k/(2D J(2R+2)\sqrt{L_0}))]_+$ for this enlarged initial radius. The lower threshold for marking cells is fixed and strictly positive.

On every moving ellipse the endpoint sites of every interpolant are within $2S(t)+R+2$ of some mark, so their denominators are at most $L(t)$ after increasing the constants. The good-circle homotopy in Part IV applies to each of the $d$ sheets in the instantaneous coordinates. The Jacobian calculation above and the same summation of the $c_d$ give the lower coefficient $2\pi\sqrt\kappa$ in front of the crossover integral. The upper bound follows from the quadratic potential comparison of Part IV using the harmonic trial of Part V in $w$. The estimate is for fixed couplings and range, with no assertion of uniformity as $J_1$ goes to zero.

## VI. Which Wilson sources see the law?

**Result.** In the leading Abelian trace approximation every irreducible $SU(N)$ source of nonzero center charge $k$ sees the same leading growth of the minimum over its weights. This statement needs no screening assumption. In the equal-stiffness problem the geometry also bounds the number of root charges needed to pass from an antisymmetric weight to any lift within bounded excess of the unrestricted infimum. The physical energy of that screening cloud is a separate question.

Take the center-symmetric holonomy on a small spatial circle of circumference $\ell$ and a nonwinding Wilson rectangle in two large directions. The normal coordinate of the reduced kink is the remaining large coordinate. The cyclic index labels holonomy eigenvalues. In the [leading dual description](https://arxiv.org/pdf/0803.0344#page=23) a weight $\mu$ prescribes a jump $2\pi\mu$ in a lift of the dual photons. At zero angle, with a common stiffness $K$ and monopole coefficient $\zeta$ as in the [three-color example](https://github.com/arivero/qcdstring/blob/97dbd34aa37b9baeda91cf35ad6e9d5fad17cd79/outputs/2025-where-the-flux-lives/gap-and-tension.md#geometry-and-classical-charge), the predicted physical tension is $\sqrt{K\zeta}$ times the dimensionless infimum. We distinguish the following choices.

* A specified weight fixes the whole lift. The contiguous block $\mu_k=\mathbf1_{[1,k]}-k\mathbf1/N$ is one such choice.
* The trace of the rank-$k$ antisymmetric representation sums over all binary subsets of size $k$. The cyclic potential need only respect cyclic permutations and reflection. Arbitrary permutations of the occupied sites at **fixed holonomy ordering** need not have equal energies.
* All integer lifts of center charge $k$ form $\mu_k+\Lambda_{\rm root}$. Indeed a common integer shift brings $\sum n_j$ to $k$. The resulting difference of two lifts is an integer vector of zero sum, generated by $e_i-e_j$.

**Representation lemma.** Every irreducible representation $R$ of charge $k$ contains *every* weight of the antisymmetric representation. Write its highest weight as $\lambda-\bar\lambda\mathbf1$ in integer row lengths with $\sum\lambda_i=hN+k$, $0\le k<N$. If two entries of a present weight differ by at least two, transfer one unit from the larger to the smaller. This is a weight again. In the $SU(2)$ subgroup for those two indices the original weight has positive Cartan eigenvalue, so the lowering operator cannot annihilate it. Each step strictly decreases the sum of squares of the integer entries and preserves the sum. At termination the entries are $h+1$ on $k$ sites and $h$ elsewhere. Subtract the mean and use Weyl invariance of the weight set to get all binary placements.

Write $T^R$ for the minimum of the fixed-lift infima over the weights of $R$. Thus

$$
 T^{\rm all}_{k,N}\le T^R\le T^{\rm bin}_{k,N}\le T^{\rm cont}_{k,N}.
$$

The all-lift lower bound and contiguous upper trial squeeze every $T^R$ to $2\pi\log s+O(1)$ for $s=\min(k,N-k)$, or $(4\pi/\sqrt\alpha)\sqrt{\log s}+O(1)$ for fixed $\alpha>0$ in Part V. For $k=0$ the same argument gives the zero weight. The squeeze alone does not determine a common additive constant. A normalized trace with positive multiplicities and nonvanishing semiclassical contributions $e^{-\mathcal A\sigma_\mu+o(\mathcal A)}$ selects this minimum at fixed $N,R$ as the area $\mathcal A$ tends to infinity with subextensive perimeter costs. A fixed individual weight can behave very differently. For example $n=(k,0,\ldots,0)$ winds one bond $k$ times. The inequality $\frac12\sum_j\dot\sigma_j^2\ge\dot\delta^2/4$ on that bond and its cosine potential give cost at least $4\sqrt2\,k$ in the equal-stiffness model.

### How much root screening is needed?

In the equal-stiffness theory let $s\to\infty$ and consider any sequence of profiles with energy $\le2\pi\log s+C$ for fixed $C$. Normalize $\sum n_j=k$. Up to conjugation take $k\le N/2$. The bounded-cluster conclusion gives a bounded number of clusters of bounded diameter and total absolute charge, two of net charges $+1,-1$ and the rest neutral. Orient the charges to sum to $n_{j+1}-n_j$ on each bond. Collapse the charge list of each cluster onto one of its bonds. Each unit moved from one bond to another in the same cluster changes the integrated site heights by a signed unit on a bounded arc between those bonds. This preserves the circular difference relation and changes the heights by a total $\ell^1$ cost $O_C(1)$, even for arcs crossing the origin. Neutral clusters disappear. The resulting integer profile is $h\mathbf1+\mathbf1_I$ for an oriented contiguous arc $I$, with

$$
 hN+|I|=k+O_C(1).
$$

Since both $k$ and $N-k$ diverge, $h=0$. Adjust one end of the arc by $O_C(1)$ sites to get a block $I_k$ of length $k$. Hence $\|n-\mathbf1_{I_k}\|_1=O_C(1)$. The difference has zero sum, so pairing positive and negative units expresses it as a sum of $\tfrac12\|n-\mathbf1_{I_k}\|_1$ roots. This argument uses bounded cluster diameters, beyond a bound on the number of cores. It says nothing about a particular fixed noncontiguous source.

Off-diagonal gauge bosons carry root charges. The root count bounds the required change of Cartan label starting from a weight already in the trace. The lightest perturbative mass for a specified root is $2\pi\min(|i-j|,N-|i-j|)/(N\ell)$ in the center-symmetric background. Even one root may span a finite fraction of the color cycle. A bounded number of roots gives no uniform bound in units of the lightest $W$ mass. At fixed $N$ a finite endpoint dressing can change the asymptotic area coefficient if the lower channel is accessible. For two idealized levels $\sigma_a R$ and $\sigma_b R+2E_{\rm end}$ with $\sigma_a>\sigma_b$, their crossing is at $R=2E_{\rm end}/(\sigma_a-\sigma_b)$. Overlaps and mixing must also be resolved. If the heavy fields are removed without matching dressed line operators, only the bare trace argument follows. Identification of the fully screened Wilson coefficient with $T^{\rm all}$ requires access to the relevant sectors, nonzero overlaps and control of the effective action. Adjoint screening preserves center charge. Dynamical fundamentals would change this experiment.

### Limits and a scale test

At fixed $N$ the Hessian gives $m_p=2\sqrt{\zeta/K}\sin(\pi p/N)$ for the local action, $1\le p<N$. With dimensionless kinetic weights the dispersion in the corresponding mass units is $2\sin(\pi p/N)/\sqrt{K_N(p)}$. The least local mass therefore falls like $1/N$ in those units. For fixed $\alpha>0$ under the running assumptions the least mass is of order $\sqrt{\log N}/N$. A mode at nonzero cyclic momentum transforms under the center associated with the small circle. A local center-neutral vacuum probe cannot create that mode alone. An opposite pair is allowed by this selection rule. These masses neither establish a uniform neutral mass gap nor measure a twisted electric-flux energy.

Take the large-loop limit for each finite theory, with transverse sizes large enough to resolve the soft modes. Hold $N\ell\Lambda\ll1$ for semiclassical control, so $m_W=2\pi/(N\ell)$ is high compared with the dual-photon band. Growing $N$ at fixed $\ell$ eventually leaves this regime. Even at fixed small $N\ell\Lambda$, [the one-loop kinetic calculation for massive adjoint stabilization](https://arxiv.org/pdf/2205.04854#page=8) motivates nonuniform corrections at small cyclic momentum. The two variational laws concern specified actions. Neither stipulates the full gauge asymptotic. For example, a uniform relative quadratic-form error $\epsilon$ changes an equal-stiffness tension by at most $O(\epsilon\log s)$ in normalized units, by squeezing between constant stiffnesses $1\pm\epsilon$ and rescaling $z$. A sufficient tolerance for a universal additive shape is $\epsilon\log s=o(1)$ together with analogous potential and source control. The weak-coupling and large-charge limits require a specified trajectory.

For any class with the stated charge-independent core constant, take $4\mid N$ and compare charges $N/2$ and $N/4$ at the same parameters. In the equal-stiffness action the difference in normalized tensions tends to $\pi\log2$ while their ratio tends to one. The two leading laws alone also give a discriminating comparison without the core constants. At common $N$ compare charges $\lfloor\sqrt N\rfloor$ and $\lfloor N/2\rfloor$. In that order the tension ratio tends to $1/2$ for the local action and $1/\sqrt2$ for the running action. A sine law or square-root Casimir extrapolation would give zero. This compares growing charges, distinct from a fixed-$k$ large-$N$ expansion.

## VII. The width and the vacuum scale

**Result.** In the cyclic cosine action, almost all the classical tension fits in two normal intervals short compared with the inverse lightest mass. The fraction in the best such intervals of width $k^\theta$ approaches $\theta$ at equal stiffness and $\sqrt\theta$ in the fixed running regime. The crossover is explicit below. At equal stiffness a sharper result distinguishes this concentration from the width of the softest mode. For $k/N\to\nu\in(0,1/2]$, the neutral intensity of the first cyclic Fourier pair has an exponential profile on the full scale $1/m_1$, even though it carries only $\sin^2(\pi\nu)/\log k$ of the tension to leading order. These are intrinsic normal profiles of the classical saddle, before averaging over the position of a fluctuating string.

### 1. Which bulk scale?

Use the charge conjugation convention $1\le k\le N/2$, $k\to\infty$, and write $m_*=\sqrt{\zeta/K}$, $z=m_* z_{\rm phys}$ and $\Sigma_k=\sqrt{K\zeta}\,T_{k,N}$. Assume the same kinetic coefficient in all three noncompact directions when interpreting inverse lengths as masses, and the nearest-neighbour cosine throughout this part. If $K_N^{-1}$ is the dimensionless inverse kinetic symbol of the crossover calculation, then
$$
 \mu_p=2\sin(\pi p/N)\sqrt{K_N(p)^{-1}},\qquad m_p=m_*\mu_p .
$$
For every fixed $p>0$ the hypotheses give, uniformly in the allowed $\alpha$,
$$
 \mu_p=\frac{2\pi p}{N}\sqrt{1+\alpha\log N}\,[1+o(1)] .
$$
Indeed the bounded logarithmic shift costs a relative $O_p(\alpha/(1+\alpha\log N))$. For $2\le p\le\sqrt N$ the logarithm in $K_N(p)^{-1}$ is at least $\tfrac12\log N-O(1)$ and the sine ratio is $p(1+o(1))$. For $\sqrt N<p\le N/2$ use $K_N(p)^{-1}\ge c$. Thus $\mu_1=\mu_{N-1}$ gives the lightest Hessian mass for large N. The corresponding charge-dependent comparison is
$$
 \boxed{\quad
 \frac{m_1^2}{\Sigma_k}
 =\frac{\sqrt\zeta}{K^{3/2}}\,
 \frac{\pi(1+\alpha\log N)(1+\sqrt{1+\alpha\log k})}{N^2\log k}
 [1+o(1)] .\quad}
$$
This uses the uniform crossover tension, including its bounded additive error. The prefactor can vary along the gauge trajectory. In particular a shrinking scale in units of $m_*$ alone does not determine the absolute scale in four-dimensional units.

The small-circle center cyclically permutes the Cartan entries. A mode with index $p\ne0$ has character $p$ or $-p$ according to Fourier convention. For example $\operatorname{tr}(\Omega^p F_{ab})$ with both factors based at the same point is gauge invariant and winds the small circle. At the center-symmetric holonomy its leading Cartan term is a Fourier component of the Abelian field strength, dual to a derivative of the corresponding mode. A suitable polarization or nonzero momentum is required. This is a charged probe. The neutral trace of a nonwinding loop cannot have a nonzero expectation with just one such insertion in a center-invariant vacuum. A subtracted bilinear in the opposite characters can detect its intensity, subject to operator matching. In the Gaussian reduced theory a concrete neutral cyclic scalar is the quadratic part of $\sum_j(1-\cos\delta_j)$, namely $\tfrac12\sum_{p\ne0}4\sin^2(\pi p/N)|\hat\sigma_p|^2$. Its connected two-point function has nonzero pair weight starting at $2m_1$ at each finite $N$ for the first pair. It gives the full Gaussian edge for sufficiently large $N$. This follows by Wick contraction and the strictly positive coefficient for the first pair. It need not survive with a uniform residue at large N. Interactions, bound states and the matching of a particular neutral probe can change the observed edge.

A cut inserted in the transfer trace and Fourier analysis of its powers resolve the electric characters [as in YM-gap, twisted purity §§1–2](https://github.com/arivero/ym-gap/blob/964b96c642c00fb0e91bdd75734d855efbc4b54e/notes/twisted-purity.md). A genuine winding probe with single-mode overlap does test its small-circle electric sector. A Hessian eigenvalue alone does not measure a twisted trace or establish the bottom of that entire sector. It is not the static slope of the nonwinding fundamental rectangle, nor a prediction for the energy of a long torelon. [The sector comparison](https://github.com/arivero/ym-gap/blob/964b96c642c00fb0e91bdd75734d855efbc4b54e/notes/flux-and-gap.md#3-neutral-and-charged-sectors) supplies the direct distinction. [YM-gap #14](https://github.com/arivero/ym-gap/issues/14) is the relevant physics question. [YM-gap #7](https://github.com/arivero/ym-gap/issues/7) supplies the character-projector convention only. Its 27-sector finite-table estimate is a different experiment.

### 2. A normal profile from annular saturation

This deduction uses the bounded-core and growing-disk estimates of Parts I and V. It applies to any sequence with bounded additive excess over the two-term integral bound in the sense
$$
 E\le2\pi I(\log k)+O(1),\qquad I(t)=\int_0^t\frac{du}{\sqrt{1+\alpha u}} .
$$
Write $e(z)$ for the actual integrand of E after summing over the color sites. For $0<\theta<1$ let $P_2(\theta)$ be the supremum of $\int_A e(z)\,dz/E$ over unions A of two normal intervals, each of length $k^\theta$. Then, uniformly in the allowed running strength,
$$
 \boxed{\quad P_2(\theta)=\frac{I(\theta\log k)}{I(\log k)}+o(1)
 =\frac{\sqrt{1+\theta u}-1}{\sqrt{1+u}-1}+o(1),
 \qquad u=\alpha\log k .\quad}
$$
At $u=0$ use the continuous value $\theta$. At $u\to\infty$ the fraction tends to $\sqrt\theta$. Constant multiples of the lengths give the same result. Two intervals allow the two defect centers to be displaced in the physical normal direction.

**Lower estimate.** In the notation of the crossover proof the numbers of marks and transitions stay bounded. The growth stops at $\log k+O(1)$, $L(t)=1+\alpha(t+O(1))$ and $dt/\sqrt{L(t)}$ integrates to $I(t)+O(1)$. The degree sum in absolute value is nonincreasing under mergers and at least two. If greater than two, for sufficiently late times the angular energy is bounded below by $2\pi+c_0$ in the frozen metric before the Jacobian factor, with $c_0>0$. Indeed either at least three circles carry charge or one has absolute degree at least two along with another charged circle. The degree-$d$ angular bound is $2\pi d^2/(1+\sqrt{1+4d^2/r^2})$. The integrated Jacobian correction is bounded. Since $I(t)$ tends to infinity uniformly in $\alpha$, bounded excess forces exactly two charged disks after some uniformly bounded growth time. Thereafter charged descendants remain distinct and contain the earlier charged sweeps, including after merging with neutral disks. At $t=\theta\log k-C$ with C sufficiently large, both disks project to normal intervals of length at most $k^\theta$, since their radii are $O(e^t)$ and the normal semiaxis is $r/\sqrt{L(t)}$. Their combined swept energy is at least $2\pi I(\theta\log k)-O(1)$. The localized density $e_*$ integrates in the circular direction to at most $e(z)$ **at each z**, since the quadratic-form comparison holds at each z.

**Upper estimate.** Remove an arbitrary such union A. Set $t_0=\theta\log k+2\log\log k$. On every charged moving circle at $t\ge t_0$ the removed fraction of angle is $o(1)$ uniformly, since the normal coordinate equals $z_c+r\sin\varphi/\sqrt{L(t)}$ and the preimage fraction is at most $C(k^\theta\sqrt{L(t)}/r)^{1/2}$. The square root also covers tangency. Use the actual fixed interpolation density $e_*$, put $H=r\int_{\rm circle} e_* ds_L$, and $H_o$ for the part outside A. Cauchy on the two arcs separately gives, with $f$ the removed angular fraction,
$$
 2\pi\le\sqrt{2H_o(2\pi+2H/r^2)}+\sqrt{16\pi f H}.
$$
Here $|U|^{-2}\le1+2e_*$ on the retained arcs and $|U|^{-2}\le4$ on the others. Sum over the two circles and integrate with measure $dt/\sqrt{L(t)}$ on $[t_0,t_*]$. Its total counting both circles is $W=2[I(\log k)-I(\theta\log k)]+o(I(\log k))$. Disjoint sweeps and the Jacobian lower factor $1-\alpha/(2L)\ge1/2$ give $\int H=O(I(\log k))$. Hence $\int H/r^2=o(I(\log k))$, and the second square root integrates to $o(I(\log k))$. Cauchy in time on the first gives $\int H_o\ge\pi W-o(I(\log k))$. Restoring the area Jacobian changes this by $o(I(\log k))$ since $\alpha/L(t)\le1/t_0$. This gives the required lower bound outside every A.

Consequently any fixed fraction strictly below one fits in two intervals whose individual lengths times $\mu_1$ tend to zero. The same holds relative to the inverse Gaussian neutral edge $1/(2m_1)$ and all fixed-p single-mode lengths. No fixed nonzero fraction fits in two intervals of bounded length in $m_*^{-1}$ units, by letting $\theta$ decrease to zero. Thus a heavy probe sensitive only to modes of mass comparable to $m_*$ need not see a thin string. In the equal-stiffness theory, if the sharp core comparison gives a real center separation $o(k)$ on an $o(1)$-minimizing sequence, both intervals can be enclosed in **one** interval of length $o(k)$ for each prescribed fraction below one. This last assertion uses the sharper position bound, not only the logarithmic law.

### 3. A wide, measurable component in the thin-energy limit

In the equal-stiffness problem require $E\le 2\pi\log k+O(1)$. Suppose $k/N\to\nu\in(0,1/2]$, the separation in $z$ of the two charged clusters is $o(k)$, and the excess over the specified lift infimum is $o(1)$. These assumptions hold for a contiguous lift sequence under Part III for profiles with vanishing excess. Use unitary discrete Fourier transforms with $d_p=e^{2\pi i p/N}-1$, $\mu_p=|d_p|$. For each fixed positive p the normalized pair of conjugate frequencies in the kinetic energy contributes $|\partial_z\hat\sigma_p|^2$. This quantity is invariant under cyclic shifts. Center the real coordinate at one charged disk, $z_0$. In the scaled variable $x=\mu_p(z-z_0)$,
$$
 \boxed{\quad |\partial_z\hat\sigma_p|^2 dz
 \ \longrightarrow\ \frac{2\pi}{p}\sin^2(\pi p\nu)e^{-2|x|}dx \quad}
$$
in total variation after the indicated rescaling. This is not a statement about the far tail at fixed $N$. In particular the first pair's kinetic energy contributes asymptotically $\sin^2(\pi\nu)/\log k$ of the whole tension. Of this pair contribution a fraction $e^{-2a}$ lies outside $|z-z_0|\le a/\mu_1$ for every fixed $a>0$, up to $o(1)$. The physical exponent there is $2m_1$. This observable has a broad component even as the energy fraction carried by that component decreases.

**Derivation.** On each bond write $\delta=2\pi n+r+\sin\delta$, where $n$ tracks the nearest branch, switching once in each nonzero transition and staying on its original side in a return interval. At any ambiguity inside such a component the discrepancy $|\delta-2\pi n|$ is at most $4\pi/3$. Thus $|r|\le C(1-\cos\delta)$ and $\sum_j\int |r_j|\,dz=O(\log k)$. Write $v$ for the final lift. Let $\mathcal R$ be the first variation of the energy. Its norm dual to $\|\eta\|_L^2=\int(|\dot\eta|^2+|d\eta|^2)dz$ on mean-zero tests is $o(1)$, since for compact variations
$$
 E(\sigma+\eta)\le E(\sigma)+\mathcal R(\eta)+\tfrac12\|\eta\|_L^2.
$$
Optimize along each test using the $o(1)$ excess. This avoids an existence assumption for exact minimizers.

In Fourier mode p the distributional equation is
$$
 (-\partial_z^2+\mu_p^2)\hat\sigma_p
 =\overline d_p(2\pi\hat n_p+\hat r_p)+\hat{\mathcal R}_p .
$$
Put $G_p(z)=e^{-\mu_p|z|}/(2\mu_p)$. The derivative from the residual has $L^2$ norm $o(1)$ by the dual norm above. The $r$ term contributes at most $\mu_p\|G_p'\|_2\|\hat r_p\|_1=O(\log k/N)$ in $L^2$ for fixed p. The remaining derivative is
$$
 \frac{2\pi\overline d_p}{\sqrt N}\sum_a q_a e^{-2\pi i p j_a/N}G_p(z-z_a),
$$
with signed transitions $q_a$ on bonds $j_a$ at times $z_a$. The formula follows by differentiating $n$, whose derivative is the finite signed sum of switches. No growing homogeneous solution is compatible with the endpoint limits.

The bounded clusters of the core argument let us collapse the charges within each disk at $o(1)$ cost in this derivative norm. A displacement of bounded length changes $G_p$ in $L^2$ by at most that displacement times $\|G_p'\|_2$, and a bounded change of bond shifts its phase by $O(1/N)$. Since $\|G_p\|_2=1/(2\mu_p^{3/2})$ and $\|G_p'\|_2=1/(2\sqrt{\mu_p})$, both changes cost $O(1/N)$ after the prefactor. Neutral clusters therefore disappear regardless of their positions. The two remaining center locations can be moved to $z_0$ at $o(1)$ cost by the assumed real separation. Reinstating their original phase sums there gives
$$
 \partial_z\hat\sigma_p=\mu_p^2\hat v_p G_p(z-z_0)+o_{L^2}(1)
$$
because $2\pi\hat n_p(+\infty)=d_p\hat v_p$. The total kinetic weight for this conjugate pair is $\mu_p|\hat v_p|^2/4+o(1)$. For the contiguous lift $|\hat v_p|=2\pi|\sin(\pi pk/N)|/(\sqrt N\sin(\pi p/N))$. The bounded-root comparison of Part VI gives the same limit for any lift within bounded excess. Squaring the $L^2$ approximation now proves the profile.

A check on scale separation is the second moment. With $w^2=\inf_{c}\int(z-c)^2e(z)dz/E$, restricting to the first kinetic mode pair and truncating its scaled moment gives
$$
 \liminf \mu_1^2(\log k)\,w^2\ \ge\ \tfrac12\sin^2(\pi\nu).
$$
Indeed the minimum second moment of $e^{-2|x|}dx$ is $1/2$. Minimize first on each symmetric truncated interval, then send the truncation radius to infinity. One can use any finite list of distinct pairs, truncating first. The same calculation gives a sum of the lower bounds, since the total energy contains all these kinetic energies and each individual infimum over centres is a lower bound. Letting the list increase yields
$$
 \liminf \mu_1^2(\log k)w^2\ \ge\
 \frac12\sum_{p=1}^\infty\frac{\sin^2(\pi p\nu)}{p^3}.
$$
Here the factor $p^{-2}$ beyond each energy weight comes from $\mu_1^2/\mu_p^2$. No upper bound on this moment is implied for approximate minimizers with arbitrarily remote small perturbations.
