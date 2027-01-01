# Fractional tunnelling and the spectrum of electric strings

**QCDS-93/S1 · 24 November 1993 · Supplement in the counterfactual QCD string series**

## Abstract

A transition between vacua on a twisted spatial torus can carry a fraction of a unit of topological charge. A winding electric source measures a splitting between sectors of definite flux. Can those splittings tell us the charges of the transitions? We consider a gas of independent events in a finite box, allowing every integer lift of a centre translation. The zero-angle splitting fixes a sum of rates. The oriented slope and even curvature give two further moments on a discrete set. For four colours we obtain a sharp lower bound on a finite-angle experiment using the first two moments, with equality attained by explicit gases. The interpolation points are triangular numbers. At zero angle the charge-two gap and curvature and the directed charge-one slope give the diagnostic $C_2-3D_2+4V_1$. Alternatively combine the charge-two gap at imaginary angle and the oriented charge-one energy difference as in (22) and divide by $D_2(0)$. A strictly positive diagnostic, or a normalized tilted reading above one at positive angle magnitude, detects odd lifts beyond the two shortest ones under the gas hypothesis.

We give direct transfer calculations, including the even-flip constraint in the two-colour trace, and an alternative process in which the activity of the vacuum changes in time. Its ground branch passes a test using only the first curvature and fails a stricter one using the oriented slope. The alternative predicts the two frequencies of the winding correlator and, for an insertion acting identically on the two internal configurations, their relative weights. These results concern a mechanism of finite-volume splitting. We give the additional measurements required to connect them to a long electric string.

## 1. Two ways of seeing a transition

Consider a box much longer in Euclidean time than in space. One way to look for tunnelling is to follow a configuration through the box, suppress short-distance fluctuations and count changes of vacuum. Another is to draw a line winding around space and measure the energy which propagates between two such insertions. The first experiment requires us to say which changes we count. The second requires us to identify the electric flux of a state. Agreement is a physical result when the two prescriptions have been fixed independently.

This year the RTN collaboration [1] has compared the two in a small box of two-colour gauge theory with a magnetic twist. In the description by a dilute gas, a half-instanton changes the sign of a winding order parameter. Its rate fixes the electric splitting. The agreement in a range of volumes makes it worth asking what else that description predicts. Suppose the splitting at zero vacuum angle were known exactly. Would a measurement of the topological response still contain information? Could a gas passing both tests give a wrong answer at a second angle?

There is a reason for a string programme to ask this question. The line may be regarded as a source of a closed electric string. At large size the lowest energy in its sector tests the cost of wrapping flux around the box. In a sufficiently small twisted box that energy can instead be governed by transitions between a few nearly classical configurations. The operator and its transformation under the centre can be kept fixed as the size changes. Following the energy alone may miss a change in the way the flux is supported. We propose to follow the sensitivity to topological charge at the same time.

The distinction also matters to the interpretation of a source in a dual description. A winding number modulo four is enough to identify a conserved electric label. It cannot say whether a history changing the vacuum by one step has topological charge $1/4$ or $-3/4$. The two histories acquire the same character from an electric line and different phases from the vacuum angle. They can be distinguished without recognizing an instanton on an individual configuration. We will use the integer ambiguity as a source of predictions.

The starting point is the classification of fluxes and large gauge transformations on a torus [2–4]. We use their topological relation as an input. We then assume a particular dynamics of tunnelling. The additional hypotheses enter where the transfer matrix is constructed. We will also solve a transfer problem with the same boundary translation and a variable internal state. It illustrates the accuracy needed to interpret a curvature close to the boundary of the allowed region.

The results of our earlier articles on a vibrating string concerned excitations in a flux sector. Here even the lightest state in each sector is a different state. A gap to a second vibration of a given string is not the energy of a second unit of flux. The two measurements use different projectors. No identification of a topological transition with an internal particle on the vibrating string will be needed.

## 2. What the twist fixes

### 2.1 The group of translations

Take pure $SU(N)$ gauge theory without fundamental dynamical matter on a spatial three-torus. Write $L_i$ for the three lengths. Transition matrices $\Omega_i$ identify the gauge field across opposite faces. With the convention $\zeta=\exp(2\pi i/N)$ they obey
$$
 \Omega_i(x+L_j\hat j)\Omega_j(x)
 =\zeta^{n_{ij}}\Omega_j(x+L_i\hat i)\Omega_i(x).
$$
The antisymmetric integers $n_{ij}$ are understood modulo $N$. Put $m_i=\epsilon_{ijk}n_{jk}/2$. On adjoint fields the two ways of translating around the corner agree. A fundamental test line requires the appropriate transition matrix at a seam. A dynamical fundamental would impose an extra consistency condition, so the pure-gauge specification is material.

Gauge transformations which are periodic up to centre phases on the faces can be classified by a vector $\mathbf k$ of these phases. They act by characters on the electric sectors. With a time boundary glued by such a transformation the fractional part of the topological number is, up to orientation, $\mathbf k\cdot\mathbf m/N$. One way of reading this rule is to extend the spatial transition functions to the four-torus. The integer ambiguity is the ordinary winding of a transformation without centre phase. The fractional part comes from pairing the temporal twists $n_{0i}$ with the complementary spatial twists. In the convention with the opposite orientation of the temporal seam the formula has a minus sign [3,4]. We fix the positive step below to carry $+1/N$.

Choose a primitive twist, so some translation has $\mathbf k\cdot\mathbf m=1$ modulo $N$. A primitive step repeated $N$ times has ordinary integer winding, which can be chosen to be one by a choice of lift for a step with fractional part $1/N$. In a $\theta$ vacuum an integer winding acts with phase $e^{i\theta}$. If $S$ denotes the lifted translation, we may therefore choose the character
$$
 S\longmapsto e^{i\phi_k},\qquad
 \phi_k=\frac{2\pi k+\theta}{N},\qquad k=0,\ldots,N-1 .             \tag{1}
$$
We follow only this cyclic quotient, holding the other characters fixed. The sign of $k$ relative to a conventional electric vector is a matter of orientation. In the convention with $m_3=1$ and negative geometric temporal twist for the positive step, $k=-e_3$. A choice of the generator is part of the specification of an oriented response.

One need not assume a literal set of $N$ isolated wells in the full configuration space to use (1). For example one can first project on a character of the commuting translations and study the lowest eigenvalue of the resulting Hamiltonian. A description by a small number of wells is a further dynamical approximation. Also, for nonprimitive twist the image of the fractional pairing may be a proper subgroup. In that case the denominator of the fractional unit and the number of characters retained in this experiment have to be changed together.

### 2.2 Energies and orientations

Denote the lowest tracked energy by $E_k(\theta)$. Assume that the branch is isolated near zero, or that the symmetry resolution has already separated levels that would be degenerate there. With the other characters chosen compatibly, reflection of the topological number gives $E_{-k}(\theta)=E_k(-\theta)$. The continuation by $2\pi$ permutes the characters in (1). A particular smooth energy need not be periodic in $2\pi$ by itself. Minimizing over branches before differentiating could produce an artificial cusp.

Let
$$
 \begin{aligned}
 D_k(\theta)&=\tfrac12[E_k(\theta)+E_{-k}(\theta)]-E_0(\theta),\\
 D_k&=D_k(0),\\
 V_k&=\left.\tfrac N2\,\partial_\theta(E_k-E_{-k})\right|_0,\qquad
 C_k=-N^2 D_k''(0).
 \end{aligned}                                                    \tag{2}
$$
All three arrays have dimensions of energy. $D_k,C_k$ are even on the cyclic group and $V_k$ is odd. The notation $C_k$ refers to a difference of curvatures, which need have no fixed sign from the definition alone. Even if $E_0$ is minimal at zero angle, a second derivative of an energy *difference* is not a vacuum susceptibility.

The sign of $V_k$ can be calibrated before the measurement by specifying the oriented loop and the sign of the topological density. For a pair of unit jumps with positive rates our convention makes $V_1$ positive for $N>2$. This last sign is a check on the convention for a prepared example. One cannot reverse the experimental sign after inspecting the data to make a proposed law hold. Reversing the definition of the generator also reverses the association of the electric labels with the lifts.

For $N=2$ the nonzero character is its own conjugate and $V_1=0$. The even response still resolves different absolute charges. For $N=3$ there is one independent even splitting and an oriented slope. For $N=4$ there is also a self-conjugate sector $k=2$. This sector acts as a filter of odd transitions. It will be particularly useful because the magnitude of the character difference is then independent of the particular odd lift.

### 2.3 A gauge-invariant source

A winding line along a closed spatial path in the box is the trace of the path-ordered exponential closed with the transition matrix. For a path winding successively around several cycles one must specify their order and the closing transformation on the covering space. A change of seam convention may multiply the line by a fixed centre phase which cancels against its conjugate in a diagonal correlator. Its character under a transformation periodic up to the centre is determined by the winding vector. Spatial smearing can improve its overlap without altering that character if every added path has the same winding.

Use $\Phi_k$ for a source creating the chosen flux from the vacuum. On a time circle of length $\mathcal T$ the gauge-theory correlation function has the transfer form
$$
 G_k(t)=
 \frac{\operatorname{Tr}\left[e^{-(\mathcal T-t)H}
                 \Phi_k^\dagger e^{-tH}\Phi_k\right]}
      {\operatorname{Tr}e^{-\mathcal T H}},
 \qquad 0<t<\mathcal T .                                          \tag{3}
$$
The trace here includes all allowed exterior sectors with the specified magnetic twist. Alternatively insert a projector onto sector zero on the exterior leg and use the same projector in the denominator. The two prescriptions agree on an isolated vacuum in the limit of sufficiently long exterior propagation. At finite extent they generally differ. The charge-two source may be a double winding or a suitable two-index line. The leading energy requires nonzero overlap onto the lowest state in the selected channel, which is not guaranteed by the character.

At zero temperature the leading exponential in (3) has exponent $E_k-E_0$. An operator normalization cancels in a time difference of logarithms. A product of two separately averaged traces would not give the same projection. In particular a measurement projecting on the real part before forming the logarithm can mix the two orientations. At $\theta=0$ this can be harmless for the gap and disastrous for its derivative. We return to this issue in Section 10.

## 3. What can be learned from two colours?

### 3.1 Flips in an open time interval

In the small volume of [1] the magnetic twist is $(1,1,1)$ for $SU(2)$. The spatial line with winding $(1,1,1)$ distinguishes two perturbative vacua. Its electric splitting compares $\mathbf e=(1,1,1)$ and zero. The topological transitions of interest have absolute charge $1/2$. The computation of the relevant saddle and the use of twist to isolate it have a history preceding the measurement [3,5]. The numerical experiment is important because the frequency of transitions is itself dynamical.

For a dilute description let $n(t)$ count independent flips in a time interval of length $t$, with total rate $\gamma$ per unit time and both orientations combined. If the measured quantity is exactly a sign, its autocorrelation on an infinite time line is
$$
 \langle(-1)^{n(t)}\rangle
  =e^{-\gamma t}\sum_{n\ge0}\frac{(-\gamma t)^n}{n!}
  =e^{-2\gamma t}.                                                \tag{4}
$$
The splitting is $2\gamma$. This is the continuum-time form of the rate argument of [1]. For independent Bernoulli trials on time slices of spacing $a_t$ and flip probability $p<1/2$, the result is instead $(1-2p)^{t/a_t}$. The fitted gap is $-a_t^{-1}\log(1-2p)$. When $p=\gamma a_t+O(a_t^2)$ both yield (4) to leading order. A counter which records only the parity of the number of Poisson flips on a slice measures $p=(1-e^{-2\gamma a_t})/2$, not the mean number on the slice.

The actual winding operator also fluctuates within a vacuum. At large time these fluctuations only change the overlap if the excited states are separated and the source has the required ground component. Counting transitions after smoothing is a different operation. Closely spaced pairs can be lost, while an unsmoothed sign can change even in the absence of a passage between vacua. A comparison of the two measurements should state the smoothing and time resolution and examine the range of separations over which the sign correlator and the full correlator have the same decay.

### 3.2 Periodic time

A periodic history in the untwisted temporal ensemble must return to the same well. Conditioning on an even total count matters even for a gas without interactions. Let the independent counts in the two arcs have respective means $\gamma t$ and $\gamma(\mathcal T-t)$. The even projector is $(1+(-1)^{n_1+n_2})/2$. It gives
$$
 \begin{aligned}
 {\mathbb P}(\text{even})&=\tfrac12(1+e^{-2\gamma\mathcal T}),\\
 G_{\rm sign}(t)&=\frac{e^{-2\gamma t}+e^{-2\gamma(\mathcal T-t)}}
                          {1+e^{-2\gamma\mathcal T}},\\
 \langle n_1+n_2\rangle_{\rm even}
      &=\gamma\mathcal T\tanh(\gamma\mathcal T).
 \end{aligned}                                                    \tag{5}
$$
The last identity follows by differentiating the even exponential series $\cosh(\gamma\mathcal T)$. For few events the mean is quadratic in the expected unconstrained count. The unconditional estimate of $\gamma$ by total count divided by extent would then be biased low. The ratio of the two-event probability to the zero-event probability in this ensemble is $(\gamma\mathcal T)^2/2$. It supplies an alternative estimator in the rare-event regime, still requiring a reliable identification of two distinct flips.

There is a useful identity eliminating the rate even at finite extent. At the midpoint $G_{\rm sign}(\mathcal T/2)=\operatorname{sech}(\gamma\mathcal T)$. With $c$ the measured midpoint value of an exactly normalized sign the predicted mean is
$$
 \langle n\rangle_{\rm even}=\sqrt{1-c^2}\,
                  \operatorname{arcosh}(1/c).                     \tag{6}
$$
This tests a joint normalization of the count and the transfer signal. An unknown overlap factor in a general Polyakov-line correlator prevents using its raw midpoint value in (6). In that case one can first extract the gap from the shape in (5) with a free common amplitude and insert half the gap in the expression for the mean.

The two vacua also admit a trace calculation with a nonzero angle. Give the positive and negative half-instantons rates $\gamma/2$. The off-diagonal transition per unit time is $\gamma\cos(\theta/2)$. Up to a common energy the two eigenvalues are $\mp\gamma\cos(\theta/2)$. The thermal partition function contains $2\cosh(\mathcal T\gamma\cos(\theta/2))$. It has the required $2\pi$ periodicity even though the unsorted branches interchange. To find the connected second charge cumulant differentiate its logarithm at zero. One obtains $\gamma\mathcal T\tanh(\gamma\mathcal T)/4$. This equals one quarter of the conditioned count, since the independent signs of the charges are still equally likely at a fixed even count. A change of the return rule for the wells would change both quantities.

### 3.3 A charge experiment independent of the rate

Suppose now that some flips carry $3/2$ units of charge. Let their combined rate be $\gamma_3$ and the remaining unit-index flips have rate $\gamma_1$. None of (4)–(6) can distinguish them if $\gamma_1+\gamma_3=\gamma$. At nonzero angle the gap is
$$
 D_1(\theta)=2\gamma_1\cos(\theta/2)+2\gamma_3\cos(3\theta/2).
$$
The ratio $C_1/D_1$ is $1+8\gamma_3/\gamma$. Thus a charge measurement at zero angle by the second derivative of a *winding* energy tests a different property from the observed gap. If one also allows absolute charge $5/2$ or higher, a given excess bounds the population of all higher lifts by $(C_1/D_1-1)/8$. A zero excess forces the shortest absolute lift under the assumptions. An arbitrarily small admixture of a very long lift can carry a fixed excess. A positive lower bound on its population would need additional information.

Ordinary integer instantons that do not change the well require care in comparing with the vacuum susceptibility. An independent gas of these events multiplies both branch partition functions by the same angle-dependent factor. It changes the thermal charge fluctuation and drops out of $D_1(\theta)$. The test using the winding difference is thus less sensitive to this background than comparing the count directly to the total susceptibility.

In [1] the two determinations use the count of changes and the decay of a winding correlator. The return constraint and the treatment of the time resolution both matter in assessing a conversion between the two. The work does not provide the two orientation derivatives required below. Nor does its two-colour result determine a four-colour rate. It motivates testing a precise premise, namely that a transition with a known centre displacement also has a known distribution on the lifted charge lattice.

## 4. A gas on the covering group

### 4.1 Independent increments

Denote by $r\in\mathbb Z\setminus\{0\}$ the index of a jump, so its charge is $r/N$ and its displacement on the centre coordinate is $r$ modulo $N$. Let $a_r\ge0$ be a rate for each signed index with $a_r=a_{-r}$. Assume a finite second moment. At first we consider finite real angles. To continue to a nonzero imaginary angle we require $\sum_r a_r e^{|r|h}<\infty$ at the largest $h$ used, with room for any derivatives taken there. The rates have no extra dependence on the angle. They exhaust the sector-dependent part of the transfer energy. This last assumption excludes a static potential depending independently on the character.

At zero angle the generator on functions of the vacuum label $j$ is
$$
 ({\cal L}f)(j)=\sum_r a_r [f(j+r)-f(j)].
$$
The incoming and outgoing probabilities in an infinitesimal step add to one. Giving the translation factor the multiplier $e^{ir\theta/N}$ leaves the diagonal loss unchanged. An eigenfunction with character $e^{2\pi i k j/N}$ gives the energy
$$
 E_k(\theta)=B(\theta)+\sum_r a_r[1-\cos(r\phi_k)].                \tag{7}
$$
Here $B$ collects common vacuum terms. For real $\theta$ the tilted generator is Hermitian because the backward weight is the complex conjugate of the forward one. Exponentiating it gives a positive transfer operator. At imaginary angle it need not be Hermitian. The complex conjugate pair of eigenvalues there will be used with its orientation intact.

A second derivation starts with the product of characteristic functions of independent Poisson counters. The expectation of $\exp[i\phi\sum_r r n_r]$ over time $t$ is $\exp[t\sum_r a_r(e^{ir\phi}-1)]$. Applying the centre character and the vacuum phase together gives (7). Resolving the endpoints of the walk modulo $N$ is a discrete Fourier inversion. At $\theta=0$ the probability of displacement $j$ is
$$
 P_j(t)=\frac1N\sum_k e^{-2\pi i jk/N}e^{-tD_k}.                  \tag{8}
$$
Its positivity at just one time is a weak test. If (8) is nonnegative for arbitrarily short times then $P_j'(0)\ge0$ for every $j\ne0$. Conversely nonnegative derivatives there and probability conservation generate nonnegative transition probabilities at every time. This reconstructs the projected rates on the finite cyclic group. It supplies no choice of their lifts.

### 4.2 What enters each derivative

From (7) the three quantities in (2) become
$$
 \begin{aligned}
 D_k &=\sum_r a_r(1-\cos(2\pi kr/N)),\\
 V_k &=\sum_r r a_r\sin(2\pi kr/N),\\
 C_k &=\sum_r r^2 a_r(1-\cos(2\pi kr/N)).
 \end{aligned}                                                    \tag{9}
$$
The sign of $C_k$ comes from subtracting the vacuum curvature. At $N=2$ this gives the factor eight found from the half- and three-half-charge example. Multiples of $N$ contribute to none of these measurements. More generally the full difference $D_k(\theta)$ weights the first line by $\cos(r\theta/N)$. We may set the invisible rates to zero when constructing a gas, or supply an independent common gas for a measured vacuum term if the latter admits such an interpretation.

The derivation presupposes a single increment law after forgetting everything except the vacuum label. The transfer property of the microscopic gauge theory by itself only ensures composition when all intermediate fields have been integrated or summed with a complete resolution. It does not imply that the vacuum label alone has independent increments. We will use both the first and the second derivatives of the energies to tell how far this reduction can be trusted.

## 5. The inverse question at zero angle

### 5.1 A slope and a curvature for each displacement

Use the finite Fourier transform
$$
 \widehat X_j=\frac1N\sum_{k=0}^{N-1} X_k e^{-2\pi i jk/N}.
$$
For each $j\ne0$ define $p_j=-\widehat D_j$, $l_j=i\widehat V_j$ and $q_j=-\widehat C_j$. The even or odd symmetry specified in (2) makes these three quantities real. Orthogonality in (9) gives
$$
 (p_j,l_j,q_j)=\sum_{r\equiv j\bmod N}a_r(1,r,r^2).               \tag{10}
$$
In the middle equation both signs of $r$ give the same contribution after the sine and the odd weight have been combined. This explains why no factor $1/2$ occurs. The zero Fourier components of $D,C$ are already fixed by $D_0=C_0=0$ and those of the other harmonics. They must not be interpreted as measured rates for an invisible integer jump.

If $p_j<0$ a projected probability at short time would be negative in (8). When $p_j=0$, both $l_j$ and $q_j$ must vanish. For $p_j>0$ put $\mu_j=l_j/p_j$. Choose consecutive lifts $a,b=a+N$ with $a\le\mu_j\le b$. Every lift satisfies $(r-a)(r-b)\ge0$. Taking its mean gives
$$
 q_j/p_j\ \ge\ (a+b)\mu_j-ab
        =\mu_j^2+(\mu_j-a)(b-\mu_j).                               \tag{11}
$$
The extra term above the ordinary variance condition is forced by the lattice of charges. It cannot be dropped even if the hypothesis on the gas is meant only at small $\theta$. When a mean coincides with a lift either neighbouring interval gives the same answer.

These tests are sufficient. Start with the two-point distribution on $a,b$ with the desired mean. It attains the lower boundary. Moving to the pair $a-mN,b+mN$ at the same mean raises the second moment by $m(m+1)N^2$. A mixture of the initial and a sufficiently distant pair attains any larger finite target. Multiply by $p_j$ to obtain the rates in the residue class. Use the reflected rates for $-j$. For a self-conjugate class $l_j=0$, and averaging the constructed distribution with its reflection keeps both even moments. The resulting rates have finite support. They reproduce (9) by the inverse transform, including the $k=0$ constraints.

Thus one may build a candidate dynamics before comparing a single higher derivative. The construction is far from unique in the interior of the allowed region. An important exception occurs on a lower boundary. There every rate in the selected class must sit on at most two specified lifts. Consequently the entire angular response of that class is fixed by the measured moments, even if the activity in other classes is unknown.

Without the oriented measurement let $b_j=\min(j,N-j)$. The sharp restriction is simply $q_j\ge b_j^2 p_j$ on an occupied class. A shortest lift with the required reflection and a suitably longer pair suffice. For the first winding sector the complete set of zero-angle splittings then gives
$$
 C_{1,\min}=\sum_{j=1}^{N-1}b_j^2p_j(1-\cos(2\pi j/N)).           \tag{12}
$$
An independent measured $V$ can raise this floor by forcing longer lifts. It cannot lower it.

### 5.2 If only the first two splittings are known

At large $N$ it can be expensive to measure every sector. There is a sharp version of (12) requiring only $D_1,D_2$. Suppose $D_1>0$. Give a member of the gas probability $a_r(1-\cos(2\pi r/N))/D_1$. This weights a transition by its contribution to the first gap. Put $X_r=\sin^2(\pi r/N)$. Then
$$
 \overline X=1-\frac{D_2}{4D_1},\qquad C_1/D_1=\overline{r^2}.    \tag{13}
$$
Let $x_b=\sin^2(\pi b/N)$, $1\le b\le\lfloor N/2\rfloor$. The possible abscissae are precisely these $x_b$, and the least squared index at each is $b^2$. The points $(x_b,b^2)$ form a convex lower chain because $(\arcsin\sqrt x)^2$ is convex. For example, its series about zero has nonnegative coefficients obtained by squaring the positive series for $\arcsin\sqrt x$, and continuity gives the endpoint. Multiplication by $N^2/\pi^2$ yields the ordinates. Thus $\overline X$ must be in the given interval, and for $x_b\le\overline X\le x_{b+1}$
$$
 \frac{C_1}{D_1}\ \ge\
 b^2+(2b+1)\frac{\overline X-x_b}{x_{b+1}-x_b}.                   \tag{14}
$$
When there is just one distinct abscissa its value fixes $\overline X$ and the floor is one. Reflection-symmetric rates on the two shortest indices, with weights determined by interpolating $\overline X$ and dividing back by the first-gap factors, attain (14). Thus the first two splittings alone do not generally require all the harmonics of a measured spectrum.

For $N=4$ the two abscissae are $1/2$ and one. The admissible range is $0\le D_2\le2D_1$, and
$$
 C_1\ge4D_1-\frac32 D_2 .                                         \tag{15}
$$
In particular measured gaps close to the cost of two independent fundamental strings give the weakest bound, $C_1\ge D_1$. More binding, interpreted as a smaller ratio $D_2/D_1$, requires a larger response in these units. The implication uses a hypothesis on the *cause* of both gaps. A conventional long-string calculation can give the same two gaps for entirely different reasons.

### 5.3 An example with six colours

Take the hypothetical zero-angle shape $D_k=k(N-k)D_1/(N-1)$. The full inverse is elementary. The cyclic second difference is constant except for the jump of the first difference at zero. Transforming it and using $2-2\cos(2\pi j/N)=4\sin^2(\pi j/N)$ gives
$$
 p_j=\frac{D_1}{2(N-1)\sin^2(\pi j/N)} .
$$
Each nonzero displacement then has equal probability in (13). At $N=6$ the squared shortest lifts are $1,4,9,4,1$. Their mean is $19/5$. If only the first two gaps had been measured, they would give $D_2/D_1=8/5$, so $\overline X=3/5$. Interpolation between $1/4$ and $3/4$ in (14) gives $31/10$. The difference between the two floors is measurable without resolving individual transitions. A third sector has fixed a displacement that a two-sector experiment could omit.

This example also illustrates the separate information in a count. The total rate of nontrivial projected motions is $\sum_{j\ne0}p_j=\widehat D_0$. An observer who measured this sum and only one of the gaps would still not have the full distribution in general. Counting motion invisible to the centre line would give an additional contribution to the apparent total. It is necessary to say which wells a counter distinguishes.

## 6. Four colours and oriented odd charge

### 6.1 Two independent gases seen by the lines

From here take $N=4$ and use a primitive twist. There are two visible classes of motion, odd and twice an odd index. Let $A_o=\sum_{r\ {\rm odd}}a_r$ and $A_e=\sum_{r\equiv2}a_r$. The sums include the two signs. Then
$$
 D_2=2A_o,\qquad D_1=A_o+2A_e,
 \qquad
 C_2=2\sum_{r\ {\rm odd}}r^2a_r,\qquad
 C_1=C_2/2+2\sum_{r\equiv2}r^2 a_r .                             \tag{16}
$$
Only odd indices enter $V_1$. The last equation implies
$$
 C_1-C_2/2\ \ge\ 4(D_1-D_2/2).                                    \tag{17}
$$
This is a test of the even jumps alone. If $D_1=D_2/2$ there is no such weight and equality is required. If $D_2=0$ the odd gas is absent and $V_1=C_2=0$. We now assume $D_2>0$.

On the odd gas divide by $A_o$ to get a probability law. Both signs of a given index have the same value of
$$
 z=r\sin(\pi r/2)\in 1+4\mathbb Z .
$$
Every point of this latter lattice corresponds to one absolute odd index. Its first few values in order of increasing absolute charge are $1,-3,5,-7,9,-11$. The measured mean and square mean are
$$
 \mu=\mathbb E z=2 V_1/D_2,\qquad
 M_2=\mathbb E z^2=C_2/D_2 .                                      \tag{18}
$$
The two closest secants to $z=1$ give $\mathbb E(z+3)(z-1)\ge0$ and $\mathbb E(z-1)(z-5)\ge0$. Thus
$$
 C_2\ge\max\{D_2,\ 3D_2-4V_1,\ 12V_1-5D_2\}.                      \tag{19}
$$
The first entry is redundant when both oriented tests are available but useful by itself. For means further away use the corresponding secant of $z^2$ on the lattice, exactly as in (11). The full odd test and the even condition (17), together with their empty-class rules, are necessary and sufficient for all five real measurements $D_1,D_2,V_1,C_1,C_2$. There is no independent slope on the self-conjugate line.

The combination on which we concentrate is
$$
 \Delta=C_2-3D_2+4V_1=D_2\,\mathbb E[(z+1)^2-4].                  \tag{20}
$$
It is insensitive to an arbitrary relative fraction of charges $1/4$ and $3/4$ in absolute value. Every larger absolute odd charge gives a strictly positive contribution. In particular
$$
 {\mathbb P}(|r|\ge5\mid r\ {\rm odd})\le\Delta/(32D_2).
$$
A positive measured value gives evidence for additional lifts within the gas model. The same value can arise from changing the mechanism itself. A more discriminating experiment uses the finite-angle dependence.

### 6.2 Saturation fixes a distribution

If $\Delta=0$, the odd weights lie at $z=1,-3$. Solving the mean condition gives probabilities $(\mu+3)/4$ and $(1-\mu)/4$. The whole odd gap and oriented energy difference are then fixed,
$$
 \begin{aligned}
 \frac{D_2(\theta)}{D_2}
    &=\frac{\mu+3}{4}\cos(\theta/4)
       +\frac{1-\mu}{4}\cos(3\theta/4),\\
 \frac{E_1(\theta)-E_{-1}(\theta)}{D_2}
    &=\frac{\mu+3}{4}\sin(\theta/4)
       -\frac{1-\mu}{4}\sin(3\theta/4).
 \end{aligned}                                                    \tag{21}
$$
For instance an imaginary-angle difference can reverse sign even at saturation. With $\theta=4ih$ the sign for $h>0$ is that of $\mu+3-(1-\mu)(4\cosh^2h-1)$, provided the common positive factor has been removed. For $0<\mu<1$ there is a unique reversal. For $\mu=1$ there is none. For $\mu\le0$ the difference divided by $i$ is negative at all positive $h$, except for the vanishing derivative at the origin when $\mu=0$. The distinction is lost by keeping the even energy alone.

A second example uses the much stronger hypothesis of unit odd and shortest even indices only. Then $2V_1=D_2=C_2$ and (15) is saturated. The angular dependence of the first gap follows directly,
$$
 D_1(\theta)=\tfrac12D_2\cos(\theta/4)
                +(D_1-\tfrac12D_2)\cos(\theta/2).
$$
For an even mixture of larger lifts with the same $D_1,D_2$, continuation to imaginary $\theta$ can only increase the two coshes after averaging within the corresponding class. This comparison uses absolute charges and pays no attention to which odd class has the positive orientation in $V_1$. The next construction retains that information.

## 7. A sharp bound away from zero angle

### 7.1 Folding the odd lattice

At $\theta=i\eta$ put $h=\eta/4\ge0$ and
$$
 U(\eta)=\frac{E_1(i\eta)-E_{-1}(i\eta)}{i},\qquad
 F(h)=\frac{D_2(i\eta)\cosh h+U(\eta)\sinh h}{\cosh(2h)}.           \tag{22}
$$
The imaginary continuation is convenient because a positive real weight can be placed on each topological history. The oriented energies themselves can be complex; $U$ is real with the present symmetry. Equations (7) and (16) give
$$
 D_2(i\eta)/D_2=\mathbb E\cosh(zh),\qquad
 U(\eta)/D_2=\mathbb E\sinh(zh).
$$
Addition of the two arguments in (22) replaces $z$ by $z+1$. The absolute values after this translation are $2,6,10,\ldots$, each with a twofold ambiguity. Write
$$
 |z+1|=4n+2,\qquad p_n=\frac{n(n+1)}2,\qquad
 X=4\sinh^2(2h),\qquad m=\frac{\Delta}{32D_2}.
$$
The measured moments imply $\mathbb E p_n=m$ exactly. The new observable is
$$
 \frac{F(h)}{D_2}=\mathbb E P_n(X),\qquad
 P_n(X)=\frac{\cosh((4n+2)h)}{\cosh(2h)}.                         \tag{23}
$$
The quantities $p_n$ in this section are triangular abscissae, separate from the displacement rates of Section 5. The weights on them are probabilities of the folded odd gas. No factor of the total rate remains.

The first cases are $P_0=1$, $P_1=1+X$, $P_2=1+3X+X^2$. The general expression follows from addition of hyperbolic functions,
$$
 P_{n+1}=(2+X)P_n-P_{n-1},\qquad
 P_n(X)=\sum_{j=0}^n {n+j\choose 2j}X^j .                         \tag{24}
$$
Indeed the second difference of the binomial coefficient at fixed $j$ is ${n+j-1\choose 2j-2}$, which supplies the coefficient shifted by multiplication by $X$. This is an identity of polynomials. Each nonconstant coefficient is nonnegative, so any occupied $n\ge1$ forces $F(h)$ to increase strictly at positive $h$. For real angles the same polynomials have a negative argument and this inference fails.

The first two nonconstant coefficients are $p_n$ and $p_n(p_n-1)/6$. Their meaning is simple. The first is fixed by (20). The second distinguishes absolute lifts beyond the first two *folded* levels. In particular matching the first curvature and the oriented slope leaves a prediction for the sign of a specified fourth-order term. The expression in $X$ is useful because the $h^4$ coefficient of $X$ itself need not be subtracted by fitting two independent powers of the angle.

### 7.2 Convexity at the allowed abscissae

The first moment $m$ alone yields $F/D_2\ge1+mX$. This line can be attained up to $m=1$. At larger $m$ it misses some of the information in the integrality of topological charge. To improve it, define
$$
 B_j(p_n)={n+j\choose 2j}
   =\frac{2^j}{(2j)!}\prod_{i=0}^{j-1}(p_n-p_i) .                 \tag{25}
$$
The product follows by pairing $n-i$ with $n+1+i$. It vanishes on the first $j$ abscissae for $j>0$. To the right of $p_{j-1}$ the polynomial is a product of nonnegative increasing linear factors. Its first and second derivatives are nonnegative there. On the earlier abscissae all the measured values are zero, so interpolating those values by straight lines also gives a convex function. This distinction between convexity on the allowable points and convexity on the entire real axis matters. For example a high-degree product may be negative between two of its early roots.

The piecewise linear interpolation of $P_n(X)$ with respect to $p_n$ is therefore convex for every $X\ge0$. For $X>0$ the slopes on successive intervals increase strictly because the coefficient of $X^2$ is strictly convex on the triangular lattice. Let $p_j\le m\le p_{j+1}$ and define
$$
 \omega=\frac{m-p_j}{j+1}.
$$
The chord inequality now yields
$$
 \boxed{\quad\frac{F(h)}{D_2}\ \ge\
          (1-\omega)P_j(X)+\omega P_{j+1}(X).\quad}               \tag{26}
$$
A proof avoiding any interchange of an infinite power series with the charge sum is to extend the line of this chord in both directions. It minorizes every discrete value, by (25). Integrating the line requires only the finite moment $m$. If the exponential moment diverges the right side still exists but the proposed experiment is not finite. We restrict (26) to the region in which the continuation is defined.

For $m$ interior to the indicated interval equality at one strictly positive argument requires all folded weight to be at its two endpoints. At a triangular value only a single endpoint can occur. The same distribution consequently gives equality at every available angle. The result also holds for the difference between two experiments at $X_2>X_1\ge0$, with $P_n(X)$ replaced by $P_n(X_2)-P_n(X_1)$. All the nonconstant coefficient multipliers are again positive. A difference measurement can eliminate a common additive offset if the rest of the normalization is independently known.

### 7.3 Why the measured orientation does not spoil sharpness

There is a possible difficulty with (26). The folding kept $\mathbb E[(z+1)^2]$ and forgot the sign of $z+1$. The extremal distribution might violate the experimentally prescribed $\mathbb E z$. For this problem the extremum can always be attained with that extra constraint.

Define $b_n=4n+2$. As a function of $p_n$, $b_n=\sqrt{4+32p_n}$ is concave, and the linear interpolation of its lattice values is concave as well. If a distribution is admissible at all,
$$
 |\mu+1|\le \mathbb E b_n
       \le (1-\omega)b_j+\omega b_{j+1}=:\bar b .                 \tag{27}
$$
Keep just the two weights $1-\omega,\omega$. At **each** retained index give the two lifts $z=-1+b_n$ and $z=-1-b_n$ relative probabilities $(1+\xi)/2$ and $(1-\xi)/2$, with $\xi=(\mu+1)/\bar b$. They are allowed points of the odd lattice and have the desired mean. Since $z^2=(z+1)^2-2z-1$, their square mean is the required one. To make the original CP-symmetric gas, give the two values $r=\pm |z|$ equal halves of each probability times $D_2/2$. This works for either sign of $z$ because $|z|\sin(\pi |z|/2)=z$.

The even class in (17) can be supplied independently by the construction of Section 5 with mean zero. Thus the bound remains sharp with *all* the zero-angle measurements held fixed. No hidden assumption about the even part of the transfer energy is needed. Conversely $m\ge0$ and (27) are sufficient for the two odd moments, giving a second solution of the odd part of the inverse problem. Near $m=0$ the two allowed signs correspond exactly to the two shortest absolute lifts of (21).

One can also quantify the stability of saturation. Let $L_j$ be the extended chord in (26), and put $p=p_n$. For $X>0$ the difference $P_n-L_j(p)$ is bounded below by the contribution from its quadratic coefficient alone,
$$
 P_n-L_j(p_n)\ge\frac{X^2}{6}(p_n-p_j)(p_n-p_{j+1}).              \tag{28}
$$
All higher coefficients have nonnegative differences from their chords and the lower two cancel. Outside the selected pair of abscissae the product has a strictly positive minimum $d_j$. It occurs at $p_{j-1}$ or $p_{j+2}$, omitting the former at $j=0$. Hence
$$
 {\mathbb P}(n\notin\{j,j+1\})
 \le\frac{6}{X^2 d_j}
 \left(\frac{F(h)}{D_2}-L_j(m)\right).
$$
For $j=0$ the product at $p_2=3$ is six, so excess over $1+mX$ bounds the population on indices $n\ge2$ by the excess divided by $X^2$. A separate mean estimate may be tighter at small angle. The right side in (28) explains why measuring very close to zero can be inefficient even when all derivatives are analytic there.

### 7.4 A finite comparison without taking a second derivative

Suppose the second angle is more accurate than a fit of $C_2$. With $X>0$ the directly measured quotient
$$
 M(X)=\frac{F(h)/D_2-1}{X}
$$
is at least $m$. For $X_2>X_1>0$, monotonicity of the polynomial coefficients gives
$$
 M(X_2)-M(X_1)\ge (X_2-X_1)\,\mathbb E[p(p-1)]/6 .
$$
Terms of degree three and higher in (24) also imply a bound in the other direction for the intercept. Every power $X^r$, $r\ge1$, has $X_1^r\le X_1(X_2^r-X_1^r)/(X_2-X_1)$. Applying this to $M$ gives the interval
$$
 \frac{X_2 M(X_1)-X_1 M(X_2)}{X_2-X_1}
     \le m\le M(X_1).                                             \tag{29}
$$
One can replace the lower bound by zero if it is negative. Equality on the left requires no powers above the linear one in $M$, hence support through $p_2$ only. These inequalities are useful when the beginning of a short time plateau is better determined in the ratio of two tilted propagators than in a cumulant of charge squared.

An upper bound on the actual finite-angle amplitude from the first two oriented moments would be a different matter. At $\mu=-1$, put weight $m/p_n$ at an arbitrarily high folded level and the rest at zero, splitting signs equally everywhere. For fixed $m>0$ the moments are kept exactly. Every law in the sequence has a finite exponential moment for every finite argument. At any positive $X$, $P_n(X)$ grows exponentially with $n$, while $p_n$ grows only quadratically. The finite-angle signal is then unbounded along the sequence. A uniform tail bound, or a microscopic upper limit on the charge carried by one event, is new information. This explains the usefulness of a lower envelope whose extremizers contain only a few lifts.

## 8. Two transfer experiments with the same derivatives

### 8.1 Constructing the matrices

We test (26) at the intermediate value $m=2$, between $p_1=1$ and $p_2=3$. The predicted normalized polynomial is $1+2X+X^2/2$. The extra datum is $\mu=-1$. We will compute the tilted eigenvalues directly with two quite different step distributions. Both can be implemented with a real transfer at real topological weight and no fit to a finite-angle energy.

Take four orthonormal well labels $j=0,1,2,3$ with cyclic shift $S$. Use the convention in which the Fourier column $k$ has shift eigenvalue $i^k$. For positive odd $r$ give the pair of jumps $r,-r$ total rate $w_r$, with $\sum w_r=1$ in the energy units of this section. The tilted loss operator at $\theta=4ih$ is
$$
 H(h)=I-\frac12\sum_{r>0} w_r
          \left[e^{-rh} S^r+e^{rh} S^{-r}\right].                \tag{30}
$$
Its rows have only three nonzero positions. The diagonal is one. The two off-diagonal entries are the negatives of the coefficients $b_+,b_-$ of $S,S^{-1}$ in the square-bracket sum with its weights and factor $1/2$. In real arithmetic they are
$$
 b_+=\frac12\left(\sum_{r\equiv1} w_r e^{-rh}
                  +\sum_{r\equiv3} w_r e^{rh}\right),
 \qquad b_-=b_+(-h).
$$
The four eigenvalues are $1-b_+-b_-$, $1-i(b_+-b_-)$, $1+b_++b_-$ and $1+i(b_+-b_-)$. This can be seen by acting on the two real columns of alternating and constant signs and the two circularly polarized columns. In particular $D_2(i\eta)=2(b_++b_-)$ and $U=2(b_--b_+)$. The loss term is not to be recomputed at nonzero tilt. Doing that would alter the partition function even if it left these two differences unchanged.

The first distribution uses $r=5,7,9,11$ with $w_r=1/4$ apiece. The second uses $r=1,3$ with $w_r=1/3$ apiece and $r=13,15$ with $w_r=1/6$ apiece. At zero weight parameter both matrices reduce to the same nearest-neighbour walk. The table gives derivatives of the eigenvalues with the factors of four in (2) included.

| Distribution | $D_1$ | $D_2$ | $V_1$ | $C_1$ | $C_2$ |
|---|---:|---:|---:|---:|---:|
| $5,7,9,11$ | 1 | 2 | $-1$ | 69 | 138 |
| $1,3,13,15$ | 1 | 2 | $-1$ | 69 | 138 |

For example the first sum of squared indices is $(25+49+81+121)/4=69$. The second is $10/3+(169+225)/6=69$. The oriented contributions are $(5-7+9-11)/4$ and $(1-3)/3+(13-15)/6$. Thus $\Delta=128$ and the mean of the triangular coordinate is two in both cases. The absence of twice-odd transitions makes (17) an equality. Such large charge moments are chosen to illustrate the arithmetic of a test with an attainable boundary; no observed topological density has been used.

### 8.2 The held-out reading

Set $q=e^{2h}$. The finite reading in (22) from the two measured off-diagonal entries is
$$
 \frac{F}{D_2(0)}
    =\frac{b_-e^h+b_+e^{-h}}{\cosh(2h)}
$$
in the units of (30). For the first matrix the numerator becomes
$\tfrac14(q^3+q^{-3}+q^5+q^{-5})$. For the second it is
$\tfrac13(q+q^{-1})+\tfrac16(q^7+q^{-7})$.
Choose $q-q^{-1}=1$, or $q=(1+\sqrt5)/2$. The denominator is $\sqrt5/2$. Powers reduce by $q^2=q+1$ and $q^{-1}=q-1$. The sums at powers $1,3,5,7$ are respectively $\sqrt5,2\sqrt5,5\sqrt5,13\sqrt5$. We get
$$
 (F/D_2)_{\rm first}=7/2,\qquad
 (F/D_2)_{\rm second}=5 .                                         \tag{31}
$$
This evaluation used the signed translations before folding. Since $X=(q-q^{-1})^2=1$, the first reading is exactly the registered floor. The other lies strictly above it. At a general angle the second polynomial is $1+2X+5X^2/3+X^3/3$. The excess over the first is $7X^2/6+X^3/3$. Both approach one and have identical first derivatives in $X$.

One should not regard this example as an independent test of the Poisson law in nature. Its independent element is the procedure for evaluating the quantities. The prediction used convexity of the folded response. The reading used diagonalization of a tilted transition matrix and evaluation at a fixed algebraic argument. To test the underlying dynamics we next change the generator while keeping translation symmetry, quantized charge and positivity.

## 9. An active and an inactive well

### 9.1 A transfer with internal motion

Let each well have two internal configurations $A,B$. In either configuration it can switch to the other at rate $b>0$. In $A$ it can also step to either adjacent well at rate $a$ per direction, carrying the two shortest opposite fractional charges. In $B$ it cannot step. No topological number is attached to switching. This is a local-in-time process with nonnegative transition rates and a uniform invariant measure at zero angle. It has eight states. In each character its Hermitian loss matrix at real angle is
$$
 {\cal H}_k=
 \begin{pmatrix}
 b+2a t_k&-b\\
 -b&b
 \end{pmatrix},\qquad t_k=1-\cos\phi_k .                           \tag{32}
$$
Both eigenvalues are nonnegative for $t_k\ge0$. Every step has the correct phase and the energy set has the flow in (1). The spectrum contains an internal line as well as a low energy,
$$
 E_k^\pm=b+a t_k\pm R_k,\qquad R_k=\sqrt{b^2+a^2 t_k^2}.
$$
The ground branch is $f(t)=b+at-\sqrt{b^2+a^2t^2}$. The conditional probability of an additional step increases after a step is observed, since that observation selects configuration $A$. Summing the two internal states loses the independence of increments even at zero angle. There are never any microscopic jumps carrying the long charges of Section 8.

The five measurements on the ground branches are
$$
 \begin{aligned}
 D_1&=b+a-\sqrt{b^2+a^2},&
 D_2&=b+2a-\sqrt{b^2+4a^2},\\
 V_1&=a-\frac{a^2}{\sqrt{b^2+a^2}},&
 C_2&=2a-\frac{2a^2}{\sqrt{b^2+4a^2}},\\
 C_1&=a+\frac{a^2 b^2}{(b^2+a^2)^{3/2}} .
 \end{aligned}                                                    \tag{33}
$$
For instance at $k=1$ the first derivative of $t_k$ with respect to $\theta/4$ is one and its second derivative is zero. At $k=0$ they are zero and one. Thus $C_1=f'(0)-f''(1)$. At $k=2$ the first derivative is zero and the second derivative is minus one. Both the common vacuum term and the curvature of the square root must be retained for these results.

At $a=b=1$ the first inequality (15) has positive margin
$$
 C_1-4D_1+\tfrac32D_2=
 -\tfrac52+4\sqrt2+\frac1{2\sqrt2}-\tfrac32\sqrt5>0 .
$$
The odd measurement gives instead
$$
 \Delta=-3+\frac{13}{\sqrt5}-2\sqrt2<0 .                          \tag{34}
$$
The latter sign can be checked by squaring the positive sides of $13/\sqrt5<3+2\sqrt2$. It reduces to $7/5<\sqrt2$. The sign of the first margin follows already from $\sqrt2>1.41$, $\sqrt5<2.24$ and $1/(2\sqrt2)>0.35$. Thus a test of the first curvature alone can accept a pair of gaps which the directed test discriminates. The sign of (34) is small despite the complete absence of long elementary jumps. An error in projecting the large-time behaviour could easily exceed it.

This construction gives a physical alternative hypothesis, namely an additional state correlated with the rate of change of the well. It is an effective transfer for the box. We have not constructed a gauge-field realization of its internal switch. It predicts much more than a negative margin. We can eliminate its two rates using state-resolved measurements and predict an entire time profile as well as the response to a topological weight.

### 9.2 A direct measurement of the missing state

Prepare the vacuum at $\theta=0$ and apply the character operator without acting on the internal label. The internal vector is then $v=(1,1)/\sqrt2$. For propagation time $t$ with $t_k=1-\cos(2\pi k/4)$ fixed the normalized answer is
$$
 G_k(t)=e^{-(b+a t_k)t}
        \left[\cosh(R_k t)+\frac{b}{R_k}\sinh(R_k t)\right].        \tag{35}
$$
This follows by subtracting half the trace of (32). The traceless matrix squares to $R_k^2 I$ and has expectation $-b$ in $v$. The two weights $(1\pm b/R_k)/2$ sum to one. The larger belongs to the lower energy. The upper weight is strictly positive in every nonzero sector for $a>0$. The equal-time value fixes the source normalization in this particular preparation.

Use the initial derivative in sector one to determine $a=-G_1'(0)$. Its large-time slope is $D_1$. Solving the first equation of (33) gives
$$
 b=\frac{D_1(2a-D_1)}{2(a-D_1)},\qquad 0<D_1<a.
$$
This gives a definite prediction for $G_2(t)$ and every quantity in (33), with no topological insertion used to set a parameter. An independent check insensitive to the additive vacuum energy and overall normalization is possible if the two frequencies are resolved. Let their separation be $s_k$ and the difference of the two weights divided by their sum be $w_k$, with the lower weight taken first. Then
$$
 s_1 w_1=s_2w_2=2b,\qquad
 s_2^2-s_1^2=12a^2,\qquad
 1-w_2^2=\frac{4a^2}{b^2+4a^2}.
$$
For the equal-rate example the line separations are $2\sqrt2$ and $2\sqrt5$. These are features of the full two-state transfer which cannot be inferred by simply changing the inferred charge of a single event.

An early-time diagnostic also follows without derivatives. For $t,s>0$ the failure of multiplication is
$$
 G_k(t+s)-G_k(t)G_k(s)=
 \frac{a^2 t_k^2}{R_k^2}e^{-(b+a t_k)(t+s)}
                        \sinh(R_k t)\sinh(R_k s) .                 \tag{36}
$$
It is the matrix element through the internal vector orthogonal to the preparation. Equation (36) is positive, as required for a sum of two positive spectral weights. The corresponding kernel of two times has rank one. If an external source has unknown overlap with several internal states, positive curvature of its logarithm alone is generic. The rank, the relation between the two sectors, and the independent slope and curvature are the informative predictions.

At finite lattice spacing an exactly instantaneous derivative in (35) may be hard to identify. Equal time steps $d$ give a recurrence
$$
 G_k(t+2d)-(x_-+x_+)G_k(t+d)+x_-x_+G_k(t)=0,\qquad
 x_\pm=e^{-E_k^\pm d}.
$$
Four consecutive measurements determine its two coefficients if the two roots are visible and distinct. The determinant $G_k(0)G_k(2d)-G_k(d)^2$ is the product of the two weights times $(x_--x_+)^2$. This checks the precise degeneracy in which the extraction becomes singular. The next time and the other character supply independent tests. Large-time projection alone would erase the upper weight one needs here.

## 10. Measuring the angle response without identifying lumps

### 10.1 First take the logarithm in each orientation

Let $Q$ denote the topological number of a history, in the convention of (1). Take a regulated path integral at fixed magnetic twist and a temporal ensemble specified once for all the measurements. For the unprojected trace (3) write ${\cal W}_k(t)$ for the complete product of the two winding insertions. Then
$$
 \log\frac{G_k(t,\theta)}{G_k(t,0)}
 =\log\frac{\langle{\cal W}_k(t)e^{i\theta Q}\rangle_0}
                 {\langle{\cal W}_k(t)\rangle_0}
     -\log\langle e^{i\theta Q}\rangle_0 .                          \tag{37}
$$
An imposed sector projector can itself involve a sum over temporal twists. In that case the same sum and its topological phases must be included in the numerator and reference trace. In particular a total integer charge on the ordinary temporally periodic history does not prohibit fractional changes on an interval inside the trace. The two-colour return problem of Section 3 is an explicit example.

Define $K_{n,k}$ as the difference of the two cumulants of $Q$ on the right, with powers of $i$ removed. For example
$$
 K_{2,k}=
 \frac{\langle{\cal W}_kQ^2\rangle}{\langle{\cal W}_k\rangle}
 -\left(\frac{\langle{\cal W}_kQ\rangle}{\langle{\cal W}_k\rangle}\right)^2
 -\langle Q^2\rangle+\langle Q\rangle^2 .
$$
A winding insertion is not a probability density. Its first moment can be imaginary; the square in this expression is an ordinary square. For the unprojected trace take the exterior time $\mathcal T-t$ large first, or verify the simultaneous suppression criterion in Section 10.2. Suppose that $t$ and $\mathcal T-t$ both allow projection on the specified states and that the first two angle derivatives of the logarithmic remainder divided by $t$ tend to zero. Then
$$
 \begin{aligned}
 V_k&=-\frac{iN}{2}\lim\frac{K_{1,k}-K_{1,-k}}{t},\\
 C_k&=-\frac{N^2}{2}\lim\frac{K_{2,k}+K_{2,-k}}{t}.
 \end{aligned}                                                    \tag{38}
$$
An equivalent prescription with two long inner lengths uses a difference in the numerator and the corresponding difference of lengths in the denominator. The angle derivatives of the external overlaps then cancel if these overlaps are independent of the inner length. A test of the plateau in the unweighted energy does not bound the derivative of an excited overlap.

Averaging orientations on the level of ${\cal W}$ causes a specific error. Consider two pure exponentials with opposite linear energy slopes $\pm v$ and identical even piece $d(\theta)$. The average is $e^{-t d(\theta)}\cosh(tv\theta)$ for real angle. Its second logarithmic derivative at zero has an extra $t^2 v^2$. The spurious curvature grows with time after dividing by $t$. Analytic continuation gives a cosine and permits zeros of the averaged signal. Measuring the orientations separately and averaging their logarithms removes this term. The phase convention of the logarithm at nonzero imaginary angle should be continued from zero, or reconstructed from short successive changes with controlled phase errors.

### 10.2 A finite time circle in the four-state gas

For a character operator with unit action from sector $j$ to $j+k$, the exact gas trace for a periodic time of length $\mathcal T$ is
$$
 G_k(t,\theta)=
 \frac{\sum_j e^{-(\mathcal T-t)E_j(\theta)-tE_{j+k}(\theta)}}
      {\sum_j e^{-\mathcal T E_j(\theta)}} .                       \tag{39}
$$
A common energy shift, even if it depends on angle, drops out. At $N=2$ this formula reduces to (5) with the appropriate gap. At $N=4$ and $\theta=0$ set $a=D_1,b=D_2$ just for this example. For $k=2$ the numerator is
$e^{-tb}+e^{-(\mathcal T-t)b}+2e^{-\mathcal T a}$
and the denominator is $1+2e^{-\mathcal T a}+e^{-\mathcal T b}$. The term constant in the inner time represents propagation from either odd sector to the other. It survives the projection of the two winding sources onto the same spatial symmetry. Fitting only two reflected exponentials can therefore shift the extracted charge-two splitting.

To decide whether a ground-branch derivative can be used, divide the numerator of (39) by its term with $j=0$. Each other contribution then has suppression at zero angle
$$
 \exp[-(\mathcal T-t)D_j-t(D_{j+k}-D_k)] .
$$
A derivative of order $r$ adds at most a polynomial of degree $r$ in the lengths at a fixed, differentiable spectrum. Sufficient control is obtained by taking exterior time large first, or by requiring all the displayed exponents to grow in magnitude with a negative sign faster than the logarithm of these polynomials. For multiple low levels in a sector, include the individual energies and the actual matrix elements of the loop. The formula with all weights one is a control for a model of tunnelling. It has no general status as a thermal correction to be subtracted from a gauge measurement.

### 10.3 The order of the comparisons

A possible protocol is to fix a spatial geometry, a topological charge prescription and two sources of each centre character. Extract the zero-angle gaps from a matrix of their correlations. Repeat at larger exterior time. The first independent prediction for a gas is then (15). With the odd slope and the second curvature one obtains the new mass of the folded distribution, $m$ in (23), and the admissibility test (27). These require a common normalization of charge. If the measured charge has an unknown multiplicative factor, the linear and quadratic terms of (20) change differently. Fitting that factor to saturation would remove the test.

Next choose a nonzero imaginary angle with a finite signal and sample its tilted distribution independently. Measure $D_2(i\eta)$ and the two oriented logarithms. A Taylor estimate made solely from the first two cumulants cannot test the nonlinear prediction. A pair of independently measured angles gives the secant interval (29) for comparison with the derivative measurement. The construction permits a null test at zero excess and a quantitative test when the excess is positive.

All the gap margins in (15), (17), (19) and (20) are linear in the measured energies and derivatives. It is preferable to form those combinations on common samples before assigning errors. The choice of chord in (26) itself depends on the measured $m$. If the uncertainty crosses a knot one can compare directly to both extended chords. For example multiplying the extension $P_j+(m-p_j)(P_{j+1}-P_j)/(j+1)$ by $D_2$ leaves an affine combination of $D_2$ and $\Delta$. The quantity to be tested at each selected angle then involves no division by a noisy gap. The largest chord gives the floor, but selecting the most discrepant of several tests after looking at the data requires a joint uncertainty statement.

In an actual lattice theory the charge density can mix with a cutoff definition of a coincident product. Taking the two derivatives of a fixed normalized path integral specifies the contacts at that regulator. Identifying them with derivatives along a physical $\theta$ path needs control of the normalization and any remaining subtractions. A comparison should first refine the lattice at fixed physical shape, time prescription and spatial size, and then examine the size dependence. In particular a finite lattice spacing can change the relative weight of a small tunnelling configuration and a large one. The argument for (26) uses nonnegative rates and quantized lifts of one common charge. An arbitrary continuous estimate of charge after smoothing does not have this discrete support on each event.

## 11. What happens to a long string?

Let the spatial torus become large at fixed shape, and suppose the winding sectors used here become stable connected tubes with $D_k(L)=L\,\sigma_k+o(L)$ along the chosen direction. Suppose also that the second angle derivatives admit the same scaling with differentiable $\sigma_k(\theta)$. These assumptions go beyond a measurement of a static potential in a topologically trivial box. If the independent gas continued to exhaust the leading splitting, (15) would require
$$
 -16\,\sigma_1''(0)\ge4\sigma_1-\frac32\sigma_2 .                  \tag{40}
$$
The corresponding even/odd separation and orientation inequality involve the extensive parts of $C_2$ and $V_1$. They compare the angle response of a string to its binding. The Casimir terms in the energy of the tube do not enter (40) if their derivatives remain subextensive. A transition between different branches as $L$ increases, or a failure of uniform differentiation, would require another argument.

At fixed $N$ a process localized in a small box need not remain dilute at all sizes. One alternative already allowed by the same symmetries is the internal motion of Section 9. Another is a common angle-dependent vacuum energy and a sector splitting only weakly sensitive to that angle. To see the issue locally in $\theta$, take a tower of states labelled by an integer $j$ with energies
$$
 E_{k,j}=c(\theta-2\pi j)^2+T_{k+j},\qquad
 T_{k+N}=T_k,\quad T_k=T_{-k},\quad T_0=0,\quad
 0\le T_k<4\pi^2c .
$$
The lowest member near zero is $j=0$. Its gap is $T_k$ and all gap derivatives vanish there. The change $\theta\mapsto\theta+2\pi$ induces precisely (1) on relabelling the tower. If $T_k$ itself has a nonnegative cyclic rate representation, the exponential of $-tT_{k+j}$ has nonnegative Fourier coefficients by (8). Combining each character of $j$ with the shifted Gaussian by Poisson summation gives positive weights at charges in the corresponding coset of the integers. This construction obeys the phase quantization with a different origin of the sector energy. It does not derive such a tower from the Yang–Mills Hamiltonian.

The two alternatives make different additional predictions. One contains a second low frequency tied to the measured activity in every nonzero sector. The other contains levels displaced by the ordinary winding of the vacuum and undergoing a relabelling under a full turn of the angle. A measurement outside the weakly split region can discriminate between them. The work still needed is to derive a microscopic transfer or measure the extra spectrum and the angular response in the same box. Merely observing fractional charge on a classical solution cannot decide which part of the electric energy it carries.

## 12. Conclusions

The principal result is an attainable lower envelope for a transmission experiment at imaginary angle. It uses three zero-angle readings in the odd sector and no fitted activity. Equality at a positive angle limits the allowed distribution to two neighbouring triangular abscissae, and the measured orientation can be restored while keeping that extremum. A second measurement bounds the curvature without a direct fit of a second derivative. In the example of Section 8 a single tilted reading distinguishes two processes that agree in every energy, slope and curvature at zero.

For two colours the distinction begins already between the rate of half-instantons and the charge carried by all processes that flip the well. The midpoint identity is a way of checking the return condition in a small box. For four colours the test of an odd lift uses a different line from the first curvature. The two-state example gives an explicit mechanism for a violation even with only the shortest elementary charges. This makes the time profile of the same line an important part of the experiment.

The historical target is a prediction conditional on a transfer mechanism. It is not a determination of the topological susceptibility or the string tension in four-dimensional gauge theory. The line can be followed from the small twisted box to a long string. The mechanism controlling its gap may change on the way.

## Appendix. Memory and historical record

**Available and rederived.** The topological classes, electric characters, fractional saddle and two-colour measurement are period inputs [1–5]. The simple relation between the energy splitting and a dilute rate belongs to this history. We rederived it to specify the rate and the temporal ensemble. The finite-group transform, characteristic functions of independent events, ordered spectral sums and convex interpolation are elementary tools.

**Used to select the question.** A possible connection between the angle response of an ordinary confining string and fractional topological transitions motivated the comparison. No measured four-colour rate, curvature or continuum string ratio has entered the calculation. The shape used in Section 5.3 is an example of a proposed spectrum. The finite-angle continuation is a proposed additional observation.

**Without a specific remembered answer.** The sharp folded envelope with a prescribed oriented slope, its stability estimate, and the two-state activity example are the results to scrutinize separately. The independent character calculation reproduces the equal-moment comparison in (31). The test with actual gauge ensembles remains open.

**Editorial record outside November 1993.** This supplement was written after the [modern zero-angle analysis](../../ideas/twisted-flux-response.md) and the [four-colour measurement](../../ideas/su4-measurement.md) of this programme. The second-moment restrictions and the two-angle monotonicity test were known to the author from that work. The later data mix finite time, volume, charge calibration and cutoff effects. They have not been used as a blind test of the extension in (26). The [registration of P51](https://github.com/arivero/qcdstring/commit/f2350e013d9eb0fa692f0e46257ff670585061b1) specifies the adjacent-triangular interpolation at fixed admissible orientation and the polynomial $1+2X+X^2/2$ at $m=2$, $\mu=-1$. The subsequent evaluation of the two matrices tests that prediction at $X=1$. The corresponding physical measurement remains outstanding. No historical priority is asserted.

## References available in November 1993

1. RTN Collaboration, M. García Pérez et al., [Instanton-like contributions to the dynamics of Yang–Mills fields on the twisted torus](https://arxiv.org/abs/hep-lat/9302007), February 1993 preprint, Phys. Lett. B **305**, 366–374.
2. G. 't Hooft, [A property of electric and magnetic flux in non-Abelian gauge theories](https://doi.org/10.1016/0550-3213(79)90595-9), Nucl. Phys. B **153**, 141 (1979).
3. G. 't Hooft, [Some twisted self-dual solutions for the Yang–Mills equations on a hypertorus](https://doi.org/10.1007/BF01208900), Commun. Math. Phys. **81**, 267 (1981).
4. P. van Baal, [Some results for $SU(N)$ gauge fields on the hypertorus](https://ilorentz.org/research/vanbaal/DECEASED/HOME/JOUR/CMP85_529.pdf), Commun. Math. Phys. **85**, 529 (1982), and [doctoral thesis, Chapter III](https://www.lorentz.leidenuniv.nl/research/vanbaal/DECEASED/HOME/PHD/chap3.html), 1984.
5. M. García Pérez and A. González-Arroyo, [Numerical study of Yang–Mills classical solutions on the twisted torus](https://arxiv.org/abs/hep-lat/9206016), 1992 preprint.
