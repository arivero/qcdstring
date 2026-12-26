# Can one spatial derivative normalize the endpoint charge?

**26 December 2026 · Supplement to [the polarized sum, section 7](extra-third.md#7-the-strength-summed-over-all-energies) · [Issue 18](https://github.com/arivero/qcdstring/issues/18) · [Checks](code/one_derivative.py) · [PDF](one-derivative.pdf)**

There are twelve one-derivative spinor doublets of either parity before integration by parts. A necessary test of the full static algebra fails for every linear combination, even with arbitrary admixtures of the three lower-dimensional currents. A mixed difference of four measurements cancels the sea and leaves a positive squared removal amplitude. The test uses more preparations than the two lowest clouds. With only those clouds, the contact result below is conclusive for the half-filled local contraction. A general condensate in that restricted test remains open.

## 1. Operator basis

Use two flavours at equal time. Label a Dirac quark by its $\gamma^0$ eigenvalue $p=\pm1$, spin and isospin. Take a fixed static colour triplet, an isosinglet. Consider the definite-parity spinor with isospin one half made of three quark fields. Use the same overall complex normalization for the whole doublet. At a spatial site contract colours with $\epsilon_{abc}$. For the derivative on the third field use
$$
 D_iq(x)=\frac{U_i(x)q(x+a\hat i)-U_i^\dagger(x-a\hat i)q(x-a\hat i)}{2a}.
$$
The fields at the central site and the transported difference transform in the same representation. The regulator retains both links. Spatial link entries commute as multiplication operators even though their colour matrices can have nontrivial ordered products. This distinction will matter below.

Here is an explicit basis prescription. Square brackets denote normalized spin and isospin Clebsch projections. For charge parity $P$ take
$$
 \epsilon_{abc}\Big[\big[[q^a_p q^b_{p'}]_{s,i}
       (D q^c_{-Ppp'})\big]_{j,1/2}\Big]_{1/2,1/2}.
$$
In the inner step leave the spatial index of $D$ free, coupling the third **spin** to $s$. In the outer step couple the index as a vector to $j$. For $p\le p'$ use exactly these labels.

| Pair signs | $(s,i)$ | Allowed $j$ | Number |
|---|---|---|---:|
| $--$ | $(0,0),(1,1)$ | $1/2$ for $s=0$, $1/2,3/2$ for $s=1$ | 3 |
| $-+$ | $(0,0),(0,1),(1,0),(1,1)$ | same rule | 6 |
| $++$ | $(0,0),(1,1)$ | same rule | 3 |

The minus sign in the third parity accounts for the spatial derivative. Colour and fermion interchange give two minus signs. The two undifferentiated labels therefore belong to the symmetric square of the eight spin, flavour and parity labels. With one differentiated slot fixed, ordering the other two labels and projecting them gives all tensors with no further exchange relations. Differentiating a different slot just relabels the indices. The independent character count in the code takes highest-weight differences of the 864 components. The count refers to continuum rotation tensors with the displayed lattice stencil. At finite spacing the exact spatial symmetry is cubic.

In the continuum, summing the three derivative placements embeds the fully symmetric internal cube. Its $\left(j,\frac12\right)$ content of the opposite parity supplies three parents at $j=\frac12$ and one at $j=\frac32$. Coupling their gradients to spin one half leaves four descendants. The embedding is injective by symmetrizing the marked slot back. Eight relative derivatives remain in a translation-invariant integral without a boundary. With a weight $f$ multiplying the current a total gradient gives a $-\partial_i f$ insertion and a surface term. On a lattice the centred difference of a product also leaves displaced products. We keep all twelve operators in the contact calculation. In particular no derivative is passed through a static-line insertion or through a time-ordering symbol. The first-order Dirac equation solves for the time derivative of each Cauchy datum. It imposes no linear relation on its independent spatial first derivatives at a time slice. The three zeroth-order spinors of the chosen parity, including the time component used in [section 4](extra-third.md#4-the-orbital-mesons-with-j--32), are retained with arbitrary mixing coefficients, including inverse powers of the cutoff.

## 2. Both time orders with the same subtraction

Fix one spin projection. At fixed spatial links write a component as $Q_F=\sum_{i<j<k}F_{ijk}c_kc_jc_i$ in canonical quark variables, with antisymmetric extension of $F$. All sites, displacements, smearings and contacts are part of the tensor. Define $L_F(v\wedge w)$ to be the remaining covector $F(v,w,\cdot)$. On a Slater state with occupied orbitals $S$,
$$
 \langle Q_F^\dagger Q_F\rangle=\sum_{i<j<k\in S}|F_{ijk}|^2,\qquad
 \langle Q_F Q_F^\dagger\rangle=\sum_{i<j<k\notin S}|F_{ijk}|^2 .
$$
Here all three indices belong to the indicated set or its complement, in the basis diagonalizing the occupations. In a quasifree sea replace these indicators by products of $n_i$ or $1-n_i$. Their sum weights each triple by
$$
 1-n_i-n_j-n_k+n_i n_j+n_i n_k+n_j n_k .
$$
Subtract the same expression at the reference sea. Normal ordering gives the operator version on arbitrary states. The sextic symbols cancel, the one-body matrix is the negative single-leg contraction, and the two-body matrix is exactly $L_F^\dagger L_F$. A different Wick reference changes the constant and one-body terms. It leaves this last matrix unchanged. In particular a difference acting on a contracted field generates displaced contact terms **inside** this Gram matrix. Treating the derivative as an external momentum after computing the contact would lose those terms.

At the local reference $n=I/2$ the linear response vanishes for every tensor. On the two-quark valence cloud the connected sum is then just the pair norm. For the $udd$ component this vanishes on both polarizations of $uu$. In the notation of [equation (4)](extra-third.md#5-a-static-algebra-with-rotation-terms) these values are $C_A$ and $C_A-2g$. Both must vanish. The $dd$ value is then required to vanish too. For the spin-down pair and the spin-up charge it contains at least $4|\beta|^2/9$ from the direct antiquark transition. This excludes every nonzero required axial transition, whatever the scalar amplitude $\alpha$. This use of half filling requires the contraction across the **whole stencil**, a stronger input than its on-site value.

## 3. A test independent of the one-body contraction

The following argument tests an operator identity on a larger set of valence preparations. It allows arbitrary $\kappa$ in the reference $I/2+\kappa\gamma^0$, and also a fixed nonlocal contraction. The same sea, valence orbitals for both flavours and gauge background distribution must be used throughout. No induced change of the sea around a different preparation is included.

Take two orthogonal packets $f,h$ with supports separated by more than the maximum separation of two legs of the charge. For the displayed stencil that separation is at most one step. Give both the same spin projection. Couple a pair in orbitals $a,b$ to a colour antitriplet and join it to the static line. Use the symmetric orbital product for identical spins and flavours, normalized also at $a=b$. Use a common colour frame transported to the line. The one-body reduced density has one occupation in each packet, or two in the same packet, with the same colour average.

Let $D_{ab}$ be the vacuum-subtracted anticommutator for $udd$ on the $dd$ pair minus that on the $uu$ pair. In the static algebra the energy and spin terms cancel by isospin symmetry, so $D_{ab}=2g$ independently of the packets. On the other hand the one-body contributions are additive in $a,b$. The two-body matrix vanishes on $uu$ by flavour and on $fh$ by support. Consequently
$$
 D_{ff}-2D_{fh}+D_{hh}
 =\|L_F(dd;ff)\|^2+\|L_F(dd;hh)\|^2 .
$$
The norms include the colour average. For the polarized spin-down packet $f$ the first term bounds the direct amplitude from above by Cauchy–Schwarz. If every tested diagonal entry differs by at most $\epsilon$ from the algebra then
$$
 8\epsilon\ \ge\ \|L_F(dd;ff)\|^2
             \ \ge\ \frac49|\beta_f|^2 .
$$
The last inequality uses a normalized one-antiquark orbital and the reduced matrix element convention of the earlier note. At zero error any compact source packet admitting a disjoint partner has zero direct amplitude. At fixed finite stencil and bounded coefficients the large-box conclusion extends by approximating localized orbitals by compact ones in the norm of the removal map. No simultaneous continuum approximation is used.

**A second test on colour singlets.** Even a longer spatial kernel cannot implement the same algebra on the full finite static-source CAR sector if its coefficients are link multiplication operators. Compare the diagonal brackets of the $udd$ and $duu$ isospin components at fixed spin. Their difference is linear in $I_3$. Screen the static triplet with a fixed pair of down quarks. Add neither, either, or both of two colour-singlet $uuu$ baryons, filling all three colours in orthogonal orbitals $x,y$ in a common tree frame. The mixed occupation difference cancels constants and single-particle terms. The $udd$ component cannot remove two up quarks. The $duu$ component gives, up to sign,
$$
 \sum_{a,b}\|L_{duu}(u_{x,a}\wedge u_{y,b})\|^2=0 .
$$
The screening pair is unchanged. The colour average and integration against any fixed gauge wavefunction preserve positivity. Varying the gauge wavefunction gives the assertion almost everywhere. Taking distinct basis orbitals first kills every off-diagonal orbital contraction. Taking $(e_i\pm e_j)/\sqrt2$ and then $(e_i\pm i e_j)/\sqrt2$ as the two orthogonal orbitals kills the difference and sum of the same-orbital contractions. Thus $Q_{duu}=0$, and isospin forces the doublet to vanish. This proof assumes the full regulated singlet sector with baryon additions. It does not impose that hypothesis on an effective multiplet of a few states.

## 4. Which channels remain?

The scalar $[ud]$ and axial $dd$ amplitudes must both be nonzero for the proposed charge. The residual covector after removing two quarks has isospin one half. A spatial derivative can give spin three halves. Thus the connected pair term has zero $(1/2,3/2)$ weight and nonnegative $(3/2,1/2)$ weight separately. For the polarized source their Clebsch weights would each be $2/9$ times the corresponding reduced strength. The spin channel can only increase the pair norm. For the scalar pair the remaining channel has $(1/2,1/2)$. These statements concern the connected pair term. A single time order can have additional multiparticle channels, and a vacuum-subtracted one-body contribution need not be positive. The contrast above eliminates it without imposing positivity on that subtraction.

The [neutral multiplet test](https://github.com/arivero/particles/blob/c79c5e26b00e41627e071712c9592fc4913743ea/neutral-mass.md) shows that a projected charge can retain its arrows by retaining extra states. The [two-current construction](https://github.com/arivero/piongap/blob/257457d4682c50fcca96178eb48569b278f0ad7d/papers/charged-supercurrents/two-currents.md) separates baryon and lepton rows. An exact identity for the pure cubic baryon row on the larger spaces fails here. An algebra required only on the lowest clouds at nonzero condensate, a current containing electric fields with noncommuting coefficients, or operators with additional quark pairs evade at least one hypothesis. A normalized mass-deformation response of the projected operator would test the first alternative. A physical [common pole](https://github.com/arivero/physres2/issues/14) remains a separate requirement.

## Reproduction and limits

Run `python3 code/one_derivative.py` with NumPy. The independent weight count gives 12, 4 and 3 for each parity as registered. A seven-mode calculation checks every entry in the two orders after reconstructing the lower-body operator from occupations zero through two. In a separate finite polynomial test the two packet differences are $21/2,31/2$ at $\kappa=-1/4$, $13,13$ at zero and reversed at $+1/4$. The sum is 26 in all three cases. Adding a cross-packet coefficient of 6 gives $26-36=-10$, illustrating the support restriction. This tests the contact identity on finite modes, with no simulation of QCD. The string and gauge correspondence remains open.
