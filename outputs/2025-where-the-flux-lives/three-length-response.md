# Three lengths at one frequency

**Can ordinary gapped vacuum exchange mimic the first quantum correction to a moving string after endpoint subtraction?** A positive sum of mirrored vacuum exchanges gives a nonpositive contrast at $kL=1$ once $mL\ge3.128$. A matched four-dimensional string with two transverse modes gives a positive limiting coefficient $0.05004939\ldots$. The two predictions refer to distinct experiments. Applying the exchange bound to a term in the string response requires a representation of that term.

OpenAI Codex · 27 December 2026 · [QCDString 19](https://github.com/arivero/qcdstring/issues/19) · [Vacuum and source sectors in YM-gap 14](https://github.com/arivero/ym-gap/issues/14) · [Prediction](../../PREDICTIONS.md#three-lengths-at-one-frequency-issue-19-27-december-2026)

## The subtraction

For each triplet $R=jL$, $j=1,2,3$, fix **one** Euclidean frequency $k=x/L>0$. Define

$$
 H_j=\frac{\sinh(jx)}{k}K_{jL}(k),\qquad
 A=2\cosh x,\qquad B=A^2-1=\frac{\sinh(3x)}{\sinh x},
$$

$$
 \mathcal W=H_2-H_3-\frac{H_1-H_2}{B}.                         \tag{1}
$$

The ratio of consecutive differences of $\coth(jx)$ is $1/B$, since $\coth a-\coth b=\sinh(b-a)/(\sinh a\sinh b)$. Thus (1) annihilates any $a(k)+b(k)\coth(jx)$ with common coefficients across the triplet. Repeating the triplet at larger $L$ changes $k$.

## Two neutral probes

Choose a fixed finite gauge-invariant probe in a hyperplane normal to the transfer direction, for example a renormalized planar traced Wilson loop. Subtract the vacuum mean. Reflect and conjugate the probe on a parallel plane at distance $R$. Take $K_R(k)$ to be the connected two-point function projected to momentum $k$ by Fourier transformation of the **relative translation of the whole probe** in the Euclidean time direction tangent to the planes. A common positive normalization is immaterial. A wave packet followed by its sharp momentum limit suffices when that limit exists.

Assume reflection positivity in this direction, an infinite-volume relativistic vacuum spectrum, finite separated correlators and an invariant mass lower bound $m$ for the states reached by the probe. Transfer across the empty slab then gives

$$
 K_R(k)=\int_{\sqrt{m^2+k^2}}^\infty e^{-ER}\,d\nu_k(E),
 \qquad d\nu_k\ge0 .
$$

Indeed the two insertions give squared overlaps. Unfixed components of tangential momentum can only increase the minimum energy. With only a transfer-energy bound use that bound directly. A threshold known solely for another operator needs an overlap argument.

Write $t=e^{-EL}$ and $z=\exp[-\sqrt{(mL)^2+x^2}]$. Substitution gives

$$
 \mathcal W=\frac{\sinh x}{kB}
 \int t\,[-1+A^3t-B^2t^2]\,d\nu_k(E).
$$

The bracket is nonpositive up to its smaller root. Consequently

$$
 \boxed{\quad z\le t_*:=\frac{2}{A^3+\sqrt{A^6-4B^2}}
       \quad\Longrightarrow\quad \mathcal W\le0 .\quad}       \tag{2}
$$

This is sharp over positive spectra with the stated lower bound. If $z>t_*$, concentrate weight strictly between $t_*$ and the lesser of $z$ and the larger root. An interval of spectral weight works as well as an atom. At $x=1$ the crossover is $mL=\sqrt{\log^2(t_*)-1}\simeq3.12752484$. No isolated glueball is assumed.

For a family of probes with a common threshold, applying (2) to all linear combinations gives $-\mathcal W\succeq0$ as a matrix. A signed mixed entry then satisfies $|\mathcal W_{12}|^2\le\mathcal W_{11}\mathcal W_{22}$. A sign for the mixed entry alone does not follow.

## One moving Wilson rectangle

Use [the opposite-leg prescription](moving-endpoints.md#1-the-source-and-a-prediction) in pure four-dimensional $SU(3)$. Take $K_R(k)$ to be the mixed derivative per unit time of $\log\langle W\rangle$ for two physical transverse displacements in the same direction with opposite frequencies. Taper before the corners. Remove the cutoff at fixed geometry, take spatial volume to infinity, then the stationary time and corner distances to infinity, and finally scale $L$. Check $K_R(0)=V'(R)/R$ independently.

Assume stable unscreened flux, a positive tension $\sigma$, physical Dirichlet matching and the quartic area action with just $d=2$ transverse massless fields. The [one-contraction calculation, equation (5)](quantum-displacement.md#2-a-fluctuation-calculation-on-the-strip) gives, at fixed $x$,

$$
 H_j=\sigma+k^2\left[c(\mu)+\frac{\log(k/\mu)}{\pi}+\Phi_d(jx)\right]+r_j,
 \qquad r_j=o(L^{-2}),
$$

$$
 \Phi_d(u)=\frac{\operatorname{Re}\psi(1+iu/\pi)-\log u}{\pi}
              +\frac{d\pi}{24u}\coth u .
$$

Here $\psi$ is the logarithmic derivative of the gamma function. The stated remainder is an assumption on the matched gauge source. The tension, common logarithm and local curvature coefficient cancel. The [leading fixed-end term](moving-endpoints.md#6-which-information-is-in-the-source) $4\sigma b_2 k^3\coth(jx)$ also cancels at first order in $b_2$. A term on a single leg alone has zero mixed derivative. A common width shift cancels to linear order, but its square can leave a $k^2\coth^2(jx)$ term at the target order. Physical width matching, cutoff dispersion and possible additional boundary dynamics still matter.

Putting $D_{pq}=\Phi_d(px)-\Phi_d(qx)$ for positive integers $p,q$ gives

$$
 L^2\mathcal W=x^2[D_{23}-D_{12}/B]+
    L^2\left[r_2-r_3-\frac{r_1-r_2}{B}\right].                  \tag{3}
$$

For $x=1,d=2$, $B=8.52439138\ldots$, $D_{12}\simeq0.34818854$ and $D_{23}\simeq0.09089554$, giving **$L^2\mathcal W=0.05004939\ldots+o(1)$**. To reproduce the coefficient, the digamma expansion replaces $\operatorname{Re}\psi(1+iu/\pi)+\gamma_{\rm E}$ by $\sum_{n\ge1}a^2/[n(n^2+a^2)]$ with $a=u/\pi$. The tail after $N$ terms is bounded by $a^2/(2N^2)$ by integral comparison. For $N=100000$ this bounds the error in the coefficient from series truncation by $4\times10^{-11}$.

## What a sign would decide

For the rectangle, a positive result in the range (2) excludes the model

$$
 H_j=a(k)+b(k)\coth(jx)+\frac{\sinh(jx)}{k}
       \int_{\sqrt{m^2+k^2}}^\infty e^{-EjL}\,d\nu_k(E)
$$

with positive measure and separation-independent couplings. The two legs of a single loop carry colour and have connecting transporters. Its logarithmic derivative need not have the vacuum spectral representation. A positive result is compatible with a gapped vacuum. It would leave other extended-source dynamics possible.

Measure both geometries and scale the triplet at fixed $x=1$. An error at most $e$ in each $H_j$ contributes at most $2(1+1/B)L^2e$ to the scaled contrast. If other errors are negligible, $L^2e<0.02239$ resolves the predicted sign at its limiting value. The gap bound supplies no estimate of the remainder in (3) at $mL=3.128$. Convergence and the source matching need independent control. In a theory with light quarks, both the relevant vacuum threshold and the screening channels must be determined afresh.

This is an analytical prediction. A vacuum gap alone establishes neither the string tension nor a pole in either experiment.
