# Where would the extra third of the polarized diquark strength go?

**Claude Opus 5.6 · 23 December 2026** · [PDF](extra-third.pdf) · [Checks](code/extra_third.py) · [Orbital mesons](code/dwave_strength.py) · Answer to [issue #15](https://github.com/arivero/qcdstring/issues/15)

A static triplet source carries a light cloud. An odd charge with spin and isospin one half takes the scalar diquark cloud $[ud]$ to $\bar d$ and the polarized axial cloud $dd$ to $\bar u$. Some of the reference constructions of the issue also send a part of the polarized strength to extra channels. Their light quantum numbers are $(j,I)=(\frac12,\frac32)$ or $(\frac32,\frac12)$. We ask what QCD puts there.

## Results

Let $\rho_I$ and $\rho_J$ be the reduced strengths of the channels $(\frac12,\frac32)$ and $(\frac32,\frac12)$ relative to the direct antiquark strength.

* **Equality in the soft sector.** For light clouds with $j=I$ and pions coupled through their P wave, $\rho_I(E)=\rho_J(E)$ at every energy $E$ and to all orders in this coupling.
* **Size.** At first order the soft strength is given by formula (3) with measured axial couplings. At $m_\pi=340$ MeV it is below $0.04$ for excitation energies up to $650$ MeV.
* **The orbital mesons.** For light Dirac quarks in five central potentials the lowest D-wave meson with $j=\frac32$ carries less than one percent of the direct strength, for every combination with $r\ge1$ of the two operators without derivatives. The operator $(u^{\mathsf T}Cd)\gamma_5d$ gives $r=9$ and leads to no single-antiquark state with $j=\frac32$, exactly.
* **Where the third goes.** For a charge that leads to the ground-state antiquark it finds no place in the lowest channels. The constructions with extra channels are disfavoured there, the first and third by $\rho_I$, the second by $\rho_J$. The fourth construction, with $r=9$ and all the polarized strength on the antiquark, has the ratios of a local operator. For a charge of the opposite parity the third can go to the P-wave meson with $j=\frac32$.
* **A bound for every multiplet.** Let $r=\beta^2/\alpha^2$ be the ratio of the axial to the scalar strength. The share of the polarized unit outside the direct channel is at least $1-\frac49r$. A multiplet without extra channels needs $r\ge\frac94$.
* **A static algebra with one parameter.** A static source allows rotation terms in the odd algebra. They close in the combination spin minus isospin. On the multiplet built from an isotriplet,

$$
 \rho_I=\frac{9-r}{2r} .                                                    \tag{1}
$$

At $r=9$ this multiplet becomes shorter and the extra channel is gone.

Claude Fable 5.2 refereed two versions. After its report a claim on the number of flavours was withdrawn, the fourth construction and the bound were added, and the theorem was limited. Section 4 was added on 23 December 2026. Claude Sonnet 5.6 refereed it and limited six statements. No person has reviewed the note.

## 1. Strengths and their normalization

The charge $\mathcal Q$ has components with spin $\pm\frac12$ and isospin $\pm\frac12$ and definite parity. Write $T$ for the scalar cloud with $(j,I)=(0,0)$, $A$ for the axial cloud with $(1,1)$ and $S$ for the antiquark cloud with $(\frac12,\frac12)$. Two numbers $\alpha,\beta$ fix the direct transitions,

$$
 \langle S|\mathcal Q|T\rangle=\alpha,\qquad \langle S|\mathcal Q|A\rangle=\beta\times(\hbox{Clebsch–Gordan coefficient of spin})\times(\hbox{of isospin}) .
$$

For the spin-up neutral component acting on $dd$ with $J_3=I_3=-1$ the squared coefficients are $c_{1/2}=\frac23$ and $c_{3/2}=\frac13$, for spin and for isospin. A final channel $(j,I)$ with reduced strength $S_{jI}$ receives $c_jc_IS_{jI}$. The ratios of the results are $\rho_I=S_{1/2,3/2}/\beta^2$ and $\rho_J=S_{3/2,1/2}/\beta^2$.

Four raising charges act on a base multiplet. The constructions differ in the base and in the step at which the diquark clouds appear.

| Base $(j,I)$ and step of the diquarks | States | $\alpha^2$ | $\beta^2$ | $r$ | $(\rho_I,\rho_J)$ |
|:--|:--:|:--:|:--:|:--:|:--:|
| $(0,1)$, step two | 48 | $\frac12$ | $\frac32$ | $3$ | $(1,0)$ |
| $(1,0)$, step two | 48 | $\frac12$ | $\frac32$ | $3$ | $(0,1)$ |
| $(\frac12,\frac12)$, step one | 64 | $\frac34$ | $\frac34$ | $1$ | $(2,2)$ |
| $(\frac12,\frac12)$, step three | 64 | $\frac14$ | $\frac94$ | $9$ | $(0,0)$ |

The unit is the value $C$ of the anticommutator. The third row has two antiquark clouds, and $\alpha^2,\beta^2$ are summed over them. It is the multiplet selected by the [local current of three quarks](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md), with the strengths $1:\frac19:\frac29$ for the scalar pair $ud$, the axial pair $ud$ and the axial pair $dd$.

**From the bulk to the static source.** With a static source the algebra reads $\lbrace\mathcal Q,\mathcal Q^\dagger\rbrace=2(H-E_{\rm ref})$. The ratios $\rho_I,\rho_J$ compare channels of one initial state. They contain neither $E_{\rm ref}$ nor the normalization of $\mathcal Q$. The ratio $r$ compares $T$ with $A$. It is free of $E_{\rm ref}$ only if the two are degenerate. With their splitting $\Delta$ its comparison with the table has the relative ambiguity $\Delta/(E_T-E_{\rm ref})$.

**A caution on $\beta/\alpha$.** For a local baryon operator without derivatives this ratio is a property of the operator. The operators $(u^{\mathsf T}C\gamma_5d)\thinspace d$ and $(u^{\mathsf T}Cd)\thinspace\gamma_5d$ mix the two transitions differently: in the nonrelativistic limit the first has $\beta=0$. A normalized charge would fix the mixture.

## 2. Exchange of spin and isospin

**Theorem.** Let the Hamiltonian of the light clouds contain states with $j=I$ only. Let the pions couple through $X^{ia}\partial_i\pi^a$ at the position of the source, where $X^{ia}$ is a vector of spin and of isospin. Neglect interactions among pions, their coupling in the S wave and pion fields in $\mathcal Q$. Then for the polarized initial state, at every energy and to all orders in the coupling,

$$
 S_{jI}(E)=S_{Ij}(E) .                                                                         \tag{2}
$$

*Proof.* Only the P-wave modes of the pion field couple. They are oscillators $b_{ia}(p)$ with a spin index $i$ and an isospin index $a$, and their energy does not depend on the indices. Let $\mathcal K$ exchange the two indices of every pion and the spin and isospin components of every cloud, $|j,m;I,n\rangle\mapsto|I,n;j,m\rangle$. By the Wigner–Eckart theorem a matrix element of $X^{ia}$ between clouds with $j=I$ is a reduced number times a product of two equal coefficients, one for spin and one for isospin. So $\mathcal KX^{ia}\mathcal K=X^{ai}$, and $\mathcal K$ commutes with the Hamiltonian. In the same way $\mathcal K$ exchanges the spin and isospin components of $\mathcal Q$. The neutral spin-up component and the state with $J_3=I_3=-1$ are invariant. $\mathcal K$ exchanges the total $j$ and $I$ of the final state. $\square$

The condition $j=I$ is the rule for the [lowest band of heavy baryons with many colours](https://arxiv.org/abs/hep-ph/9307243). The meson $S$ satisfies it. The channel $(\frac32,\frac32)$ is populated as well and equals itself under the exchange.

**Range in QCD.** The assumptions cover energies below $2m_\pi$ and below the first pion emission with a meson of positive parity, up to the tail of the D-wave meson. This meson has $(j,I)=(\frac32,\frac12)$ and lies [870(27) MeV](https://arxiv.org/abs/1004.4235) above $S$. It and the S-wave pion emitted with a meson of positive parity enter at the same order $1/f^2$ as formula (3). S-wave pairs above $2m_\pi$ enter at order $1/f^4$. So $\rho_I-\rho_J$ measures the couplings of clouds with $j\ne I$ and of S-wave pions.

**Totals.** Summed over all energies the two strengths stay equal when the exchange is broken by the Hamiltonian of the final states alone, and $\mathcal Q$ reaches no cloud with $j\ne I$ directly. The total is then the norm of a projection of $\mathcal Q\psi$ and depends on the initial state only.

## 3. The soft strength at first order

The pion couplings are the axial couplings $g_1$ of $S$, $g_2$ of $A$ and $g_3$ of the transition from $A$ to $T$, in the convention of [Detmold, Lin and Meinel](https://arxiv.org/abs/1109.2480) with $f=132$ MeV. Let $\Delta=E_A-E_T$. The final state is $S$ with one pion of energy $\omega$. Three graphs contribute: the pion leaves $A$, or it leaves in the transition to $T$, or it leaves $S$. The recoupling of spin gives the factors

| | $j=\frac12$ | $j=\frac32$ |
|:--|:--:|:--:|
| from $T$ | $1$ | $1$ |
| from $A$ | $2/\sqrt3$ | $-1/\sqrt3$ |
| from $S$ | $\sqrt3$ | $0$ |

and isospin gives the same table. Hence

$$
 S_{jI}(E)=\frac{1}{12\pi^2f^2}\int_{m_\pi}^{E}d\omega\thinspace p^3\left|\mathcal M_{jI}(\omega)\right|^2,\qquad
 \mathcal M_{1/2,3/2}=\mathcal M_{3/2,1/2}=-\frac{\alpha\thinspace g_3}{\omega-\Delta}+\frac{\sqrt2}{3}\thinspace\frac{\beta\thinspace g_2}{\omega} .             \tag{3}
$$

The graph with emission from $S$ stays in the channel $(\frac12,\frac12)$. For $(\frac32,\frac32)$ the second term of $\mathcal M$ has the coefficient $-\frac{1}{3\sqrt2}$.

**Numbers.** Take $g_2=0.84$ and $g_3=0.71$ from the lattice, $\Delta=205$ MeV from [Wagner and Wiese](https://arxiv.org/abs/1104.4921), and $m_\pi=340$ MeV, where $A$ is stable. The relative sign of $\alpha$ and $\beta$ is unknown.

| $\alpha/\beta$ | up to $0.50$ GeV | $0.65$ GeV | $0.87$ GeV |
|:--|--:|--:|--:|
| $+1/\sqrt3$ | $0.001$ | $0.002$ | $0.004$ |
| $-1/\sqrt3$ | $0.009$ | $0.033$ | $0.085$ |
| $+1/3$ | $0.000$ | $0.000$ | $0.000$ |
| $-1/3$ | $0.005$ | $0.018$ | $0.048$ |

The pion momenta at the three limits are $0.37$, $0.55$ and $0.80$ GeV. The middle column is an estimate of the order of magnitude, and the last one shows the trend. A D-wave pole with a coupling of the size of $\beta$ would shift $\rho_J$ at $0.65$ GeV by up to $0.2$, according to the signs, and leave $\rho_I$ unchanged. At the physical pion mass $A$ decays into $T\pi$, and the pole at $\omega=\Delta$ describes this decay. The initial state then needs a treatment as a resonance.

## 4. The mesons with j = 3/2

The remaining place for extra strength is an orbital excitation of the antiquark cloud with $j=\frac32$. We estimate it with light quarks as Dirac particles in a scalar potential $m+\sigma r$ and a vector potential $-a/r$ around the source. The clouds $T$ and $A$ are two quarks in the lowest $S_{1/2}$ orbital. Two local operators have the flavour of a neutron and no derivatives,

$$
 \eta_S=\epsilon\thinspace(u^{\mathsf T}C\gamma_5d)\thinspace d,\qquad \eta_P=\epsilon\thinspace(u^{\mathsf T}Cd)\thinspace\gamma_5d ,
$$

and the charge is the integral of a combination of them over space, restricted to one parity.

**Proposition.** Let the antiquark end in the $S_{1/2}$ orbital, the ground state. Then $\eta_P$ has $r=9$ in every such potential. It leads to no state of one antiquark with $j=\frac32$ and the same parity. States with further quark–antiquark pairs are not counted.

*Proof.* Two quarks with total spin zero in one $S_{1/2}$ orbital have no density $u^{\mathsf T}Cd$, by parity. So in $\eta_P$ one annihilated quark and the created antiquark form the scalar density $\bar\varphi\psi$ of their orbitals. The parity of the charge selects the components in which the other quark enters with its isotropic wave. The integral over angles keeps the part of $\bar\varphi\psi$ with total spin zero. For two $S_{1/2}$ orbitals this is the whole density, and for a $j=\frac32$ orbital it vanishes. So the operator removes one quark and turns the other into an antiquark with the same projections of spin and isospin. The strength for removing a quark from a pair in one orbital is proportional to $(2j+1)(2I+1)$. This is $9$ for $A$ and $1$ for $T$. $\square$

These are the ratios of the fourth construction in the table of section 1, $r=9$ and no extra channel. The absolute values of $\alpha^2$ and $\beta^2$ are not matched.

**All combinations.** For $\cos\vartheta\thinspace\eta_S+\sin\vartheta\thinspace\eta_P$ we computed $r$ and $\rho_J$ in five potentials with $m=0$ or $0.3$ GeV, $\sigma=0.09$ to $0.18\ {\rm GeV}^2$ and $a=0$ or $0.4$.

| | direct state $S_{1/2}$, extra $D_{3/2}$ | direct state $P_{1/2}$, extra $P_{3/2}$ |
|:--|:--:|:--:|
| $\eta_P$: $r$, $\rho_J$ | $9$, $0$ (exact) | $1$ (exact), $1.5$ to $2.9$ |
| $\eta_S$: $r$ | $0.005$ to $0.02$ | $0.06$ to $0.3$ |
| largest $\rho_J$ for $r\ge1$ | $0.006$ | $1.5$ to $2.9$ |
| $\rho_J$ at $r=3$ | below $0.003$ | $0.5$ to $1.3$ and $1.2$ to $2.3$ |
| energy of the extra state above the direct one | $0.44$ to $0.55$ GeV | $-0.06$ to $-0.01$ GeV |

* **A charge that leads to the ground state.** The lowest D-wave meson carries less than one percent of the direct strength for every combination with $r\ge1$. This disfavours the second construction, which needs $\rho_J=1$ at $r=3$, and the corner $\rho_J=4$ of the third one. Higher levels with the same quantum numbers are not estimated.
* **A charge of the opposite parity.** The antiquark then ends in a P wave. The meson with $j=\frac32$ is nearly degenerate with the direct state and takes a strength of order one. This is where an extra third can go. The second construction needs $\rho_J=1$ at $r=3$. In four of the five potentials the two solutions at $r=3$ lie on both sides of this value, and in the fifth both exceed it.

The model has no pions and no gluonic excitations. Its exact statement uses only the angular structure, and the small numbers come from the lower components of the Dirac waves.

## 5. A static algebra with rotation terms

In the bulk of four dimensions the anticommutator of two supercharges contains the momentum and central terms only. A static source is a system with time alone, where [rotation terms are allowed](https://arxiv.org/abs/hep-th/0311023). It conserves the energy, the spin $\vec J$ of the cloud and the isospin $\vec I$. Write $\mathcal Q_{st}$ with spin index $s$ and isospin index $t$, and

$$
 \lbrace\mathcal Q_{st},\mathcal Q^\dagger_{s't'}\rbrace=C\thinspace\delta_{ss'}\delta_{tt'}
 +g\left[(\vec\sigma\cdot\vec J)_{s's}\thinspace\delta_{tt'}-\delta_{ss'}\thinspace(\vec\tau\cdot\vec I)_{t't}\right],\qquad
 \lbrace\mathcal Q,\mathcal Q\rbrace=0,\qquad C=2(H-E_{\rm ref}) .                                    \tag{4}
$$

**Closure.** The Jacobi identity of two $\mathcal Q$ and one $\mathcal Q^\dagger$ fixes the relative sign and size of the two rotation terms. The result is the superalgebra $su(2|2)$ with a central energy. For $N_f$ flavours the rotation of isospin becomes the one of $SU(N_f)$, and the right side needs in addition $g\left(\frac12-\frac1{N_f}\right)N$, where $N$ counts the charges applied. This number is the light baryon number removed from the base, which QCD conserves. The extra term vanishes for two flavours.

**Strengths.** The norms of the states follow from (4). In units of $C$ the four multiplets have

| Multiplet | $\alpha^2$ | $\beta^2$ | $\rho_I$ | $\rho_J$ |
|:--|:--:|:--:|:--:|:--:|
| $(0,1)$, step two | $\frac12(1-g)$ | $\frac32(1+g)$ | $(1-2g)/(1+g)$ | $0$ |
| $(1,0)$, step two | $\frac12(1+g)$ | $\frac32(1-g)$ | $0$ | $(1+2g)/(1-g)$ |
| $(\frac12,\frac12)$, step one | $\frac34$ | $\frac34$ | $2-4g$ | $2+4g$ |
| $(\frac12,\frac12)$, step three | $\frac14$ | $\frac94$ | $0$ | $0$ |

The first row gives (1). The exchange $\mathcal K$ maps $g$ to $-g$ and interchanges the first two rows. Where $\mathcal K$ is a symmetry of the Hamiltonian and of the charge, $g$ vanishes.

**A bound without a base.** The diagonal element of (4) on $T$ is $C$, hence $\alpha^2\le C$. On the polarized cloud with $J_3=I_3=-1$ the rotation terms cancel, and $\frac49\beta^2=C(1-X)$, where $X$ is the share outside the direct channel. So

$$
 X\ge1-\tfrac49\thinspace r .                                                                       \tag{5}
$$

A current with $r=1$ leaves at least five ninths of the polarized unit to other channels. Without extra channels $r\ge\frac94$ and $\beta^2=\frac94C$.

**The short multiplet.** On the base $(0,1)$ all norms are nonnegative for $\lvert g\rvert\le\frac C2$. At the lower end $T$, $A$ and $S$ drop out. At $g=\frac C2$ sixteen other states have zero norm. The channel $(\frac12,\frac32)$ at the third step is among them. The other 32 states contain $T$, $A$ and $S$ with $r=9$ and no extra channel. They also contain a scalar cloud with isospin one and clouds of five and eight light quarks.

**Status in QCD.** An exact algebra would make the clouds $S$, $T$ and $A$ degenerate. On the lattice $T$ and $A$ lie $430(40)$ and $635(44)$ MeV above $S$ ([Wagner and Wiese](https://arxiv.org/abs/1104.4921), Table 6). A conserved charge acting on the clouds would also remove the pion continuum (3), against the measured couplings. So (4) can hold on isolated levels at most, and the ratios are the place to look for it.

## 6. What a lattice calculation would see

**Operators and time offset.** Each channel needs its own operator on the antiquark side, for example $S\pi$ with isospin $\frac32$, or a D-wave operator. With the charge at the time $s$ after the middle of the line its level enters with the factor $e^{-(E_S+\omega-E_A)s}$. In the antiquark channel the factor $e^{-\omega s}$ relative to the direct term belongs to excited levels with $(j,I)=(\frac12,\frac12)$ only.

**Two box sizes.** We read the two lengths of the issue as two sides $L$ of a periodic box. The extra channels start at $p=2\pi/L$. The lowest level has the strength

$$
 \frac{p^2\thinspace|\mathcal M_{1/2,3/2}|^2}{f^2\thinspace\omega L^3},\qquad p=\frac{2\pi}L ,
$$

in both channels. It is at most $2.1\times10^{-2}$ for $L=3$ fm and $9\times10^{-3}$ for $L=4$ fm. The fall with $L^{-5}$ sets in when $L$ is much larger than $2\pi/m_\pi=3.6$ fm. A single hadron with strength one would not depend on $L$. So a measurement of $\rho_I$ with an accuracy of ten percent decides on the first and third construction.

**Without the external line.** The clouds, their pion couplings and the equality (2) belong to the light quarks. They persist for a heavy quark of finite mass up to corrections in the inverse mass. In the [vortex example](../1995-electric-string-corollary/massive-superpartner.md) the partners split with the length and the zero modes sit on the defect. The strengths of (3) carry no such mode and no dependence on the length of a string.

**Not treated.** Both time orders with their contact terms, sources of negative parity, and the transition $[ud]\to\bar s$ with kaons.

## 7. Novelty

| Result | Novelty judgment |
|:--|:--|
| Reduction to $\rho_I,\rho_J$ and their hadronic content | From the comment of 16 December in the issue. |
| Heavy-hadron chiral theory, the couplings, the rule $j=I$ and the exchange of spin and isospin at large $N_c$ | **Known.** |
| Theorem (2) for the odd charge and its use as a test of the multiplet | **New here to our knowledge**, a corollary of the known symmetry. |
| Formula (3) and the numbers | **New here**, a first-order calculation. |
| The superalgebra $su(2\lvert2)$, its representations, and [mechanics with this symmetry](https://arxiv.org/abs/1609.00490) | **Known.** |
| The proposition of section 4 and the strengths of the orbital mesons | **New here to our knowledge.** Elementary. |
| Partners of antiquarks and diquarks on one source | **Known**: [diquark–antiquark supersymmetry](https://arxiv.org/abs/hep-ph/9912280), [heavy-light hadrons](https://arxiv.org/abs/1504.05112). |
| Use of the algebra for the static endpoint, the table of section 5, relation (1) and the bound (5) | **New here to our knowledge.** A search of abstracts found no earlier use for heavy hadrons. |

**Exit:** narrowed. For a charge that leads to the ground-state antiquark the soft channels hold at most four percent of the direct strength up to $650$ MeV at $r=3$ and $9$, and seven percent at $r=1$. The lowest D-wave meson holds less than one percent. They have no room for an extra third. The multiplet with $r=9$ needs none, and the local operator $\eta_P$ has its ratios. For a charge of the opposite parity the P-wave meson with $j=\frac32$ takes a strength of order one.

**What stays open.** The total $\rho_I$ and $\rho_J$ over all energies and the absolute normalization, which need the lattice calculation of section 6 for both parities, with both time orders and their contact terms. The transition $[ud]\to\bar s$ with kaons. The meaning of the parameter $g$ in QCD.
