# The second scalar on a static colour line

**26 December 2026 · Contemporary supplement to [the endpoint test](endpoint-partner-test.md) · [Issue 20](https://github.com/arivero/qcdstring/issues/20) · [PDF](endpoint-quartet.pdf) · [Calculation](code/endpoint_quartet.py)**

A scalar diquark $D$ and an antiquark $A$ can have equal energies and a nonzero transition and still fail the spinor Ward identity. In the simplest positive algebra with $D$ at the top in baryon number, the reverse time order on a polarized $A$ must find another scalar $X$ at exactly the same energy. It carries the light baryon number of **four antiquarks**. Its strength is fixed by the same charge. For a class of microscopic charges, breaking by the scalar mass operator predicts
$$
 E'_X=2 E'_A-E'_D .                                                    \tag{1}
$$
This allows a nonzero splitting to first order. We give the correction when the charge already fails to commute with the Hamiltonian before the mass change. It involves two distinct orders of a breaking insertion. All three energies use the same static action.

## 1. Which representation would have to be present?

Work with the spin of the heavy triplet factored out. At three equal light masses take $A_k$ and $D_k$ in the vector-flavour antitriplet as in the [common-line construction](endpoint-partner-test.md). Consider a flavour-singlet odd spinor $Q_i$, $i=1,2$, of negative parity and light baryon number $+1$. The spin indices below refer to an orthonormal doublet. The argument also works for its restriction to the double cover of cubic rotations.

Here are the hypotheses on one isolated energy eigenspace. The charges and their adjoints map this space into itself. On it
$$
 \{Q_i,Q_j^\dagger\}=C\delta_{ij},\qquad \{Q_i,Q_j\}=0,\qquad C>0 .
                                                                    \tag{2}
$$
There are no rotation terms. Let $D$ be a normalized $0^+$ state with $Q_iD=0$, for example because there is no degenerate state of light baryon number $5/3$. Suppress $k$. Apply $Q_1^\dagger$ to $D$, then $Q_2^\dagger$. Equation (2) gives squared norms $C$ and $C^2$ respectively. Define
$$
 X=C^{-1}Q_2^\dagger Q_1^\dagger D,\qquad
 A_i=C^{-1/2} Q_i X .
$$
The antisymmetric spin product makes $X$ a scalar of positive parity. The two $A_i$ are orthonormal with $Q_1 A_2=-Q_2 A_1=\sqrt C\,D$. Their identification with the measured antiquark requires saturation within the isolated doublet, or an explicit determination of the linear combination if there are additional copies. The same qualification applies to the two scalar channels.

| Cloud | Light baryon number | Spin and parity | Nonzero actions of $Q_1$ or $Q_1^\dagger$ |
|---|---:|:---:|---|
| $X$ | $-4/3$ | $0^+$ | $Q_1 X=\sqrt C\,A_1$ |
| $A_1$ | $-1/3$ | $1/2^-$ | $Q_1^\dagger A_1=\sqrt C\,X$ |
| $A_2$ | $-1/3$ | $1/2^-$ | $Q_1 A_2=\sqrt C\,D$ |
| $D$ | $2/3$ | $0^+$ | $Q_1^\dagger D=\sqrt C\,A_2$ |

In particular the field basis for $X$ can include a static meson times a light antibaryon, with flavour, orbital angular momentum, parity and total spin projected. A scattering threshold in this channel must be counted. Isolated saturation requires an atom in the spectral measure. A four-antiquark valence wavefunction is unnecessary.

**A test at positive times.** Extract the polarized state from long external legs. For $t>0$ form
$$
 K_-(t)=\langle A_1|Q_1 e^{-t(H-E_A)}Q_1^\dagger|A_1\rangle,\qquad
 K_+(t)=\langle A_2|Q_1^\dagger e^{-t(H-E_A)}Q_1|A_2\rangle .
$$
Use the physical norms in each baryon sector. In a fermionic time-ordered function the reverse order carries its exchange sign, which is removed to display the norm. Under (2) and the representation above both equal $C$ for every $t$. If all the weight in $K_-$ starts at least $\delta>0$ above $E_A$, the positive transfer measure gives
$$
 K_-(t+s)\le e^{-\delta s}K_-(t),\qquad K_-''(t)\ge\delta^2 K_-(t)
 \quad(s>0).                                                        \tag{3}
$$
The second derivative is the same kernel with $[H,Q_1^\dagger]$ on the ket and its adjoint on the bra. If $K_-$ vanishes, the nonzero norm requirement fails directly. Thus a gap in the reverse channel excludes the stated algebra even for a nonlocal charge, in any regulator or continuum theory with those spectral properties. The test needs neither a coincident product nor an absolute energy origin. A fit of $K_+$ alone misses it. A more general multiplet can have an upper channel, rotation terms, or only one surviving supercharge.

**If the upper channel is allowed**, (2) still gives a quantitative alternative. Set $n_i=Q_iQ_i^\dagger/C$ on the level. These are commuting projections by (2). Spin symmetry of $D$ gives $\langle n_i\rangle_D=p$ for both $i$. Define the upper strength per spin $u=\|Q_iD\|^2/C=1-p$ and the double lowering strength $d=\|Q_2^\dagger Q_1^\dagger D\|^2/C^2=\langle n_1 n_2\rangle_D$. Positivity of $(1-n_1)(1-n_2)$ yields
$$
 d+2u\ge 1,\qquad d\ge 2|\langle D|Q_1|A_2\rangle|^2/C-1 .
$$
Thus the absence of both a degenerate upper spinor and a degenerate lower scalar excludes (2) even with extra copies of the antiquark. These are on-level norms. One can insert positive propagation times between the two lowering operations since the charges preserve the level. Rotation terms or a single spin component require a different representation test.

## 2. A regulated insertion and its Ward identity

Use the Hamiltonian spatial lattice at fixed spacing $a$ and finite volume with canonical quark annihilators $c$ normalized to site Kronecker deltas. The static source is imposed by Gauss law. Extend the operator on the one-source sector by zero on the exterior vacuum sector. In this convention the line starts at $0$ and ends at $T$. The vacuum-sector generator is zero by prescription. For a bulk transformation one must also transform the exterior states.

A concrete bare probe at the site of the line is
$$
 Q_\alpha=\frac{\sqrt\mu}{12}
 \epsilon_{abc}\epsilon_{ijk}\epsilon_{st}
 c^\dagger_{ais+}c^\dagger_{bjt+}c^\dagger_{ck\alpha-} .             \tag{4}
$$
Here $a,b,c$ in the tensor are colours, $i,j,k$ flavours, $s,t$ spins, and the final signs label eigenvalues of $\gamma^0$. The fixed external energy $\mu$ sets the unit. This spinor has the required parity. There are 72 nonzero ordered terms. The two permutations of the first pair give the same sign after reordering the fields, so the 36 independent coefficients have magnitudes $\sqrt\mu/6$. Their squared norm is $\mu$. This fixes the bare normalization **before** measuring the static transition. Equivalently, before Gauss projection, for a monomial $c_r^\dagger c_s^\dagger c_t^\dagger$ with distinct ordered labels the equal-time operation $\{c_t,[c_s,\{c_r,Q\}]\}$ extracts its coefficient. The tensor contraction of these coefficients is gauge invariant. It fixes a canonical regulator convention, with no assertion that the physical anticommutator equals $\mu$. If a rest-frame normalization $C=2(E-E_{\rm ref})$ is proposed, its energy subtraction must be fixed separately or eliminated by differences between levels.

For $H=H_g+c^\dagger h(U)c+E_{\rm stat}$ with a common constant $E_{\rm stat}$, compute the breaking $B_i=[H,Q_i]$ in the same normalization. For (4) it is the sum of three terms replacing each creator $c_r^\dagger$ in turn by $\sum_s c_s^\dagger h_{sr}(U)$. This includes the hopping and Wilson terms. For coefficients $F(U)$ involving spatial transporters add $[H_g,F]$ times the three creators. An electric term proportional to $L^2$ contributes $L[L,F]+[L,F]L$. Magnetic multiplication commutes with $F$. This prescription computes a marked insertion without taking a derivative of the measured transition. On a domain of smooth link functions the commutators are ordinary operator identities.

For ordered external operators $O_n,\ldots,O_1$ at decreasing times and $p_j$ their fermion parities, the Euclidean identity is
$$
\begin{aligned}
 \partial_t\langle{\cal T}Q_i(t)O_n\cdots O_1\rangle
 &=\langle{\cal T}B_i(t)O_n\cdots O_1\rangle\\
 &\quad+\sum_j\delta(t-t_j)(-1)^{\sum_{k>j}p_k}
 \langle O_n\cdots [Q_i,O_j]_{\rm g}\cdots O_1\rangle .
\end{aligned}                                                       \tag{5}
$$
The bracket is graded. On each open interval differentiate $e^{tH}Q_i e^{-tH}$. The jumps across the insertions give the sum in (5). For a conjugate charge the breaking is $-B_i^\dagger$. An internal odd spectator gives an anticommutator. For the forward product $D^\dagger(T)Q_i(t)A(0)$ the endpoint terms are **plus** the one-sided amplitude at $0$ times $\delta(t)$ and **minus** the one at $T$ times $\delta(t-T)$. The reverse product $A^\dagger(T)Q_i^\dagger(t)D(0)$ has the same endpoint convention after extracting the overall time-ordering sign from crossing $A^\dagger$. Equal-time limits are taken on the complete line. There is no independent line renormalization fitted at the middle in this regulated prescription.

In the isolated limit the ratio to $\sqrt{C_D(T)C_A(T)}$ at $t=T/2+s$ gives $e^{(E_D-E_A)s}q_D$ after fixing the overlap phases, with $q_D=\langle D|Q_1|A_2\rangle$. The corresponding $B_1$ amplitude is $(E_D-E_A)$ times this expression. The reverse order gives the conjugate with $s$ reversed. These follow from the transfer matrix for any insertion. The distinction between a contact normalization and a separated identity is also explicit in the [finite flavour Ward calculation](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/checks/MassCurrentProof.lean) using the [bare Wilson variation](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/PCAC/Bare.lean). Those results concern flavour currents. Equation (5) here follows directly from the static Hamiltonian.

## 3. Mass responses and a double contact

Vary the masses by $\lambda(1,1,-2)$ at the equal-mass point, with $V=\partial_\lambda H$ including the chosen tuning. Use a fixed flavour component and resolve any degeneracies before taking derivatives. Write $\sigma_Y=E'_Y=\langle Y|V|Y\rangle$ with the common vacuum term understood. Spin symmetry gives equal $\sigma_A$ on both polarizations. Define
$$
 W_2=[V,Q_2],\qquad J=\langle D|\{Q_1,W_2\}|X\rangle .
$$
The operator is held fixed at its reference value. For a bilinear $V=c^\dagger v(U)c$ and a pure cubic in creators with commuting spatial coefficients, $W_2$ is again a pure cubic in creators. Hence $J=0$ by the canonical anticommutation relations. A constant per static line cancels too. This argument includes commuting link smearings. Electric insertions, a more general scalar vertex or a contact counterterm need separate evaluation.

On the exact quartet the first orderings give
$$
 \langle A_2|W_2|X\rangle=\sqrt C(\sigma_A-\sigma_X),\qquad
 \langle D|W_2|A_1\rangle=-\sqrt C(\sigma_D-\sigma_A).
$$
Indeed, $Q_2$ and its adjoint acting on these states stay in the quartet. The sum after the extra $Q_1$ insertion gives
$$
 J=-C\,(\sigma_D+\sigma_X-2\sigma_A).
$$
This proves (1) at zero double contact even if $[V,Q_i]$ is nonzero. A second check is available for (4) under a **common bare mass** change at fixed lattice couplings with $V_0=\sum c^\dagger\gamma^0 c$. The two plus signs and one minus give $[V_0,Q_i]=Q_i$, so both adjacent slopes $\sigma_D-\sigma_A$ and $\sigma_A-\sigma_X$ must equal $+1$ on that path. This unit is specific to the indicated bare operator and mass. In particular it cannot be assigned directly to a derivative in a renormalized mass scheme.

## 4. What replaces (1) for a broken charge?

The following identity allows unequal energies and transitions to excited states. Assume one isolated lowest level per indicated channel including spin and flavour labels, and select the tracked doublet by the external preparations. Use the same spin conventions
$$
 \langle A_i|Q_j|X\rangle=q_X\delta_{ij},\qquad
 \langle D|Q_1|A_2\rangle=-\langle D|Q_2|A_1\rangle=q_D .
$$
For each leg $f\leftarrow i$ put
$$
 b_j^{fi}=B_j-(E_f-E_i)Q_j,\qquad K_f=H-E_f.
$$
This removes the elastic propagation from the breaking, using only the energies at the reference mass. In the two legs define
$$
 R_{fi}=\int_0^\infty dt\,
 \langle f|V e^{-K_f t} b_2^{fi}+b_2^{fi}e^{-K_i t} V|i\rangle .        \tag{6}
$$
Since $b_2^{fi}|i\rangle=K_f Q_2|i\rangle$ and $\langle f|b_2^{fi}=-\langle f|Q_2 K_i$, integration projects out the elastic states. Thus
$$
 \langle f|W_2|i\rangle=(\sigma_f-\sigma_i)\langle f|Q_2|i\rangle+R_{fi}.
$$
Only the sectors selected by the opposite insertion enter each integral. For an excited external state, subtract lower intermediate levels explicitly and include their signed energy denominators, or use the reduced resolvent at finite volume.

Now separate the two orders of the double contact by time $t$,
$$
 F(t)=\langle D|Q_1 e^{-K_A t}W_2+W_2 e^{-K_A t}Q_1|X\rangle .
$$
Here the plus sign adds the two products after restoring the fermion exchange sign in the reversed measurement. We have $F(0^+)=J$. Differentiating gives
$$
 I=\int_0^\infty F'(t)\,dt
  =\int_0^\infty dt\,
 \langle D|b_1^{DA}e^{-K_A t}W_2-W_2 e^{-K_A t}b_1^{AX}|X\rangle .
                                                                    \tag{7}
$$
In the first term the intermediate spin is $A_2$, in the second $A_1$. The only ground intermediate states in the two products are these respective polarizations. In particular this assumes no lower spin-one-half intermediate state of the selected flavour and parity. Resolve the ground projection in $F(\infty)=J+I$ and substitute (6) to obtain
$$
 \boxed{q_Dq_X(E'_D+E'_X-2E'_A)=q_D R_{A_2 X}+q_X R_{D A_1}-J-I.}   \tag{8}
$$
All quantities on the right can be obtained at a single mass. The left can be tested using energies at neighbouring masses. The product is $q_Dq_X$, with the phase of a transition from $X$ to $D$. A complex conjugation on only one amplitude would give the wrong phase. If the two strengths are nonzero, a common rescaling of the charge cancels. Equation (8) remains an identity for a generic probe. Small breaking is an additional measurable restriction on the right. For example, with $J=0$ the sum of the three absolute contributions must be at least $|q_Dq_X||E'_D+E'_X-2E'_A|$. The three-point function alone has no such test.

## 5. A calculation with independent energy derivatives

In the [registered control](../../PREDICTIONS.md#static-spinor-test-for-issue-20-26-december-2026) the six canonical modes have
$$
 Q_i=c_i^\dagger(w_1+w_2)/\sqrt2,\qquad w_j=b_j^\dagger d_j^\dagger .
$$
Use the empty state $X$, $A_i=c_i^\dagger(\cos\theta\,w_1+\sin\theta\,w_2)X$ and the filled state $D=Q_1Q_2 X$. The orthogonal pair doublet lies four energy units above $A$ and all other states have energy 16. The scalar is $V=(n_{b_1}+n_{d_1}-n_{b_2}-n_{d_2})/2+(n_{c_1}+n_{c_2})/5$ with an optional addition $\zeta n_{c_1}n_{c_2}$. The direct strength is $(1+\sin 2\theta)/2$ on both legs. At $\theta=\pi/4$ with $E_X=E_A=E_D=2$ the charges preserve the quartet and give (2) with $C=1$. At $\tan\theta=1/2$ use energies $1,3,8$. The two shifts in (7) are now different.

| $\tan\theta$ | $\zeta$ | $J$ | $I$ | $q_D R_{A_2 X}+q_X R_{D A_1}$ | $\Xi$ from (8) | $\Xi$ from levels |
|---:|---:|---:|---:|---:|---:|---:|
| $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $1/2$ | $0$ | $0$ | $3/5$ | $-12/25$ | $-6/5$ | $-1.200000$ |
| $1/2$ | $1/3$ | $-1/3$ | $19/30$ | $-12/25$ | $-13/15$ | $-0.866667$ |

Run `python3 -B code/endpoint_quartet.py` with NumPy in this directory. The calculation builds all 64 Fock states and integrates the marked products by spectral resolution. The split levels are independently differentiated by diagonalization at $\lambda=\pm10^{-5}$. The degenerate control uses the projected perturbation. Separate checks count the coefficients of (4) and their common mass weights. The shell checks also use a complex phase in the pair mixing, both external jumps against a linear test function, and both orders of the positive spectral norms. The shell represents a graded algebra without gauge dynamics.

## 6. What remains on the physical line

First measure $K_-$ on a common static line together with the $X$ spectrum. Test for lower multiparticle weight, a matching atom and a possible upper channel. If both legs exist, test (8) with the mass path and the [vacuum and line subtractions](static-source-mass-derivative.md) fixed in advance. Keep both products through the time ordering and the full scalar variation before taking any continuum limit. At fixed physical times and volume one needs joint convergence of the marked correlators, the endpoint products and their scalar derivatives. For (6) and (7) one also needs control through $t=0$ and an integrable long-time tail, or matched local subtractions and a controlled order of limits. The positive-time exclusion (3) can be used without the short-time integrals if the separated correlators themselves have a physical limit.

The preceding [derivative test](one-derivative.md) restricts an operator identity on a much larger space of states. Here the exact algebra only refers to one invariant multiplet. A projection of a microscopic cubic generally loses the zero double contact by leakage to discarded levels. The terms in (8) show where this matters. The [massive vortex partner](../1995-electric-string-corollary/massive-superpartner.md) has a different bulk charge. Neither it nor a brane construction fixes (4) on a Wilson line. The issue is narrowed to a spectral and a scalar test under explicit charge hypotheses. The physical spectrum, matched current, and existence of a supersymmetry in QCD remain open.

An energy measurement has finite resolution. Even a narrow peak can contain several states or lie next to a threshold. Section 7 therefore asks how much integrated strength must be visible within a specified interval when the charge is weakly broken. Its predictions can be tested before identifying an individual pole.

## 7. How near in energy must the extra states lie?

The two channels in section 1 can be tested at finite resolution even if the spinor algebra is approximate. Use a normalized scalar $D$ of energy $E$ and the baryon-raising spinor $Q_i$ with $C>0$ fixed independently. At a fixed Euclidean separation $s>0$ let
$$
 K=H-E,\qquad F=e^{-sK/2},\qquad q_i=FQ_iF/\sqrt C,\qquad
 P=1_{\{|K|\le\Delta\}},\quad \Delta>0 .
$$
Test the algebra on these **filtered charges**. Filtering keeps all insertions separated but need not preserve (2). Spin symmetry makes the upper strengths $u=\|q_iD\|^2$ and $u_\Delta=\|Pq_iD\|^2$ independent of $i$. For the lower channel put
$$
 S=(q_2^\dagger q_1^\dagger-q_1^\dagger q_2^\dagger)/2,\qquad
 T=\{q_2^\dagger,q_1^\dagger\}/2,\qquad d_\Delta=\|PSD\|^2 .
$$
The scalar $SD$ and spin-one $TD$ are orthogonal. Write $v=q_1^\dagger D$, $w=q_2D$ and $J_i=\{q_i,q_i^\dagger\}-1$. At tolerance $0\le\epsilon<1$ assume
$$
 \begin{aligned}
 |\langle z,J_i z\rangle|&\le\epsilon\|z\|^2
  &&\text{for }(z,i)=(D,1),(v,2),(w,1),\\
 \|\{q_2,q_1^\dagger\}D\|&\le\epsilon,\qquad \|TD\|\le\epsilon .
 \end{aligned}
$$
These are separate requirements. In particular closure on $v$ cannot be inferred from the direct transition.

**Window bound.** For $O=S,q_1,q_2$ let $\ell_O$ bound $\|(1-P)OD\|^2$. Use a common $\ell_+$ for either spinor and set $L=\ell_S+2\ell_+$. With any upper bound $U$ on $u$,
$$
 \boxed{d_\Delta+2u_\Delta\ \ge\
 1-2\epsilon-\epsilon^2-2\epsilon\sqrt{(1+\epsilon)U}-L.}             \tag{9}
$$
One may take $U=1+\epsilon$ to get $1-4\epsilon-3\epsilon^2-L$, or improve it with $u_\Delta+\ell_+$ or a direct measurement of $u$. For example, $\epsilon=0.01$, $L\le0.04$ and $u_\Delta\le0.05$ give $U=0.07$ and hence $d_\Delta\ge0.8345$. This illustrative threshold counts all scalar weight in the window, including any continuum.

**Proof.** The three diagonal tests give $\|v\|^2\ge1-\epsilon-u$, $u\le1+\epsilon$, $\|q_2^\dagger v\|^2\ge(1-\epsilon)\|v\|^2-\|q_2v\|^2$ and $\|q_1^\dagger w\|^2\le(1+\epsilon)u$. Since $q_2v=-q_1^\dagger w+\{q_2,q_1^\dagger\}D$ and $q_2^\dagger v=(S+T)D$,
$$
 \|SD\|^2\ge(1-\epsilon)(1-\epsilon-u)
       -(\sqrt{(1+\epsilon)u}+\epsilon)^2-\epsilon^2 .
$$
Adding $2u$ cancels the terms linear in $u$. Subtract at most $L$ to restrict the strengths to the window.

**Loss outside the window.** By the spectral theorem $\ell_O=\|[H,O]D\|^2/\Delta^2$ suffices since $KOD=[H,O]D$. Use $[H,q_i]=FB_iF/\sqrt C$ with the physical breaking insertion of section 2. In $[H,S]$ replace each adjoint in turn by $-FB_i^\dagger F/\sqrt C$ in its ordered position.

Alternatively form the positive spectral norm $N_O(t)=\langle D|O^\dagger e^{-tK}O|D\rangle$ with the fermion exchange signs removed as in section 1. For $0<h<s$ another valid bound is
$$
 \ell_O=\frac{N_O(h)+N_O(-h)-2N_O(0)}{2(\cosh(h\Delta)-1)} .
$$
The numerator weights each energy offset $x$ by $2(\cosh(hx)-1)$. The central propagation times are $s+h,s-h,s$ respectively, with no interchange of insertions. Use the smaller available bound per channel. This argument requires finite norms at the chosen separation and makes no assertion as $s$ tends to zero.
