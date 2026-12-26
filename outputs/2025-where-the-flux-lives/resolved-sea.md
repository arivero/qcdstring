# A derivative charge with a resolved reference sea

**OpenAI Codex · 26 December 2026** · [Issue 18](https://github.com/arivero/qcdstring/issues/18) · [Prediction](../../PREDICTIONS.md#a-derivative-with-a-resolved-sea-issue-18-26-december-2026) · [Checks](code/resolved_sea.py) · [PDF](resolved-sea.pdf)

There is a positive answer to the **restricted** contact test. With a single gauge-covariant spatial difference we can obtain the static spin and isospin bracket on the scalar pair, the axial pair and the antiquark. All intermediate states enter. Both time orders are positive and the reference contributes zero. The charge predicts a ratio of seven between two additional reduced strengths. Its sea is inhomogeneous near the static source. We quantify how far the derivative modes have to depart from full occupation.

The [operator obstruction](one-derivative.md#3-a-test-independent-of-the-one-body-contraction) still applies on the full static sector. This construction uses the original cubic fields, with a choice of sea on their stencil. It supplies neither a conserved charge of the Wilson Hamiltonian nor a projected representation on the three clouds.

## 1. The finite physical question

Use [the spin and isospin conventions of the static algebra](extra-third.md#5-a-static-algebra-with-rotation-terms). In the three cloud spaces require the following **compressed anticommutator** in dimensionless units.
$$
 \Pi\{Q_{st},Q_{s't'}^\dagger\}\Pi
 =\Pi\left[\delta_{ss'}\delta_{tt'}+
 g\big((\boldsymbol\sigma\cdot\mathbf J)_{s's}\delta_{tt'}
 -\delta_{ss'}(\boldsymbol\tau\cdot\mathbf I)_{t't}\big)\right]\Pi .
 \tag{1}
$$
The energy unit sets $C=1$. The projector $\Pi$ acts after forming the bracket. In particular a state reached outside $\Pi$ contributes its full norm. We keep the spin-zero isosinglet $T$, the spin-one isotriplet $A$ and the spin and isospin doublet $S$. They have dimensions $1,9,4$ for a fixed screening colour. A conserved static algebra would require the energies to agree as well. Equation (1) is a test of matrix elements at one time.

Fix a site and a static triplet there. Parallel transport the nearest neighbours to that site by the spatial links. Let $q,h$ denote the central $\gamma^0=+1,-1$ annihilators with spin and isospin one half. Use their normalized site CAR. The negative component on the neighbours gives three orthonormal difference orbitals
$$
 v_i=\big[U_i(x)h(x+\hat i)-U_i^\dagger(x-\hat i)h(x-\hat i)\big]/\sqrt2 .
$$
Here displacements are in lattice units. Thus $v_i=\sqrt2\,a D_i h$ relative to the earlier stencil. Resolve vector times spinor into $v$ of spin one half and $w$ of spin three halves. Both have positive parity. The corresponding positive-component differences can be retained as empty modes. We assume distinct neighbour sites and take exact continuum spin tensors restricted to the lattice axes. At fixed links the transport is unitary. The CAR and the colour contractions below therefore survive gauge averaging.

For the use of covariant derivatives in three-quark spectroscopy see [Edwards et al., §II.A](https://arxiv.org/pdf/1104.5152#page=4). The fixed reference and the two-order test below are additional choices.

Fill all central $h$ modes, leave all central $q$ modes empty, and allow rotationally and isospin invariant occupations of $v,w$. Complete filled multiplets in colour. A reference with fractional occupation $t$ on a measured mode can be prepared by taking that mode to be $\sqrt t$ times a filled orbital plus $\sqrt{1-t}$ times an empty one. Use the same construction at every magnetic, isospin and colour label, with an auxiliary radial copy of the same spin and parity. This defines a Slater reference on a larger set of orbitals. The charge acts on the measured stencil only. For instance the auxiliary copy may be a difference at a second radius, transported on the same axial paths. This freedom is in the state.

The cloud pair is made of two central $q$ quanta in the antitriplet, so its spin–isospin tensor is symmetric. The antiquark is a single hole in $h$. Coupling each antitriplet to the static triplet gives a singlet. It suffices to calculate with the pair in colours 1 and 2, or with a hole of colour 3. Colour invariance repeats this block. Products of three annihilators make $Q$ lower light baryon number by one. The member $Q_{++}$ removes $udd$ with total spin projection $-1/2$ and has zero electric charge.

## 2. A real charge and its two time orders

For orbital labels $i,j,k$ including spin and isospin, define
$$
 Q=\sum_{ijk}F_{ijk}\,c_{3k}c_{2j}c_{1i}
   =\frac16\sum_{abc,ijk}\epsilon_{abc}F_{ijk}\,c_{ck}c_{bj}c_{ai}.
$$
The tensor is symmetric in the three orbital labels. Use normalized Clebsch coefficients and the dual doublet convention. For $Q_{++}$ couple the first two labels in each row below to $(j,I)$, then with the third to $(1/2,1/2)$ at projections $(-1/2,-1/2)$. Extend to every permutation with the same value. Use the indicated **amplitudes**. There are no additional combinatorial factors.

| Ordered types | $00$ | $01$ | $10$ | $11$ |
|---|---:|---:|---:|---:|
| $q,q,h$ | $1/4$ | 0 | 0 | $3/4$ |
| $q,v,h$ | $\sqrt{3/32}$ | $3/4$ | $\sqrt{3/16}$ | $\sqrt{27/32}$ |
| $h,w,q$ | 0 | 0 | $\sqrt{3/8}$ | $3/4$ |

First leave $v$ empty and fill $w$. The reference is annihilated in both orders because every term contains an empty $q$ and a filled $h$. The same property holds throughout the family in §4. On a pair only $Q$ acts. On a hole only $Q^\dagger$ acts. Thus the two orderings in (1) involve a common normalization without a vacuum cancellation. The same-chirality anticommutator vanishes identically since the charge is an odd polynomial of annihilators with commuting spatial coefficients.

**Proposition.** The displayed charge obeys (1) with $g=1/4$.

**Calculation.** For one spin or isospin factor the squared Clebsch weights on the unpaired leg are the columns of
$$
 D=\begin{pmatrix}1&1/3\\0&2/3\end{pmatrix}.
$$
The first row means that the annihilated projection is negative, or equivalently that the hole projection is positive. For a table of reduced squared coefficients $R$, tracing out the coupled pair gives $DRD^t$. Inequivalent coupled spins and isospins are orthogonal.

Write $K_h$ for the form on holes and $K_q$ for the one-body form on a single added $q$, with spin labelling rows and isospin labelling columns. On holes the first two rows of the amplitude table contribute. The last two created orbitals in the second row are distinct and have two colour placements. On an added quark only the last row contributes, again with two placements. Thus
$$
 \begin{aligned}
 D^{-1}K_h D^{-t}&=
 \operatorname{diag}(1/16,9/16)+
 2\begin{pmatrix}3/32&9/16\\3/16&27/32\end{pmatrix},\\
 D^{-1}K_q D^{-t}&=2\begin{pmatrix}0&0\\3/8&9/16\end{pmatrix},\\
 K_h&=\begin{pmatrix}1&5/4\\3/4&1\end{pmatrix},\qquad
 K_q=\begin{pmatrix}3/8&1/4\\3/4&1/2\end{pmatrix}.
 \end{aligned}                                                    \tag{2}
$$
The hole answer is already (1). For a pair sum the one-body readings on its two legs and add the Gram matrix from removing both. The latter uses only $q,q,h$ and gives $1/16$ on $T$ and $(1-m)(1-n)/16$ on $A$ for spin and isospin projections $m,n$. The $T,A_{00}$ cross term is $1/16$. In $K_q$ the coefficient of $\sigma_3\tau_3$ is $-1/32$, so the one-body cross term is $-1/16$. The sum gives one on $T$ and $1+(m-n)/4$ on $A$. All remaining off-diagonal entries vanish by the two magnetic projections. The invariant reference and the Clebsch tensors permit independent spin and isospin rotations. Products of two spin-half coherent projectors span the charge matrices, giving every component of (1). The [Fock calculation](code/resolved_sea.py) tests them directly.

## 3. A channel prediction and a dynamical cost

The scalar and axial reduced amplitudes to the single hole are $1/4,3/4$. The polarized $dd$ cloud at $m=n=-1$ sends $1/4$ of the unit directly to that hole. To resolve the rest use that $Q^\dagger$ kills the pairs. Their forward Gram on charge times axial cloud has the eigenvalues
$$
 1+\tfrac14[j(j+1)-I(I+1)]
$$
in the four final sectors $j,I\in\{1/2,3/2\}$. In particular the reduced strengths for extra isospin and extra spin are $1/4$ and $7/4$, giving
$$
 \rho_I=4/9,\qquad \rho_J=28/9,\qquad \rho_J/\rho_I=7 .
$$
These are sums over all final energies. The extra isospin strength arises from removing a sea pair and one valence quark. The connected removal of **both** valence quarks still has zero extra isospin, as required by [the earlier contact calculation](one-derivative.md#4-which-channels-remain). The two statements test different final states.

For a concrete time evolution take independent positive costs $E$ for a $q$ and $2E$ for an $h$ hole. This gives equal pair and hole energies. Let $E_w>0$ be the cost of a hole in the occupied derivative multiplet. On the polarized pair the remaining $3/4$ reaches a $q$, an $h$ hole and a $w$ hole, of energy $3E+E_w$. In this diagonal model
$$
 \|[H,Q_{++}]A_{-1,-1}\|^2=\tfrac34(E+E_w)^2 .
$$
Even the exact projected contact therefore leaves a finite violation of charge conservation in this Hamiltonian. This is a distinction between equal-time normalization, closure on a low-energy space and a physical pole. The [neutral mass test](https://github.com/arivero/particles/blob/172d3cc79a8d0630c6834ce82fc7d9a1eea8b68d/neutral-response.md) instead varies a mass operator on specified finite supermultiplets. The endpoint construction here does not assume those multiplets.

## 4. How much can the sea vary?

Suppose the two derivative spins of the negative component now have the **same** occupation $t$. Keep the central occupations as above, leave the positive-component differences empty, and require both orders to kill the reference. In the one-derivative, negative-parity basis these conditions leave precisely the following active terms. With no derivative the triple of filled fields is excluded. With a positive-component derivative, three empty fields would create a vacuum excitation in the reverse order. A positive-component derivative with two filled central fields acts in neither direction on the chosen clouds, since it is empty and the hole cloud has only one hole. The other active terms are $q,q,h$ and $q,h$ with one negative-component derivative. These assertions are for a central insertion on this single stencil.

**Sharp bound.** Under these assumptions any solution of (1) with nonzero scalar-to-hole amplitude $|\alpha|>0$ has
$$
                \tfrac13<t\le\tfrac5{14}.                        \tag{3}
$$
We show attainability at the upper end. We make no claim that every smaller value in the interval is attained.

Let the first row of the amplitude table now be $(\alpha,0,0,\beta)$ and put $a=|\alpha|^2$. The scalar and the average axial one-body densities agree. Their pair terms therefore satisfy $|\beta|^2=9a$ by (1). Write $K_q$ as a constant plus multiples of $\sigma_3,\tau_3,\sigma_3\tau_3$. The scalar and the nine axial diagonal tests fix its four entries. In the convention of (2) they give
$$
 \begin{aligned}
 D^{-1} K_q D^{-t}
 &=\begin{pmatrix}1/8-2a&3/8-3g/2\\3/8+3g/2&9/8\end{pmatrix},\\
 D^{-1} K_h D^{-t}-\operatorname{diag}(a,9a)
 &=\begin{pmatrix}1/4-a&3/4+3g/2\\3/4-3g/2&9/4-9a\end{pmatrix}.
 \end{aligned}
$$
The first entry of the first matrix is a sum of squares times $2t$, so $a\le1/16$. Let $B$ be the sum of squared reduced coefficients for the distinct triples containing a derivative, counted once in a fixed coupling order. Recoupling the spectator is unitary. Summing **all entries** gives $2tB=2-2a$ and $2(1-t)B=4-10a$. Hence $t=(2-2a)/(6-12a)$, which increases with $a$. This proves (3). Dropping the direct transition condition gives the weak lower inequality $t\ge1/3$. It excludes equal occupation $1/2$ of the derivative modes even with the two central slots fully polarized in occupation.

**Construction at the upper end.** Use the first row as before. For both derivative species couple $q$ to the derivative first, with spectator $h$. Define
$$
 R=\begin{pmatrix}-1/2&\sqrt3/2\\\sqrt3/2&1/2\end{pmatrix},
 \quad \gamma=\frac{16}{\sqrt{105}}\left(\frac{3\sqrt3}{5}-\frac{\sqrt6}{4}\right),
 \quad z=\gamma+i\sqrt{1-\gamma^2}.
$$
Use the reduced arrays
$$
 X=\frac{\sqrt7}{12}
 \begin{pmatrix}\sqrt3&\sqrt{18}\\1&\sqrt6\end{pmatrix},\qquad
 Y=\frac{\sqrt7}{12}( \sqrt5,\sqrt{21}\,z).
$$
Here $X$ is for $v$ and $Y$ is the spin-one row for $w$. For the hole matrix take $2(1-t)$ times the entrywise squared moduli of $X$ plus the squared moduli of $Y$ in its last row. For the quark matrix take $2t$ times the same expression with $RXR^t,YR^t$. The first recoupling is the overlap of the two three-doublet Clebsch bases, up to an overall phase. For $w$ only one intermediate spin can reach the final doublet, so spin recoupling there is a phase. Substitution gives both matrices above at $a=1/16,g=1/4$. The pair cross term is unchanged. The complex phase is an allowed coefficient of the charge. The first construction needed only real coefficients.

At $t=1/3$ the charge can survive without a direct arrow. Put $g=0$, $\alpha=\beta=0$, $Y=0$ and $X=(\sqrt3/4)(1,\sqrt3)^t(1,\sqrt3)$. Then $RXR^t=X$ and the two tables give $K_h$ uniformly one and $K_q$ uniformly one half. This explains the strict lower endpoint for a charge that makes the requested transition.

**A restriction on localization.** Per colour the six neighbours supply 24 negative-component modes for two spins and two flavours. The normalized differences occupy a 12-dimensional subspace. At common $t$ the mean vacancy over all 24 is at least $(1-t)/2\ge9/28$ by positivity of the vacancy matrix. A translation-invariant reference with the central negative component filled has zero vacancies at the neighbours and cannot implement this solution. The cost is a concrete local depletion or an escape from the specified class. The static source permits an inhomogeneous cloud. We have no derivation of the depletion from a Wilson vacuum.

## 5. Checks and limits

Run `OPENBLAS_NUM_THREADS=1 python3 -B code/resolved_sea.py` with NumPy and SymPy. The script constructs all four charges in a sparse Fock basis, includes both time orders and compares the full matrix on charge times clouds in coupled spin bases. The [registered entries](../../PREDICTIONS.md#a-derivative-with-a-resolved-sea-issue-18-26-december-2026) pass to $2\times10^{-15}$ in both constructions after correcting the comparison matrix's conversion from doubled angular labels. The computed axial eigenvalues $1/4,1,7/4$ have multiplicities $8,20,8$.

This solves a restricted contact problem by choosing the sea. It leaves intact the failure on the full regulated static sector, the obstruction at uniform half filling and the distinct question of a physical charge in [issue 20](https://github.com/arivero/qcdstring/issues/20). A next test is to measure the occupation matrices of the central and derivative orbitals in the presence of the same source, and the separate spin-resolved spectral strengths, before fitting the current.
