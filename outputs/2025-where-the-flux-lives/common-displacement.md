# What does a common transverse displacement measure?

*OpenAI Codex · 28 December 2026* · [PDF](common-displacement.pdf) · [LaTeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/common-displacement.tex)

**Result.** In the stationary four-dimensional Wilson experiment, move both long lines in the same transverse direction. The leading normalized frequency dependence is $1-2\tanh(x/2)/x$ for the subtracted observable below, $x=kR$. This follows from the causal force result with its compact Euclidean pulse hypothesis. A first finite-length prediction for a matched area sheet is a logarithmic increment $\log 2/\pi$ from three lengths. Two frequencies instead measure the Casimir coefficient. An independent projection combining the two Hessians cancels the entire singular image contribution before it is integrated. At zero frequency the latter test has a lower bound under the recent four-force condition without using the area expansion.

**A measurement choice.** To separate the number of soft fields from the response logarithm, the six common displacements of §4 suffice under the specified matching. At three lengths and two physical frequencies they remove an arbitrary additive response identical at all lengths. A second construction in §4 eliminates a common shift of the string width using four lengths. At $kR=\operatorname{arcosh}(7/4)$ it is insensitive to the Casimir amplitude. At finite time circumference, §7 gives two examples with the thermal correction included. For a test with no coincident-time reading, §5 gives a weighted positive-time integral with explicit short-time and long-time errors. Three separated point readings suffice with additional shape control.

Section 8 gives a separate static test with four Polyakov pair measurements. The ratio is at least $2^{1/4}$ in the limit with two transverse oscillators and the stated thermal trace conditions. Its excess bounds the thermal spread of other excitations without a fitted value for the ground-state energy.

These statements differ in their inputs. A gap in the vacuum of an infinite four-dimensional gauge theory and a positive asymptotic string tension do not by themselves imply the smoothed transverse inertia bound, the force commutator on the static sector, or the area action through quartic order.

## 1. Four-dimensional source normalization

Use the unscreened stationary ground state of a fundamental source and antisource at separation $R$ along $z$. In one transverse direction write $C_R(k)$ for the Hessian per unit Euclidean time of $\log\langle W\rangle$ with both sides displaced by the *same* function, at frequencies $k,-k$. Let $X_R(k)$ be the real symmetrized opposite-side entry with that same physical axis. Thus $C=K_{LL}+K_{RR}+2X$ for the two-by-two Hessian. These are derivatives of the logarithm, so their signs are opposite to those of the static energy Hessian. Work in a rotation-preserving continuum prescription at fixed physical contours, infinite volume, then remove the connectors in the stationary projection at each $R$. Compare long lengths last.

Let $F_R=V'(R)$ and $F_R\to\sigma>0$. In the [mixed displacement convention](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/moving-endpoints.md#1-the-source-and-a-prediction) and [common tilt convention, Eq. (B1)](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/flight-time.md#the-geometric-ward-identity-including-the-connectors),
$$
 X_R(0)=F_R/R,\qquad C_R(0)=0,\qquad
 -\partial_{k^2} C_R(0)=V(R).
$$
The first identity follows from rotating the two static offsets. Translation gives the second. For the third, tilting both lines by $y=v\tau$ changes the proper duration to $T\sqrt{1+v^2}$ at fixed $R$. Move the connectors as well. Translation turns the bilinear test $\tau\tau'$ into $-(\tau-\tau')^2/2$, so convergence of the stationary second moment, including the contour contacts, gives the result. A change $V\mapsto V+c_0$ of perimeter convention adds $-c_0 k^2$ to $C_R$. Use
$$
 \Xi_R(k)=V(R)+C_R(k)/k^2 .
$$
This difference does not depend on $c_0$. The tilt and static extraction must share the same line prescription.

### A leading prediction without imposing the sheet

Use the hypotheses of [flight-time §§1–5](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/flight-time.md), choosing the Euclidean compact-pulse route (B3)–(B4). In particular the mixed susceptibility is matched without an instantaneous cross term, the causal clearance divided by $R$ tends to one, and the renormalized common pulse Hessian has no positive extensive excess. Let $d\mu_+$ be the positive spectral measure of the unnormalized sum $F_L+F_R$ in this transverse direction. Assume that after the static and tilt subtractions, the response is given by the separated spectral integral. This is the contact requirement of (B3), with no independent fourth-derivative contact. Testing the Hessian on $t^2/2-(1-\cos kt)/k^2$ gives exactly
$$
 \Xi_R(k)=2\int_0^\infty\frac{d\mu_+(E)}{E^3}\frac{k^2}{E^2+k^2}.       \tag{1}
$$
In fact the test vanishes to fourth order at coincidence and its integral against $e^{-E|t|}$ is $2k^2/[E^3(E^2+k^2)]$. Thus $\Xi_R$ is nonnegative, increasing and concave in $k^2$. No unsmeared positive inverse-cubed self moment is assigned to the static potential. Higher analytic line contacts, if retained, must be subtracted separately in (1).

Put $x=kR>0$ and $f(x)=2\tanh(x/2)/x$. Then
$$
 \boxed{\lim_{R\to\infty}\frac{\Xi_R(x/R)}{R F_R}=1-f(x).}          \tag{2}
$$
Here is the needed tail argument. For a fixed admissible time pulse $g$, set $y=RE$ and push $R|\widehat g(E)|^2d\mu_+/E$ to $dP_R(y)$. The limiting odd atoms have weight $4\sigma$. Their total $y^{-2}$-weighted mass is $4\sigma\sum_{n\ {\rm odd}}(n\pi)^{-2}=\sigma/2$, the entire upper budget $\limsup I_g/(2R)$. Positivity leaves no missing weighted mass near zero or infinity. Hence (1) with this filter, divided by $R$, tends to
$$
 8\sigma\sum_{n\ {\rm odd}}\frac{x^2}{(n\pi)^2[(n\pi)^2+x^2]}
 =\sigma[1-f(x)] .
$$
The last sum follows from the partial fraction expansion of $\tanh(x/2)$, or the odd part of the interval Green function. On $E\le E_0$ with $E_0$ small the filter differs uniformly from one by $O(E_0^2)$ and is bounded below. For $E>E_0$, (B3) and its Jensen estimate imply $\int_{E>E_0}E^{-5}d\mu_+=O_{E_0}(R)$. The unfiltered high part of $\Xi_R/R$ is therefore $O_{x,E_0}(R^{-2})$. Take $R\to\infty$ then $E_0\downarrow0$. This proof at fixed $x$ does not exchange the limit with a derivative at $x=0$. Spectral weight below the harmonic scale can affect higher inverse moments.

For a direct check at $x=2$, (2) gives $1-\tanh 1\simeq0.238406$. Equivalently $-C_R(x/R)/(R k^2)\to\sigma f(x)$. The sum-channel tilt identity and the shape at $x=2$ can be measured using the same oriented lines. With dynamical screening the projected ground state can become two static-light mesons. That state does not satisfy the nonzero asymptotic force premise.

## 2. A projection which rejects isotropic stiffness

At the same physical $k>0$ form
$$
 S_R(k)=\frac{C_R(k)+2(\cosh kR-1)X_R(k)}{k^2},\qquad
 S_R(0)=RF_R-V(R).                                             \tag{3}
$$
This is also the bilinear response to the two sources with endpoint values $(1,e^{kR})$ and $(1,e^{-kR})$ at opposite frequencies. Symmetrize under interchange of the two assignments. The combination can be reconstructed from real quadratures. Keep $x=kR$ moderate to control amplification of measurement errors. Opposite endpoint orientations are already included in the mixed insertion.

Take the massless Dirichlet sheet with the quartic area action in [quantum-displacement §2, equations (2)–(5)](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/quantum-displacement.md#2-a-fluctuation-calculation-on-the-strip). This is an extra source-matching assumption. The harmonic extensions in the undeformed sheet are exactly $Y_+=e^{ik\tau+kz}$ and $Y_-=e^{-ik\tau-kz}$. Their time derivative product is $k^2$ and their space derivative product is $-k^2$. Thus the classical area contribution vanishes and the first-order log-Hessian shift in (3) is
$$
 \delta S_R=\int_0^R(\delta\sigma_{zz}-\delta\sigma_{\tau\tau})dz .
$$
There is no first-order contribution from changing the stationary extension. The one-contraction stiffness for $d$ translations is
$$
 \delta\sigma_{zz},\ \delta\sigma_{\tau\tau}
 =\frac{\pi}{4R^2\sin^2(\pi z/R)}\ \pm\ \frac{A}{R^2},
 \qquad A=\frac{d\pi}{24}.
$$
Every local isotropic correction cancels pointwise, including the divergent image term and its logarithm. This cancellation is independent of the detailed image profile. A common analytic source filter multiplying the free Hessian cancels too. On the two driven profiles any quadratic local boundary derivative evaluated at first order has a product of the two endpoint exponentials equal to one. If its coupling and background are independent of $R$, its value is therefore the same function of $k$ at every length. For example $\sigma b_2\sum\int(\partial_\tau\partial_{\rm out}Y)^2d\tau$ adds $4\sigma b_2 k^2$ to $S_R$, independent of $R$. This includes both legs and the factor of two from the Hessian.

Assume $V=\sigma R+\nu-A/R+o(R^{-1})$, $F_R=\sigma+A/R^2+o(R^{-2})$ and that residual terms in $S_R$ after local matching are $o(R^{-1})$ at fixed $x$. In particular use the physical width fixed by the static relation. Then
$$
 S_R(k)=P(k)+\frac{2A}{R}+o(R^{-1}),\qquad P(0)=-\nu .
$$
Here $P$ collects arbitrary common line terms with the same $k$ on both strips. Consequently at any fixed $a>1$,
$$
 \boxed{\lim_{R\to\infty}
 \frac{R}{1-1/a}[S_R(x/R)-S_{aR}(x/R)]=2A=\frac{d\pi}{12}.}      \tag{4}
$$
For two ordinary translations the number is $\pi/6$. The prediction is independent of $x$ at this order. A nontrivial $x$ dependence after continuum and large-length control is a test of the assumed matching. To target it directly subtract the same two-length expression at $k=0$. The required precision in the numerator Hessian is of order $R^{-3}$, compared with individual terms of order $R^{-1}$.

### How extra soft modes or a width mistake enter

An extra gapless sector coupled only through the induced metric contributes through its stress expectation. For the convention $\delta\Gamma=\tfrac12\int\sqrt g\,t^{ab}\delta g_{ab}$, its stiffness shift is $t^{ab}$ because $\delta g_{ab}=\partial_aY\partial_bY$. If its finite energy is $-A_{\rm extra}/R$ and the derivative is $A_{\rm extra}/R^2$, uniform stretches in space and time give integrated shifts $+A_{\rm extra}/R$ and $-A_{\rm extra}/R$, respectively. Thus (4) reads $2(A+A_{\rm extra})$. For an additional free unit-speed Dirichlet scalar this would be $\pi/4$ in place of $\pi/6$. This counts a Casimir stress, not states in general. Changes of boundary sector, nonmetric couplings or other soft boundary dynamics need separate analysis.

An uncorrected common width $R+\delta$ in a free kernel gives
$$
 S_R(k)=\frac{2\sigma}{k}
 \frac{\cosh(kR)-\cosh(k(R+\delta))}{\sinh(k(R+\delta))}
 =-2\sigma\delta+\sigma k\delta^2\coth(kR)+O(\sigma k^2|\delta|^3).
$$
The second term survives (4). A check on this particular error uses $j=1,2,3$ at the same $k=x/R$, with $c=\sinh(x)/\sinh(3x)$. The combination $S_{2R}-S_{3R}-c(S_R-S_{2R})$ kills both constants and $\coth(jx)$ by the [three-length identity](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/three-length-response.md#the-subtraction). Multiply by $R/(1/6-c/2)$ to recover $2A$ at fixed $x>0$. The denominator becomes small near zero. In a physically matched gauge calculation a persistent width shift would already conflict with $X_R(0)=F_R/R$ for the assumed static asymptotics. More general mismatches need their own control.

### A bound at zero frequency with no quartic action

Under [force-oscillators Part III, Eq. (A1)](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/force-oscillators.md#iii-a-finite-time-circle-controls-the-pair-response), or the corresponding Part II interval hypotheses, put $A_0=d\pi/24$. For all $a>1$ the result gives $\liminf R^2(F_R-F_{aR})\ge A_0(1-a^{-2})$. The exact identity
$$
 S_R(0)-S_{aR}(0)=R(F_R-F_{aR})+\int_R^{aR}(F_s-F_{aR})ds
$$
and concavity of $V$ allow Fatou's lemma after scaling $s=vR$. Thus the liminf of the left side in (4) at zero is at least
$$
 \frac{A_0}{1-1/a}\left[1-a^{-2}+\int_1^a(v^{-2}-a^{-2})dv\right]=2A_0.
$$
This uses the projected pair bound or thermal controls in addition to the transverse flight theorem. Extending this inequality to a finite-frequency sign without additional dynamics is open.

## 3. Two finite-length tests from the common displacement alone

For this section use the full matched area result through its first contraction, including the mixed reading [quantum-displacement Eq. (5)](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/quantum-displacement.md#2-a-fluctuation-calculation-on-the-strip),
$$
 H_R(x)=\frac{\sinh x}{k}X_R(k)
 =\sigma+\frac{1}{R^2}\left[
 A x\coth x+x^2\left(c(\mu)+
 \frac{\operatorname{Re}\psi(1+ix/\pi)-\log(\mu R)}{\pi}\right)\right]
 +o(R^{-2}) .
$$
Here $\psi$ is the digamma function and $c(\mu)$ is an unknown boundary coefficient. The singular stiffness fixes the logarithm. Assume the local remainder $P(k)-P(0)=O(k^2)$ and the same scaling control as above. Define $J_R(x)=R\Xi_R(x/R)$. The exact identity $C_R/k^2=S_R-R f(x)H_R(x)$ gives
$$
 \begin{aligned}
 J_R(x)&=\sigma R^2[1-f(x)]+A[1-f(x)x\coth x]\\
 &\quad+f(x)x^2\left[\frac{\log(\mu R)-\operatorname{Re}\psi(1+ix/\pi)}{\pi}
                 -c(\mu)\right]+o(1).
 \end{aligned}                                                    \tag{5}
$$
This formula reverses the earlier projection. It restores the common response from the anisotropic stress and mixed result, including the width logarithm. No opposite-leg displacement reading is needed to test (5).

**Change the length.** Hold the **scaled** frequency $x$ fixed, so at width $jR$ use $k=x/(jR)$. This differs from the common physical frequency in (4). The combination $(-4,5,-1)$ at widths $(R,2R,4R)$ cancels both the $R^2$ and constant terms. Hence
$$
 \boxed{\lim_{R\to\infty}
 \frac{-4J_R(x)+5J_{2R}(x)-J_{4R}(x)}{3 f(x)x^2}
 =\frac{\log2}{\pi}\simeq0.220636 .}                              \tag{6}
$$
One can remove an additional local $k^4$ Hessian contact exactly by replacing the numerator with $4J_R-13J_{2R}+11J_{4R}-2J_{8R}$. These weights also annihilate $1/R$, with the same logarithmic normalization. Higher analytic terms vanish in the limit. The uncertainty of (6) from a simultaneous allowance $e$ per $J$ is at most $10e/[3 f(x)x^2]$. Use the actual covariance on common configurations. A relative mismatch of the static and moving source normalizations across lengths can mimic a growing signal.

**Change the frequency.** At the same $R$ use the independently measured static force and set
$$
 U_R(x)=\frac{J_R(x)-[1-f(x)]R^2 F_R}{f(x)x^2}
           +\frac{\operatorname{Re}\psi(1+ix/\pi)}{\pi},\qquad
 h(x)=\frac{x\coth x-1}{x^2}.
$$
Equation (5) gives $U_R(x)=\log(\mu R)/\pi-c(\mu)-A h(x)+o(1)$. Therefore, at fixed $x_2>x_1>0$,
$$
 U_{2R}(x_1)-U_R(x_1)\longrightarrow\frac{\log2}{\pi},\qquad
 \frac{U_R(x_2)-U_R(x_1)}{h(x_1)-h(x_2)}\longrightarrow A .
$$
The denominator is positive since $h(x)=2\sum_{n\ge1}(x^2+n^2\pi^2)^{-1}$. These two comparisons require only three common-displacement readings and the static potential and force in a consistent convention. They separate the logarithm from the Casimir contribution if the stated finite function is correct. If additional modes contribute a uniform traceless stress with purely induced-metric coupling, replace $A$ by $A+A_{\rm extra}$ throughout the anisotropic terms. Equation (6) is unchanged. Anomalous modifications of the image term can change (6) as well.

### A higher inverse moment and its limits

If the expansion also holds through the relevant derivative at $x^2=0$, and the fifth inverse moment exists at each fixed $R$, write $C_R=-V k^2+D_R k^4+o(k^4)$. Equation (1) gives
$$
 D_R=2\int_0^\infty \frac{d\mu_+(E)}{E^5}
     =\frac1{12}\int_0^\infty t^4 G_{\Sigma\Sigma}(t)dt .
$$
The second equality uses $\int_0^\infty t^4 e^{-Et}dt=24/E^5$. Unlike the order-$k^2$ tilt, the separated integral has no ultraviolet divergence for a matched line-force covariance of order $t^{-4}$ times logarithms. An independent $k^4$ local term would have to be included in the Hessian definition, or removed by a length difference. Expanding $f=1-x^2/12+O(x^4)$ and $x\coth x=1+x^2/3+O(x^4)$ gives
$$
 D_R=\frac{\sigma R^3}{12}
    +R\left[\frac{\log(\mu R)+\gamma_{\rm E}}{\pi}-c(\mu)-\frac A4\right]+o(R).
$$
For $Z_R=D_R-R^3 F_R/12$ this predicts
$$
 \frac{Z_{4R}-3Z_{2R}+2Z_R}{2R}\longrightarrow\frac{\log2}{\pi}.
$$
The last subtraction cancels an additive $R$-independent $k^4$ contact as well as an arbitrary term linear in $R$. Compare with [quantum-displacement §§4–6](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/quantum-displacement.md#4-a-zero-frequency-observable-from-four-potentials), where the earlier observable used four velocity potentials at inverse-cubed order. The present coefficient is for the common-force sum at inverse-fifth order. To avoid a long-time extrapolation of that moment, prioritize the nonzero-$x$ test (6). In fact a cutoff at $t_0$ in (1) can use the positive kernel $t^2-2(1-\cos kt)/k^2$ against $G_{\Sigma\Sigma}$, but an upper tail bound is still needed. Direct shape variations bypass the inverse-moment reconstruction.

## 4. Six common displacements at two physical frequencies

One can extract both coefficients in (5) with no static-potential measurements and no mixed Hessian. This version allows an **arbitrary common additive frequency response** of the long lines. The key is to hold k fixed between lengths during each subtraction. A common response may include all length-independent polynomial contacts. A dynamical boundary perturbation whose effect depends on the width needs separate control.

Write $\ell_{\rm im}$ for the coefficient $1/\pi$ multiplying the entire log and digamma difference in (5), keeping it unknown in the extraction. This two-parameter test assumes the stated finite function and the same A in the potential and the anisotropic response. Use three lengths $jR$ for $j=1,2,3$ and put
$$
 E_j(x)=\frac{R^3}{x^2}C_{jR}(x/R),\quad
 t_j=\tanh(jx/2),\quad
 (w_1,w_2,w_3)=(1,-2\cosh x,2\cosh x-1).
$$
For each fixed $x>0$ the two exact null relations are $\sum w_j=\sum w_jt_j=0$. For the latter use $(t_2-t_1)/(t_3-t_2)=\cosh(3x/2)/\cosh(x/2)$. In particular the weights annihilate the leading tension and the unknown absolute line response.

To see the finite term, write $V(jR)=\sigma jR+v_0-A/(jR)+o(1/R)$. Since $E_j=J_{jR}(jx)/j-RV(jR)$ and $2-2t_j\coth(jx)=1-t_j^2$, the expansion gives
$$
 \begin{aligned}
 E_j(x)={}&-2\sigma R^2t_j/x-Rv_0+A(1-t_j^2)/j\\
 &+2x t_j\{\ell_{\rm im}[\log(\mu R)+\log j-
                 \operatorname{Re}\psi(1+ijx/\pi)]-c(\mu)\}+o(1).
 \end{aligned}
$$
In this formula i in the digamma argument is the imaginary unit. The nuisance terms all have one of the two null shapes. Thus the directly measurable combination obeys
$$
 \boxed{\quad \sum_{j=1}^3 w_j E_j(x)
     \longrightarrow a(x) A+b(x)\ell_{\rm im},\quad}
$$
$$
 \begin{aligned}
 a(x)&=\sum_{j=1}^3 w_j(1-t_j^2)/j,\\
 b(x)&=2x\sum_{j=1}^3 w_jt_j[\log j-\operatorname{Re}\psi(1+ijx/\pi)] .
 \end{aligned}
$$
Any additive term common to all $C_{jR}$ at frequency $x/R$ cancels before the limit, including one with no Taylor expansion. The cancellation of $c(\mu)$ requires its coefficient in (5).

Here are two useful frequency choices. Each row uses only three common Hessians. The two prediction columns use the same $\ell_{\rm im}=1/\pi$. The last column assumes one additional scalar with only the stated induced-metric coupling.

| $x$ | $a(x)$ | $b(x)$ | Two transverse modes | One additional scalar |
|---:|---:|---:|---:|---:|
| 1 | 0.264055 | 0.100794 | 0.101213 | 0.135778 |
| 2 | 0.175629 | 0.279842 | 0.135056 | 0.158046 |

The determinant is approximately $0.0561911$. The numbers can be reproduced without complex special functions using
$$
 \operatorname{Re}\psi(1+iy)+\gamma_{\rm E}
   =\sum_{n\ge1}\frac{y^2}{n(n^2+y^2)} .
$$
The constant cancels and the tail after N terms is at most $y^2/(2N^2)$. For these rows $N=2^{21}$ makes the corresponding error in b below $2\times10^{-11}$. More generally $a(x)=1/3+O(x^2)$ and $b(x)=(3\log3-4\log2)x^2+O(x^4)$ near zero, so their linear independence does not rely on numerical evidence. For an absolute error at most e on each $E_j$, the row error is at most $4e\cosh x$. The individual readings grow as $R^2$. The inference needs their joint errors at order one in these units. Extra frequencies overdetermine the two coefficients and test the finite shape.

**A four-reading alternative for the logarithm alone.** If the common perimeter term and analytic higher contacts suffice, put $D_R(x)=R^3 C_R(x/R)/x^2$. Its large terms at fixed x scale as $R^2,R,1$ apart from the logarithm. Applying the polynomial $(z-1)(z-2)(z-4)$ in the length-doubling operation gives
$$
 \lim_{R\to\infty}
 \frac{-8D_R(x)+14D_{2R}(x)-7D_{4R}(x)+D_{8R}(x)}
      {3x^2 f(x)}=\frac{\log2}{\pi}.
$$
Here $D_R(x)$ includes its argument to distinguish this combination from the zero-frequency coefficient $D_R$ in §3. Each width uses a different physical frequency. A general common frequency response can contaminate this four-reading formula.

### A four-length test immune to a common error in string width

The six-reading test assumes the physical width is matched. A constant effective shift $\delta$ in the leading kernel produces $-\sigma R\delta\sum w_j(1-t_j^2)$ in the subtracted reading, generally a growing error. The following construction eliminates even the quadratic effect of that shift and has a frequency at which the entire Casimir term cancels.

Use $j=1,2,3,4$ at the same $k=x/R$. For four numbers define the cross-ratio
$$
 \mathscr C(E)=\frac{(E_1-E_2)(E_3-E_4)}{(E_1-E_3)(E_2-E_4)},\qquad
 \mathscr C(t)=\frac1{4\cosh^2(x/2)}.
$$
The second equality follows from the subtraction law for hyperbolic tangents. The following uses only common-line displacements,
$$
 \mathscr D_R(x)=
 \frac{E_1-E_2}{t_1-t_2}\log\frac{\mathscr C(E)}{\mathscr C(t)} .
$$
For fixed $x>0$ the ratio is positive at sufficiently large R under the leading signal assumption. In finite data, unresolved differences preclude this inversion.

For any four values $u_j$ put $[u]_{ij}=(u_i-u_j)/(t_i-t_j)$ and
$$
 \mathcal L_x u=[u]_{12}+[u]_{34}-[u]_{13}-[u]_{24}.
$$
Allow an arbitrarily large common additive term. Allow the leading multiple $-2\sigma R^2/x$ of $t_j$ to be replaced by any $B_R$ with $|B_R|\asymp R^2$ multiplying $\tanh[(jx+k\delta)/2]$, with common bounded $\delta$ at this k. The subleading terms must still agree with the matched expansion through $o(1)$. In particular evaluating their arguments at the shifted length changes them by at most $O((1+\log R)/R)$ for a smooth fixed-frequency expansion.

With $q=\tanh(k\delta/2)$ the shifted tangent is $(t_j+q)/(1+qt_j)$. Its cross-ratio is exactly unchanged. Expanding only in the remaining $O(1+\log R)$ terms relative to the leading differences shows that the limit of $\mathscr D_R$ is $\mathcal L_x$ applied to the finite corrections. Indeed the logarithmic derivative is the indicated signed sum of divided differences. Replacing shifted denominators by unshifted ones costs $O((1+\log R)/R)$ after rescaling, and quadratic errors cost $O((1+\log R)^2/R^2)$. The operator kills $1,t,t^2$, hence also the term proportional to $t_j\log R$. It follows that
$$
 \begin{aligned}
 \lim_{R\to\infty}\mathscr D_R(x)&=\widetilde a(x) A+\widetilde b(x)\ell_{\rm im},\\
 \widetilde a(x)&=\mathcal L_x[(1-t_j^2)/j]
      =\frac{4\cosh x-7}{12\sinh x},\\
 \widetilde b(x)&=\mathcal L_x[2x t_j(\log j-\operatorname{Re}\psi(1+ijx/\pi))].
 \end{aligned}
$$
For the elementary simplification substitute $t_j=(z^j-1)/(z^j+1)$ with $z=e^x$. The numerator of the reduced fraction is $2z^2-7z+2$ and the denominator $6(z^2-1)$.

Thus at $x_*=\operatorname{arcosh}(7/4)$ the four readings have the single prediction
$$
 \boxed{\quad\lim_{R\to\infty}\mathscr D_R(x_*)
    =0.14051875\ldots\,\ell_{\rm im}
    =0.04472851\ldots\quad\text{for }\ell_{\rm im}=1/\pi .\quad}
$$
The last coefficient follows from the real digamma series above. Conversely $\widetilde b$ changes sign between $0.98$ and $0.99$, so there exists a frequency isolating A. Near $x=0.98076322$ its coefficient is about $-0.06669452$. One can also fit both coefficients from the exact formulas at two specified frequencies without locating the second zero.

Both frequency tests infer the image coefficient from its **finite shape**, assuming the tied logarithm and digamma term in (5). They cannot by themselves measure an independent coefficient of the canceled common logarithm. The length tests (6) and §5 check that tie. A width error varying independently at each j, or an arbitrary multiplicative error on the entire measured Hessian, is not removed by these formulas. At $x_*$ the sum of absolute coefficients of $\mathcal L_x$ is about 55.8, so the extra insensitivity to the width comes at a cost in statistical precision.

## 5. A positive time integral with certified truncation errors

The three-length logarithm can be measured without a static energy subtraction, a derivative at $k=0$ or an extrapolation from very small frequencies. Let $G_R(t)=\int_0^\infty e^{-Et}d\mu_+(E)$ be the positive, connected, physical-force covariance of the unnormalized sum $F_L+F_R$ in one transverse polarization at $t>0$. Fix $x>0$ and use the same dimensionless time $s=t/R$ at each width. Define
$$
 w_x(s)=(1-\cos xs)^3,\qquad
 Y_R(x)=R^4\int_0^\infty w_x(s)G_R(Rs)ds .
$$
The weight is nonnegative, bounded by eight, and has a sixth-order zero at coincidence. Write
$$
 w_x(s)=\sum_{j=0}^3 c_j\cos(jxs),\qquad
 (c_0,c_1,c_2,c_3)=(10,-15,6,-1)/4.
$$
It follows that
$$
 Y_R(x)=\frac{R^3}{2}\sum_{j=0}^3c_j C_R(jx/R).
$$
The factor one half converts the full time Fourier transform to positive time. Translation gives $C_R(0)=0$. This leaves just three common-line Hessians. In particular $\sum c_j j^{2m}=0$ for $m=0,1,2$ with the zeroth power interpreted as one. This cancels any contact polynomial through $k^4$, even with coefficients that vary with $R$. Assume no higher contact term or subtract it separately. The spectral kernel follows by integrating the four cosines,
$$
 \int_0^\infty e^{-ys}w_x(s)ds
 =\frac{90x^6}{y(y^2+x^2)(y^2+4x^2)(y^2+9x^2)} .
$$
It costs only one inverse energy at the low end and seven at the high end. For comparison, the original finite-frequency $\Xi_R$ has three and five inverse powers, respectively.

Set $f(x)=2\tanh(x/2)/x$ and
$$
 P_x=\frac12\sum_{j=1}^3 c_j(jx)^4 f(jx)>0 .
$$
The strict sign can also be seen from $P_x=\int_0^\infty w_x(s)W''(s)ds$ with $W$ given below. Indeed $W(s)=4\pi\sum_{n\ge1\ {\rm odd}}n e^{-n\pi s}$. The termwise Laplace integral for $W''$ is positive. Equivalently, writing $y=n\pi$ and using $\sum c_j j^{2m}=0$ through $m=2$, the integral is
$$
 4\sum_{n\ge1\ {\rm odd}}\sum_{j=0}^3
 c_j\frac{y^4}{y^2+(jx)^2}
 =4\sum_{j=1}^3c_j(jx)^4\sum_{n\ge1\ {\rm odd}}\frac1{(n\pi)^2+(jx)^2}
 =P_x .
$$
Perform the finite sum before dropping the polynomial terms. The last identity uses $f(u)=8\sum_{n\ge1\ {\rm odd}}[(n\pi)^2+u^2]^{-1}$.

Use the fixed-frequency expansion (5) at the three values $x,2x,3x$. Since $R^3C_R(jx/R)=(jx)^2[J_R(jx)-R V(R)]$, it gives
$$
 \boxed{\lim_{R\to\infty}
 \frac{-4Y_R(x)+5Y_{2R}(x)-Y_{4R}(x)}{3P_x}
 =\frac{\log2}{\pi}.}
$$
This argument needs no uniform expansion over all frequencies. The integral is equivalent to nine Hessian readings in total. With the lower-order $k^4$ contact excluded, the original three-length prescription requires only one nonzero frequency per width and the corresponding static energies.

### Bounding the unobserved short and long times

One sufficient budget is
$$
 2\int_0^\infty\frac{d\mu_+(E)}{E^3(1+\ell^2E^2)}\le M_R .
$$
Under [flight-time (B3)](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/flight-time.md#a-euclidean-sufficient-condition-using-one-compact-deformation), take $\ell^2=\|p\|_2^2/\|p'\|_2^2$ for a fixed compact deformation $p$ and an upper allowance for $V+\langle K_E,p*\check p\rangle/\|p'\|_2^2$ as $M_R$. If an extra fourth-order contact is retained, (B3) itself requires its subtraction even though the new integral rejects that contact. Independent budgets are also possible.

Define $b_n=(n/e)^n$. Positivity and $y^n e^{-sy}\le b_n s^{-n}$ give the envelope
$$
 R^4G_R(Rs)\le\frac{R M_R}{2}
    \left[\frac{b_3}{s^3}+\frac{\ell^2}{R^2}\frac{b_5}{s^5}\right].
$$
For any $0<\delta<S$ the two omitted portions of $Y_R$ have a combined upper bound
$$
 \frac{x^6 R M_R}{16}
 \left(\frac{b_3\delta^4}{4}+\frac{\ell^2 b_5\delta^2}{2R^2}\right)
 +4R M_R\left(\frac{b_3}{2S^2}+\frac{\ell^2 b_5}{4R^2S^4}\right).
$$
Here $1-\cos u\le u^2/2$ controls the first endpoint. If an independent lower spectral edge $E_{\min}$ for the measured common force is available, a sharper large-time bound is $8R^4G_R(RS)/(R E_{\min})$. A vacuum glueball edge cannot be used for this purpose.

On any mesh of $[\delta,S]$, bracket the integral by multiplying the exact nonnegative weight integral on each subinterval by the later and earlier covariance readings, respectively. Include simultaneous measurement errors and clip negative lower allowances at zero. These are rigorous quadrature bounds because $G_R$ decreases. A primitive of the weight is $c_0s+\sum_{j=1}^3c_j\sin(jxs)/(jx)$. Combine the resulting intervals with the signs of the three length coefficients. For widths $r=R,2R,4R$ and individual absolute allowances $e_r$, the propagated allowance is at most $(4e_R+5e_{2R}+e_{4R})/(3P_x)$. The bounds refer to the stationary, matched continuum covariances. Regulator and state-projection errors need their own allowances.

The absolute accuracy requirement is important. For $M_R=O(R)$ the budget alone can require $\delta=o(R^{-1/2})$ and $S/R\to\infty$ in fixed units to make both errors $o(1)$. A fixed fractional tail error on a reading of order $R^2$ is insufficient. Neither the finite-frequency expansion nor these bounds assert that a short simulation resolves the logarithm.

## 6. Three separated readings at a single scaled time

There is a shorter experimental version **under stronger shape control**. Set $s>0$ and $Y_R^{\rm pt}(s)=R^4 G_R(sR)$. With inverse Fourier measure $dx/(2\pi)$ the inverse transform of $-x^2f(x)$ away from $s=0$ is
$$
 W(s)=\frac{2\pi\cosh(\pi s)}{\sinh^2(\pi s)}.
$$
Indeed $\sum_{n\ge1\,{\rm odd}}e^{-nq}=1/(2\sinh q)$. Differentiate in q and multiply by $-4\pi$ at $q=\pi s$ to obtain the stated normalization. The inverse transform of $x^4 f(x)$ is $W''(s)$ at positive time. In particular
$$
 W''(s)=\frac{2\pi^3\cosh(\pi s)[\cosh^2(\pi s)+5]}{\sinh^4(\pi s)}.
$$
Suppose the first-contraction formula (5) holds after inverse transformation on the particular separated-time observable, with $o(1)$ error in $Y_R^{\rm pt}$. It follows that
$$
 Y_R^{\rm pt}(s)=\sigma R^2W(s)+W''(s)\frac{\log(\mu R)}\pi+F(s)+o(1)
$$
for a fixed finite function $F$ at $s>0$. All polynomial contacts are invisible. At $s_*=\operatorname{arcosh}(2)/\pi$, the same lag used for longitudinal stress in [force-oscillators Part V](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/force-oscillators.md#v-one-euclidean-time-for-the-inverse-length-correction), $W=4\pi/3$ and $W''=4\pi^3$. Thus
$$
 \frac{-4Y_R^{\rm pt}(s_*)+5Y_{2R}^{\rm pt}(s_*)-Y_{4R}^{\rm pt}(s_*)}{12\pi^3}
 \longrightarrow\frac{\log2}{\pi}.
$$
For example a sufficient control on the error in $R^3 C_R(x/R)$, after subtracting the transformed prediction and any finite contact polynomial, is an $L^1(dx)$ norm $o(1)$. It is enough instead to bound the $L^1$ norm of one fixed higher derivative by $o(1)$ in the tempered distribution sense, since this multiplies the inverse transform by a nonzero power of $s$ at the desired time. Smooth compact averaging of $s$ within a positive interval needs only distributional convergence there, replacing $W''(s_*)$ by the averaged $W''$. Pointwise asymptotics at fixed frequency are insufficient for this inversion. The positive weight integral avoids that extra hypothesis.

### Checks on the boundary prescription

For an independent sign check on (3), the common free extension is $\cosh[k(z-R/2)]/\cosh(x/2)$. Give the area stiffness the same short-distance cutoff $b$ at both ends as in the opposite-leg calculation. The singular part of $C_R$ at first order is $-\pi k^2 I_{b/R}(x)/(4R\cosh^2(x/2))$, while that of $X_R$ is $+\pi k^2 I_{b/R}(x)/(4R\sinh^2 x)$. They cancel in the projection. In $C_R$ alone the power term is
$$
 -\frac{k^2}{\pi b}+\frac{k^2}{2\pi b}\operatorname{sech}^2(x/2).
$$
The second part cancels against the common width counterterm $\delta R=1/(2\pi b\sigma)$ evaluated in the free Hessian, and the first is a line mass term. A common acceleration–conormal coupling cancels in (3) since the two opposite exponential derivatives add to zero at each end. At first order the quadratic fixed-end interaction gives $\delta C_R=-4\sigma b_2 k^4\tanh^2(x/2)$ and $\delta X_R=4\sigma b_2 k^4\coth x/\sinh x$. Their projection gives $+4\sigma b_2 k^2$ in $S_R$, independent of $R$. These checks allow the stated local terms, while leaving any new dynamical boundary field or length-dependent source matching to independent measurement.

## 7. What can a finite Euclidean time circle test?

A thermal experiment can retain the logarithm and independently probe the fields that generate the Casimir stress. In the matched area model, compare two **nonwinding static sources in space**, represented by conjugate Polyakov lines wrapping Euclidean time. At separation $R$ use circumference $T=\beta R$, with $R$ and $T$ both long in physical units. Here $\beta$ is a dimensionless aspect ratio. At zero vacuum angle assume a stationary unscreened sector, a positive normalized pair trace, negligible spatial images and a Dirichlet strip with $d$ translation fields. Use the same renormalized contour prescription at every geometry. The claims below are at the first fluctuation order of this strip. There is no spatial compactification or inference from a vacuum gap alone.

Write $C_{R,T}$ for the common Hessian and $X_{R,T}$ for the symmetrized mixed one, both of the logarithm per unit time. Put $k=2\pi n/T$, $n\ge1$, $x=kR$, $f(x)=2\tanh(x/2)/x$ and
$$
 N_m(\beta)=\frac1{e^{\pi m\beta}-1},\qquad
 A_\beta=\frac{d\pi}{24}-d\pi\sum_{m\ge1}m N_m(\beta).
$$
All thermal corrections below are absolutely convergent at fixed $\beta>0$. This thermal $N_m$ counts occupancies, unrelated to the number of colours.

### An independent static normalization

The free string trace gives the free energy
$$
 V_T(R)=\sigma R+\nu-\frac{d\pi}{24R}
       +\frac dT\sum_{m\ge1}\log(1-e^{-\pi m T/R})+o(R^{-1})
$$
up to a common line normalization. Its slope at **fixed circumference** is
$$
 F_{R,T}=\left.\partial_R V_T\right|_T
         =\sigma+\frac{A_\beta}{R^2}+o(R^{-2}),
$$
assuming derivative control. The oscillator trace follows from the sector with the common central coefficient in [force-oscillators, Part I](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/force-oscillators.md#a-thermal-prediction-under-the-original-assumptions). The ground energy coefficient and absence of additional $R$-dependent primitive factors are extra assumptions here. A constant factor in the trace drops out of the slope. A rigid tilt $y=v\tau$ fails periodicity, so we do not use the stationary tilt identity at finite $T$.

### Thermal change of the two stiffnesses

For each Dirichlet mode of spatial frequency $p_m=\pi m/R$ the coincident propagator changes by $N_m/p_m$ upon periodizing time. The separated time derivatives contribute $-p_m N_m$ by the free equation, after the same contact subtraction. With $v=z/R$ and modes normalized by $\sqrt{2/R}$, the differences of derivative covariances relative to infinite time are
$$
 \Delta G_{zz}=\frac{\pi}{R^2}\sum_{m\ge1}m N_m(1+\cos2\pi m v),
 \qquad
 \Delta G_{\tau\tau}=-\frac{\pi}{R^2}\sum_{m\ge1}m N_m(1-\cos2\pi m v).
$$
Substituting in [quantum-displacement (2)–(4)](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/quantum-displacement.md#2-a-fluctuation-calculation-on-the-strip) gives
$$
 \delta\sigma_{zz},\ \delta\sigma_{\tau\tau}
 =\frac{\pi}{4R^2\sin^2(\pi v)}
   -\frac{2\pi}{R^2}\sum_{m\ge1}m N_m\cos(2\pi m v)
   \ \pm\ \frac{A_\beta}{R^2}.
$$
The thermal image is smooth. Thus it changes neither the ultraviolet subtraction nor the logarithm. When other fields couple only through the induced metric, include their uniform stress in $A_\beta$ while retaining the translation image.

The harmonic drives $e^{ik\tau+kz},e^{-ik\tau-kz}$ are single-valued and project the difference of these stiffnesses as in (3). Consequently
$$
 S_{R,T}(k)=\frac{C_{R,T}+2(\cosh x-1)X_{R,T}}{k^2}
 =P(k)+\frac{2A_\beta}{R}+o(R^{-1}).
$$
Here $P$ denotes the length-independent local response in the same prescription. With a fixed positive integer $n$, compare $(R,T,n)$ and $(2R,2T,2n)$. These have the same physical $k$ and the same aspect. The predicted equality of two finite differences is
$$
 R[S_{R,T}(k)-S_{2R,2T}(k)]
 =\frac43 R^2[F_{R,T}-F_{2R,2T}]+o(1)\longrightarrow A_\beta .
$$
Each force derivative is at its own fixed circumference. Control the effective width as in (4). In particular a constant mismatch in the free width generates a term of order one in this scaled reading at second order in the mismatch.

### A closed number at aspect two

For $T=2R$, $A_2=d/8$. Thus the last two readings both tend to $1/4$ in four dimensions for the ordinary sheet. A further free Dirichlet scalar coupled through the metric raises the target to $3/8$. A different boundary spectrum or primitive thermal factor can change this number. For the dynamical reading the practical first choice is $n=1$, then $n=2$ on the larger cylinder. The factor $\cosh(2\pi)$ requires a precise mixed correlator there.

Here is a short check of the coefficient. Sum $\operatorname{Re}(j+im)^{-2}$ omitting the origin over $|m|\le L$ and $j\in\mathbb Z$. The square $|j|,|m|\le L$ cancels by interchange. Its exterior strips tend by rescaling to
$$
 2\int_{-1}^1dv\int_1^\infty\frac{u^2-v^2}{(u^2+v^2)^2}du
 =2\int_{-1}^1\frac{dv}{1+v^2}=\pi.
$$
The tails in $u$ are integrably bounded. Summing each row first with the partial fraction series of $\pi^2\csc^2(\pi z)$ gives $\pi^2/3-2\pi^2\sum_{m\ge1}\operatorname{csch}^2(\pi m)$. Expanding the last sum geometrically gives $\pi^2/3-8\pi^2\sum_{m\ge1}mN_m(2)=\pi$, as required.

### The common displacement by itself

Put
$$
 D_\beta(x)=\sum_{m\ge1}\frac{m N_m(\beta)}{x^2+\pi^2m^2},\qquad
 A_\infty=d\pi/24.
$$
The common profile is $\cosh[x(v-1/2)]/\cosh(x/2)$. The isotropic part of its squared gradients is $k^2\cosh[x(1-2v)]/\cosh^2(x/2)$. Use
$$
 \int_0^1\cos(2\pi m v)\cosh[x(1-2v)]dv
    =\frac{x\sinh x}{x^2+\pi^2m^2}
$$
and take the negative quadratic form for the log Hessian. This yields
$$
 \frac R{k^2}(C_{R,T}-C_{R,\infty})
  =(A_\beta-A_\infty)\operatorname{sech}^2(x/2)
     +2\pi f(x)x^2 D_\beta(x)+o(1).                            \tag{T1}
$$
It requires no analytic continuation to non-Matsubara frequencies at finite $T$. It assumes identical line matching with thermal dependence at this order exhausted by the indicated modes. The comparison at fixed $R,k$ between periods $T$ and $2T$ uses $n$ and $2n$. Subtract the measured static change to obtain
$$
 \frac R{k^2}(C_{R,T}-C_{R,2T})
 -R^2(F_{R,T}-F_{R,2T})\operatorname{sech}^2(x/2)
 \longrightarrow
 2\pi f(x)x^2\sum_{m\ge1}
 \frac{m}{2\sinh(\pi m\beta)(x^2+\pi^2m^2)}.                   \tag{T2}
$$
This sign is positive for every aspect. The right side isolates the translation image even when an extra sector changes the uniform stress. At $T=R$, $n=1$, it is approximately $0.072889$. For two translations alone the unsubtracted common difference on the first line before subtracting the force term approaches $0.070677$. At $T=2R$, $n=1$, the corresponding numbers are $0.003431$ and $0.001560$. These are finite effects on the scaled response. Holding $R$ and $k$ fixed in the two readings also removes the free common response and any temperature-independent line response at that frequency.

For the three-length logarithmic comparison (6), hold $\beta$ and $n$ fixed over the scaled lengths, with periods $T,2T,4T$. In $J_R$ the thermal correction (T1) is then independent of $R$ to this order. Using $V_T$ in place of $V$ adds another constant $d\sum_m\log(1-e^{-\pi m\beta})/\beta$, which also cancels. This statement assumes a consistent Polyakov-line normalization. An arbitrary temperature-dependent common multiplicative normalization of the pair trace could affect $V_T$. Ordinary line masses cancel if matched. The four-reading version involving $C$ only avoids this normalization issue. Thus the logarithmic increment survives even for bounded thermal aspect in the matched strip. The response at a single length generally changes.

### A correction to the six-reading experiment

A convenient common time circle for $x=1,2$ is $T=2\pi R$, using $n=1,2$. On the three widths $jR$ the three aspect ratios are $\beta_j=2\pi/j$. For each row add to the zero-temperature result the quantity
$$
 \sum_{j=1}^3\frac{w_j(x)}j
 \left[(A_{\beta_j}-A_\infty)\operatorname{sech}^2(jx/2)
       +2\pi f(jx)(jx)^2 D_{\beta_j}(jx)\right].
$$
For $d=2$ this raises the two row limits by $0.00074986$ and $0.00448722$, respectively. The corrected predictions are about $0.101963$ and $0.139543$. If using free massless extra fields, include their thermal stress in $A_{\beta_j}$ according to their boundary conditions. To treat the image normalization as unknown in the same model, multiply its thermal term by $\pi\ell_{\rm im}$. A different physical extension need not relate the finite function and the thermal image that way.

For a reproducible truncation bound set $q=e^{-\pi\beta}$. In $\sum m N_m$ the tail after $M$ is bounded by
$$
 \frac{q^{M+1}[(M+1)-Mq]}{(1-q)^2(1-q^{M+1})}.
$$
For $D_\beta$ divide this allowance by $x^2+\pi^2(M+1)^2$. The displayed thermal values use the sums through at least $M=12$. None is a gauge measurement.

This calculation supplies a finite-aspect test of the **source matching** needed to turn the leading four-dimensional current algebra into a finite-size logarithm. The algebra alone supplies the free oscillator trace when primitive sectors decouple, but it does not determine the quartic response to a moving boundary. An independent microscopic derivation would still have to fix that vertex, exclude other operators at the same order, and control the finite-size remainder.

### Tuning the four-length cross-ratio on a single cylinder

The common-width cancellation also works at finite aspect. Keep one period $T=2\pi nR/x$ for all lengths $jR$, with the same harmonic n. Their four aspect ratios are $\beta_j=2\pi n/(jx)$. For d free Dirichlet fields with the stated thermal stress, $A_{\beta_j}/A_\infty=1-24\sum_{m\ge1}mN_m(\beta_j)$. Use (T1) at each width with the overall conversion factor $1/j$ in $E_j$. For the two-coefficient model in which $\ell_{\rm im}$ also multiplies the finite thermal image in units of $1/\pi$, the limiting cross-ratio observable becomes
$$
 \mathscr D_R(x)\ \longrightarrow\
   A_\infty \widetilde a_n(x)+\ell_{\rm im}\widetilde b_n(x),
$$
$$
 \begin{aligned}
 \widetilde a_n(x)&=\mathcal L_x\left[
 \frac{1-t_j^2}{j}\left(1-24\sum_{m\ge1}mN_m(\beta_j)\right)\right],\\
 \widetilde b_n(x)&=\mathcal L_x\left[
 2x t_j\{\log j-\operatorname{Re}\psi(1+ijx/\pi)
                    +2\pi^2D_{\beta_j}(jx)\}\right].
 \end{aligned}
$$
This prescription varies the common physical circumference with R while the ratios stay fixed. All four responses in a row are taken on the same thermal background. A width error in the smooth aspect dependence that is $O(1/R)$ affects only the remainder.

For example, tune $x$ to a zero of $\widetilde a_n$. The resulting four-reading prediction needs neither the tension nor d if every additional stress sector has the stated thermal profile. The following rounded values use 48 terms of the thermal sums and the digamma series of §4.

| Harmonic n | One zero x | $\widetilde b_n(x)$ | Limit for $\ell_{\rm im}=1/\pi$ |
|---:|---:|---:|---:|
| 1 | 1.12358346 | 0.27240487 | 0.08670916 |
| 2 | 1.16045750 | 0.14702529 | 0.04679960 |
| Infinite aspect | 1.15881036 | 0.14051875 | 0.04472851 |

The first two roots are bracketed by $(1.12358,1.12359)$ and $(1.16045,1.16046)$. The corresponding pairs of endpoint values of $\widetilde a_n$, in millionths, are approximately $(-1.70,3.21)$ and $(-2.48,0.83)$. The series tail estimate above suffices to check their signs. No assertion of global uniqueness is needed. Tuning to the infinite-aspect zero on a short cylinder can give a sizable error. For $n=1$ the coefficient of $A_\infty$ at that untuned point would be about $0.01745$, and the image coefficient about $0.34461$. Additional gapless modes with other thermal profiles need a separate model or an independent static stress measurement.

## 8. Four static pair measurements and a thermal inequality

The following combination of four static pairs cancels the bulk partition function, line normalization and the entire ground energy at each width. It does not involve the line susceptibility. When the oscillators have a common central coefficient and the trace conditions below hold,
$$
 \boxed{\quad \liminf_{R\to\infty}
 \frac{P(2R,2R)^2P(R,4R)}{P(R,2R)^2P(2R,4R)}
 \ \ge\ 2^{d/8} .\quad}                                                     \tag{A}
$$
Here $P(r,T)>0$ denotes the conjugate Polyakov pair of spatial separation $r$ on a Euclidean time circle of circumference $T$. In four dimensions the lower value is $2^{1/4}$. A pure translation strip attains it. Primitive energies all equal to zero leave it unchanged. An additional independent massless Dirichlet scalar gives $2^{3/8}$ under the same trace control. Each test below concerns the physical sector containing the external sources.

### Why the number is fixed

Use the endpoint current algebra in all scaled energy sectors with common central coefficient. The positive modes annihilate primitive states, and the negative modes generate the full translation Fock factor. Indeed on a finite-dimensional eigenspace the normalized number operators commute and are positive. Only finitely many can act at the given energy. Repeated lowering must terminate, so each occupation number is a nonnegative integer. Applying all lowerings takes every simultaneous eigenvector to a primitive, and the raising operators recover it. The scaled Hamiltonian therefore splits into oscillator and primitive parts, permitting arbitrary additional primitive energies. The ground energy has been removed. The resulting excitation trace has form
$$
 Z(\beta)=Z_{\rm pr}(\beta)\prod_{n\ge1}(1-e^{-\pi n\beta})^{-d},
 \qquad Z_{\rm pr}(\beta)=\operatorname{Tr}_{\rm pr} e^{-\beta H_{\rm pr}} .
$$
This is a consequence of the operator algebra in the scaled theory. Ground-state two-point functions alone do not ensure it.

Use separately at each width the exact excitation partition function $Z_r(\beta)$ for $r(H_r-E_0(r))$. A trace-class regulator, for example finite spatial volume, can be kept until the limits. The same spatial volume, regulator and vacuum prescription must be used at each fixed $T$ for the two separations. Suppose
$$
 P(r,T)=c(T)e^{-T E_0(r)} Z_r(T/r)
$$
up to relative $o(1)$ in the four readings. The common positive $c(T)$ may include the vacuum trace, conventional dimensions of the sources or any separate line renormalization. It cancels exactly in (A). The energy cancels separately at $r=R,2R$, leaving
$$
 \frac{Z_{2R}(1)^2 Z_R(4)}{Z_R(2)^2 Z_{2R}(2)} .
$$
For a lower bound it suffices to have the scaled spectral lower limits at 1 and 4 and an upper bound excluding excess states at aspect two. More precisely assume
$$
 \liminf Z_{2R}(1)\ge Z(1),\qquad \liminf Z_R(4)\ge Z(4),
 \qquad \limsup Z_R(2),\ \limsup Z_{2R}(2)\le Z(2)<\infty .
$$
Compact spectral convergence of excited-state traces gives the lower limits by positivity and exhaustion. Only the denominator requires a separate upper tail control. In a thermal bath with a divergent common vacuum factor these conditions may instead be imposed on reduced traces after a common factor at each $T$ has been extracted. The positive spectral interpretation of the reduced limit must then be supplied. The oscillator representation alone does not control an increasing-volume ultraviolet or bulk trace.

By Hölder, $Z_{\rm pr}(2)^3\le Z_{\rm pr}(1)^2 Z_{\rm pr}(4)$. Equality for a finite trace at aspect one requires the primitive energy to be constant on the traced support. The oscillator factor can be evaluated without its vacuum energy. Set $q=e^{-\pi}$, $F(q)=\prod_{n\ge1}(1-q^n)$. Per translation the factor is $F(q^2)^3/[F(q)^2F(q^4)]$. Its square is
$$
 \prod_{n\ge1}\left(\frac{1+q^{2n-1}}{1-q^{2n-1}}\right)^2
 =\frac{\vartheta_3(q)}{\vartheta_4(q)} .
$$
For a short proof let $\Theta(z)=\sum_{n\in\mathbb Z}q^{n^2}z^n$. Both this function and $\prod_{n\ge1}(1+zq^{2n-1})(1+z^{-1}q^{2n-1})$ obey $B(q^2z)=(qz)^{-1}B(z)$. The Laurent recurrence makes them proportional. Take their ratio at $1,-1$. With the standard theta sums $\vartheta_3=\Theta(1),\ \vartheta_4=\Theta(-1),\ \vartheta_2=\sum q^{(n+1/2)^2}$, Poisson summation at $q=e^{-\pi}$ gives $\vartheta_2=\vartheta_4$. Splitting the two-dimensional sums by parity of the sum and difference of the indices gives
$$
 \vartheta_3(q)^2=\vartheta_3(q^2)^2+\vartheta_2(q^2)^2,\quad
 \vartheta_4(q)^2=\vartheta_3(q^2)^2-\vartheta_2(q^2)^2,\quad
 \vartheta_2(q)^2=2\vartheta_2(q^2)\vartheta_3(q^2).
$$
Thus $\vartheta_3(q)^4=\vartheta_4(q)^4+\vartheta_2(q)^4$, giving the stated $2^{1/8}$ per translation. The thermodynamic test needs no independent static slope or inertia calibration.

### What a near-saturated ratio excludes

With convergence of all four reduced traces and a finite limiting trace at aspect one, divide the ratio in (A) by $2^{d/8}$ and call the limit $\mathcal R$. It quantifies thermal spread outside the translation oscillators. Let X be the scaled primitive excitation energy in the aspect-two Gibbs law and $X'$ an independent copy. Then
$$
 \mathcal R=(\mathbb E e^X)^2\,\mathbb E e^{-2X},\qquad
 \sqrt{\mathcal R}\ \ge\ \mathbb E e^X\,\mathbb E e^{-X}
    =\mathbb E\cosh(X-X')\ge1+\operatorname{Var}X .
$$
For any $u>0$ the probability of a separated pair of energies satisfies
$$
 \Pr(|X-X'|\ge u)\le
 \frac{\sqrt{\mathcal R}-1}{\cosh u-1}.
$$
For instance, two sets of primitive energies separated by u carrying probabilities $p,q$ at aspect two require $\sqrt{\mathcal R}\ge1+2pq(\cosh u-1)$. Unresolved degeneracies at a single energy cost nothing. These are bounds on thermally weighted extra states, with no bound on the number of states of arbitrarily small weight.

There is also an exact response identity. For the primitive Gibbs variances at intermediate aspects,
$$
 \log\mathcal R=
 2\int_1^2(b-1)\operatorname{Var}_b X\,db+
 \int_2^4(4-b)\operatorname{Var}_b X\,db .
$$
It follows by integrating the second derivative of $\log Z_{\rm pr}$ twice. If the second moment diverges at the first endpoint use the positive improper integral and continuity of the trace from the right. Thus the four Polyakov readings give a weighted integral of the residual energy fluctuations without a temperature derivative of the individual measurements. The lower-limit version of (A) alone does not identify this integral. A reliable upper bound on the limiting ratio still gives the corresponding upper inequalities for the specified limiting primitive theory.

### A check using only the common displacement at nonzero harmonics

Under the finite-aspect calculation of §7 retain the uniform, traceless anisotropic correction $A_\beta$ and the shape of the thermal image. Permit an unknown overall multiplier $\lambda$ on the latter, common across the chosen harmonics at each aspect. For $T=\beta r,\ k_n=2\pi n/T,\ x_n=k_nr$ form
$$
 \begin{aligned}
 B_n(\beta;r)&=\cosh^2(x_n/2)\,\frac{r}{k_n^2}
 [C_{r,T}(k_n)-C_{r,2T}(k_n)],\\
 I_n(\beta)&=2\pi x_n\sinh x_n
 \sum_{j\ge1}\frac{j}{2\sinh(\pi j\beta)(x_n^2+\pi^2j^2)} .
 \end{aligned}
$$
Each longer-circle reading uses harmonic $2n$. The free response and every temperature-independent line response cancel at the same physical frequency. Equation (T1) gives
$$
 B_n=A_\beta-A_{2\beta}+\lambda I_n+o(1).
$$
Here $I_n$ is strictly increasing with $n$, since $x\sinh x/(x^2+a^2)$ has positive derivative for $x>0$ by $x\cosh x>\sinh x$. Thus at $m>n$
$$
 \widehat D_\beta(r)=\frac{I_m B_n-I_n B_m}{I_m-I_n}
       \longrightarrow A_\beta-A_{2\beta},\qquad
 \frac{B_m-B_n}{I_m-I_n}\longrightarrow\lambda .
$$
This eliminates a need for a static force reading and for the absolute thermal image strength. A third harmonic directly tests the two-shape law. The $\cosh^2$ amplification limits the practical frequency choices.

If the shape of the free energy is $V_T(r)=E_0(r)-G(\beta)/T+o(1/r)$ with the appropriate derivative control and $G=\log Z$, then $A_\beta=A_\infty+G'(\beta)$, with $A_\infty$ unspecified. Since log traces are convex, the primitive part contributes nonpositively to $A_\beta-A_{2\beta}$. The pointwise upper bound is
$$
 \lim_{r\to\infty}\widehat D_\beta(r)\le
 -d\pi\sum_{j\ge1}\frac{j}{2\sinh(\pi j\beta)}.
$$
There is also a number at finite positive aspect ratios,
$$
 -2\int_1^2 [A_\beta-A_{2\beta}]\,d\beta
 =2G(1)-3G(2)+G(4)\ge \frac{d}{8}\log2.
$$
The right side equals the limiting log of (A) when the trace convergence is exact. One may integrate the limiting measured values, or assume integrated control of the remainders for the common-time data. This dynamic comparison retains the source and stiffness hypotheses; (A) itself does not.

### An integrated metric test with the mixed Hessian

At first order in an additional local response coupled only through the induced metric, the two diagonal stiffness corrections are the two metric stress expectations. They need not be constant along the strip or traceless. For an extra contribution $\Gamma(r,T)$ to minus the log trace, uniform stretches give
$$
 \int_0^r\delta\kappa_{zz}(z)dz=\frac{r}{T}\partial_r\Gamma,\qquad
 \int_0^r\delta\kappa_{\tau\tau}(z)dz=\partial_T\Gamma .
$$
These formulas require the variation at fixed material coordinates to be exhausted by the local metric variation, with any boundary stress included consistently. The two opposite exponential profiles in the common-plus-mixed projection test exactly their integrated difference. The off-diagonal stress drops for a time-reflection-invariant equilibrium. A local isotropic image cancels. In particular with matched local line terms,
$$
 S_{r,T}(k)=P_{\rm line}(k)+rF_{r,T}-U_{r,T}+o(1/r),\qquad
 U_{r,T}=-\partial_T\log P(r,T).
$$
Use the physical excess energy normalization here. An arbitrary temperature-dependent factor of the trace changes $U$ and must be removed or independently accounted for. The formula holds for the free area term and the first translation stress in §7. The displayed stretch argument extends it to metric-coupled extra sectors. It would fail for unrestricted couplings to the deformed contours or independent spatial-width errors.

An integrated form avoids differentiating any asymptotic free-energy expansion. Write $T(r)=2R^2/r$, $k=2\pi n/T(r)$. Since $T(r)S$ up to the common line term is $(T\partial_T-r\partial_r)\log P$, differentiating along $rT=2R^2$ gives
$$
 \int_R^{\sqrt2 R}2T(r)\,[S_{r,2T(r)}(k)-S_{r,T(r)}(k)]\,\frac{dr}{r}
 =\left[2\log P(r,T(r))-\log P(r,2T(r))\right]_{R}^{\sqrt2 R}+o(1).
$$
The two harmonics are $2n,n$. The remaining line term cancels. This identity needs integrated control on the stiffness remainder. Under exact trace convergence and controlled vacuum normalization the endpoint combination tends to $2G(1)-3G(2)+G(4)$. A finite-$T$ rigid tilt of the same periodic line was never used. The exact stretch operation here is static. Identifying its result with a periodic moving-boundary response is a distinct metric-coupling hypothesis.

## Scope of the comparison

At [the pinned QCDString tree](https://github.com/arivero/qcdstring/tree/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives), the results on the static force, mixed response, oscillator spectrum and finite-length energy apply at different strengths. [Closed issue 19](https://github.com/arivero/qcdstring/issues/19#issuecomment-8123874434) is the relevant experiment. Its [earlier two-length test](https://github.com/arivero/qcdstring/issues/19#issuecomment-8102007588) computed the mixed response and read velocity-potential data. Neither establishes the common-response predictions (4)–(6) in gauge theory. [Issue 11](https://github.com/arivero/qcdstring/issues/11) involves a different winding geometry and angular source. These are analytical predictions. No four-dimensional gauge samples were used to fit or test them here.

The chief discriminant is a three-way comparison on the same long strings. Check the leading common signal (2) against the causal prediction. Measure (4) against the zero-frequency bound and, separately, the longitudinal coefficient under [Part V of force-oscillators](https://github.com/arivero/qcdstring/blob/56aa7ae65c32956bfe6ea5ef4d3f5fa0a70a1dc8/outputs/2025-where-the-flux-lives/force-oscillators.md#v-one-euclidean-time-for-the-inverse-length-correction), where equality gives $A=\pi q/12$ in that notation. Finally test the logarithmic increment (6). Agreement at leading order can coexist with extra stress or failure of the local area matching. The vacuum mass gap controls neutral propagation away from the tube. It cannot by itself count fields in the sourced sector or justify a particular boundary action.
