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

## Five lengths to remove a common width shift

A common shift $\delta$ of the strip width changes the free response to $\sigma/[\cosh(k\delta)+c_j\sinh(k\delta)]$, where $R_j=a_jL$, $1=a_1<\cdots<a_5$, $k=x/L$ and $c_j=\coth(a_jx)$. Its Taylor coefficient at order $n$ in $k\delta$ is a polynomial of degree at most $n$ in $c_j$. Define

$$
 p_j=\prod_{i\ne j}(c_j-c_i),\qquad w_j=p_1/p_j,\qquad
 F=\sum_{j=1}^5 w_j H_j,\qquad H_j=K_{R_j}(k)\sinh(a_jx)/k .
$$

By the leading coefficient in Lagrange interpolation, $F$ cancels every cubic or lower polynomial in $c_j$. This removes the shift through third order, including the quadratic term that survives (1). For fixed $x>0$ and bounded common $\delta$, the remaining free contribution is $O(\sigma(k\delta)^4)$. Length-dependent matching still needs control.

For the matched sheet above, $L^2F/x^2\to\sum_j w_j\Phi_d(a_jx)$ at fixed $x$. Subtract $d\pi\coth^2(u)/24$ from $\Phi_d(u)$ inside the sum without changing it. The difference is $-\log(u)/\pi+\mathrm{const}+O(u^2)$. As $x\downarrow0$, $xc_j\to1/a_j$, so the limiting weights $w_j^0$ are computed at the reciprocal lengths. Hence

$$
 C=\lim_{x\downarrow0}\lim_{L\to\infty} L^2F/x^2
   =\frac1\pi\sum_j w_j^0\log(1/a_j)<0 .
$$

Indeed this is the fourth divided difference of $\log y$ times a positive factor, and its fourth derivative is $-6/y^4$. The order of limits avoids assuming a uniform long-string remainder near zero frequency.

For reflected neutral probes, divide the integrand by $t\sinh(x)/k>0$, where $t=e^{-EL}$. The sign is governed by $P_x(t)=\sum_j w_j[\sinh(a_jx)/\sinh x]t^{a_j-1}$. Two designs give opposite signs to the sheet for sufficiently small positive $x$.

- For $a=(1,2,3,4,5)$ the limiting weights are $(1,-32,162,-256,125)$ and $\pi C=544\log2-162\log3-125\log5$. At $mL\ge\log64$ we have $0<t\le1/64$. On this interval $P_0=1-64t+t^2(486-1024t)+625t^4>0$.
- For equally spaced reciprocals take $a=(12,15,20,30,60)/12$. The limiting weights are $(1,-4,6,-4,1)$ and $\pi C=\log(3645/4096)$. At $mL\ge4\log6$, $P_0\ge1-5t^{1/4}-10t^{3/2}\ge1-5/6-10/6^6>0$.

In both designs the negative sheet coefficient and positive bulk kernel persist by continuity, using the compact $t$ intervals including zero. If each $H_j$ has error at most $e$, the error in $F$ is bounded by $e\sum_j|w_j|$. In the two designs $|C|/\sum_j|w_j^0|$ is respectively $0.001151$ and $0.002321$. These factors multiply $x^2/L^2$, so very small $x$ is demanding.

**A finite-frequency choice.** On the reciprocal grid at $x=1$ the exact weights are approximately $(1,-7.23065,26.85894,-74.58735,53.95906)$. The two negative coefficients of $P_1$ have magnitudes below $9.95$ and $390$. These outward bounds follow by substituting the exact weights and bounding each hyperbolic sine through degree 25 with a geometric tail on arguments up to 5. Thus $mL\ge4\log10$ suffices for $P_1\ge1-9.95/10-390/10^6>0$. The digamma series above gives $L^2F\to-3.19957$ for $d=2$ to the shown precision. The bound after (3) at $N=100000$, now using the largest argument 5 and the sum of absolute weights, limits the series truncation error to less than $7\times10^{-9}$. With $\sum_j|w_j|\simeq163.636$, $L^2e<0.0195$ resolves that limiting sign if other errors are negligible. Use the exact weights to avoid leaking the tension. Errors in raw $K_{R_j}$ are amplified by $\sinh(a_jx)/k$ before weighting. Measure the covariance across lengths and bound the finite-length remainder separately.
