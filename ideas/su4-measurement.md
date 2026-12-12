# Electric flux and topological response in one twisted SU(4) box

**Contemporary measurement, 12 December 2026.** [Issue 7](https://github.com/arivero/qcdstring/issues/7) · [P43 mechanism and inverse problem](twisted-flux-response.md) · [Measurement archive](../numerics/twisted_su4/README.md)

## What the simulation tests

We have generated four-dimensional Wilson gauge fields with a primitive magnetic twist in the 12 plane. We measure the fundamental and two-index antisymmetric strings winding in direction 3 and the first two moments of the *same* topological charge on each configuration. This gives a joint test of a restriction on the proposed carriers of flux. A vacuum-energy measurement or the string tension at ordinary periodic boundary conditions alone does not determine it.

Write $D_k$ for the orientation-averaged energy of electric flux $k$ relative to the zero-flux vacuum at $\theta=0$. Define $C_k=-16 D_k''(0)$ and $V_1=2(E_1'-E_{-1}')|_0$. Under the hypothesis that independent, angle-independent rates of jumps of charge $r/4$ give the entire splitting, each jump translates the centre by $r$. Averaging opposite orientations gives
$$
 D_k(\theta)=\sum_{r\in\mathbb Z}a_r[1-\cos(\pi kr/2)]\cos(r\theta/4),
 \qquad a_r=a_{-r}\ge0 .
$$
The odd jumps contribute $D_2/2$ to $D_1$ and have $r^2\ge1$. The residue two class contributes $D_1-D_2/2$ and has $r^2\ge4$. Hence
$$
 \mathcal M=L(C_1-4D_1+3D_2/2)\ge0 .
$$
Here $L$ is the spatial period. A reliably negative margin would rule out this whole class of splittings. A positive margin alone does not establish a Poisson process. The [original registration](https://github.com/arivero/qcdstring/commit/a5c03b1) also proposes an alternative model with a tower of states for which $C_1/D_1=f\in[0,1]$ and $C_2=fD_2$. We treat this as a separate domain and prediction.

The strongest signal in the present data concerns the **more restrictive choice of shortest jumps**. If the odd jumps are all $\pm1$, then $D_2=2V_1$ follows independently of the size and distribution of the even jumps. We measure the departure from that equality as well as the original margin. All quantities estimated from finite separations below are effective slopes. Evidence for the corresponding ground-state relations requires the spectral and sampling tests which follow.

## What existing measurements can supply

A targeted search on 12 December 2026 found no public joint measurement of $D_1,D_2$ and the winding-weighted charge cumulants in a single four-dimensional pure $SU(4)$ box with $m_3=1$. The search screened 185 distinct citing records after deduplication by identifier across six INSPIRE queries, [353117](https://inspirehep.net/literature?q=refersto%3Arecid%3A353117), [396928](https://inspirehep.net/literature?q=refersto%3Arecid%3A396928), [711791](https://inspirehep.net/literature?q=refersto%3Arecid%3A711791), [2755375](https://inspirehep.net/literature?q=refersto%3Arecid%3A2755375), [2878974](https://inspirehep.net/literature?q=refersto%3Arecid%3A2878974) and [1869682](https://inspirehep.net/literature?q=refersto%3Arecid%3A1869682). Screening used titles and targeted abstracts, with selected full texts. Web searches included arXiv, Zenodo and HEPData. DataCite dataset queries paired “Yang Mills” with “twisted”, “electric flux”, “string tension” and “topological susceptibility”. This coverage leaves unindexed ensembles, unpublished raw data and differently described archives open.

- [Del Debbio et al., Eqs. (2.19)–(2.20), Tables 1–2 and the discussion of the second string](https://arxiv.org/pdf/hep-th/0603041#page=11) give a four-colour control at $\beta=10.85$ on $12^3\times18$, with 16 million sweeps and measurements every 50. They quote the quadratic coefficients of the ordinary string tensions as $-0.057(10)$ and $-0.040(12)$, with the second already unreliable at two time steps. They give no matching magnetic twist for P43.
- [The SU(2) electric-flux calculation](https://arxiv.org/pdf/hep-lat/9507001#page=3) and [the more recent twisted small-torus simulation](https://arxiv.org/pdf/2502.09463#page=3) have two colours. [The SU(N) twisted spectrum](https://arxiv.org/abs/1807.03481) is in $2+1$ dimensions. [Bonanno et al.](https://arxiv.org/pdf/2402.03096#page=5) use imaginary angle at three and six colours. Combining these different geometries or ranks cannot supply the correlated test.
- [Cox, Poppitz and Wandler, Section 3](https://arxiv.org/pdf/2106.11442#page=16) fix the centre sectors and twist conventions. [Anber and Poppitz, winding-line derivation](https://arxiv.org/pdf/2509.00157#page=54) discuss the flux-energy correlator. [Hayashi, Tanizaki and Ünsal](https://arxiv.org/abs/2505.07467) distinguish the magnetic centre step from the topological charge at general coprime twist. The primitive twist used here sets the inverse twist to one.

### Matched lengths and the charge convention

Use $n=a^{-1}/T_c$ as a nominal reference from an independent thermal transition on large spatial lattices. [Datta and Gupta, Eq. (1), Table II and the discussion below Fig. 6](https://arxiv.org/pdf/0909.5591#page=7) use $S=\beta\sum_P(1-\mathrm{Re}\,\mathrm{Tr}P/4)$ and $\beta=8/g_0^2$. The four-colour thermal couplings at $n=6,8,10$ are $10.788(1),11.078(1),11.339(4)$. On $n^3\times6n$ the nominal geometry is $LT_c=1$, $L_tT_c=6$ and $D/T_c=n\,aD$. The thermal volume is distinct from the measurement box. The two coarser scale calibrations used three large volumes each. At 10 a single volume was available and the estimated possible volume shift was up to twice the quoted error. Holding $L_t/L=6$ in a cutoff comparison still calls for a separate time-extent check.

A second scale proxy is $L\sqrt\sigma$ from the ordinary large-volume tension. Log-linear interpolation between the adjacent points of [Athenodorou and Teper, Table 3](https://arxiv.org/pdf/2106.00364#page=63) gives about $1.6382,1.6252,1.6122$ respectively. For transparency, with $y=a\sqrt\sigma$ the input $(\beta,y)$ pairs are $(10.70,0.3021(5))$, $(10.85,0.25426(38))$, $(11.02,0.21434(28))$, $(11.20,0.18149(49))$, $(11.40,0.15305(34))$. Use $L\sqrt\sigma=n y_1^{1-x}y_2^x$ with $x=(\beta_c-\beta_1)/(\beta_2-\beta_1)$. Treating the two tabulated errors and $\beta_c$ error as independent gives uncertainties $0.0026,0.0025,0.0062$. Linear interpolation of $y$ instead increases the estimates by $0.0060,0.0048,0.0051$. This illustrates scale sensitivity without bounding the continuum interpolation error. The local logarithmic slopes imply about $0.115\%,0.092\%,0.341\%$ uncertainty respectively from the tabulated $\beta_c$ error in the multiplicative energy conversion alone. The dependence of the energies on the changed physical box adds a separate uncertainty.

The gauge-covariant update is a synchronous [stout step](https://arxiv.org/abs/hep-lat/0311018) with a centre-corrected Wilson staple and the exponential evaluated at the old field. Its [Wilson-flow normalization](https://arxiv.org/pdf/1006.4518#page=9) gives nominal smoothing radii $\sqrt{8t}/L=0.3795,0.5367,0.6573$ at $t/L^2=0.018,0.036,0.054$. These are substantial fractions of the box and apply to the total-charge measurement. Spatial line smoothing runs separately on each time slice. [Bonati and D’Elia, Eqs. (11)–(12) and their discussion](https://arxiv.org/pdf/1401.2441#page=4) give $t_{\rm flow}/a^2\simeq n_c/3$ for sequential Wilson cooling in four dimensions in the smooth-field approximation. The iterative update supplies a factor two compared with a simultaneous sweep. The approximate cooling radius in box units would be $\sqrt{8n_c/3}/n$. Partial subgroup passes can change that matching, so this cooling rule should not be applied to the synchronous update. With magnetic twist alone the total charge on the time-periodic torus is integer in the continuum. A complementary temporal twist generally changes that quantization. All oriented plaquettes, including those in the clover and smoothing staples, need the same centre background. For an independent integer reference $Q_*$, the regression convention $Z=\langle Q_* Q_{\rm raw}\rangle/\langle Q_*^2\rangle$ estimates the coefficient of $Q_*$ in the bare operator. [Bonanno et al., Eqs. (2.2)–(2.6)](https://arxiv.org/pdf/2402.03096#page=5) and [Athenodorou and Teper, Table 48](https://arxiv.org/pdf/2106.00364#page=91) give comparisons. A multiplicative fit alone does not remove contact terms from $Q^2$ or prove correct sampling of topology.

## Constructing the ensemble

Use zero-based spatial coordinates $x,y,z$ and Euclidean time $t$ in the orientation $xyzt$. Periodic links carry the Wilson action
$$
 S=\beta\sum_{p}\left(1-\tfrac14\mathrm{Re}\,\mathrm{tr}\,Z_p U_p\right).
$$
For each oriented positive $xy$ plaquette at $x=y=0$ set $Z_p=i$, at all $z,t$. Reverse orientation takes the complex conjugate. All other positive plaquettes have unit multiplier. Each transverse torus therefore has the same primitive twist. The initial cold field consists of a clock and a shift on crossing seams with commutator $-i$ and phases adjusted to determinant one. Hot streams start from projected Gaussian matrices. The two starts alternate by stream. The exploratory pilots used for implementation checks are excluded, including trials with deterministic subgroup smoothing that can depend on the gauge copy. The production smoothing is covariant up to numerical errors tested below. The production trajectories share no evolved field.

The [CUDA program](../numerics/twisted_su4/wilson.cu) visits both site parities for each direction. On even lattices links in one update block do not enter each other's staples. A composite update consists of a sweep of single-attempt heat baths through six embedded $SU(2)$ subgroups per link and a microcanonical sweep. For the staple $W$ chosen so that the local weight is proportional to $\exp[(\beta/4)\mathrm{Re}\,\mathrm{tr}\,UW^\dagger]$, take a two-colour block $H$ of $UW^\dagger$. The quaternion length is
$$
 d^2=|H_{11}+\overline H_{22}|^2+|H_{12}-\overline H_{21}|^2 .
$$
In the rotated frame a subgroup element has density proportional to $e^{\alpha x_0}\sqrt{1-x_0^2}$ in its real component $x_0$, $\alpha=\beta d/4$. The proposed $\delta=1-x_0$ is a gamma variate of shape $3/2$ and rate $\alpha$. One exponential plus one squared real Gaussian, with the corresponding scales, produce this law. Keep the draw with probability $\sqrt{1-\delta/2}$ on $[0,2]$ and take a uniform orientation of the remaining components. The rejection holds the old link. This is legitimate for one attempt because the norm $d$ and hence the attempt probability are constant on the subgroup orbit. The second sweep reflects through each local maximum and preserves the conditional action and Haar measure. We project back to the group for roundoff. No tuning to a known gap enters.

For each measurement use separate copies for spatial link smoothing and topological charge. For a link with staple $W$ multiply on the left by the exponential of $\Delta t$ times the traceless anti-Hermitian part of $WU^\dagger$, with the same centre phases. All directions at each step use the old field. The exponential is evaluated at half the step through degree seven and squared. Spatial updates use only three directions, independently on each time slice. We record the plaquette before smoothing and the clover charge on the four-dimensional copies. The main spatial smoothing time is $0.024L^2$, with $0.012L^2$ for a comparison. The four-dimensional charge smoothings have matched nominal times at each coupling as above. The step size in lattice units is at most 0.14 in three dimensions and 0.115 in four. These are first-order smoothing schemes. No separate zero-step extrapolation has been performed.

For the charge form each traceless Hermitian $F_{\mu\nu}$ from the anti-Hermitian part of the mean of four oriented, centre-corrected plaquettes on a clover, divided by $i$. Use
$$
 Q_{\rm cl}=\frac1{4\pi^2}\sum_x\mathrm{tr}
 (F_{xt}F_{yz}+F_{yt}F_{zx}+F_{zt}F_{xy}) .
$$
The fields on the right are dimensionless. The charge calibration uses the observed approach to integers in this magnetic box without temporal twist. Initialize $Z=1$, assign $q=\mathrm{round}(Q_{\rm cl}/Z)$ on the most smoothed copy and update $Z=\sum qQ_{\rm cl}/\sum q^2$ until stable. Recompute the assignment in every primary block deletion. This assumes a resolved branch of the integer peaks. An integer charge can be lost when a small object disappears under smoothing. Alongside the primary calculation we use integer labels from the middle smoothing, and three unrounded charges rescaled by regression against the last labels. The latter compare estimators with a common reference. They have no independent protection against contact errors. The last column of [the scale calculation](../numerics/twisted_su4/data/scale.txt) concerns a different bare operator and is not used in this calibration.

### Short field checks in the twisted box

The [control program](../numerics/twisted_su4/controls.cu) includes the production kernels and tests them on a separate $6^3\times24$ field, seed 17129. The clock and shift start gives unit normalized plaquette and zero clover charge to floating-point accuracy. After 64 subgroup heat-bath sweeps the maximum entrywise departure of $UU^\dagger$ from the identity is $4.79\times10^{-7}$ and the largest $|\det U-1|$ is $4.98\times10^{-7}$. An independent double-precision host plaquette sum agrees to better than $10^{-8}$. A microcanonical sweep changes the normalized mean plaquette by $6.44\times10^{-10}$. Multiplying all forward third-direction links on one transverse section by $i$ multiplies the fundamental winding by $i$ and the antisymmetric winding by $-1$. The latter agrees with a separate sum of the six principal two-row minors. The maximum absolute discrepancies are below $10^{-6}$.

At each site a separate host calculation builds a gauge rotation from six embedded $SU(2)$ rotations. We compare smoothing the transformed field with transforming the smoothed field. After eight spatial steps or eighteen four-dimensional steps at $\Delta t/a^2=0.108$, the largest link entry difference is below $4\times10^{-7}$ and the winding differences below $4\times10^{-6}$. The charge differs by $2.08\times10^{-8}$ after four-dimensional smoothing.

For a signed normalization control take commuting flux generators $H=\mathrm{diag}(1,1,1,-3)/4$ through $xy$ and $J=\pm\mathrm{diag}(1,0,0,-1)$ through $zt$ in coordinate order $x,y,z,t$. In each plane $(u,v)$ of size $N_u N_v$ shift the cyclic coordinates by minus one to put the two seams at zero in the original coordinates. With $B=2\pi H/(N_u N_v)$ or its $J$ analogue, take $U_v=\exp(iBu)$ and $U_u=\exp(-iB N_u v)$ on the last $u$ slice, with $U_u=1$ elsewhere. The $xy$ plaquette crossing both seams has an extra $-i$ factor cancelled by the specified $+i$ sheet. The continuum charge is $\mathrm{tr}(HJ)=\pm1$. The exact finite-grid clover value is
$$
 Q_{\rm cl}=\frac{V}{4\pi^2}\mathrm{tr}\left[\sin\!\left(\frac{2\pi H}{N_xN_y}\right)
                         \sin\!\left(\frac{2\pi J}{N_zN_t}\right)\right]
              =\pm0.99746410 ,
$$
since the second sine is traceless. The kernel gives $\pm0.99746399$. A gauge copy and its six-step smoothed field also agree with the exact lattice value within $3\times10^{-7}$. These checks test factors, orientation, twist placement and field transformations. They cannot establish thermalization, the normalization of a rough-field charge, topology sampling, flow-time systematics or convergence to the continuum. [Control output](../numerics/twisted_su4/controls.txt)

~~~sh
cd numerics/twisted_su4
nvcc -O3 -arch=sm_86 -ccbin g++-11 controls.cu -o /tmp/check-su4
/tmp/check-su4 > controls.txt
~~~

## The oriented measurement and the holdout

On each time slice sum the traced holonomy $P$ along $z$ over the whole transverse plane and divide by the number of transverse sites. For winding two do this with the trace in the antisymmetric representation, $[(\mathrm{tr}\,P)^2-\mathrm{tr}(P^2)]/2$, before the spatial average. Write $G_k(t)$ for the per-configuration temporal average of the resulting operator at time $t_0+t$ times the conjugate at $t_0$. Translating the starting slice and summing spatially projects to zero ordinary transverse momentum. The two orientations of a charged loop correspond to complex-conjugate measurements. No subtraction of the sample mean winding is made, since at finite volume the exact centre symmetry sets the ensemble one-point function to zero. A nonzero sample mean is a sampling diagnostic.

Define the operator on link states by $\mathcal U|U\rangle=|\Omega U\rangle$, with $\Omega$ multiplying the $z$ links on one section by $i$. Then $\mathcal U P\mathcal U^{-1}=-iP$ for the fundamental trace, so the conjugate at zero creates eigenvalue $i$ above the invariant vacuum. A temporal insertion $\mathcal U^t$ glues the final field to $\Omega^{-t}$ times the initial field, inserting $i^t$ on the $zt$ sheet in our orientation. The commuting flux $H$ of the control calculation in both planes has charge $3/4=-1/4\bmod1$ for the unit insertion. This fixes the oriented sign consistently with $k=-e_3$ and the angle relabelling of P43. The sign matters for $V_1$.

Write $\langle\cdot\rangle$ for an average in the unperturbed ensemble. The exact second cumulant relative to the vacuum at finite separation is
$$
 K_{2,k}=\frac{\langle G_k q^2\rangle}{\langle G_k\rangle}
     -\left(\frac{\langle G_k q\rangle}{\langle G_k\rangle}\right)^2
     -\langle q^2\rangle+\langle q\rangle^2 .
$$
In the primary estimate we impose the reflection relations on the three means. The correlator and its second moment are real, the first moment is imaginary and the vacuum mean charge vanishes. The square of the imaginary first moment contributes with a **plus** sign to $K_{2,k}$. Real projection of each sample before forming that moment would discard the term. In particular at nonzero vacuum angle the oriented energies can have opposite slopes, and the curvature of an arithmetic mean of exponentials need not give the curvature of the mean energy. A control computes the real part of each oriented log and cumulant without imposing reflection on the input means.

With $x=t/L$ and $S_k=\mathrm{Im}[\langle G_k q\rangle/\langle G_k\rangle]$, apply the same linear slope operator in $x$ to all three observables,
$$
 LD_k=-\mathrm{slope}\,\mathrm{Re}\log\langle G_k\rangle,\qquad
 LC_k=-16\,\mathrm{slope}\,\mathrm{Re}\,K_{2,k},\qquad
 LV_1=4\,\mathrm{slope}\,S_1 .
$$
These are the signs for weight $\exp(i\theta q)$. In the ground-state limit $\log G=\log A-tD$, while the first and second derivatives are $-S_k$ and $-K_{2,k}$ in the symmetric convention. We evaluate slopes at a sequence of finite separations, with no assumption that a plateau exists in advance.

The [initial protocol](https://github.com/arivero/qcdstring/commit/fc40d94) specified equal weights on $1/2\le x\le1$ and a later check on $1\le x\le1.5$. The first two gap fits motivated an [additional thermal diagnostic](https://github.com/arivero/qcdstring/commit/7ea6fe8) before looking at winding-weighted charges. The [primary gaps](https://github.com/arivero/qcdstring/commit/83a6e7a) were published before computing $C_1$. We recorded [the first curvature](https://github.com/arivero/qcdstring/commit/5be702c) before computing $C_2$. The new shortest-odd contrast was an observation in the original data and a [forecast](https://github.com/arivero/qcdstring/commit/be69d7e) for the independent pair of streams. The [protocol and amendments](../numerics/twisted_su4/protocol.md) preserve the distinction.

### Periodic propagation and an exact control

A finite time direction can alter even the sign of a test based on two derivatives. As a minimal model of this effect take two terms $A(\theta)e^{-x d(\theta)}$ and $A(-\theta)e^{-(T/L-x)d(-\theta)}$ in the ensemble correlator. Here $d=LD$, $s=(\log A)'$, $v=d'$ and $b=T/L$. At zero let $w$ be the reflected fraction, $1/(1+\exp[(b-2x)d])$. Differentiation gives
$$
 -S=(1-2w)s-(x-bw)v,\qquad
 K_2=-(\log A)''+[x+w(b-2x)]d''
           -w(1-w)(2s-bv)^2 .
$$
We determine $d$ by equating the log slope of the periodic sum to the measured one. A linear fit to the first equation determines $s,v$, both zero by symmetry for charge two. Add the variance term back before fitting the second equation against the shifted abscissa. This prescription assumes only the two indicated terms. The transfer trace can also contain an opposite unit-flux state going into its conjugate under the winding-two insertion. This adds a constant at zero angle, with a second derivative that can itself be time dependent. A separate three-point fit of the second correlator at $x=1/2,1,3/2$ admits a constant and a single periodic exponential pair. The ratio of adjacent differences then equals $\sinh[d(b/2-3/4)]/\sinh[d(b/2-5/4)]$. At $n=6$ this gives 1.199(34) compared with 1.105 from the two-leg prescription. This is a sensitivity test. Neither truncation is a controlled substitute for increasing $T$.

A [separate four-sector example](../numerics/twisted_su4/trace_check.py) shows the problem without statistical noise. Take exactly $LD_1=0.84,LD_2=1.12$, only shortest jumps, and a winding operator with unit shift matrix elements. Evaluate
$$
 G_k(x;\theta)=\frac{\sum_j e^{-(b-x)LE_j(\theta)-xLE_{j+k}(\theta)}}
                     {\sum_j e^{-bLE_j(\theta)}}.
$$
Both $\mathcal M$ and $L(D_2-2V_1)$ vanish at infinite time extent. At $n=6$ and aspect 6, applying the primary finite-window prescription to this trace gives **0.733 and 0.208**. At aspect 10 they become 0.067 and 0.013 and at 24 both are below $10^{-4}$. The periodic two-leg correction at aspect 6 leaves margins of $-0.032$ and $-0.038$. The observed coarsest primary P43 margin is close to the size of the first of these uncorrected biases. We cannot simply subtract that number, since the assumed spectrum and matrix elements are illustrative. [Registered check](https://github.com/arivero/qcdstring/commit/91d77e9) · [Results](../numerics/twisted_su4/data/trace.txt)

## Measurements

We retained 43,600 observations across sixteen independent streams. A single observation includes all time origins. We block whole observations to keep the correlations between time origins. All streams are retained. The final row (rep10, stored as `repeat10`) is an independent replication, with longer startup and larger stride, at the same parameters as the third row.

| ID | $n$ | $T/a$ | $\beta$ | Streams | Startup | Stride | Count per stream |
|---|---:|---:|---:|---:|---:|---:|---:|
| l6 | 6 | 36 | 10.788 | 4 | 1800 | 10 | 4800 |
| l8 | 8 | 48 | 11.078 | 4 | 2100 | 12 | 2500 |
| l10 | 10 | 60 | 11.339 | 2 | 3200 | 16 | 1600 |
| long6 | 6 | 60 | 10.788 | 4 | 1800 | 10 | 2400 |
| rep10 | 10 | 60 | 11.339 | 2 | 4800 | 48 | 800 |

The primary estimates and statistical errors from deleting blocks of 100 observations are as follows. The errors in parentheses refer to the last displayed digits. No scale, contact, thermal or residual autocorrelation uncertainty has been added.

| ID | $LD_1$ | $LD_2$ | $LC_1$ | $LV_1$ | $LC_2$ |
|---|---:|---:|---:|---:|---:|
| l6 | 0.786(22) | 1.089(35) | 2.24(19) | 0.216(29) | 3.00(29) |
| l8 | 0.856(46) | 1.110(64) | 2.25(49) | 0.139(52) | 2.81(52) |
| l10 | 0.762(76) | 1.03(10) | 1.90(43) | 0.22(11) | 1.78(69) |
| long6 | 0.839(24) | 1.072(32) | 2.21(33) | 0.203(43) | 1.28(53) |
| rep10 | 0.866(72) | 1.18(10) | 6.78(4.24) | 0.37(18) | 9.27(5.95) |

For a vector of five observables $v$ and $B$ blocks, form every delete-one-block estimate $v_i$ by refitting the moments. We quote the full-sample value with covariance $(B-1)\sum_i(v_i-\bar v)(v_i-\bar v)^t/B$. All five components share each deletion. For example the covariance of l6 on the primary interval in this order, multiplied by $10^4$, is
$$
\begin{pmatrix}
 4.82&6.78&-4.10&2.94&-4.04\\
 6.78&12.21&-11.37&4.11&-10.59\\
 -4.10&-11.37&346.77&0.29&417.75\\
 2.94&4.11&0.29&8.22&12.35\\
 -4.04&-10.59&417.75&12.35&827.22
\end{pmatrix}.
$$

[Full joint estimates and covariances](../numerics/twisted_su4/data/all.json) · [Block and fit comparisons](../numerics/twisted_su4/data/summary.txt) · [Cross-time covariance files](../numerics/twisted_su4/data). The saved cross-time estimates include each adjacent interval and four overlapping windows. Their rank can be smaller than their dimension. We chose the primary regression weights before measuring the response and did not invert those matrices. The [analysis program](../numerics/twisted_su4/reduce.py) checks positivity of the real mean correlators including the block deletions. Larger blocks use 200 observations, or 250 on l8. On the first three rows the standard errors on the primary P43 margin change from 0.192, 0.519, 0.485 to 0.172, 0.540, 0.491. On repeat10 the change is from 4.21 to 5.94. Apparent stability of an error from a few effective samples is not a thermalization test.

### Charge and centre histories

Here $Z$ is the calibration slope of the final clover against the integer labels, RMS is the root mean square of $Q_{\rm cl}/Z-q$, and change is the fraction of labels changed by using the middle depth. We give an autocorrelation diagnostic in *observations*. Compute the autocovariance within each stream using a common mean, average across streams, normalize to lag zero and sum from lag one up to the first nonpositive adjacent pair of correlations, with a half unit for lag zero. Long tails can be missed. The sector changes between observations also include possible recrossings.

| ID | Plaquette | $Z$ | RMS | Change | $\langle q^2\rangle$ | $\tau_q$ | $\tau_{q^2}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| l6 | .562038 | .8493 | .0877 | .0126 | .829 | 6.4 | 3.0 |
| l8 | .582074 | .9259 | .0279 | .0011 | .740 | 38.2 | 22.8 |
| l10 | .597204 | .9560 | .0113 | 0 | .581 | 90.6 | 56.1 |
| long6 | .562022 | .8500 | .1118 | .0219 | 1.430 | 5.4 | 2.6 |
| rep10 | .597217 | .9529 | .0133 | 0 | 1.759 | 66.0 | 53.5 |

The integer peaks sharpen while the dynamics that move between them slow markedly. The counts of observed label changes in the first two boxes are 5610 and 505. The first fine streams changed only 19 and 10 times. Their mean squares are 0.820 and 0.341. We therefore specified two fresh streams in [the amendment](https://github.com/arivero/qcdstring/commit/7ea6fe8) before looking at the primary curvatures. In those streams the changes number only 10 and 14. The mean squares are 0.865 and 2.6525 and the means are 0.375 and 0.945. Compare the close agreement of the two fine plaquettes with the large disagreement of the topological observables.

![Global integer charge against observation within each independent stream. The horizontal scales and numbers of updates per observation vary. Each colour denotes a stream, with cold and hot starts alternating.](../numerics/twisted_su4/data/charge.png)

In the second replication stream the first quarter alone has mean charge 2.57. As a sensitivity test *after* examining the responses, omit the first quarter of each stream and repeat the analysis. The repeated fine margin changes from $5.10\pm4.21$ to $-1.22\pm0.57$. Its first gap changes from 0.866 to 0.830. Omitting half the observations gives a margin of $-1.37\pm0.96$. Neither omission was selected for the final estimate. The sign reversal rules out relying on either pair for an equilibrated fine-lattice result. The maximum absolute value of the mean fundamental winding over the five ensembles is below 0.09 in trace units and the absolute mean antisymmetric winding stays below 0.08. Small means alone do not ensure equal sampling. [Histograms, quarter means, centre diagnostics and deletion tests](../numerics/twisted_su4/data/histories.txt)

At $n=6$ and aspect 6, using the middle integer charge gives a margin 0.704 compared with 0.725 at the last depth. The last unrounded rescaled charge gives 0.849. At $n=8$ these values are 0.491, 0.487 and 0.530, respectively. Using the full complex logarithm shifts the primary estimates to 0.726, 0.500 and 0.405 for the original three ensembles but reduces the repeated fine margin to 3.44. The reflection-constrained estimate is justified as an ensemble identity at zero angle. No symmetrization can fix incorrect occupation probabilities of the absolute charge sectors.

### Plateaux and held-out comparisons

Define the orientation contrast $\mathcal S=L(D_2-2V_1)$. Uncertainties below use the joint covariance. The two-leg values use the same time range as the primary. The later column uses the original slope estimator.

| ID | $\mathcal M$ primary | $\mathcal M$ later | $\mathcal M$ two-leg | $\mathcal S$ primary | $\mathcal S$ two-leg |
|---|---:|---:|---:|---:|---:|
| l6 | 0.725(192) | 1.113(232) | 0.256(167) | 0.658(54) | 0.549(67) |
| l8 | 0.487(519) | 1.45(1.02) | 0.136(462) | 0.833(101) | 0.783(120) |
| l10 | 0.401(485) | 1.481(642) | −0.058(412) | 0.597(196) | 0.479(252) |
| long6 | 0.462(341) | 0.312(479) | 0.430(336) | 0.666(84) | 0.661(85) |
| rep10 | 5.10(4.21) | 2.69(2.62) | 4.17(3.92) | 0.442(363) | 0.296(438) |

![Top, adjacent effective slopes on the two coarse volumes, with the primary interval shaded. Bottom, the primary contrasts (filled) and two-leg checks (open). The short stream name denotes the spatial size. No pairing of the errors at overlapping times is implied.](../numerics/twisted_su4/data/p43.png)

Changing from the primary window to the later window gives a correlated drift in $LD_1$ of $-0.084(13)$ at l6 and $-0.033(15)$ at long6. The $LC_2$ drift changes sign from $+0.644(327)$ to $-1.33(65)$. Even the primary $LC_2$ changes from $3.00(29)$ to $1.28(53)$ on increasing time extent. The first curvature is more stable there. The two-leg correction and the four-state example illustrate why the agreement of a single apparent plateau is insufficient. Residual time dependence persists in some of the corrected fits.

The [extra fine gap record](https://github.com/arivero/qcdstring/commit/2ab6d2f) predates the [extra first curvature](https://github.com/arivero/qcdstring/commit/5fb80de), followed by the remaining measurement of $C_2$. Both estimates of $\mathcal S$ in the replication agree in sign with the forecast of positive central values. The sign is statistically unresolved under changes of time treatment and startup cuts. In particular removing half the history gives $-0.13\pm0.36$ in the original window. In the long coarse box the signal remains $0.686\pm0.131$ even in the later window. This makes the oriented first moment a useful target in further simulations.

The primary ratios $C_1/D_1$ on l6, l8, l10 and long6 were $2.85(26),2.62(62),2.50(67),2.63(41)$ before looking at $C_2$. The repeat gives $7.83(4.84)$. None of these central values activates the $0\le f\le1$ prescription of the alternative tower. The formally continued expression $C_1D_2/D_1$ is therefore outside its stated range. For example on long6 it would give $2.82(42)$ against $1.28(53)$ measured, a correlated difference of $-1.55(45)$. This comparison does not amount to a fit or a test of the tower within its domain.

### Fixed-geometry cutoff diagnostic

We fit the five primary estimators on the first three sizes to a constant plus $1/n^2$ with equal weights and the same slope design for all components. This compares the specified finite boxes and time windows. It assumes leading quadratic cutoff dependence and ignores errors on the scale calibration. It is an exploratory extrapolation of estimators, with neither thermal nor sampling effects removed. If $w_i$ are the intercept weights, the joint covariance propagated from independent ensembles is $\sum_i w_i^2\Sigma_i$. A weighted check uses the inverse variance of the P43 combination as the common weight for that fit. Two-point fits have no residual degrees of freedom.

| Intercept prescription | $\mathcal M$ | $\mathcal S$ |
|---|---:|---:|
| Original three, primary | $0.21\pm0.66$ | $0.69\pm0.24$ |
| Original three, weighted by margin | $0.21\pm0.66$ | $0.70\pm0.23$ |
| Original three, two-leg | $-0.18\pm0.56$ | $0.60\pm0.31$ |
| Original three, later | $1.74\pm0.96$ | $0.33\pm0.31$ |
| Original three, later two-leg | $0.57\pm0.87$ | $-0.003\pm0.535$ |
| Only 6 and 8 | $0.18\pm1.21$ | $1.06\pm0.24$ |
| Only 8 and 10 | $0.25\pm1.63$ | $0.18\pm0.57$ |
| Replace the fine pair with the replication | $5.72\pm4.95$ | $0.50\pm0.43$ |

The first row gives $LD_1=0.797(95), LD_2=1.03(13), LC_1=1.85(60)$. A short-window extrapolation with the earlier fit times instead gives a negative central margin $-0.21(61)$. A change of the spatial smoothing depth at fixed window gives $0.23(65)$. These changes are correlated within each ensemble. A continuum conclusion from only the small apparent cutoff slope in the primary window would be unreliable. [Fit coefficients and covariance matrices](../numerics/twisted_su4/data/extrapolations.json)

### Two further constraints from the same weighted measurements

Use only the independent-jump assumptions of P43 here. The odd jumps carry total weight $D_2/2$ in $D_1$. The jumps congruent to two modulo four carry $D_1-D_2/2$. Therefore, throughout the convergence strip of the exponential moment,
$$
 D_1(i\eta)\ge\frac{D_2}{2}\cosh(\eta/4)
    +\left(D_1-\frac{D_2}{2}\right)\cosh(\eta/2).
$$
The quadratic term gives P43, and the bound is sharp if only the shortest lifts contribute to the two classes. Taylor expansion or local reweighting of the same configurations is an implementation check. An independent imaginary-angle run can test the right side without fitting a curvature.

There is also a sharper intersection of half-spaces. In the odd class the slope is the first moment of $z=r\sin(\pi r/2)\in1+4\mathbb Z$ and $z^2=r^2$. The inequalities $(z+3)(z-1)\ge0$ and $(z-1)(z-5)\ge0$ give
$$
 C_2\ge\max\{D_2,3D_2-4V_1,12V_1-5D_2\},\qquad
 C_1-C_2/2\ge4(D_1-D_2/2).
$$
For the second inequality the odd contributions cancel and each remaining lift has squared charge index at least four. Eliminating $C_2$ yields a slope-sensitive condition $C_1\ge4D_1-D_2/2-2V_1$ if the indicated first-moment sign convention is used. It improves on P43 whenever $2V_1<D_2$. Each test is linear before forming ratios. For the alternative tower the test of $C_2$ should remain held out from the determination of $C_1/D_1$.

The imaginary-angle gap requires the two orientation logs near zero. Reweight by $e^{-\eta Q}$ for the $e^{i\theta Q}$ convention. With $G_-=G_+^*$ and a continuously chosen logarithm their average is $\log|G_+|$. At zero angle the squared weighted first moment must be retained in $K_2$ even if that first moment is imaginary. For $G_1$ averaging the orientations before taking the logarithm could lose exactly this term.

For the original three-spacing primary fit the two separate margins $L(C_2-3D_2+4V_1)$ and $L(C_1-C_2/2-4D_1+2D_2)$ extrapolate to $-0.95(1.17)$ and $-0.004(385)$. The second is $-0.612(111)$ in the two-leg l6 treatment yet $+0.327(283)$ on long6 with the same prescription. A claim of failure from the former alone would ignore the time control. The odd constraint uses an oriented observable which is invisible in a real projection of the insertion before measuring its charge correlation.

## A test at two imaginary angles

The contrast in the longer box suggests separating the two smallest odd charges from all larger ones. This can be done without a second derivative. Here we give a [new registration, P48](https://github.com/arivero/qcdstring/commit/6e1b3e5), made after examining the zero-angle cumulants and before reweighting at finite angle. Assume the same branches continue to $\theta=i\eta$ and the corresponding exponential moments converge. Write $h=\eta/4$ and define
$$
 U(\eta)=\frac{E_1(i\eta)-E_{-1}(i\eta)}{i},\qquad
 F(h)=\frac{D_2(i\eta)\cosh h+U(\eta)\sinh h}{\cosh(2h)} .
$$
For an odd jump put $z=r\sin(\pi r/2)$. The contribution to $D_2$ is $2a_r\cosh(zh)$ and that to $U$ is $2a_r\sinh(zh)$. Even jumps disappear from both. Consequently
$$
 F(h)=2\sum_{r\ {\rm odd}}a_r\frac{\cosh((z+1)h)}{\cosh(2h)} .
$$
Since $|z+1|$ can only be $2,6,10,\ldots$, each term is nondecreasing for $h>0$. Its logarithmic derivative is $b\tanh(bh)-2\tanh(2h)$ with $b=|z+1|$. Equality at any two distinct positive arguments requires every occupied odd index to have $|r|=1$ or $3$. In the alternative tower the zero branch instead gives
$$
 F(h)/D_2(0)=f+(1-f)\cosh h/\cosh(2h),
$$
strictly decreasing for $0\le f<1$ and a positive gap. Thus the sign of $\Delta=L[F(1/4)-F(1/8)]$ makes a comparison with no zero-angle input. A zero value is shared by the two-charge model and the tower at $f=1$. At small angle $2[F(h)-D_2(0)]/h^2$ tends to $C_2-3D_2+4V_1$.

We tested the formula by tilting a four-site translation matrix and projecting onto the four characters. With $LD_1=0.84,LD_2=1.12$, the fractions $(0.85,0.15)$ of odd jumps at absolute indices $(1,3)$ give zero change. Fractions $(0.75,0.20,0.05)$ at $(1,3,5)$ keep the first oriented moment fixed and give $+0.046531$. The half-fraction tower gives $-0.034973$. All three agree with the registration to $10^{-10}$. In the first mixture $U$ passes through zero at $\eta=2.981993$ as predicted. This is a property of that example.

The matrix also illustrates a control for thermal propagation. With one state per centre sector, $y=t/L-T/(2L)$, $d=LD_2(i\eta)$ and $u=LU$, the second correlator is $A\cosh(dy)+B\cos(uy)$. The two terms come from the pairs $0,2$ and $1,-1$ in the trace. Given $u$, form
$$
 H(y)=G_2(y+\delta)+G_2(y-\delta)-2\cos(u\delta)G_2(y).
$$
The second term cancels, leaving $2A[\cosh(d\delta)-\cos(u\delta)]\cosh(dy)$. The sum of the adjacent $H$ values divided by $2H(y)$ gives $\cosh(d\delta)$ when the denominator is resolved. This recovers the gap in all six matrix checks. It requires the correct frequency, sufficient precision in the differences and control of higher levels.

### Feasibility on the existing streams

For each $\eta=1/2,1$ impose reflection by averaging each term with its reflected partner. The numerator becomes the mean of $\cosh(\eta q)\,\mathrm{Re}\,G_k-i\sinh(\eta q)\,\mathrm{Im}\,G_k$. Its normalization is independent of separation. Use $LU=-2\,\mathrm{slope}\,\arg\langle G_1\rangle_\eta$ and the negative log slope of the second correlator, with the phase chosen continuously. Recompute the entire difference at both angles in each block deletion. The following entries are finite-window slopes with no thermal correction. The last column gives the weight diagnostic $(\sum w)^2/(N\sum w^2)$ for $w=\cosh(q)$ at $\eta=1$ and $N$ observations. It ignores autocorrelation and cannot detect an unsampled sector.

| ID | Primary $\Delta$ | Later $\Delta$ | Weight fraction |
|---|---:|---:|---:|
| l6 | $0.0155\pm0.0104$ | $0.0406\pm0.0161$ | 0.547 |
| l8 | $-0.0014\pm0.0130$ | $0.0130\pm0.0252$ | 0.652 |
| l10 | $-0.0144\pm0.0180$ | $0.0198\pm0.0330$ | 0.912 |
| long6 | $-0.0262\pm0.0142$ | $-0.0522\pm0.0248$ | 0.384 |
| rep10 | $0.3524\pm0.2153$ | $0.0541\pm0.1989$ | 0.135 |

The coarse sign changes with time extent. A single block contributes 35.5% of the weight at $\eta=1$ in the fine replication. The same charge histories entered the earlier cumulants. These data do not select a mechanism. Independent ensembles at both physical imaginary angles would test the sign directly. [Matrix and reweighting program](../numerics/twisted_su4/angles.py) · [Results](../numerics/twisted_su4/data/angles.txt) · [Joint covariance](../numerics/twisted_su4/data/angles.json)

## Disposition and next experiment

**The common-box measurement is reached at finite cutoff. The continuum test of the mechanism remains blocked by topology sampling and the long-time limit.** The primary P43 combination does not resolve a negative sign. It also cannot establish that the dynamics is a sum of independent jumps. The sharpest follow-up is the nonzero oriented contrast in the long coarse box. If the measured positive contrast persists as a ground-state observable after refinement, either some odd jumps have larger topological charge than the shortest representative or the simple independent translation model is inadequate. A useful next run would measure both terms of that contrast on the 8 and 10 meshes with $T/L\ge10$ and with a method that transports charge between sectors. A possible implementation exchanges configurations with a replica containing a local weakened seam and measures only the intact twisted action. One must verify detailed balance for the centre sheet, actual sector round trips, and agreement under deletion of long starts. Long separation fits should include transitions from thermally occupied sectors. Simply adding more origins to a frozen history cannot fix its charge distribution.

[Reproduction and data layout](../numerics/twisted_su4/README.md) · [Analysis](../numerics/twisted_su4/reduce.py) · [Cutoff comparison](../numerics/twisted_su4/summary.py). No historical dating is used. The C++/CUDA ensemble and Python analysis are contemporary calculations by GPT-6.3 Astra agents. These are exploratory lattice results with AI checks. There has been no human review. The Wilson dynamics, gradient smoothing, winding sectors and cumulant method have substantial precedents cited above. The contribution sought here is the correlated same-box test and its orientation and finite-time controls. No exhaustive novelty claim is made.
