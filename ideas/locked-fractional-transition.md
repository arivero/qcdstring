# A fractional colour transition with compensating tensor surfaces

**Contemporary calculation, 12 December 2026.** [Issue 10](https://github.com/arivero/qcdstring/issues/10) · [Prediction P47](https://github.com/arivero/qcdstring/commit/4778fd4) · [Weak compensation](https://github.com/arivero/qcdstring/commit/063652b) · [Fourier test](https://github.com/arivero/qcdstring/commit/6303bd0)

## Result

We construct a twisted contribution of colour charge $1/3$ in the locked $U(3)$ theory. The simplest constant-curvature history needs tensor charges and external fermions. A second construction allows a **nonzero ordinary massive determinant without any external fermions**. Its weak bundle is the determinant line of the colour bundle plus its inverse. The same choice that cancels the baryon and lepton selection rules lets both mass columns pair globally. In the effective surface theory the missing Fourier character comes from 98 unit electric wraps and five magnetic wraps of the opposite orientation. We give an explicit anomaly-matched field content for the magnetic insertion. On a square torus there is a simultaneous minimum of all three bare gauge terms for these charges.

The alternative closed history with no tensor sources has a very different cost. At the specified spatial determinant and temporal centre step its least possible colour action alone is 128 times the action at $1/3$. It still requires a baryon and lepton insertion. A topological test of the two-form equations alone would have admitted it in the vacuum.

The observable is a **tagged Euclidean transfer amplitude** with specified backgrounds and external defects. A further calculation gives a position-dependent ratio in the harmonic theory. It isolates the kinetic coefficient of the common root phase. We retain the first failed normalization and a failed prediction about the cheapest charge carrier. Neither the absolute rate in a dynamical compactification nor a pure Yang–Mills string tension is extracted.

## The allowed backgrounds

Use the locked colour representation of [ConnesKK 108.1–4](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/108_hopf_global_flux_and_anomaly_domain.md) with the spectator prescription of [90](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/90_a_tensor_completion_without_light_mirrors.md). We work in that effective background and its adiabatic four-dimensional matter reduction. The defining bundle $E$ has rank three. Denote the determinant line by $L$, its Chern class by $l$, and the weak rank-two bundle of determinant one by $W$. Write
$$
 h=\int_{T^4}l^2,\quad n=\int_{T^4} c_2(E),\quad w=\int_{T^4}c_2(W).
$$
All colour and determinant data are pulled back from the four-torus. The weak sphere is $Y_6=\mathbb P(W)\to T^4$. Let $v=c_1(\mathcal O(1))$ on that bundle, with fibre integral one and zero additional external vortex class. The projective bundle identity gives $v^2=-c_2(W)$ on pullback. The Euler class of the vertical two-plane is $2v$. Hence $Y_6$ is spin and $p_1(TY_6)/2=2v^2$ since the torus tangent is trivial. These identities are topological and do not require a vanishing local curvature of the weak fibration.

For the total colour sphere the stable tangent formula adds $E_{\mathbb R}$ on pullback. We choose the ordinary spin lift, so $l$ must be even. In particular a separate square root of the determinant line exists. The unit five-form class on the colour sphere exists by the Gysin sequence, since $c_3(E)$ pulls back from a base of dimension four. This also addresses gauge loops pulled back from spacetime. The corresponding bundle over the spacetime mapping torus has base dimension five. Its degree-six class vanishes and the distinguished integral class on the initial spacetime sphere bundle has no basic degree-five ambiguity. Pull its extension back along the weak fibration. Use compatible lifts and fixed spin structures throughout. Gauge loops which also wind on the internal sphere would require a new check, as the example in 108.2 illustrates. The temporal clutch below itself constructs the bundle over the four-torus from a time interval. The test on an additional mapping torus is distinct.

The anomaly polynomial in the six-dimensional prescription factorizes into
$$
 \mathcal X=v^2+c_2(E)-2l^2,\qquad
 \mathcal Y=7v^2-10c_2(E)+11l^2-p_1(TY_6)/2 .
$$
Substitution gives pulled-back degree-four classes with coefficients
$$
 X=n-2h-w,\qquad Y=-10n+11h-5w .
$$
There is no mixed degree-two component under the hypotheses just given. Pullback is injective by the projective bundle formula, and the sphere of real dimension five above this base also preserves degree-four cohomology. Thus there are two separate requirements. A source-free trivialization for the electric description needs $X=0$. Integrating the magnetic equation with the unit five-form additionally requires $Y=0$ on a compact source-free solution. An off-shell electric coupling alone would not impose both. The classes in this problem are torsion free. We specify the flux and the source of each equation explicitly when we depart from the source-free domain.

Solving both gives $w=-3h/5,n=7h/5$. The even intersection form of the four-torus and $l\in2H^2(T^4;\mathbb Z)$ imply $8\mid h$. Together with integrality of $w$ this forces $40\mid h$, hence $Q_c=n-h/3\in(128/3)\mathbb Z$. The restriction is on **net closed histories**. It does not apply to a time segment whose ends carry different tensor flux or to the individual members of a neutral pair. A pure-colour compact background, a different spin lift or a different anomaly-cancelling spectrum changes the question.

## Gauge fields which realize the two classes

Use angular coordinates of period one and let $a_1=dx_1\wedge dx_2$, $b_1=dx_0\wedge dx_3$. The two further pairs $a_i,b_i$ follow by cyclic permutations of the three spatial indices. Write $a=a_1$, $b=b_1$. Pairings are $\int a_i b_j=\delta_{ij}$ and the two separate triples are isotropic. The spatial periods are equal. Let $\tau$ be the time period divided by one spatial period. Thus $*a_i=\tau b_i$ and $*b_i=a_i/\tau$. Write $L_x$ for a line of first Chern class $x$, with harmonic curvature unless specified otherwise.

In Hermitian conventions set $F_1=\mathrm{tr}\,F_E/3$ and $F_c=F_E-F_1\mathbf1$, where $F_1$ couples to the integer $6Y$. The action compared here is only
$$
 S_{\rm gauge}=\int\left[
 \frac{\mathrm{tr}_3 F_c\wedge *F_c}{g_3^2}
 +\frac{\mathrm{tr}_2 F_W\wedge *F_W}{g_2^2}
 +\frac{F_1\wedge *F_1}{2g_1^2}\right] .
$$
Thus the usual hypercharge coupling in a convention with covariant derivative containing $g_Y Y$ is $g_Y=6g_1$. This convention fixes relative numerical factors in the action and does not impose a unification relation. We keep the metric and all three positive couplings fixed in each minimization. For $l=c_1(E)$, $h=\int l^2$, $n=\int c_2(E)$ and $w=\int c_2(W)$ the bound is
$$
 \frac{S_{\rm gauge}}{8\pi^2}\ \ge\
 \frac{|n-h/3|}{g_3^2}+\frac{|w|}{g_2^2}
       +\frac{\|l_{\rm harm}\|^2}{36g_1^2}.
$$
Indeed $Q_c=-\int\mathrm{tr}\,F_c^2/(8\pi^2)=n-h/3$. Complete the self-dual or anti-self-dual square in each traceless factor, and use orthogonality of the harmonic piece to exact forms for the determinant. This convention for $Q_c$ reverses the sign of the curvature-square instanton number in [Choi et al., Eqs. (2.30)–(2.32)](https://arxiv.org/pdf/2309.03937#page=12). Neither gravitational equations, tensor-source actions, Higgs-gradient costs nor determinant magnitudes are part of this bound.

### A constant-curvature third

Let $B_a$ be the rank-two degree-one bundle pulled back from the 12 torus with curvature $2\pi(a/2)\mathbf1_2$. The half-integral flux of each diagonal entry is possible because the two transition matrices anticommute. Set
$$
 E=L_a\oplus (B_a\otimes L_b),\qquad
 \frac{F_E}{2\pi}=\mathrm{diag}(a,a/2+b,a/2+b).
$$
Here $l=2(a+b)$, $\int\mathrm{ch}_2(E)=1$, so $n=3$. The traceless curvature divided by $2\pi$ is $\mathrm{diag}(1/3,-1/6,-1/6)(a-2b)$. It is anti-self-dual at $\tau=2$. With trivial weak field the above bound is attained and gives
$$
 \frac{S_{\rm gauge}}{8\pi^2}=\frac1{3g_3^2}+\frac5{18g_1^2}
 \quad (\tau=2,\ w=0).
$$
This is even the unrestricted gauge minimum when the spatial determinant flux is $2a$, the temporal determinant flux is fixed only modulo the centre and the ordinary spin condition, and compensating sources are allowed without counting their action. To see it write $l=2a+2\sum_i m_i b_i$. The same temporal centre requires $m_1=1\bmod3$ and $m_2=m_3=0\bmod3$. Then $h=8m_1$, hence $Q_c=1/3\bmod1$ and $\|l_{\rm harm}\|^2=4(\tau+\sum_i m_i^2/\tau)$. The example minimizes both bounds and has $w=0$. Requiring a nonzero mass determinant or charging a price for the sources can change the minimization.

The construction uses the constant-curvature mechanism of [González-Arroyo](https://arxiv.org/abs/1910.12565) and its [unitary lift](https://arxiv.org/abs/2411.11962). For the cost of the compensating abelian field and matter zero modes in related quotient sectors see [Anber and Poppitz](https://arxiv.org/pdf/2110.02981#page=12). The present test also fixes an even determinant and the two tensor classes.

For explicit links in a plane $(u,v)$ with $M_u,M_v$ sites and common block flux $f$, use zero-based sites $i,j$ and put
$$
 U_u(i,j)=
 \begin{cases}
  e^{-2\pi i_{\rm c} f j/M_v}P,& i=M_u-1,\\
  \mathbf1,&\text{otherwise},
 \end{cases}
 \quad
 U_v(i,j)=e^{2\pi i_{\rm c} f i/(M_u M_v)} Q^{[j=M_v-1]},
$$
where $i_{\rm c}=\sqrt{-1}$. Choose $PQ=e^{2\pi i_{\rm c}f} QP$. In the 12 rank-two block take $P=i_{\rm c}\sigma_1$, $Q=i_{\rm c}\sigma_3$ and in each integral block take both identities. In the ordered plaquette $U_u U_v' (U_u')^\dagger U_v^\dagger$ the corner phase $e^{-2\pi i_{\rm c}f}$ cancels the commutator and all plaquettes are $e^{2\pi i_{\rm c}f/(M_uM_v)}\mathbf1$. These links implement the continuum transition functions at finite spacing.

Cut time open and use the inverse temporal seam as clutch,
$$
 g_0(x_3)=\mathrm{diag}(1,e^{2\pi i x_3},e^{2\pi i x_3}).
$$
It commutes with the spatial block transitions. Follow the determinant root continuously from $x_3=0$. The $SU(3)$ lift $e^{-4\pi i x_3/3}g_0$ ends at $\omega\mathbf1$ with $\omega=e^{2\pi i/3}$. Its central partner ends at $\omega^2$. The spatial cocycle gives the same centre element in the 12 plane. In a representation of triality $r$ and weight $s=6Y$, the two factors multiply to $\omega^{r-s}=1$. A separated colour winding in the transport convention $W\mapsto g(1)Wg(0)^{-1}$ sees $\omega^r$. Reversing transport conjugates all the phases. The full winding has no such gauge ambiguity. The two descriptions are connected by the determinant lift. The time cut implements a finite-duration return between gauge-related magnetic backgrounds. Its endpoints have nonzero curvature. No interpolation between flat vacua at infinite temporal length has been constructed by this constant field.

### A simultaneous minimum with weak compensation

The explicit field above still works as a colour field for the weak split $W=L\oplus L^{-1}$, $L=\det E$. At $\tau=2$ the weak curvature pays ten units of $8\pi^2/g_2^2$ rather than the topological floor eight. There is a **common square metric** for which the weakly compensated example attains all three gauge bounds. The colour connection can be constructed by a holomorphic quotient and the Hermitian–Einstein existence theorem. A split into three line bundles would miss this possibility.

At $\tau=1$ regard the torus as the product of elliptic curves with Kähler class $H=a+b$. Take the degree-one bundles $B_a,B_b$ of rank two on the two factors with their projectively flat connections. They are stable since their clock and shift matrices act irreducibly. Each has one holomorphic section up to scale by Riemann–Roch and the vanishing of sections of its negative-slope dual. A zero of the section would produce a saturated subline of degree at least one, contradicting stability at slope $1/2$. Form their external tensor product $P$, with a nowhere vanishing product section. This rank-four bundle has curvature $2\pi H\mathbf1/2$, and the two independent Pauli pairs generate the full matrix algebra, so the connection is irreducible Hermitian–Einstein. It is slope-stable of slope one. We use the [projectively flat correspondence on curves](https://www.math.auckland.ac.nz/~hekmati/Baraglia2017/Donaldson.pdf#page=1) and the [Hermitian–Einstein correspondence on compact Kähler manifolds](https://doi.org/10.1002/cpa.3160390714).

Define the locally free quotient $E=P/\mathcal O$ by that section. Its Chern character is
$$
 \mathrm{ch}(E)=(2+a)(2+b)-1=3+2(a+b)+ab .
$$
Thus the required colour classes have been retained. The slope of $E$ is $4/3$. A destabilizing subsheaf of rank one or two would have integral degree at least two or three respectively. Its inverse image in $P$ would then have rank two or three with slope at least one, contradicting stability of $P$. The Hermitian–Einstein connection on $E$ therefore exists. Its traceless curvature is primitive of type $(1,1)$, hence anti-self-dual, and the determinant curvature is harmonic. This connection need not be the pointwise orthogonal projection of the product connection.

Use the induced determinant connection and its inverse for $W$. Their curvatures are self-dual because $l=2H$. With $w=-8$ the result is
$$
 \frac{S_{\rm gauge}}{8\pi^2}
   =\frac{1}{3g_3^2}+\frac{8}{g_2^2}+\frac{2}{9g_1^2}
       \qquad (\tau=1).
$$
The three lower bounds are attained simultaneously, including the requirement of covariantly aligned determinant lines. At fixed spatial determinant and temporal centre this is also minimal subject to $w=-h$ because $|m_1|\ge1$ forces $|w|\ge8$. Any holonomy phases of $L$ must be matched by those in the weak splitting. This alignment makes the two ordinary mass maps between matching bundles available on the square even though the non-Abelian colour connection there is not known in closed coordinate form.

## The least closed history without net tensor sources

Fix the same spatial determinant and temporal centre. For a closed history with both integrated obstructions zero we have $w=-3h/5$, $n=7h/5$. Consequently $m_1$ is a multiple of five and equals one modulo three. Equivalently,
$$
 m_1=-5\bmod15,\qquad
 (h,n,w,Q_c)=\left(8m_1,\frac{56m_1}5,-\frac{24m_1}5,\frac{128m_1}{15}\right).
$$
This is a restriction on complete histories in the chosen classes. Individual pieces of a neutral history need not satisfy it. The unique least absolute $m_1$ is $-5$, giving $(h,n,w,Q_c)=(-40,-56,24,-128/3)$. The other two temporal determinant integers vanish at the minimum of the harmonic term. This argument fixes the actual spatial determinant flux. Merely specifying its centre residue would leave other abelian competitors.

On the same square as the weakly compensated example, choose
$$
 E=L_{6a+2b}\oplus L_{-2a-6b}^{\oplus2},\qquad
 W=L_u\oplus L_{-u},\qquad u=2\sum_{i=1}^3(a_i-b_i).
$$
The traceless colour line curvatures are $(16,-8,-8)(a+b)/3$ in flux units and are self-dual. The weak curvature is anti-self-dual with $-\int u^2=24$. Directly, $l=2a-10b$, $\int\mathrm{ch}_2(E)=36$, and $n=-56$. The temporal clutch winds $-10$ in the determinant. Its continuously lifted colour factor still ends at $\omega$. This gives the following simultaneous minimum of the three positive kinetic terms,
$$
 \frac{S_{\rm gauge}}{8\pi^2}
   =\frac{128}{3g_3^2}+\frac{24}{g_2^2}+\frac{26}{9g_1^2}.
$$
Every other allowed value of $m_1$ increases each of the three respective lower bounds when the other two temporal integers are zero. This proves global minimization within the indicated gauge-kinetic problem, including non-Abelian competitors. Tensor trivializability concerns cohomology. It neither implies zero tensor kinetic energy nor solves the compact Einstein and matter equations.

### The same elongated box as the explicit fractional field

Keep $\tau=2$ and the same closed class. A representative suitable for a direct lattice comparison is
$$
 E=L_{3a+b}\oplus L_{-3a-11b}\oplus L_{2a},\qquad
 u=(a_1-2b_1)+(a_2-2b_2)+2(a_3-2b_3),\qquad W=L_u\oplus L_{-u}.
$$
It has the same characteristic numbers. The weak and central terms in units of $8\pi^2$ are $24/g_2^2$ and $29/(18g_1^2)$. The colour term is $(128/3+1/6)/g_3^2$. The excess is minimal over split line connections at the same metric and determinant. Indeed, for the spatial and temporal exponents $p_i,q_i$ of the three lines in the 12 and 03 planes the excess from these planes is
$$
 \frac14\sum_{i=1}^3(q_i-2p_i+14/3)^2 .
$$
This follows by completing the self-dual square after removing the trace. The three shifted differences are integers plus $2/3$ and sum to zero. Their smallest sum of squares is $2/3$, realized by $(-1/3,-1/3,2/3)$. The other planes and nonharmonic parts cannot reduce it. A rank-one plus rank-two connection has a scalar difference of at least $1/3$ in absolute value on the line. The complementary two-dimensional block must carry the opposite trace, so even after arbitrary internal mixing there is an excess of at least $(1+1/2)(1/3)^2/4=1/24$.

An irreducible connection can remove even this last excess. Equip the same elongated torus with the **opposite** complex orientation and Kähler class $H'=a-2b$ by conjugating the second elliptic curve. In that orientation $l^2=40$, $n=56$, $\int lH'=14$, with degree coprime to rank three. The primitive Mukai vector $(3,l,-36)$ has square 256. By [Yoshioka, Theorem 0.1](https://arxiv.org/pdf/math/0009001#page=1) the moduli space of stable sheaves is nonempty of dimension 258. Here the rank is positive, $l$ is algebraic and the integral coprime slope excludes strictly semistable sheaves. In fact there are stable vector bundles in this space. A non-locally-free sheaf with double-dual quotient of length $j>0$ has stable double dual of the same slope, with Mukai square $256-6j$. Stability of the hull follows by intersecting a putative destabilizing subsheaf with the original sheaf. A stable hull has moduli dimension at most $258-6j$ by Riemann–Roch and Serre duality, since endomorphisms are scalar and obstructions of trace zero vanish. There are finitely many possible $j$, as the tangent dimension cannot be negative. The dimension of its scheme of length-$j$ quotients is $4j$ by [Ellingsrud and Lehn, Theorem 1](https://arxiv.org/abs/alg-geom/9704016). These loci have dimension at most $258-2j<258$. The remaining locally free sheaves are slope stable by coprimality. Their Hermitian–Einstein connections have anti-self-dual traceless curvature in the complex orientation, hence self-dual in the original orientation. The actual gauge minimum on the elongated box is therefore $128/(3g_3^2)+24/g_2^2+29/(18g_1^2)$ in units of $8\pi^2$. The explicit split connection used in the test costs the extra $1/(6g_3^2)$. These algebro-geometric existence arguments go beyond the registered split-link test.

### A check by periodic links

[The closed-lift calculation](../numerics/locked_closed.py) implements the integer line connections as products of the above periodic links in all six planes. It recovers the fluxes by summing principal plaquette phases. It uses their intersection products for the Chern numbers and four-dimensional Dirac indices, checks the temporal centre, and separately enumerates the solutions with $|m_1|\le150$, $|w|\le1000$ in the given congruence class. The four smallest $m_1$ in absolute value are $-5,10,-20,25$. This finite check confirms the arithmetic of the selection rule. Its unbounded version follows from the congruence.

For a line with spatial and temporal triples $p,q$, the signed index on the flat four-torus is $p\cdot q$. Sum these products for the individual lines in each representation. The resulting signed indices of the six ordinary multiplets $(Q,L_{\rm weak},u,d,\nu,e)$ in either split representative are $(0,-64,-64,16,0,-80)$ per family, giving $\Delta B=\Delta L=48$ in total. Extra zero modes of opposite chirality can occur even for the same index. For example the six individual $Q$ components on the square give three pairs $(-8,8)$, so an insertion inferred only from the vanishing net $Q$ index there would miss those modes. This computation uses the curvature index, distinct from direct spectral counting.

The spatial mesh sizes 10 and 20 have temporal sizes $\tau$ times the same numbers. The leading Wilson-action error for a constant diagonal field goes as the fourth power of the spacing by expansion of the cosine. Extrapolating with weights $(-1,16)/15$ gives the colour actions $42.6666026$ and $42.8333174$ in units of $8\pi^2/g_3^2$, on square and elongated boxes respectively. The largest relative discrepancy across all six kinetic coefficients is below $1.6\times10^{-6}$. The check tests the split representatives only. The benchmark, including reconstructed integers, plaquette spreads and separate matter indices by line, is recorded in [the printout](../numerics/locked_closed.txt).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 numerics/locked_closed.py > numerics/locked_closed.txt
~~~

## A spectral test of the fractional representative

The [calculation with finite links](../numerics/locked_transition.py) builds the two periodic factor fields on the elongated box and extracts the unitary and traceless plaquette phases. The colour seam ends at $\exp(2\pi i/3)$ and the unwrapped determinant winds twice. The discrete actions, in units of $8\pi^2$ with couplings removed, are

| Spatial mesh | Colour | Central |
|---:|---:|---:|
| 8 | 0.33331102 | 0.27769350 |
| 16 | 0.33333194 | 0.27777251 |
| Leading cosine error removed | 0.33333333 | 0.27777778 |

The central coefficient uses one third of the determinant curvature. It would be wrong to multiply it by another colour multiplicity with the coupling convention above. The continuum colour value uses the anti-self-dual metric. In the weakly compensated example on the elongated torus the weak curvature is harmonic but has a nonzero anti-self-dual part as well as a self-dual part.

To test the chiral counting directly we use the sign of a two-dimensional Wilson kernel on each factor, before multiplying the chiral indices. This is a finite regulator check, distinct from replacing the determinant by its continuum Chern polynomial. For example, on a rank-$r$ block let $T_\mu$ translate a spinor forward with the corresponding link. The operator is
$$
 D_W=2-\tfrac12\sum_{\mu=1,2}
   [(1-\sigma_\mu)T_\mu+(1+\sigma_\mu)T_\mu^\dagger],
 \qquad H_m=(-\sigma_3)(D_W-m).
$$
The two axes stand for the oriented coordinates on the factor. The chirality $-\sigma_3$ assigns positive index to our positive plaquette flux, since the connection convention for forward translation gives the opposite sign for the other spin convention. Use $-\mathrm{tr}\,\mathrm{sign}(H_m)/2$ and explicitly count the kernel and its chiralities in $-\sigma_3+\mathrm{sign}(H_m)$. [Overlap construction](https://arxiv.org/abs/hep-lat/9707022) · [Chiral symmetry and the index](https://arxiv.org/abs/hep-lat/9802011). We use antiperiodic spin on the first direction of each factor to remove free zero modes. On the rank-two block only the first factor counts two colours. The second sees the common scalar connection. Multiplying the two signed counts corresponds to the product Dirac operator built from the two chiral problems, with zero modes on both factors. We do not infer a nullity for a general interacting four-dimensional lattice Dirac matrix from this factorization.

At spatial sizes 6 and 8, both negative mass choices 0.8 and 1.2 give the same indices. All Wilson kernels used have absolute eigenvalues above 0.05. The tested chiralities have no extra zero-mode pairs. Selecting independent evaluation rows in the factor kernels by pivoted QR gives smallest product singular values at least 0.0158 for the reported meshes. This tests that independent linear measurements exist in the given basis. The gauge contractions of the resulting insertions are a separate step below. [Spectra, source and Fourier checks](../numerics/locked_transition.txt)

## What the ordinary fermion measure requires

Keep the gauge background fixed and work first at zero Yukawa couplings. We use the three ordinary families with vortex-neutral spectators in [ConnesKK 90.1–2](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/90_a_tensor_completion_without_light_mirrors.md), on the [locked quotient of 108.4](https://github.com/arivero/conneskk/blob/c8a68be/results/108_hopf_global_flux_and_anomaly_domain.md#which-fermions-supply-the-tensor-descent). We count a single chiral family once before summing over three copies. Adding light mirror families would change the selection rule. For comparison with earlier work on the Standard Model quotient, see [Anber and Poppitz, Eqs. (2.17), (3.12) and Table (3.15)](https://arxiv.org/pdf/2110.02981#page=13). Baryon violation by combined twists is established. Here we also need the tensor charge of the measure and a way to saturate it.

Let $L=\det E$ and $I=h/2-n$. Take the orientation in which $D_+$ on the flat four-torus has index $\int\mathrm{ch}_2$. For positive index we use left fields and conjugate right fields as insertions. Reversing the orientation conjugates the process. The weak-sphere kernel at vortex charge two supplies a doublet and the kernel at charge one supplies a singlet. A neutral spectator sees the spin line $\mathcal O(-1)$ and has no such kernel. In the corresponding four-dimensional action the indices of the indicated bundles are

| Species | Bundle | Signed index | At $(8,3,0)$ | At $(8,3,-8)$ |
|---|---|---:|---:|---:|
| $Q_L$ | $E\otimes W$ | $2I-3w$ | 2 | 26 |
| $\ell_L$ | $L^{-1}\otimes W$ | $h-w$ | 8 | 16 |
| $u_R$ | $E\otimes L$ | $I+5h/2$ | 21 | 21 |
| $d_R$ | $E\otimes L^{-1}$ | $I+h/2$ | 5 | 5 |
| $\nu_R$ | $\mathbf1$ | 0 | 0 | 0 |
| $e_R$ | $L^{-2}$ | $2h$ | 16 | 16 |

Indeed $\int\mathrm{ch}_2(E\otimes L^d)=I+(d+3d^2/2)h$ by multiplying Chern characters, and $\mathrm{ch}_2(W)=-c_2(W)$. The table uses the **bundle** index for each row, and a minus sign on the right rows when forming the charges of the insertion. With baryon number $1/3$ per quark, lepton number one per lepton and vortex charge two or one respectively on doublets or singlets, summing gives
$$
 \Delta B=\Delta L_{\rm lepton}=-3(h+w),\qquad
 \Delta N_v=-6n-6h-24w=2Y+14X .
$$
For example the first equality for one family follows from $(2I-3w)-(2I+3h)$ in the quark rows and $(h-w)-2h$ in the lepton rows. On the compact source-free lattice $(h,n,w)=(40s,56s,-24s)$ this requires $\Delta B=\Delta L_{\rm lepton}=-48s$. Even a sector allowed by both tensor equations gives a vanishing vacuum integral for $s\ne0$ if the remaining interactions conserve baryon and lepton number and no charged matter operators are inserted. A constant change of fermion variables in that sector gives the selection rule. Yukawa masses conserving these charges cannot evade it.

In our signs the Grassmann measure of the zero coefficients transforms with charge $-\Delta N_v$. The periods shift by $(2,14)\lambda_v$, so the background factor $\exp[i(Y\theta_e+X\theta_m)]$ supplies precisely $\Delta N_v$. This is the integrated anomaly check. The local anomaly uses the full factorized polynomial and the descent preserving colour, hypercharge and the weak currents. In particular compensating a constant vortex charge alone would leave the compact tensor equations to be addressed.

### A marked correlator at $w=0$

On the literal representative with the weak field trivial, choose a spin structure and flat phases eliminating accidental kernels in the zero-field factors, including a nonperiodic spin direction for the neutral neutrino. In a factor of the torus with constant central curvature the two chiral squared Dirac operators differ by a flux term of definite sign. The oscillator ground state has just the chirality selected by that flux. If the flux vanishes, a generic flat holonomy makes both kernels empty. The rank-two bundle on the first two-torus has central curvature, so the same argument applies, with degeneracy given by its integral degree. On the product the two squared operators add and the multiplicities multiply. In $E\otimes L^d$ the two blocks have pairs of degrees
$$
 (1+2d,2d),\qquad(1+4d,1+2d).
$$
The second pair counts the rank in the first factor only. At $d=0,1,-1$ the multiplicities in the two blocks are $(0,1),(6,15),(2,3)$. Negative degrees in both factors give the same four-dimensional chirality as positive degrees in both. The weak doublet multiplicity is applied afterwards. Thus the positive counts above can all be saturated with the field content, per family,
$$
 Q_L^2\,\ell_L^8\,(\bar u_R)^{21}(\bar d_R)^5(\bar e_R)^{16} .
$$
Powers here denote point-split Grassmann products, with independent test functions. Their total $6Y$ is $2-24-84+10+96=0$. The ten weak doublets can be paired with alternating tensors. For colour, pair both quarks with antiquarks and use eight alternating tensors for the remaining twenty-four antiquarks. Each such tensor produces a factor $L^{-1}$ on covectors. Including the remaining determinant powers gives $-8-21+5-8+32=0$. These are genuine quotient contractions.

One can ensure a nonzero component of this correlator on the stated background as follows. Parallel transport fields to a common point, retaining external spin labels. The distinct curvature eigenvalues separate the line and rank-two blocks. In the rank-two block the two noncommuting cycle holonomies generate the full matrix algebra. For example, diagonalize one projectively and use the other to exchange the two eigenspaces. Spectral projectors and their products with the other holonomy thus give covariant matrix units up to phases. They let us sample any component and route it to either slot in the doublet of colour directions. Use all eight antiquark line slots in the eight colour alternating tensors and sixteen rank-two slots there, leaving two rank-two slots to pair with the quarks. Local evaluations with transported spin components span the dual of the finite-dimensional kernel, since a section vanishing under every such evaluation is zero. Choose independent evaluations in each block. This makes the Grassmann integral a product of nonzero evaluation determinants, with the two weak components paired at each independent spatial evaluation of a doublet. Choices of colour frame cancel in the completed contractions. The construction is an existence statement for marked, possibly nonlocal insertions at fixed background. It does not assert that a coincident product, a spin average or the integral over gauge backgrounds has this value.

## An anomaly-matched pair of tensor sources

We now **specify** the missing magnetic probe as an external spin defect in the six-dimensional nonchiral tensor theory. The choice of defect fields is additional physical input. The calculation tests inflow and zero modes for this choice. It does not derive a dynamical brane tension. Use distinct weak fibres, with the spin structures of the sheet and the normal bundle kept separately. Write $J_e,J_m$ for the integral four-currents of the oriented sources in the six-dimensional base. The conventions are $db=-\mathcal X+J_m$ in differential-cochain notation and the topological coupling $b(\mathcal Y-J_e)$. In the zero-mode reduction a positive wrapped source inserts $e^{-i\theta_e}$ or $e^{-i\theta_m}$. The integrated conditions become $\int J_e=Y$, $\int J_m=X$ on the external four-cycle in the sense of the base four-class. On a nontrivial weak fibration this means equality of the pulled-back classes. The anomaly product with the bulk matter included leaves
$$
 \mathcal X\mathcal Y+(-\mathcal X+J_m)(\mathcal Y-J_e)
 =\mathcal X J_e+\mathcal Y J_m-J_m J_e .
$$
Use disjoint representatives with no dyonic sheet and no crossing of the electric and magnetic defects. There is then no local intersection term. Unit electric and magnetic probes require sheet anomalies $-\mathcal X$ and $-\mathcal Y$ respectively. The normal-bundle terms are important. Compare the string inflow law in [Shimizu and Tachikawa, Eq. (2.4)](https://arxiv.org/pdf/1608.05894#page=4) for chiral tensor systems. The product above uses the two distinct null charge directions of the nonchiral theory. We use integral electric and magnetic units, so changes of Dirac surfaces through integral intersections contribute a whole turn of the phase. We do not fuse the sources into a single dyon with a self-intersection term.

### A concrete magnetic spectrum

Use complex left-minus-right Weyl counting on a positively oriented weak sphere. A basic set from [ConnesKK 86.1](https://github.com/arivero/conneskk/blob/c8a68be/results/86_wrapped_string_and_the_two_weak_roots.md) has left fields of $(N_v,6Y)=(1,3),(1,-3),(0,0)$ and right fields $(2,0),(0,3),(0,-3)$. It gives $-v^2$, vanishing mixed trace and zero signed rank. The electric string of 90.2 adds left fields in $E+2L^{-1}+\mathbf1+L$ and seven neutral right singlets. The added fields have vortex charge zero and contribute $-c_2(E)+2l^2$, where $l=c_1(E)$.

For the magnetic defect take **seven** basic sets and add the following vortex-neutral matter.

* On the right take ten copies of $E$ and twelve copies of $L$.
* On the left take twenty-six neutral singlets and one copy each of the two chiral spin representations of the oriented rank-four normal bundle $\mathcal N$.

The total dimensions are 51 left and 63 right. In $\left[\widehat A(T\Sigma)\,\mathrm{ch}\right]_4$ the signed rank $-12$ supplies $p_1(T\Sigma)/2$. The right representations add $10c_2(E)-11l^2$. If the normal roots are $y_1,y_2$, the four spin weights are $(\pm y_1\pm y_2)/2$ with all signs. Half the sum of their squares is $p_1(\mathcal N)/2$. Together this gives
$$
 -7v^2+10c_2(E)-11l^2+
       \frac{p_1(T\Sigma)+p_1(\mathcal N)}{2}=-\mathcal Y|_\Sigma .
$$
These are formal four-classes for descent on the sheet. In a connection that does not split along the sheet, the tangent and normal sum differs from the ambient representative by a local transgression. Use the split representative or include that transgression. Replacing the normal spinors by four singlets preserves the dimensions and fails the normal anomaly test.

On these spin backgrounds there is a useful global check on the *individual* determinant lines. The group for the sheet calculation is $U(3)\times U(1)_v\times\mathrm{Spin}(4)_{\mathcal N}$ with separate spin structure on $\Sigma$. In degree three of its spin bordism sequence only $H_2(BG;\mathbb Z_2)$ can contribute. Its two classes are dual to $l,v$. The incoming degree-two differential from $H_4(BG;\mathbb Z)$ is dual to squaring those mod-two classes, and $l^2,v^2$ lift independently. Thus the term dies and there is no remaining flat spin determinant anomaly of this group. This uses the same spin bordism differential as [90.1](https://github.com/arivero/conneskk/blob/c8a68be/results/90_a_tensor_completion_without_light_mirrors.md#vortex-neutral-spectators). It presumes the extending bulk flux domain of 108, fixed normal lifts, integral tensor units and disjoint defects. It is not a classification of global phases for arbitrary intersections, changes of framing, self-dual tensors or extra K3 charges. In particular [91.1](https://github.com/arivero/conneskk/blob/c8a68be/results/91_full_k3_charge_of_a_wrapped_surface.md) exhibits membrane charges invisible in a smaller gauge projection.

### The two ways of absorbing the sphere zero modes

At a fixed weak fibre the pulled-back colour and normal bundles are trivial with the base connections. Choose the product normal connection along the fibre, or an adiabatic deformation with the untwisted spinor gap retained. All vortex-neutral species then have spin line $\mathcal O(-1)$ and no chiral kernel. In one basic set the two charged left fields have one zero mode each and the right field of charge two has a two-dimensional cokernel. At zero sheet Yukawas insert the four independent Grassmann coefficients, two left and two conjugate right. The latter form a weak doublet whose alternating product is a singlet. The marked product has vortex charge $-2$ and hypercharge zero. Reverse orientation conjugates the insertion. Hence $58$ electric and $13$ reverse magnetic sheets in the $w=0$ calculation carry marked charge $-116+182=66$, cancelling the three-family ordinary insertion of charge $-66$. Parallel transport the individual marks in the vortex connection before contracting. The product is gauge invariant and saturates both sets of fermion kernels. The tensor factors cancel the background Fourier character of the two constant periods, and the cancelling local variations follow from inflow above.

Alternatively, independent roots $H_-,H_+$ of hypercharges $-3,+3$ in $6Y$ units and vortex charge one give a mass matrix on the unpaired modes. It is the map from two copies of $H^0(\mathcal O)$ to $H^0(\mathcal O(1))$ with those two columns, up to fixed nonzero Yukawas. Its determinant phase is $\alpha=\arg\det(H_-,H_+)$ in a chosen orientation. A magnetic wrap contributes seven determinants. At collinearity its matrix has rank seven instead of fourteen and this mode saturation fails. At sufficiently small coupling on a finite round fibre the other spinor modes are separated by a strictly positive gap of order the inverse radius, so the leading determinant is nonzero for independent roots. This argument treats the roots as specified background fields and assumes no other unpaired sheet degrees of freedom.

## A fractional transition with no external fermions

The obstacle for the trivial weak bundle is a net anomalous matter number. A matter-neutral transition with ordinary number-conserving Yukawas requires $w=-h$. There is an embedding that realizes this condition at the level of the bundles *and* their connections. Take
$$
 W=L\oplus L^{-1},\qquad
 E\otimes W=(E\otimes L)\oplus(E\otimes L^{-1}),\qquad
 L^{-1}\otimes W=\mathbf1\oplus L^{-2}.
$$
Here $c_2(W)=-l^2$. The vertical tangent on $\mathbb P(W)$ has first Chern class twice the tautological dual class, so this weak geometry admits the spin structure required for the kernel reduction. Using the [root assignments of 94.1](https://github.com/arivero/conneskk/blob/c8a68be/results/94_spin_hopf_trajectory_and_its_charge_lift.md), take $H_-$ in the trivial summand of $W\otimes L^{-1}$ and $H_+$ in that of $W\otimes L$. With the induced split weak connection and vanishing external vortex connection they are parallel, independent sections. Hypercharge flux alone would obstruct such constant choices at $w=0$. The tensor phases here refer to the harmonic reduction of [90.2](https://github.com/arivero/conneskk/blob/c8a68be/results/90_a_tensor_completion_without_light_mirrors.md#the-same-descent-sees-the-geometric-weak-group). The argument uses the ordinary chiral quotient fields. In a higher-dimensional embedding the vertical gap and the projected kinetic action would also have to survive the curvature of this weak connection. A large base compared with the weak radius permits the adiabatic limit. We make no claim of an exact gravitating solution.

Each left summand sees the same four-dimensional connection as its matching right field. Give the up and neutrino rows the first root and the down and charged-lepton rows the second, with nonzero real Yukawa coefficients after fixing constant phases. At fixed background each paired massless Dirac operator has nonzero eigenvalues in opposite pairs $\pm i\lambda$, contributing positive factors $\lambda^2+|m|^2$ to the massive determinant. A positive unpaired index requires $\bar\psi_R M^\dagger\psi_L$, contributing the negative of the mass phase per unit of index. Opposite chirality gives the conjugate, so this result requires only the index even if accidental zero pairs occur. On each family the two column indices are
$$
 I_u+I_\nu=I+5h/2=3h-n,\qquad
 I_d+I_e=I+h/2+2h=3h-n .
$$
Thus the ordinary determinant is nonzero and carries phase $3(n-3h)\alpha$. As a sign check it gives $3\alpha$ on a pure colour instanton with $n=1,h=w=0$, matching 90.2. For $n=3,h=8$ each column has index 21 per family. With $X=-5,Y=98$ the full phase from these terms is
$$
 -63\alpha+98\theta_e-5\theta_m=-63u-5v_m,
 \qquad u=\alpha-\theta_e,\quad v_m=\theta_m-7\theta_e.
$$
The required probe exists in the specified effective source theory. A positively oriented electric wrap gives $e^{iu}$ and a magnetic one gives $e^{i(7u-v_m)}$ up to nonzero factors, on using the root insertions. The product of 98 electric and five **reverse** magnetic wraps gives $e^{i(63u+5v_m)}$. The product of the two characters is unity. The external colour angle still contributes $e^{i\theta_c/3}$ when the other independent angles are held fixed in this sector. The opposite process is its conjugate. Without this probe, integration over either unpinned constant angle annihilates the isolated contribution. This is a fixed-background contribution to a specified twisted correlator. Its absolute size requires the core actions, the tensor field kinetic cost, the other determinants and an integral over configurations. These are external insertions. No assumption of spontaneously available dynamical magnetic strings enters the source construction.

### Neutral Fourier lattice and minimality

Under the same alignment, the two phase coefficients on any matter-neutral sector are
$$
 (P_u,P_m)=\big(3(n-3h),\,n-h\big),\qquad
 P_u-3P_m=-6h.
$$
On ordinary spin lifts of the four-torus $h\in8\mathbb Z$, giving a sublattice of index 48 in the two coefficient directions if all these bundles are permitted. With the colour fraction fixed to $+1/3\bmod 1$, $h=8\bmod24$, so $P_u-3P_m=-48\bmod144$. The two integers also recover $h=(3P_m-P_u)/6$ and $n=h+P_m$. An independently generated potential pinning an angle can convolve different Fourier components. The selection refers to the tagged term before such additional interactions.

For the literal value $Q_c=1/3$, $n=(h+1)/3$ and
$$
 X=(1-2h)/3,\qquad Y=(38h-10)/3.
$$
Neither can vanish for integer $h$. Both absolute values are smallest at $h=8$ in the permitted congruence class. Thus $98$ electric and five reverse magnetic units minimize every positive additive cost of these two kinds of **unit, disjoint** source among matter-neutral literal lifts. This does not minimize an interacting defect action or a dyonic binding energy. Allowing the colour integer to change at fixed fractional part gives other options. For $X=0$, $n=h$ and the smallest $|h|$ choice gives $(h,n,w)=(8,8,-8)$, $Y=48$, $Q_c=16/3$. For $Y=0$, $n=8h/5$ requires $5\mid h$, giving $(-40,-64,40)$ at smallest magnitude, $X=-24$, $Q_c=-152/3$. The [symbolic calculation](../numerics/locked_sheet.py) expands the individual sheet weights, tests the normal-spin control and the two saturation matrices, and samples the neutral congruences. [Output](../numerics/locked_sheet.txt)

Allowing baryon and lepton sources can alter these costs. For example $w=-13$ at $h=8,n=3$ gives $X=0,Y=123$, $\Delta B=\Delta L_{\rm lepton}=15$. Requiring $Y=0$ at literal charge instead needs $w=(23h-10)/15$, hence $5\mid h$, and already the nearest admissible $h=-40$ has $X=129$. A boundary admitting flux, a different spin prescription or a nonzero external vortex class changes the charge equations. In particular with the unit fibre flux and a nonzero external vortex class the mixed terms of 90.2 require additional support beyond pointlike wraps of the weak sphere.


## The transfer observable

Cut time in a fixed spatial magnetic background, with spatial determinant flux $2a$. For a temporal determinant winding $2j$ along the third spatial circle and zero transverse temporal determinant windings, let $\mathcal T_{j,n,w}[\mathcal O]$ denote the contribution to a twisted trace with the corresponding clutch at the ends. Project onto $c_2(E)=n$ and $c_2(W)=w$, insert the indicated disjoint wrapped probes and, when needed, the marked fermions. The trace can be defined by gluing the kernel on the interval with the transition function on the final slice. For the explicit elongated field the transition is $g_0$ above. The spatial projective colour lift of this gluing ends at $\omega^j$ with $\omega=e^{2\pi i/3}$. Its partner is the inverse phase on the central charge-one line in the covering description. On the quotient this is a single permissible gauge transformation. To select a temporal centre class $t$ one sums $j=t\bmod3$ with the desired abelian winding weights. Holding $j$ itself fixed is more selective.

In the aligned sector the relative phase of the no-mark integrand before insertion of the surfaces is
$$
 \exp\big[i\theta_c(n-h/3)+i\theta_h h+i\theta_w w
                         +iP_u u+iP_m v_m\big].
$$
Here $\theta_h$ multiplies the integer $h$ directly, and the periods in this equation are constant modes. The other angles are independent bookkeeping sources. For the choice $j=1,n=3,w=-8$ the two angles $u,v_m$ project onto the compensating integer pair $(63,5)$. Indeed averaging over their fundamental domain gives
$$
 \int\frac{du\,dv_m}{(2\pi)^2}
       e^{-i(63u+5v_m)} e^{i(pu+qv_m)}
   =\delta_{p,63}\delta_{q,5} .
$$
We checked the four neighboring integer pairs and the selected one by multiplying the separate determinant and period phases, then sampling both angles at 257 equally spaced points. This finite sum distinguishes the tested characters without aliasing. At fixed other sources, the surviving contribution acquires $e^{i\theta_c/3}$ under variation of the colour angle from zero. The opposite temporal and spatial orientation conventions must be conjugated consistently.

The contribution can also be distinguished by its dependence on the temporal class. A $2\pi$ shift in $\theta_c$ gives $e^{-2\pi i h/3}=\omega^j$ since $h=8j$. Equivalently a simultaneous shift $\theta_h\mapsto\theta_h+2\pi/3$ restores the original phase. For a generating sum $\sum_{t=0}^2\omega^{-rt}\mathcal T_t/3$ over the three temporal classes the first operation alone sends $r$ to $r-1$. This is a response of **combined** backgrounds. A colour triplet of the light theory also carries central charge. It cannot be used to measure a separate topological colour line by ignoring that charge. With dynamical fundamentals we have not constructed superselection sectors of an exact pure-colour one-form symmetry.

For the literal transition no lower bound on an absolute tunnelling rate follows. There is, however, a nonzero term in the effective probe expansion with explicit assumptions. At fixed compatible gauge fields, choose the nonvanishing ordinary mass matrices above, take sufficiently small nonzero sheet couplings and keep the compact harmonic sector with no further pinning. Pull off the known phase, regulate the nonzero-mode determinants and specify finite, nonzero unit-source normalizations. In the zero period-winding component the remaining positive Gaussian integral over the two angular fluctuations with neutralized external charges is nonzero at any fixed ultraviolet regulator. The next calculation displays this integral explicitly. This exhibits a contribution to the twisted kernel. Interference with other backgrounds, the action of the source cores, the availability of the sources in a microscopic completion and the limit of arbitrarily long time are separate problems.

### Moving a pair of the compensating surfaces

Consider the term just identified, with 98 electric and five reverse magnetic insertions. Hold the background and 101 of the inserts fixed. Move one electric insertion from $x$ to $x'$ and one reverse magnetic insertion from $y$ to $y'$, all distinct external points. Use a constant root modulus and the harmonic phase action obtained by eliminating the vortex connection at two-derivative order as in [ConnesKK 110](https://github.com/arivero/conneskk/blob/c8a68be/results/110_quark_sources_and_the_magnetic_period.md#the-kinetic-cost-of-magnetic-compensation). We keep its three positive kinetic coefficients independent and assume no extra phase potential. For a varying root phase $\alpha$ the three squares, with a common factor $1/2$ suppressed, are
$$
 A_H(d\alpha-y_v)^2+
 e_0(d\theta_e-y_v)^2+
 b_0(d\theta_m-7y_v)^2 .
$$
Here $y_v$ is twice the abelian vortex connection and $e_0=f_e^2,b_0=f_m^2$. The kinetic term of a propagating massive vector, higher derivatives, a phase-dependent determinant and position-dependent kinetic terms are outside the stipulated harmonic model. The coordinate charges of the two movable probes are $q_e=(1,-1,0)$ and $q_{\bar m}=(-7,0,1)$, orthogonal to $(1,1,7)$. In the invariant basis $(u,v_m)$ the inverse metric after eliminating $y_v$ is
$$
 G^{-1}=
 \begin{pmatrix}1/A_H&0\\0&1/b_0\end{pmatrix}
 +\frac1{e_0}\begin{pmatrix}1&7\\7&49\end{pmatrix}.
$$
Indeed the covariance of any two invariant linear combinations is the contraction of their three charges with $\mathrm{diag}(1/A_H,1/e_0,1/b_0)$. Integrating the gauge direction leaves this contraction unchanged. The two movable charges in the invariant basis are $(1,0)$ and $(-7,1)$. Their pairing is **$-7/A_H$**, independent of both tensor norms.

Let $C(x,y)$ be the resulting tagged contribution with the stated positions. Integrating a Gaussian with a neutral source $J$ gives an exponential of $-\langle J,G^{-1}\mathcal G J\rangle/2$ with $\mathcal G=(-\Delta)^{-1}$ on mean-zero functions, together with the common backgrounds and determinants. Use the same regularization for the four correlators. Self-energies, terms depending on just one moving point and all interactions with fixed sources cancel. At fixed noncoincident points the remaining Green-function difference has a finite continuum value. In the sector with no phase windings,
$$
 \log\frac{C(x,y) C(x',y')}{C(x,y') C(x',y)}
 =\frac{7}{A_H}\left[
 \mathcal G(x,y)+\mathcal G(x',y')-\mathcal G(x,y')-\mathcal G(x',y)
 \right].
$$
The kernel in four dimensions has units of inverse length squared, cancelling those of $1/A_H$. A further sum over harmonic windings, interactions of the probes or a generated potential for the physical phases can modify this formula. Reversing the magnetic orientation while adding two fixed reverse magnetic insertions keeps the net charges and reverses the sign of the logarithm.

This was an instructive failed prediction. The [first registration](https://github.com/arivero/qcdstring/commit/f0f8d33) interchanged the root and electric norms and predicted $7/e_0$ in the numerator of the comparison. The first regulated calculation gave 0.3375 against 0.16875. We corrected the inverse pairing and [registered its dependence on the other coefficients](https://github.com/arivero/qcdstring/commit/caeda0e) before extending the comparison. The [program](../numerics/locked_response.py) fixes $\theta_m=0$ on nonconstant modes and inverts the six-variable Hessian of $\alpha,\theta_e$ and four gauge links at each momentum. The scalar Green difference is calculated separately in position space. Fixed marks and a distributed background enter all four integrals. The background contains a common test fluctuation. Its mean is subtracted together with the insertions, representing the required neutral background. The nonconstant integration is a check of the harmonic reduction, independent of microscopic core dynamics.

In unit lattice spacing take $x=(0,0,0,0)$, $x'=(2,0,1,1)$, $y=(1,0,0,0)$ and $y'=(2,0,1,2)$. Selected log ratios on the eight-site-per-direction lattice are

| $A_H$ | $e_0$ | $b_0$ | Direct | First forecast |
|---:|---:|---:|---:|---:|
| 1 | 2 | 3 | 0.343774 | 0.171887 |
| 10 | 2 | 3 | 0.034377 | 0.171887 |
| 1 | 2 | 30 | 0.343774 | 0.171887 |
| 1 | 5 | 3 | 0.343774 | 0.068755 |

The corrected prediction agrees within $10^{-8}$ for both orientations at sizes 4, 6 and 8. This observable separates the kinetic coefficient of the field common to both sources from their individual tensor normalizations. [Full output](../numerics/locked_response.txt)

## Which transition minimizes a specified cost?

On the square fix $l|_{T^3}=2a$ and the same combined temporal centre as above. Allow $h=8j$, $j=1\bmod3$, and arbitrary $n$. Keep the aligned split connection on $W=L\oplus L^{-1}$ and require no net ordinary fermionic insertion. Add a positive cost per unit disjoint external surface and ignore all other terms in this comparison. In units of $8\pi^2$ denote the colour coefficient by $A=1/g_3^2$, put $B=4(1/g_2^2+1/(36g_1^2))$ and write $e,m$ for the two unit surface costs in the same units. At fixed $j$ extra transverse temporal determinant integers do not change the required wrapping charges, and only increase the harmonic bound. We can therefore minimize at zero transverse temporal winding. In particular the aligned weak term is fixed by the harmonic norm of $l$, even when its absolute topological bound would be smaller. The lower functional is
$$
 \mathcal C(j,n)=A|n-h/3|+B(1+j^2)+e|16h-10n|+m|n-h|.
$$

**Five candidates suffice for all positive weights.** At $j=1$ the integer corners of this convex function of $n$ are among $2,3,8,12,13$. The point 2 and all points below it are dominated by 3. Above 13 all terms increase or stay fixed. Between successive remaining corners an integer minimizer can be taken at an end. For $|j|\ge2$ compare the individual nonnegative costs. Write $a_c=|n-h/3|$, $x=|n-h|$ and $y=|16h-10n|$.

- If $a_c<16/3$, then $x\ge2|h|/3-a_c>5$ and $y\ge38|h|/3-10a_c>98$. Also $a_c\ge1/3$. The choice $(1,3)$ is cheaper.
- If $a_c\ge16/3$ and $y\ge48$, the choice $(1,8)$ is cheaper.
- If $0<y<48$, integrality implies $y\ge2$. Then $x>(6|h|-48)/10\ge4.8$, so $x\ge5$, and $a_c>19|h|/15-4.8>31/3$. The choice $(1,13)$ is cheaper.
- If $y=0$, $5\mid h$ and the smallest allowed $|j|$ is five at $j=-5$. Take $n=-64$. Larger multiples increase all the nonzero lower bounds.

All the controlling gauge minima are available. For $j=1,n=8,12,13$ use the same square complex structure and the stable-sheaf argument above with vector $(3,l,4-n)$ of square $6n-16$. The coprime slope and dimension deficit of the non-locally-free loci are unchanged. For $j=-5,n=-64$ use the explicit split lines with exponents $(6,2),(-4,-8),(0,-4)$ on $a,b$. Their differences between the temporal and spatial exponents are all $-4$, so the traceless field is self-dual. The integral of the second Chern character is $44$, giving $n=-64$. In this case the weak field is the prescribed split connection, not the anti-self-dual solution of the closed problem. Thus for the comparison with the *specified* external costs we can minimize exactly, even though the full physical instanton measure is unknown.

| $j,n$ | $\lvert Q_c\rvert$ | $1+j^2$ | Electric units | Magnetic units |
|---|---:|---:|---:|---:|
| 1, 3 | $1/3$ | 2 | 98 | 5 |
| 1, 8 | $16/3$ | 2 | 48 | 0 |
| 1, 12 | $28/3$ | 2 | 8 | 4 |
| 1, 13 | $31/3$ | 2 | 2 | 5 |
| −5, −64 | $152/3$ | 26 | 0 | 24 |

At fixed $j=1$ the three successive slopes between the four remaining positive corners are $A-10e-m$, $A+m-10e$ and $A+m-6e$. In particular the literal third wins strictly among those four if $A>10e+m$. Under this inequality it also beats the last row, by direct subtraction. A cheap electric insertion by itself need not favour the lowest colour action. With $A=B=1,m=2,e=0.1$ our [original forecast](https://github.com/arivero/qcdstring/commit/c9c8130) incorrectly chose the first row. The second row costs $12+2/15$ and wins. The [revised test](https://github.com/arivero/qcdstring/commit/f66d39b) at $m=1/2$ and $e=0.01,0.1,0.2,1,100$ selected all five rows successively. Independent enumeration over $|j|\le50$, $|n|\le800$, and transverse determinant parameters in steps of three through magnitude nine agrees with the five-candidate formula at 512 further positive choices. [Program](../numerics/locked_competition.py) · [Output](../numerics/locked_competition.txt)

This comparison allows integer colour charge to vary in a fixed fractional class. It does not sum those different Fourier sectors in the experiment with the fixed $(63,5)$ insertion. The latter selects $j=1,n=3$ in the absence of further insertions. Tensions, long-distance interactions and microscopic availability of the required probes must be supplied to turn the cost comparison into a dynamical hierarchy.

## What follows for electric flux

The closure test in [issue 10](https://github.com/arivero/qcdstring/issues/10) is reached for the specified external spin probes and the reduced chiral and tensor action. A closed source-free history of literal charge $1/3$ fails the two class constraints. Adding disjoint compensating surfaces permits it, and matching a weak connection to the determinant bundle removes the need to insert ordinary fermions. A second escape is to concatenate a relative history and its time reverse at the same spatial determinant. The temporal winding, the integrated characteristic numbers and the two tensor charges of that pair cancel. It gives no net colour-angle phase. This distinction between an insertion and a neutral history is important for interpreting flux tunnelling.

The [independent-jump test](twisted-flux-response.md) instead assumes a pure centre symmetry, specified rates and no spectator dependence of the splitting. Here integer components of the same fractional centre transition can carry different tensor charges and different ordinary selection rules. The angle shift and a character projection survive the combined gluing, but no rate distribution has been derived. A meaningful comparison would first decouple the screening matter while retaining a specified charge lattice or explicitly measure the combined colour and central flux response. Even that would leave the twist and rank of the four-colour test to match.

The constant-curvature construction, projective lifts, index theory and anomaly descent have earlier sources cited in the derivation. The candidate contributions are the simultaneous action and matter constraints, the magnetic spin defect with its normal anomaly, the selected two-period character, and the separated-source and five-candidate tests. Priority is open. The next physical problem is to derive a defect spectrum and its tension from the microscopic compactification, including any charges missing in the projected theory, and to evaluate the normalized transition with the tensor action and nonconstant determinants. These results establish neither a new gravitational solution nor an irreversible confinement mechanism. The calculations are contemporary work by GPT-6.3 Astra agents. No human review.

### Reproduction

From the repository root with Python 3, NumPy, SciPy, SymPy, Pandoc and XeLaTeX, run the following. All kinetic comparisons are in the units stated in their sections. The two fractional transfer constructions use the same positions and periods only within each comparison.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 numerics/locked_transition.py > numerics/locked_transition.txt
python3 numerics/locked_closed.py > numerics/locked_closed.txt
python3 numerics/locked_sheet.py > numerics/locked_sheet.txt
python3 numerics/locked_competition.py > numerics/locked_competition.txt
python3 numerics/locked_response.py > numerics/locked_response.txt
python3 outputs/build_article.py ideas/locked-fractional-transition.md
~~~

[First registered test](https://github.com/arivero/qcdstring/commit/4778fd4) · [Compensating weak field](https://github.com/arivero/qcdstring/commit/063652b) · [Fourier selection](https://github.com/arivero/qcdstring/commit/6303bd0) · [Magnetic sheet and elongated field](https://github.com/arivero/qcdstring/commit/0cea980)
