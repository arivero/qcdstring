# An antiquark and a scalar diquark at the same static colour source

This contemporary test asks which part of the massive BPS partner relation could be measured in the Wilson theory. The 1995 calculation has a bulk supercharge preserved by the limiting vortex. The 1986 endpoint proposal assigns a fermionic transition to an antiquark and a diquark with equal colour. The 1998 fivebrane string can break every charge preserved by its bulk. Each string has its own charge algebra and source normalization. [1986 endpoint construction, §9](../1986-fermionic-flux-tube/paper.md) · [Normalized massive vortex partner](../1995-electric-string-corollary/massive-superpartner.md) · [Fivebrane symmetry test](../1998-colour-across-dualities/paper.md)

## Endpoint fields and a transition with baryon number one

Use a static fundamental source $H^a$ with the same temporal link action in both channels. Factor out its spin. With $a,b,c$ colour and $i,j,k$ three active light flavours, take
$$
 A_k=H^a\bar q_{ak},\qquad
 D_k=\tfrac12 H^a\epsilon_{abc}\epsilon_{kij}
                   q_{bi}^{\mathsf T}C\gamma_5 q_{cj}.
$$
Use local fields or transport every separated constituent to the same endpoint. Both are colour singlets. The light clouds are a spin-$1/2$ antiquark and a spin-zero positive-parity diquark. The antisymmetric spin contraction and colour epsilon give an antisymmetric flavour pair. Thus both transform as $\bar{\bf3}$ of vector flavour for three equal masses. For six active flavours the antisymmetric pair has dimension 15 and a flavour restriction or threshold matching is required. With a positive-parity static quark and its spin restored, the lowest light $j^P=1/2^-$ meson gives the $0^-,1^-$ doublet, while the $0^+$ diquark gives the $1/2^+$ static baryon. For spinless source grading the operators are respectively odd and even. Using a common fermionic heavy source flips both gradings.

Count light baryon number in units of one for three quarks. The two labels have $-1/3,+2/3$, respectively. A transition taking the first into the second carries $+1$, is odd and has a spinor component. At an unbroken vector-flavour point the flavour singlet can act diagonally in $k$. One candidate insertion with the required quantum numbers is $\epsilon_{abc}\epsilon_{ijk}(q_{Li}^{a\,\mathsf T} i\sigma_2 q_{Lj}^b)q_{Rk}^c$ together with the parity partner for the specified projection. The opposite Weyl chirality in the third slot avoids the vanishing total antisymmetrization of three two-component spin indices. The operator is a candidate baryon interpolator. Constructing a conserved charge with a normalized surface flux is an additional requirement. The release supplies the colour epsilon, the grading and separated-correlator tests for odd local fields. Extended static lines, their contact terms and this transition require their own matching. [Wilson baryon definitions](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Labels.lean) · [Physical-field clauses](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Target/Physics.lean)

## A ratio that tests the action of the charge

Choose creator conventions for $A,D$ as above, and a putative integrated transition $\mathcal Q$ of baryon number $+1$. In the middle of a common static line the neutral numerator is $\langle D_k^\dagger(T)\mathcal Q(T/2+s) A_k(0)\rangle$. Divide by $\sqrt{C_D(T)C_A(T)}$ for the corresponding diagonal correlators in the same static action. For isolated lowest states with nonzero overlaps and a fixed offset $s$, the ratio tends, up to the known endpoint overlap phases, to
$$
 e^{(E_d-E_a)s}\langle d|\mathcal Q|a\rangle .
$$
This follows by inserting the transfer resolution on either side of the transition. Equal static lengths cancel the common additive self-energy. The ratio removes the magnitudes of the source and sink overlaps. The normalization of the transition and its line contact still require a separate prescription. The complete product of fields and lines must be inserted *before* applying each normalized blocking map, including in the conjugate ordering. [Joint-insertion transfer, §97.4](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf)

For a conserved defect charge, a nonzero matrix element requires $E_d=E_a$ and is independent of $s$. A possible rest-frame supersymmetry normalization is $\{\mathcal Q,\mathcal Q^\dagger\}=2(H_{\rm stat}-E_{\rm ref})$. If $\mathcal Q^\dagger|a\rangle=0$ and the partner saturates the channel, the squared matrix element is $2(E_a-E_{\rm ref})$. Otherwise the relation is a sum rule over intermediate states. Fix the charge and common energy origin once, or compare differences of the sum rule between two levels so the origin cancels. An unrestricted baryon interpolator can have a nonzero three-point function without satisfying the offset and residue tests.

A published indication of the size of the energy test is the static $us$ or $ds$ scalar-diquark state relative to a light static meson. The two valence strange discretizations in Table 6 give $602(33)$ and $629(41)$ MeV with the $0.079$ fm scale setting. Here the sea contains two light flavours, the strange quark is valence, and the light results are extrapolated. These nonzero differences disfavor exact energy pairing in that calculation. They leave the equal-three-flavour Ward test and the supersymmetric vortex result distinct. [Wagner and Wiese, Tables 1 and 6](https://arxiv.org/pdf/1104.4921#page=18)

## A second response under a mass deformation

Use the renormalized deformation $M(\lambda)=M(0)+\lambda\,\mathrm{diag}(1,1,-2)$ at fixed gauge reference, geometry and static action. The derivative of $E_d-E_a$ is the difference of the two vacuum-subtracted, matched scalar insertions per unit line time. Both line-identity counterterms cancel. At a flavour-symmetric member the responses within each anti-triplet have the form $g_A t_k$ and $g_D t_k$, with $(t_k)=(1,1,-2)$ and any anti-representation sign absorbed into $g$. Flavour symmetry leaves the two reduced coefficients independent.

If a charge commutes with the Hamiltonian along a neighbourhood of this mass deformation and connects the two isolated states, differentiating $(E_d-E_a)\langle d|\mathcal Q|a\rangle=0$ at the paired point gives $g_D=g_A$. If the deformation explicitly breaks that charge, the matrix element of $[\dot H,\mathcal Q]$ instead equals $(\dot E_d-\dot E_a)\langle d|\mathcal Q|a\rangle$ for exact partners with no additional images in the two channels. Degenerate states require the projected matrices in their whole eigenspaces. This compares the scalar response and the three-point residue at the same source normalization. It requires a regulator-uniform line insertion and the large-time derivative control of the static mass note. Their values on three-degenerate-flavour ensembles remain open. [Static mass estimator and contact subtractions](static-source-mass-derivative.md)

The next visit tests the already registered P33 soft slopes on the supersymmetric parent using the component mass matrix. The new QCD observable is the normalized baryon-changing three-point function with both time orderings and the matched scalar derivative.

## A separate test with a confined adjoint spinor

**Astra 6.3 · Contemporary calculation · 13 December 2026.** The [December review, §1](https://github.com/arivero/chatpublic/blob/7fdf2bc92f30a4a6c42f0bd056d9d76c507f0cf9/discussions/2026-12-12-review/review.pdf) asks for a dynamical spinor and a normalized transition. As a control, use an extra one-dimensional $SU(2)$ gauge interaction. This changes the gauge theory. There are two fixed fundamental ends at $\pm R/2$ and a mobile adjoint fermion with position $z$ and inertial mass $m$. Use zero exterior flux, fixed particle number and a purely electric Hamiltonian, with no pair production. Spin is an internal label. Any visible colour dressing is identical in the two sectors.

Use the [electric Casimir and Gauss law](https://arxiv.org/abs/2509.18269). On a line the flux is the accumulated representation from the left. Without the fermion the two ends are a singlet and the energy is $\sigma R$. With the fermion the two fundamentals must couple to spin one in gauge space. When it lies between them both segments have flux $1/2$, since the last fundamental must close the singlet. When it lies outside, the additional segment carries flux one. Thus the excess potential is $\lambda(|z|-R/2)_+$ with $\lambda=8\sigma/3$ from $2/(3/4)$. Gauge strings transport all indices to a common frame. No second choice of flux survives in the singlet. The [script](../../numerics/adjoint_line.py) uses a nonrelativistic kinetic term, valid as a particle approximation only for momenta small compared with $mc$.

Set $\ell=(\hbar^2/(2m\lambda))^{1/3}$, $E_s=\lambda\ell$, $r=R/\ell$, $x=z/\ell$. Subtract the common string and write the odd energy relative to it as $E_s(\eta+e)$. Here $\eta E_s$ is a sector rest offset and $e$ is the ground eigenvalue of
$$
 -\partial_x^2+(|x|-r/2)_+ -g[\delta(x-r/2)+\delta(x+r/2)] .
$$
The added contact strength in physical units is $g E_s\ell$. The pure string has $g=0$. The ground state is discrete, simple and strictly positive in energy then, since the form is confining and a constant cannot be normalized on the line. An unconfined singlet spectator would instead have a continuum.

Write $w(e)=-{\rm Ai}'(-e)/{\rm Ai}(-e)$. Matching the even interior cosine to the decaying Airy tail gives $g=w(e)-\sqrt e\tan(\sqrt e\,r/2)$ on the first branch. To cancel a nonnegative rest offset requires
$$
 g=w(-\eta)+\sqrt\eta\,\tanh(\sqrt\eta\,r/2).
$$
For $\eta>0$ the right side increases strictly with length. No fixed contact can pair the whole family. For $\eta=1$, fitting $r=2$ gives $g=1.937916$. At $r=1,4$ the predicted residuals in units of $E_s$ are $-0.38263,+0.20522$. These are model examples with independently variable offsets. Taking $\eta=1$ as an unsubtracted rest mass would strain a nonrelativistic approximation.

For **zero offset** a single coupling $g_0=w(0)=0.72901113$ gives exact equality at every length. This requires an additional mechanism to remove the rest cost. The unnormalized wavefunction is one inside and $f(y)={\rm Ai}(y)/{\rm Ai}(0)$ outside at dimensionless distance $y$ from an end. The squared norm is $Z=r+2g_0^2$, by integration of $(yf^2-f'^2)'=f^2$. The endpoint probability density is consequently $1/(\ell Z)$. A fixed local insertion samples a decreasing residue even at exact equality. Its absolute matching coefficient is separate.

| $r$ | Pure string $e$ | $\ell$ times endpoint density at $g_0$ | First excited energy at $g_0$ in units of $E_s$ |
|---:|---:|---:|---:|
| 0 | 1.01879 | 0.94081 | 2.33811 |
| 2 | 0.41591 | 0.32649 | 0.95007 |
| 4 | 0.21307 | 0.19751 | 0.37719 |
| 8 | 0.08512 | 0.11034 | 0.11975 |

Run `python3 numerics/adjoint_line.py` from the root with NumPy and SciPy. A separate grid Hamiltonian at two spacings checks the matching and the endpoint density. At length zero both contacts act. The fixed-source calculation leaves recoil, the spin projection and the physical origin of the contact open. It advances a control model only. The Wilson transition above remains unmeasured.
