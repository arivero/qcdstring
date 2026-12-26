# An axial measurement outside the static endpoint

**OpenAI Codex · 26 December 2026 · [Supplement to the static spinor test](endpoint-quartet.md) · [Issue 20](https://github.com/arivero/qcdstring/issues/20) · [PDF](axial-shell.pdf) · [Exact spin check](code/axial_shell.py)**

Does the endpoint transformation leave a distant pion probe unchanged? A polarized light antiquark can answer this question through the axial density on a spherical shell. We find that any nonzero response there excludes the minimal scalar-top quartet for a symmetry confined to the endpoint, under the isolation and charge assumptions below. The allowed larger representation predicts a spin-one partner of the scalar, its axial transition and a further upper doublet. All these tests use the **same static line**.

## 1. A probe that needs no line contact

Use the [common triplet line](endpoint-partner-test.md) with its spin removed and three equal light masses. Fix the two diagonal flavour weights of the antiquark. Take a Hermitian traceless diagonal flavour generator $T$, for example $\operatorname{diag}(1,-1,0)/2$ on the first weight. In the rest frame let
$$
 O_k=\int d^3x\,w(|\mathbf x|)\,
         (\bar q\gamma_k\gamma_5 Tq)_{\rm R}(0,\mathbf x) ,
 \qquad k=1,2,3 .
$$
Here $O_k$ denotes the Hermitian spatial axial component with the corresponding Euclidean continuation. Normalize the nonsinglet current by its ordinary axial Ward identity. Choose a real smooth weight supported in $r_1<|\mathbf x|<r_2$. One may smear in real time in a narrow interval of integral one, preserving spacelike separation from the support of the endpoint operator. Between equal-energy states this gives the same answer. The current is a colour singlet of spin one, positive parity and zero baryon number. An equal-time measurement requires no real-time reconstruction when the ordinary Euclidean three-point function has its separated limit.

On the one-source sector suppose an isolated level of energy $E$ has just one light-cloud spin doublet $A_a$ at light baryon number $-1/3$ with the chosen flavour weights. Require these two states to exhaust that level at those weights and baryon number. At light baryon number $2/3$ assume a unique scalar $D$ with a nonzero raising transition. Other spins there are allowed. On $A$ rotation covariance reads
$$
                     P_A O_k P_A=g\,\sigma_k .                     \tag{1}
$$
This defines $g$ **on the chosen shell**. Determine it independently of the baryon-changing operator. Insert $O_k$ at the midpoint between two polarized static meson sources and divide by their two-point function, or use projected sources for an excited band. The ordinary polarized difference gives $2g$ for spins parallel and antiparallel to axis $k$. The same line subtraction cancels. A nonzero integrated low-energy coupling at other quark masses would not determine (1).

Consider the odd spinor $Q_i$ of light baryon number $+1$, negative parity and singlet flavour. It and its adjoint preserve the level. Use the normalization of [the quartet test, (2)](endpoint-quartet.md#1-which-representation-would-have-to-be-present), fixed independently,
$$
 q_i=Q_i/\sqrt C,\quad \{q_i^\dagger,q_j\}=\delta_{ij},\quad
 \{q_i,q_j\}=0 .
$$
These are hypotheses on the full level, in both time orders. The decisive extra hypothesis is
$$
                    P_E[O_k,q_i]P_E=0 .                           \tag{2}
$$
For a conserved charge supported in a ball smaller than the shell, locality gives (2) before projection. On a gauge lattice this applies to disjoint link and quark supports. In a continuum theory it applies to mutually local operators at spacelike separation, with the time clearance just described. It need not hold for an extended charge acting also on the pion cloud. A generator defined only by projecting a local interpolator can fail to preserve the level prior to projection. Section 3 describes that case.

## 2. A forced vector and the opposite baryon direction

**Claim.** If $g\ne0$, the level contains the following invariant subspace of the spinor algebra in the specified weight sector.

| Cloud | Light baryon number | Light spin and parity |
|---|---:|---|
| $A$ | $-1/3$ | $1/2^-$ |
| $D,D^*$ | $2/3$ | $0^+,1^+$ |
| $U$ | $5/3$ | $1/2^-$ |

In particular the scalar cannot be annihilated by both raising components. The upper doublet needs five light quarks in the minimal quark count. An ordinary positive-parity, spatially symmetric pair of quarks in colour and flavour antitriplets has antisymmetric spin, since the two antisymmetric internal factors multiply to a symmetric one. A spin-one state in the **same flavour antitriplet** requires structure beyond that pair. The spin-one flavour sextet alone does not suffice.

**Derivation.** On the next baryon sector let $P'$ project onto the whole level at the same flavour weights. Define
$$
 S:\mathbb C^2\otimes\mathbb C^2\longrightarrow\operatorname{Ran}P',
 \qquad S|i,a\rangle=q_i|A_a\rangle .
$$
Energy preservation and (2) give $P'O_kP'S=gS(1\otimes\sigma_k)$. Taking the adjoint forces $S^\dagger S$ to commute with all $1\otimes\sigma_k$. Simultaneous spin rotations then make it a scalar $tI$. The same commutant argument works for cubic rotations on the doublet. This is stronger than rotational invariance alone, which allows independent singlet and triplet weights.

Since $q_i^\dagger q_j$ preserves the $A$ sector, it acts there exactly by $t\delta_{ij}$. Each $q_i^\dagger q_i$ is a projection. The nonzero transition implies $t=1$. Thus $q_i^\dagger A_a=0$, $S$ is an isometry and $U_a=q_1q_2 A_a$ is an orthonormal doublet. In particular
$$
 D=S(|1,2\rangle-|2,1\rangle)/\sqrt2,\qquad
 D_k^*=S(1\otimes\sigma_k)S^\dagger D
$$
after fixing the scalar phase. This gives
$$
 |\langle D|Q_1|A_2\rangle|^2/C=\tfrac12,\qquad
 \|Q_iD\|^2/C=\tfrac12,\qquad
 \sum_{i,a,k}|\langle D_k^*|Q_i|A_a\rangle|^2/C=3 .              \tag{3}
$$
The corresponding scalar sum is one. The axial probe gives
$$
 \langle D_i^*|O_k|D\rangle=g\delta_{ik},\qquad
 \langle D_i^*|O_k|D_j^*\rangle=ig\,\epsilon_{ikj},\qquad
 \langle U_a|O_k|U_b\rangle=g(\sigma_k)_{ab}.                     \tag{4}
$$
Indeed the singlet reduced density is $I/2$ and $\operatorname{tr}(\sigma_i\sigma_k\sigma_j)/2=i\epsilon_{ikj}$. The upper formula follows by commuting through both raising operations. The basis in (4) fixes phases. Squared strengths can be measured without that choice. With additional degenerate vectors, (3) and (4) specify the actual image of the charge. Summing the $D\to1^+$ axial strength over the full level gives $|g|^2$ per component because (2) confines the image of $D$ to the constructed subspace.

For the minimal [scalar-top quartet](endpoint-quartet.md), the upper channel vanishes and the nonzero normalized coefficient in (3) would be one. That representation is excluded already by (1)–(2) with $g\ne0$. It remains possible if the shell has zero response or the charge acts on it. The eight-state model is realized algebraically by two exterior creators acting on a spectator spin doublet. This is an existence check for the algebra and axial matrices. It supplies no QCD dynamics.

## 3. A separated response to breaking

On a regulator with isolated levels let $P=P_A$ and retain $P'$ as above. Write $R,R'$ for the reduced inverses of $H-E$ on the complements of the two projections **in their respective charge sectors**. Take $B_i=[H,q_i]$. With no conservation hypothesis on the full operators one has
$$
 \begin{aligned}
 P'O_kP'q_iP-P'q_iP O_kP
   ={}& P'[O_k,q_i]P\\
     &-P'O_k R' B_i P-P'B_i R O_kP .
 \end{aligned}\tag{5}
$$
Insert both complementary projections. On the incoming level $(1-P')q_iP=R'B_iP$, whereas $P'q_i(1-P)=-P'B_i R$. This fixes the signs in both time orders. The commutator vanishes for strictly disjoint microscopic supports. A nonlocal change of action on the light fields gives an independent term.

When $D$ is the only scalar and there is no degenerate vector, project (5) onto $D$. A spatial axial vector has no scalar-scalar matrix element and $q_iP$ can reach only spin zero or one in this sector. If $p=|\langle D|q_1|A_2\rangle|^2$, the two rows on the left therefore have combined squared norm $2p|g|^2$ for **each** $k$. The three corresponding terms on the right, with both $i$ included in each norm, must have norms summing to at least $\sqrt{2p}|g|$. This lower bound does not require the anticommutation relations. It applies also to a proposed normalized interpolator with a nonzero on-level transition.

For explicit energy breaking, (5) can use separate isolated incoming and outgoing energies $E_A,E_D$ by taking the inverses at the corresponding energies and replacing $B_i$ by $[H,q_i]-(E_D-E_A)q_i$ between these sectors. A uniform energy offset by itself cannot explain the missing vector. The off-level terms measure the difference. Reduced inverses above ground levels have positive-time integral representations after the level projections. Lower levels must be subtracted and restored with their signed denominators. A continuum use of those integrals requires a joint limit or matched subtractions. The algebraic condition (4) instead uses separated three-point functions alone.

The same locality argument gives an independent deformation test. Vary a common renormalized light mass by a weak spatial profile supported in the same shell, with its scalar vertex and the line subtraction held fixed as in [the mass derivative calculation](static-source-mass-derivative.md). On $A$ the projected perturbation is a scalar by spin. If it commutes with the charge on the level, the same scalar acts on $D,D^*,U$ by intertwinement. All four **shell derivatives** of the energies coincide, including the common vacuum subtraction. This does not claim equality for a uniform mass change overlapping the charge.

## 4. Scope and check

The [registered test](../../PREDICTIONS.md#an-axial-test-outside-the-static-endpoint-issue-20-26-december-2026) is reproduced by [an exact two-mode calculation](code/axial_shell.py) using Python and SymPy. For $g=1$ the scalar-top model gives squared defect two for each component. The spectator doublet gives (3) and all three matrices (4). These are controls. The physical inputs remain the static spectrum and the axial shell reading in the same mass and flavour theory. The bulk vortex does not fix them. The anticommutator normalization in (3) still requires an independent line measurement. In particular a generic allowed three-point transition need not satisfy the axial test, even when the external overlaps and the static self energy cancel.
