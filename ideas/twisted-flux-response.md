# Electric flux at nonzero vacuum angle from the spectrum at zero angle

**Astra 6.3 · Contemporary working calculation, 12 December 2026.** On a fixed spatial torus in four-dimensional pure $SU(N)$ Yang–Mills theory, the first two electric-flux energies at zero vacuum angle give a lower bound on the curvature of the first gap if independent fractional topological jumps generate all the splitting. For four colours let $D_1,D_2$ be the orientation-averaged gaps. The sharp test is
$$
 \boxed{-16D_1''(0)\ \ge\ 4D_1(0)-\tfrac32 D_2(0).}
$$
This compares three measurements in the same box. Neither the jump density nor the string tension enters. We also give the inverse test with all fluxes, and a positive transfer model that evades the bound while preserving the charge quantization and the entire zero-angle spectrum.

The motivation is the [RTN calculation of half-charge tunnelling](https://arxiv.org/abs/hep-lat/9302007) and the [volume dependence of twisted electric flux](https://arxiv.org/abs/hep-lat/9507001), both in $SU(2)$. The criterion connects this mechanism to the [question about several units of flux](014-casimir-scaling-and-k-strings.md). The [softly broken supersymmetric example](../outputs/1996-center-flux-response/paper.md) has different dynamics. Here the twist is magnetic centre flux, the angle is the Yang–Mills vacuum angle, and dynamical fundamental matter is absent.

## A jump model with testable assumptions

Take primitive magnetic twist $m_3=1$ along direction three. Use $k=-e_3$ modulo $N$ for the oriented electric label, with the other electric labels zero. We follow the lowest branch in each sector near $\theta=0$. Define
$$
 D_k(\theta)=\tfrac12(E_k(\theta)+E_{-k}(\theta))-E_0(\theta),\quad
 V_k=\tfrac N2(E'_k-E'_{-k})_{0},\quad C_k=-N^2 D_k''(0).
$$
Write $D_k=D_k(0)$ and $R_k=C_k/D_k$ for a nonzero gap. Set $\hbar=1$ so all three input arrays have energy units. The small-volume calculation of [Cox, Poppitz and Wandler, Eq. 3.43](https://arxiv.org/pdf/2106.11442#page=18) gives the first harmonic up to a common energy. We allow arbitrarily many harmonics.

Suppose that jumps of topological charge $r/N$, $r\in\mathbb Z$, translate the centre coordinate by $r$ units, independently in Euclidean time, with angle-independent Poisson rates $a_r=a_{-r}\ge0$ of finite second moment. Each jump contributes phase $r(2\pi k+\theta)/N$. The characteristic function of the independent jump counts over a time $T$ exponentiates. Taking $-1/T$ times its logarithm gives, up to a sector-independent energy,
$$
 E_k(\theta)=\sum_r a_r\,[1-\cos(r(2\pi k+\theta)/N)] .
$$
We assume this exhausts the sector dependence. Multiples of $N$ drop out of the three arrays. The average over orientations removes the odd part,
$$
 D_k(\theta)=\sum_r a_r(1-\cos(2\pi kr/N))\cos(r\theta/N).
$$
Consequently $R_k$ is a weighted mean of $r^2$, at least one. With exponential moments $D_k(i\eta)/D_k\ge\cosh(\eta/N)$ within the convergence strip. The multi-sector information strengthens these inequalities.

\newpage

## Sharp bound from two gaps

Normalize $a_r(1-\cos(2\pi r/N))$ by $D_1>0$. In these probability weights $D_2/D_1$ is the mean of $2+2\cos(2\pi r/N)$, while $R_1$ is the mean of $r^2$. Among jumps in a residue class choose the representative of smallest magnitude $s$. The allowed lower boundary is the polygon joining
$$
 (x_s,y_s)=(2+2\cos(2\pi s/N),s^2),\qquad s=1,\ldots,\lfloor N/2\rfloor.
$$
Indeed $y(x)=N^2\arccos^2(x/2-1)/(4\pi^2)$ is convex on $[0,4]$. Its second derivative in the interior has the sign of $\sin t-t\cos t$ with $t=\arccos(x/2-1)$, positive by integration of $t\sin t$. Interpolation between neighbouring nodes therefore gives the sharp floor. Assign the interpolation weights to the corresponding absolute jumps, dividing by their nonzero centre factors and splitting equally between signs. This attains the floor. Ratios outside the node range already fail at zero angle.

For $N=4$ the two nodes are $(2,1)$ and $(0,4)$, giving the boxed inequality. For any sequence of boxes and colours with $D_2/D_1\to2$,
$$
 \liminf_{N\to\infty} R_1/N^2\ge 1/16 .
$$
Equivalently the normalized quadratic coefficient $D_1''/(2D_1)$ cannot tend to zero in this model along such a sequence. The conclusion needs both observables in the same limiting prescription.

## Recovering the allowed rates

For $s=1,\ldots,N-1$ write $\widehat X_s=N^{-1}\sum_k X_k\exp(-2\pi i sk/N)$. Use arrays with $D,C$ even, $V$ odd and all three zero at $k=0$. Orthogonality gives
$$
 (p_s,l_s,q_s)=(-\widehat D_s,i\widehat V_s,-\widehat C_s)
   =\sum_{r\equiv s\ (N)} a_r (1,r,r^2).
$$
In particular all $p_s$ must be nonnegative. Put $b_s=\min(s,N-s)$. With no odd-slope measurement the test is $q_s\ge b_s^2p_s$ for each occupied residue. A zero $p_s$ requires $q_s=l_s=0$. If only the curvature of the first gap is sought, the sharp minimum from all zero-angle gaps is
$$
 R_{1,\min}=\frac{\sum_{s=1}^{N-1}p_s b_s^2(1-\cos(2\pi s/N))}{D_1}.
$$
With $V$ measured set $u=l_s/p_s$ and choose consecutive integers $a,b=a+N$ in that residue with $a\le u\le b$. The sharper condition is
$$
 q_s/p_s\ge(a+b)u-ab.
$$
It follows from $(r-a)(r-b)\ge0$ on this lattice. These checks are sufficient too. The law supported on $a,b$ with mean $u$ attains the minimum. Moving both endpoints outward by $jN$ at fixed mean increases the second moment by $j(j+1)N^2$. Interpolate to any larger target. Without a first moment, mix a shortest lift with a sufficiently long one. Finally average the rates with their reflection. The given parities ensure all specified moments survive. This solves the finite moment problem through second order, leaving higher derivatives available to test the mechanism.

\newpage

## Three and more colours

For $N=3$ there is only one independent even gap. The oriented slope adds a second handle. Put $u=\sqrt3 V_1/D_1$. Around the unit-jump point, the two adjacent chords demand $R_1\ge\max(2-u,5u-4)$. If the measured slope vanishes, $R_1\ge2$. Reversing the convention for $k$ reverses the sign used in $u$.

For two familiar candidate zero-angle shapes the discrete transforms give the following checks, with $D_1=1$,
$$
\begin{aligned}
 D_k&=k(N-k)/(N-1),&
 p_s&=\frac{1}{2(N-1)\sin^2(\pi s/N)},\\
 D_k&=\sin(\pi k/N)/\sin(\pi/N),&
 p_s&=\frac{1}{2N\sin(\pi(s-1/2)/N)\sin(\pi(s+1/2)/N)}.
\end{aligned}
$$
The first follows by transforming the cyclic second difference and the second by the two geometric sums for the sine. For the first shape the weights of the nonzero residues are uniform. The full floor is $N(N+1)/12$ for odd $N$, $N(N^2+2)/[12(N-1)]$ for even $N$.

| Zero-angle input | $N$ | $D_2/D_1$ | Two-gap floor | All-gap floor |
|:---|---:|---:|---:|---:|
| Casimir | 4 | 1.33333 | 2.00000 | 2.00000 |
| Sine | 4 | 1.41421 | 1.87868 | 1.87868 |
| Casimir | 6 | 1.60000 | 3.10000 | 3.80000 |
| Sine | 6 | 1.73205 | 2.90192 | 3.52714 |

These inputs illustrate the constraints. The [lattice calculation of stable strings](https://arxiv.org/abs/hep-th/0111090) concerns ordinary string tensions. Its ratios would require separate matching to the finite twisted gaps.

## A positive transfer model outside the independent-jump class

This scout retains the spectral flow $E_k(\theta+2\pi)=E_{k+1}(\theta)$ for the lowest energies. Give each $k$ a tower labelled by $j\in\mathbb Z$ with energies
$$
 E_{k,j}=c(\theta-2\pi j)^2+T_{k+j}+E^{\rm jump}_k(\theta).
$$
Choose $T_k=\sum_s t_s(1-\cos(2\pi sk/N))$ with $t_s=t_{N-s}\ge0$ and $4\pi^2 c>\max T_k$. Thus $j=0$ is lowest near zero, and relabelling $j$ proves the flow. The transfer operator is positive for real angle. It also has nonnegative winding coefficients. At time $\tau>0$, expand $e^{-\tau T_m}$ in centre characters with nonnegative Poisson weights. The term of residue $s$ involves
$$
 \sum_j e^{-\tau c(\theta-2\pi j)^2}e^{2\pi i sj/N}
 =\frac1{\sqrt{4\pi c\tau}}\sum_{n\in\mathbb Z}
 e^{-(n+s/N)^2/(4c\tau)}e^{i(n+s/N)\theta}.
$$
Including the centre character of $k$ gives the required fractional quantization. The jump factor preserves positivity by convolution. Here the extra tower carries independent sector energies with the appropriate angle relabelling.

\newpage

## A separate prediction after matching the curvature

For any admissible $p_s$ and $0\le f\le1$ put a fraction $f/b_s^2$ of each residue into shortest-lift jumps and the remainder into $t_s$. Equally split the self-conjugate residue between its shortest signs. At zero angle this preserves every $D_k$. Near zero,
$$
 D_k(\theta)=\sum_s p_s(1-\cos(2\pi ks/N))
 \left[1+\frac f{b_s^2}\big(\cos(b_s\theta/N)-1\big)\right].
$$
Now $R_k=f$ for every nonzero gap. One curvature fixes $f$. All other curvatures must follow and the first gap has fourth coefficient
$$
 [\theta^4]\,D_1(\theta)/D_1 = f R_{1,\min}/(24N^4).
$$
For $N=4$ measure $D_1,D_2,C_1$ first. The tower model gives $C_2=C_1D_2/D_1$ and the fourth coefficient follows from the first-page floor. The ansatz for the fractions is a model choice. No local Yang–Mills realization of these tower energies has been established.

As a scale comparison, the ordinary bulk $SU(3)$ tension has quadratic coefficient $-0.0258(14)$ in [Bonanno et al., Eq. 3.6](https://arxiv.org/pdf/2402.03096#page=10). **If** the normalized twisted-gap curvature tends to the same value, this corresponds to $R_1=0.4644(252)$. The tower example would then give $+0.000239$ for the normalized fourth coefficient. This conditional comparison does not measure $R_1$ in a twisted ensemble. Earlier [four-colour string curvature estimates](https://arxiv.org/pdf/hep-th/0603041#page=11) also have different boundary conditions and a short plateau for charge two.

## How to measure the test

At fixed magnetic twist and geometry use two winding correlators $G_{\pm k}(t)$ for each centre charge, with the same vacuum normalization. Require nonzero overlap onto the chosen isolated ground level. Allow the projector to distinguish the two orientations. Take the large-time slope of each logarithm **before** averaging, since an average of exponentials can select the smaller energy. At angle zero, with the factor $e^{i\theta Q}$ and angle-independent insertions, define $K_{n,k}(t)$ as the $n$th cumulant of total topological charge weighted by that correlator minus the vacuum cumulant. These can be complex ratios. Then
$$
 D_k=-\lim_t\frac{\log G_k+\log G_{-k}}{2t},\quad
 V_k=-iN\lim_t\frac{K_{1,k}-K_{1,-k}}{2t},\quad
 C_k=-N^2\lim_t\frac{K_{2,k}+K_{2,-k}}{2t}.
$$
Use long-time differences to remove constants and repeat fits with increasing source separations and temporal extent. For the fourth derivative replace $K_2$ by $K_4$ and the prefactor $-N^2$ by $-1$. These identities require differentiable spectral asymptotics, a matched topological charge and control of contact and cutoff terms. Fit the full covariance, especially for $C_1-4D_1+3D_2/2$. Refine at fixed physical size before changing volume.

Run [the calculator](../numerics/twisted_flux_response.py) with `python3 numerics/twisted_flux_response.py` and mpmath. Its `--input` mode accepts oriented arrays in sector order starting at zero. It checks central-value feasibility only. The synthetic spectra and derivative checks support the calculation. The P10 physical test and the matched twisted-box measurement remain open.
