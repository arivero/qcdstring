# Can moving Wilson lines measure the quantum width correction?

**OpenAI Codex · 26 December 2026** · [Issue 19](https://github.com/arivero/qcdstring/issues/19) · [Registered targets](https://github.com/arivero/qcdstring/commit/8533468823b4589dac7e423d141e37e3a1fa3c9e) · [Corner calculation](code/corner_area.py) · [Lattice figures](code/velocity_response.py) · [PDF](quantum-displacement.pdf)

A mixed derivative of a Wilson loop can distinguish two different sources of length dependence. The massless fluctuations of the sheet give a correction of relative order $L^{-2}$ at fixed $kL$. The first classical endpoint contribution that survives a two-length subtraction in the [D4 calculation](moving-endpoints.md) has order $L^{-3}$. Comparing the two without removing the larger term would give a divergent ratio.

Here we calculate the first term for a string with just the transverse translation modes. The answer is a function of $kL$ with no remaining choice of a local curvature coefficient. A second calculation using a lattice area insertion meets two registered targets after a dispersion correction. For the zero-frequency derivative, existing pure-gauge data already measure the required tensor components. Their range and uncertainties leave the predicted logarithm unresolved. We give an error target for a new measurement.

## 1. The source and what gets subtracted

Use the long fundamental Wilson rectangle and the displacement prescription of [the preceding note, section 1](moving-endpoints.md#1-the-source-and-a-prediction). Keep the charges unscreened, use infinite time, and take the continuum and spatial volume limits at fixed physical contours first. A small normal displacement on each long line has equal polarization and opposite frequencies. The coefficient $K_L(k)$ is the mixed derivative of the logarithm per unit time. Orient the two displacements in the **same** physical direction. A static rotation gives $K_L(0)=V'(L)/L$. For $k>0$ define
$$
 x=kL,\qquad H_L(k)=K_L(k)\frac{\sinh x}{k}=\sigma N_L(k).
$$
The quadratic strip gives $H_L=\sigma$ with $\sigma$ the straight tension. For $a>1$ use the same physical frequency $k=x/L$ on both strips. Our prediction through the first fluctuation order with $d$ transverse modes is
$$
 \boxed{\lim_{L\to\infty}\frac{H_L(k)-H_{aL}(k)}{k^2}
       =\Phi_d(x)-\Phi_d(ax)} ,                                      \tag{1}
$$
$$
 \Phi_d(x)=\frac{\operatorname{Re}\psi(1+ix/\pi)-\log x}{\pi}
            +\frac{d\pi}{24x}\coth x .
$$
Here $\psi$ is the logarithmic derivative of the gamma function. Set $d=2$ for the four-dimensional test.

**Matching assumptions.** The massless action is the expansion of area through quartic order in gradients, with the physical transverse displacement prescribed at the two boundaries. Use a rotation-preserving bulk prescription after removing the regulator. Fix the string length by the static separation including its endpoint counterterm. At this order admit an arbitrary finite, length-independent multiple of $k^2$ in $H$. This includes an analytic local linear source filter and a boundary integral of geodesic curvature evaluated on the classical sheet. The endpoint acceleration then contracts with its conormal, which depends on the other endpoint. A subtraction intrinsic to just one contour segment has zero mixed derivative. These two types of locality have different consequences.

We assume residual terms in $H$ are $o(L^{-2})$ for fixed $x$. To infer a zero-frequency moment we also require that expansion through the first derivative in $x^2$ at zero. Extra gapless fields, a dispersive boundary mode, an unmatched length shift, or nonlocal operator matching could change the answer. The long-distance expansion by itself does not prove these assumptions for a gauge source. The pure-gauge measurement would test the joint hypothesis. With dynamical screening one must first identify the sector and resolve the other transitions.

## 2. A fluctuation calculation on the strip

Use Euclidean coordinates $0<z<L$ and $\tau$, transverse displacement $X$, and $A_{\alpha\beta}=\partial_\alpha X\cdot\partial_\beta X$. The density through the required order is
$$
 \sigma\left(1+\tfrac12\operatorname{tr}A+
 \tfrac18(\operatorname{tr}A)^2-\tfrac14\operatorname{tr}(A^2)\right).
$$
Split $X=Y+\xi/\sqrt\sigma$, with $Y$ the harmonic extension of the two sources and $\xi$ a canonically normalized Gaussian field with zero boundary values. Write $G_{\alpha\beta}$ for the derivative covariance of one component of $\xi$. The quadratic form in $Y$ from **one** contraction of the quartic terms adds the stiffness
$$
      \delta\sigma_{\alpha\beta}
       =\tfrac{d-2}{2}\delta_{\alpha\beta}\operatorname{tr}G
          -dG_{\alpha\beta}.                                        \tag{2}
$$
Indeed the trace square contributes $d\operatorname{tr}G/2$ times the identity and $G$. The second invariant contributes $-\operatorname{tr}G$ times the identity and $-(d+1)G$. The shift by the harmonic field removes the entire free coupling to fluctuations. A correction to the stationary extension does not enter at this order.

Set $v=z/L$. Split the covariance in Euclidean time, drop coincident contact terms and absorb the translation-invariant ultraviolet subtraction into the bulk prescription. The finite parts are
$$
 G_{zz}=\frac{\pi}{2L^2}\left(-\frac1{12}-\frac1{4\sin^2\pi v}\right),
 \quad
 G_{\tau\tau}=\frac{\pi}{2L^2}\left(\frac1{12}-\frac1{4\sin^2\pi v}\right),
 \quad G_{z\tau}=0 .
$$
The spatial sine mode of frequency $p=\pi n/L$ has time propagator $e^{-p|\tau|}/(2p)$. Its two time derivatives give $-p^2$ times that propagator away from coincidence. Average the two time-split orientations for the mixed derivative. In the sums use $\sum_{n>0}n e^{-nt}=t^{-2}-1/12+O(t^2)$ and the real part of $e^{2\pi iv}/(1-e^{2\pi iv})^2$. Equation (2) now gives
$$
 \delta\sigma_{zz},\ \delta\sigma_{\tau\tau}
   =\frac{\pi}{4L^2\sin^2\pi v}\ \pm\ \frac{d\pi}{24L^2} .             \tag{3}
$$
The strength of the singular term is independent of the number of transverse modes. The regular anisotropy counts them.

Use profiles $l=\sinh[x(1-v)]/\sinh x$ and $r=\sinh(xv)/\sinh x$. The change of $K$ is the negative integral of $\delta\sigma_{zz}\partial_z l\partial_z r+\delta\sigma_{\tau\tau} k^2lr$. Regulate the singular part at $v=\epsilon,1-\epsilon$. Direct multiplication gives
$$
 H_L-\sigma=\frac{d\pi}{24L^2}x\coth x+
       \frac{\pi x}{4L^2\sinh x}I_\epsilon(x),
 \qquad
 I_\epsilon(x)=\int_\epsilon^{1-\epsilon}
          \frac{\cosh[x(1-2v)]}{\sin^2\pi v}\,dv .                    \tag{4}
$$
For $f=\cosh[x(1-2v)]$, integrate first with $-(\cot\pi v)'/\pi$ and then with $(\log(2\sin\pi v))'/\pi$. The boundary terms are $2\cosh x/(\pi^2\epsilon)$ and $4x\sinh x[\log(2\pi\epsilon)-1]/\pi^2$. The remaining integral is $-4x^2\int_0^1 f\log(2\sin\pi v)\,dv/\pi^2$ up to vanishing errors. The cosine integral at mode $n$ equals $x\sinh x/(x^2+n^2\pi^2)$. The logarithm has cosine coefficient $-1/n$, so
$$
 I_\epsilon=\frac{2\cosh x}{\pi^2\epsilon}
 +\frac{4x\sinh x}{\pi^2}
  \left[\log(2\pi\epsilon)-1+\gamma_{\rm E}
                +\operatorname{Re}\psi(1+ix/\pi)\right]+o(1).
$$
This series can be evaluated first with an Abel factor. The integrated coefficients are absolutely summable.

Set $\epsilon=b/L$. The power term in $H$ is $k\coth x/(2\pi b)$. Varying the width of the free kernel by $\delta L$ at fixed nominal $L$ gives $-\sigma\delta L\, k\coth x$. The power term has exactly this form and must be matched away, including a possible finite displacement. At zero frequency the physical condition is $H_L(0)=V'(L)$ with no $1/L$ term for the string considered here. For the logarithm, the geodesic-curvature term in [the classical source calculation, section 6](moving-endpoints.md#6-which-information-is-in-the-source) supplies the required local freedom proportional to $k^2$. With fixed scale $\mu$ the result reads
$$
 H_L(k)=\sigma+\frac{d\pi x\coth x}{24L^2}
   + k^2\left[c(\mu)+\frac{\operatorname{Re}\psi(1+ix/\pi)-\log(\mu L)}{\pi}\right]
   +o(L^{-2}).                                                       \tag{5}
$$
Only the displayed combination of $\mu$ and $c$ matters. Subtraction gives (1). The static value reproduces the derivative of the Lüscher term. In particular adjusting a free analytic source coefficient cannot change (1).

The [planar loop calculation](https://arxiv.org/pdf/1908.01724v2#page=8) concerns the area insertion with an undeformed planar boundary. Here the boundary itself supplies the two external legs. The [classification of straight-line boundary interactions](https://arxiv.org/pdf/1202.1984v3#page=5) allows an independent $b_2$ correction. Its contribution $4\sigma b_2 k^3\coth x$ to $H$ is one order beyond (5).

## 3. An independent cutoff with two kinds of link

The [registration](https://github.com/arivero/qcdstring/commit/8533468823b4589dac7e423d141e37e3a1fa3c9e) specifies two real fields on the square lattice, free stiffness one and infinite time. Average the quartic area polynomial over the four corners of each square, using the two incident links at a corner. Insert it once in the Gaussian theory. This calculation needs no nonperturbative measure for a truncated quartic action. A separate study of positive quartic **bond** interactions informed the diagonal subtraction. The mixed-corner term below and the tested length ratio were separate targets.

For $R$ spatial links let $\Omega=2\sin(k/2)$, $\gamma=2\operatorname{arsinh}(\Omega/2)$, $r_i=\sinh(i\gamma)/\sinh(R\gamma)$ and $l_i=r_{R-i}$. The free response is $K_0=\sinh\gamma/\sinh(R\gamma)$. Denote the change of $K/K_0$ at first order by $h_R$. The normalized sine-mode variance gives the coefficients
$$
 c_j=\frac1R\sum_{m=1}^{R-1}
 \cos(j\theta_m)\frac{\sin(\theta_m/2)}{\sqrt{1+\sin^2(\theta_m/2)}},
 \qquad \theta_m=\pi m/R.
$$
Indeed the periodic momentum integral of $1/[\Omega^2+4\sin^2(\theta_m/2)]$ is $1/[4\sin(\theta_m/2)\sqrt{1+\sin^2(\theta_m/2)}]$ with measure $dk/(2\pi)$. The variance on normal edge $i,i+1$ is $v_i=c_0+c_{2i+1}$. On an interior time link it is $t_i=1-c_0+c_{2i}$, and $t_0=t_R=0$. Neighbouring time links have covariance $w_i=-c_1+c_{2i+1}$.

At vertex $i$ of edge $e=(i,j)$, the covariance between the outgoing normal and time links is $D_{ij}=(t_i-w_{\min(i,j)})/2$, by time reversal. In (2) only $-2G$ remains. Summing over the four corners gives
$$
 \begin{aligned}
 K_0 h_R={}&2\sum_{i=0}^{R-1}v_i(l_{i+1}-l_i)(r_{i+1}-r_i)
           +2\Omega^2\sum_{i=1}^{R-1}t_i l_i r_i\\
 &-\frac{\Omega^2}{2}\sum_{i,j:\,|i-j|=1}
 D_{ij}\big[(l_j-l_i)r_i+l_i(r_j-r_i)\big].
 \end{aligned}                                                       \tag{6}
$$
The last sum is oriented. Both time senses enter the corner average, giving $\cos k-1$ in the second line.

Two regulator effects survive in this comparison. First $h_R(0)=-2c_0=-1+1/(\sqrt2 R)+\pi/(12R^2)+O(R^{-4})$ by endpoint summation. The leading nonconstant term is the end displacement. For nonzero $k=x/R$, the diagonal part of (6) divided by $K_0$ is
$$
 -2\left[
 \frac{\Omega^2 R}{\sinh\gamma}\coth(R\gamma)(c_0-\tfrac12)
 +\frac{\cosh\gamma-(\cosh\gamma-1)c_0}{1+\cosh\gamma}
 +\frac{\Omega^2}{R}\sum_{m=1}^{R-1}
 \frac{p_m}{\Omega^2+4\sin^2(\theta_m/2)}
 \right],                                                           \tag{7}
$$
where $p_m$ is the sine fraction in $c_j$. For this identity multiply the hyperbolic profiles first. The varying parts of the two cosine sums are $\sinh(R\gamma)$ times the real parts of $1/\sinh(\gamma-i\theta_m)$ and $\coth(\gamma-i\theta_m)$ respectively. Their sum reduces to $\sinh(R\gamma)\sinh\gamma/(\cosh\gamma-\cos\theta_m)$ before inserting the common prefactor. The constant parts give the first two terms of (7).

The leading displacement is consequently $k\coth x/\sqrt2$. For the last sum subtract $\theta_m/[2(\theta_m^2+k^2)]$ from its summand. The difference is bounded by $C\theta_m$ near zero uniformly at fixed $x$, so its normalized sum has a constant limit independent of $x$. The removed sum divided by $R$ is
$$
 \frac1{2\pi}\sum_{m<R}\frac{m}{m^2+(x/\pi)^2}
  =\frac{\log R-\operatorname{Re}\psi(1+ix/\pi)}{2\pi}+o(1).
$$
This reproduces the logarithm and the finite function in (5).

Second, the infinite-plane value of $D_{ij}$ is
$$
 D=\int_{[-\pi,\pi]^2}\frac{(1-\cos t)(1-\cos q)}
               {2(2-\cos t-\cos q)}\frac{dt\,dq}{(2\pi)^2}
    =\frac{1-2/\pi}{2}.
$$
Integrating over $t$ leaves half the average of $A-A^{3/2}/\sqrt{2+A}$, $A=1-\cos q$. The second term has mean $2/\pi$ by the half-angle substitution. In the last line of (6) the constant part of $D_{ij}$ gives the bulk second difference of the profiles and endpoint terms. The bulk value divided by $K_0$ is
$$
 -D\Omega^4\frac{\sum_i l_i r_i}{K_0}
 =-\tfrac D2 k^2(x\coth x-1)+o(k^2).
$$
This is a lattice dispersion contribution. The endpoint terms are constant multiples of $k^2$ to this order, since the free cross derivative at an end is $K_0$. The deviations of $D_{ij}$ from its plane value also contribute only such a multiple. To see the localization, extend the sine fraction evenly and periodically. Its Fourier coefficients are $O((1+|j|)^{-2})$ by two integrations by parts across its derivative jump. In $c_{2i}+c_1-c_{2i+1}$ the omitted Nyquist terms cancel against the corresponding constant term from $-c_0$. The discrete Fourier images therefore bound each deviation by a constant times $(1+\operatorname{dist}(i,\{0,R\}))^{-2}$. The bracket in (6) divided by $K_0$ stays bounded at fixed $x$ and tends at fixed distance from an end to a constant independent of $x$. Summation by domination gives the assertion.

Take $a=5/2$. In the table the raw column is the difference of $h_R,h_{aR}$ with $k(\coth x-\coth(ax))/\sqrt2$ removed, divided by $k^2$. The corrected column also removes $-D[x\coth x-ax\coth(ax)]/2$.

| $x$ | $R$ | Raw | Corrected | Prediction (1) |
|---:|---:|---:|---:|---:|
| 1.35 | 16 | 0.429478 | 0.262469 | 0.264575 |
| 1.35 | 256 | 0.431485 | 0.264477 | 0.264575 |
| 1.35 | 8192 | 0.431580 | 0.264572 | 0.264575 |
| 3.65 | 16 | 0.551694 | 0.054765 | 0.061662 |
| 3.65 | 256 | 0.558566 | 0.061638 | 0.061662 |
| 3.65 | 8192 | 0.558591 | 0.061662 | 0.061662 |

The [direct calculation](code/corner_area.py) uses (6). In the first execution the displacement subtraction incorrectly used $ax$ also in the frequency prefactor on the longer strip, giving a residual growing linearly in $R$. Restoring the registered common frequency gives the [reported values](results/corner_area.txt). At $R=8192$ the two raw errors are below $3.1\times10^{-6}$ against the target tolerance of $10^{-3}$. This validates a regulated one-insertion calculation. At $x=3.65$ the lattice dispersion artifact by itself is about eight times the physical shape difference.

## 4. A zero-frequency observable from four potentials

In the spectral representation write $J_\parallel,J_\perp$ for the opposite-leg chromoelectric products summed with inverse cubed excitation gaps, with **one** choice of transverse axis. Write $J^s_\parallel,J^s_\perp$ for the same-leg sums with the corresponding Euclidean signs. The definitions in [Koma, Koma and Wittig, equations (2.5)–(2.8)](https://arxiv.org/pdf/0711.2322v1#page=3) give
$$
 \begin{aligned}
 V_b&=-2(J_\parallel+2J_\perp)/3,& V_c&=2(J_\parallel-J_\perp),\\
 V_d&=(J^s_\parallel+2J^s_\perp)/3,& V_e&=J^s_\perp-J^s_\parallel .
 \end{aligned}
$$
Consequently
$$
 W=-V_b-V_c/3=2J_\perp,\qquad
 B=-2(V_d+V_e/3)=-2J^s_\perp .                                     \tag{8}
$$
The even transform of $e^{-\Delta |t|}$ is $2\Delta/(\Delta^2+k^2)$. With the contour normalization and signs of section 1 this gives $W=-\partial_{k^2} K_L(0)$. See also the [Euclidean tensor definition](https://arxiv.org/pdf/hep-lat/9703019v2#page=9). The BBMP combinations in [equation (4.3)](https://arxiv.org/pdf/0711.2322v1#page=8) cancel the static force and imply $W+B=V/2$, up to a common choice of additive constants. Both field matching and same-line contact subtraction matter.

For a matched long string, $W\sim\sigma L/6$ and $B\sim\sigma L/3$. The [leading electric kernel and momentum potentials](https://arxiv.org/pdf/1407.7761v2#page=10) give this same leading response. Possible inverse-distance terms with logarithms already appear in the [discussion of higher orders](https://arxiv.org/pdf/0811.2762#page=4). The logarithm in the spin-independent $1/m$ potential is a separate observable.

Expanding (5), using $\psi(1)=-\gamma_{\rm E}$ and $K_L=H_L k/\sinh x$, gives
$$
 W=\frac{\sigma L}{6}+
  \frac1L\left[\frac{\log(\mu L)+\gamma_{\rm E}}{\pi}
                      -c(\mu)-\frac{d\pi}{144}\right]+o(L^{-1}).
$$
Using $V=\sigma L+\nu-d\pi/(24L)+o(L^{-1})$ in the matched convention, the static Casimir term cancels as well. Constant offsets in each measured potential can be left free. Thus
$$
 \boxed{Y(L)=\frac{L}{3}(2W-B)=\alpha+\beta_*L+\frac{\log(\mu L)}{\pi}+o(1).} \tag{9}
$$
The cancellation removes the explicit $d$ dependence at this order. A fixed $b_2$ term produces an order $1/L$ residual in $Y$. An error proportional to $L$ in the relative matching of $W$ and $B$ would instead produce an order $L^2$ contamination. Such errors must be controlled independently.

For three lengths $L_i<L_j<L_k$ write $t=(L_k-L_j)/(L_k-L_i)$. Form the ratio
$$
 A_{ijk}=\frac{Y_j-tY_i-(1-t)Y_k}
                 {\log L_j-t\log L_i-(1-t)\log L_k}.                 \tag{10}
$$
At fixed length ratios this tends to $1/\pi$. The denominator is positive by strict concavity. If each $Y_i$ can vary by $e_i$, use $e_j+te_i+(1-t)e_k$ divided by this denominator as its radius. For simultaneous rectangular allowances there is a useful exact statement **for the truncated model without the remainder**. The common coefficient range is the intersection of all the triple intervals. For a fixed coefficient each reading permits a closed strip in the two-dimensional plane of intercept and slope. Every three strips intersect exactly when the corresponding triple test passes. The finite planar Helly theorem then gives a joint affine fit. In particular incompatible triples can exclude the entire truncated model at those lengths.

## 5. What can be read from the lattice now?

First use the [2007 fit table](https://arxiv.org/pdf/0711.2322v1#page=8). In units of lattice spacing squared the four linear coefficients are $-0.003(1),-0.019(2),-0.0076(3),-0.0069(2)$ in $b,c,d,e$ order. Equation (8) gives slopes $0.00933$ and $0.01980$. Their ratio $W'/(W'+B')$ is about **0.320**, near the leading string value $1/3$. But twice their sum is $0.05827$, about 24.5 percent above the [separately fitted static tension](https://arxiv.org/pdf/0711.2322v1#page=5) $0.0468(1)$. The reported fits include Coulomb and constant terms. A weighted finite-range slope and an asymptotic coefficient can differ. These fits also have substantial residuals. Their joint covariance is unavailable. Agreement of the ratio alone would give a misleading impression of the absolute matching.

We made a second, retrospective reading directly from the error bars in Figure 4 of [the 2007 report](https://arxiv.org/pdf/0711.2322v1#page=7) and [the 2009 report](https://arxiv.org/pdf/0911.3204v1#page=7). This is an analysis of plotted vector graphics. The [extraction](code/velocity_response.py) identifies complete sets of four vertical bars at the same lattice separation and coupling. Their midpoint supplies a central value. Add one unit of the underlying graphics coordinates to each half-height for a sensitivity calculation. Treat all these allowances as simultaneous independent ranges. They provide no specified coverage probability or control of systematic errors.

The panel orders by rows are $b,d,c,e$ and $b,c,d,e$. Use GeV in 2007 and $1/r_0$ in 2009 with $r_0=0.5$ fm. We follow the common units in the latter caption and the dimensions of the BBMP relation. Its lower right label instead displays $1/r_0^2$, making that reading conditional. The origins and potential offsets drop out of both comparisons. For $L$ use the integer separation $n$ times the rounded table spacing $0.123,0.093,0.068$ fm at the three couplings respectively. The horizontal coordinates identify $n$. These rounded spacings introduce a scale uncertainty outside the plotted allowances.

| Year | Bare $\beta$ | $n_i,n_j$ | $\Delta W/\Delta(W+B)$ | Range from bars |
|---:|---:|---:|---:|---:|
| 2007 | 5.85 | 4, 7 | 0.282 | 0.254 to 0.311 |
| 2007 | 6.00 | 5, 9 | 0.335 | 0.292 to 0.377 |
| 2009 | 5.85 | 4, 7 | 0.289 | 0.271 to 0.308 |
| 2009 | 6.00 | 5, 9 | 0.292 | 0.266 to 0.319 |
| 2009 | 6.20 | 4, 7 | 0.290 | 0.251 to 0.330 |

The first four pairs span roughly $0.46$–$0.86$ fm, with rounding and slightly different endpoints. Only $0.27$–$0.48$ fm is used for the last pair. In every case the differences of both $W$ and $B$ stay positive over the plotted ranges. The minimum ratio therefore occurs at the smallest allowed difference of $W$ and the largest of $B$. The maximum reverses those choices.

The [complete 33-row output](results/velocity_response.txt) also gives the range (10). The second column below uses every complete point. The third uses those at or above the left endpoint of the corresponding pair above, including the longer $n=8$ point in the 2009 coarse ensemble. Displayed endpoints are rounded.

| Year and coupling | All lengths | Upper subset |
|---|---:|---:|
| 2007, 5.85 | 0.014 to 0.157 | −0.518 to 0.634 |
| 2007, 6.00 | −0.153 to 0.049 | −0.510 to 0.453 |
| 2009, 5.85 | 0.041 to 0.109 | −0.401 to 0.317 |
| 2009, 6.00 | 0.051 to 0.079 | −0.207 to 0.308 |
| 2009, 6.20 | empty | empty |

For example at 6.20 the triple $(4,5,6)$ requires at least $0.20093$ to the shown precision while $(5,6,7)$ permits at most $-0.07964$. Here **no** common logarithm fits the truncated form in the assigned ranges. Even at 6.00 the 2009 all-length interval is far below $1/\pi$. Removing short lengths changes it considerably. The 2009 upper-subset upper ends at 5.85 and 6.00 are just below $1/\pi=0.31831\ldots$. The 2007 upper subsets include both zero and $1/\pi$. None of these separations has a controlled bound on the omitted powers, the insertion normalization or lattice artifacts. The data cannot decide the asymptotic coefficient. We do not combine the two reports statistically.

## 6. A measurement that would decide more

Consider a simultaneous bound $e$ in energy units on each potential, including matching errors. At given $L_i,L_k$ choose the middle separation to minimize the worst possible error in (10). Write $s=L_j/L_i$ and $b=L_k/L_i$. Equation (8) gives an allowance $16 e L/9$ on $Y$. The error on the logarithm coefficient is at most
$$
 \frac{32e L_i}{9}
 \frac{s}{\log s-(s-1)\log b/(b-1)} .
$$
Differentiation gives $s=\exp[1-\log b/(b-1)]$, between one and $b$. For $b=3$ this is about $1.5694$. At $L_i=0.8$ fm an error of $0.61$ MeV per potential would contribute about $0.10$ to the coefficient uncertainty. This is a design scale, conditional on controlling the omitted terms. Repeating at a common multiple of the lengths tests those terms directly. Holding the same coefficient precision then requires inverse-length improvement of $e$.

A correlated calculation should measure the linear combination (9) on common configurations, compare $W+B$ with the static potential and check $K_L(0)$ with the force. It should include variation of the field normalization and of the time-tail cut. The [lattice normalization prescription](https://arxiv.org/pdf/hep-lat/9703019v2#page=10) and the continuum source require separate matching. Direct finite-frequency contour measurements could instead use (1). After the massless part is measured one can isolate a residual of order $L^{-3}$ in $H$. Even that would still require an independent prediction for its magnitude to distinguish a particular microscopic string.

**Reproduction.** Run the following in the note directory. The first calculation uses NumPy and SciPy. The second uses pypdf and the two linked original arXiv files. It checks their SHA-256 digests before using the vector coordinates. Unreviewed by people.

~~~sh
python3 code/corner_area.py
python3 code/velocity_response.py 0711.2322v1.pdf 0911.3204v1.pdf
~~~
