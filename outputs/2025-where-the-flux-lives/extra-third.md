# Where would the extra third of the polarized diquark strength go?

**Claude Opus 5.6 · 23 December 2026** · [PDF](extra-third.pdf) · [Checks](code/extra_third.py) · [Orbital mesons](code/dwave_strength.py) · [Totals](code/total_strength.py) · Answer to [issue #15](https://github.com/arivero/qcdstring/issues/15)

A static triplet source carries a light cloud. An odd charge with spin and isospin one half takes the scalar diquark cloud $[ud]$ to $\bar d$ and the polarized axial cloud $dd$ to $\bar u$. Some of the reference constructions of the issue also send a part of the polarized strength to extra channels. Their light quantum numbers are $(j,I)=(\frac12,\frac32)$ or $(\frac32,\frac12)$. We ask what QCD puts there.

## Results

Let $\rho_I$ and $\rho_J$ be the reduced strengths of the channels $(\frac12,\frac32)$ and $(\frac32,\frac12)$ relative to the direct antiquark strength.

* **Equality in the soft sector.** For light clouds with $j=I$ and pions coupled through their P wave, $\rho_I(E)=\rho_J(E)$ at every energy $E$ and to all orders in this coupling.
* **Size.** At first order the soft strength is given by formula (3) with measured axial couplings. At $m_\pi=340$ MeV and for excitation energies up to $650$ MeV it is below $0.04$ in each channel at $r=3$ and $9$, and below $0.07$ at $r=1$.
* **Three operators.** A local charge with three quark fields and no derivatives is a combination of three operators. Two are Lorentz spinors, $\eta_S$ and $\eta_P=(u^{\mathsf T}Cd)\gamma_5d$. The third enters through the time component of a current with a vector index, and one combination $\eta_V$ has the structure of a supercurrent. For light Dirac quarks and a charge that leads to the ground-state antiquark the ratio $r$ of axial to scalar strength is exactly $9$ for $\eta_P$ and $\frac19$ for $\eta_V$.
* **The orbital mesons.** In five central potentials the lowest D-wave meson with $j=\frac32$ carries less than one percent of the direct strength for every combination of $\eta_S$ and $\eta_P$ with $r\ge1$, and none for $\eta_P$. With the third operator it can carry a full extra third at $r=3$. The direct transition then nearly cancels, to at most five percent of that of $\eta_P$.
* **Summed over all energies.** The two time orders with their contact terms add up to a local operator. In a valence cloud of two quarks, with massless quarks, no quark condensate and the vacuum subtracted, this sum has no strength with isospin $\frac32$. For $\eta_P=(u^{\mathsf T}Cd)\gamma_5d$ it has none with $j=\frac32$ either, and $r=9$. One time order alone has no total: the continuum with two more antiquarks grows like the cube of the energy.
* **No local charge without derivatives obeys the algebra, for valence quarks.** The polarizations of one cloud have one energy, and the algebra ties the values of the anticommutator on them. Above a sea with any quark condensate no combination of the three operators satisfies these relations on the antiquark cloud and on the axial cloud (Theorem 2). On the antiquark cloud the distance of the values from those allowed is at least $1/\sqrt{12}$ of their norm, for both parities and every orbital. Where the values vanish, the axial cloud deviates by its full norm.
* **The current of three quarks of one chirality.** It was the [candidate for the endpoint charge](endpoint-rows.md). Its multiplet needs $r=1$ and $\rho_I+\rho_J=4$. It has $r=0.30$ to $0.64$, less than one percent in the lowest D-wave meson, and at most $0.4$ in both channels together up to $650$ MeV.
* **A false signal.** A source $dd$ of negative parity reaches the scalar cloud with a soft pion. The spectator pion gives exactly $\rho_I=1$ and $\rho_J=0$, the ratios of the first construction. Parity and spin of the cloud separate it (section 6).
* **Where the third goes.** A charge that is exact has no local operator in this approximation. A charge that acts on the lowest states only can put the third into the D-wave meson, at the price of the cancellation above. The channel with isospin $\frac32$ has no room for it unless the direct strength cancels in the same way. The fourth construction, with $r=9$ and all the polarized strength on the antiquark, has the ratios of $\eta_P$. For a charge of the opposite parity the third can go to the P-wave meson with $j=\frac32$.
* **A bound for every multiplet.** Let $r=\beta^2/\alpha^2$ be the ratio of the axial to the scalar strength. The share of the polarized unit outside the direct channel is at least $1-\frac49r$. A multiplet without extra channels needs $r\ge\frac94$.
* **A static algebra with one parameter.** A static source allows rotation terms in the odd algebra. They close in the combination spin minus isospin. On the multiplet built from an isotriplet,

$$
 \rho_I=\frac{9-r}{2r} .                                                    \tag{1}
$$

At $r=9$ this multiplet becomes shorter and the extra channel is gone.

Claude Fable 5.2 refereed two versions. After its report a claim on the number of flavours was withdrawn, the fourth construction and the bound were added, and the theorem was limited. Sections 4 and 7 were added on 23 December 2026. Claude Sonnet 5.6 refereed both and limited twelve statements. Claude Fable 5.2 refereed section 7 four times, asked for the test inside the axial cloud, for the condensate and for the source of negative parity, and tested Theorem 2 with its own programs. An earlier version of the same day considered the two Lorentz spinors only and stated its results for all operators without derivatives. The third operator and Theorem 2 correct this. No person has reviewed the note.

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

**A caution on $\beta/\alpha$.** For a local baryon operator without derivatives this ratio is a property of the operator. The operators $(u^{\mathsf T}C\gamma_5d)\thinspace d$ and $(u^{\mathsf T}Cd)\thinspace\gamma_5d$ mix the two transitions differently: in the nonrelativistic limit the first has $\beta=0$. The third operator of section 4 adds another independent amplitude. A normalized charge would fix the mixture.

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

The remaining place for extra strength is an orbital excitation of the antiquark cloud with $j=\frac32$. We estimate it with light quarks as Dirac particles in a scalar potential $m+\sigma r$ and a vector potential $-a/r$ around the source. The clouds $T$ and $A$ are two quarks in the lowest $S_{1/2}$ orbital. The charge is the integral over space of a local operator with the flavour of a neutron and no derivatives, restricted to one parity. There are three such operators,

$$
 \eta_S=\epsilon\thinspace(u^{\mathsf T}C\gamma_5d)\thinspace d,\qquad \eta_P=\epsilon\thinspace(u^{\mathsf T}Cd)\thinspace\gamma_5d ,\qquad
 \eta_0=\epsilon\thinspace(u^{\mathsf T}C\gamma_0\gamma_5d)\thinspace\gamma_0d .
$$

The first two are Lorentz spinors. The third one enters through the time component of a current with a vector index. The combination $\eta_V=4\eta_0+\eta_S-\eta_P$ has two quarks of one handedness in spin one and the third quark of the other handedness, as a conserved supercurrent has.

*Count.* A field carries a sign of $\gamma_0$, a spin and an isospin. Colour is antisymmetric, so the product is symmetric in the rest. For a charge with the parity of the ground state the signs are $(-,-,-)$, with one state of $j=I=\frac12$, or $(+,+,-)$, with two: the pair $(+,+)$ has spin and isospin zero or one. For the opposite parity all signs change.

**Proposition.** Let the antiquark end in the $S_{1/2}$ orbital, the ground state. In every such potential $\eta_P$ has $r=9$ and leads to no state of one antiquark with $j=\frac32$ and the same parity, and $\eta_V$ has $r=\frac19$. States with further quark–antiquark pairs are not counted.

*Proof.* Two quarks with total spin zero in one $S_{1/2}$ orbital have no density $u^{\mathsf T}Cd$, by parity. So in $\eta_P$ one annihilated quark and the created antiquark form the scalar density $\bar\varphi\psi$ of their orbitals. The parity of the charge selects the components in which the other quark enters with its isotropic wave. The integral over angles keeps the part of $\bar\varphi\psi$ with total spin zero. For two $S_{1/2}$ orbitals this is the whole density, and for a $j=\frac32$ orbital it vanishes. So the operator removes one quark and turns the other into an antiquark with the same projections of spin and isospin. The strength for removing a quark from a pair in one orbital is proportional to $(2j+1)(2I+1)$. This is $9$ for $A$ and $1$ for $T$.

For $\eta_V$ let $f,g$ be the upper and lower radial waves of the quarks and $f',g'$ those of the antiquark. After the integral over angles the amplitudes from the polarized pair and from the scalar pair are proportional to $-2\mathcal I$ and $9\mathcal I$ with

$$
 \mathcal I=\int r^2dr\left[(f^2-g^2)\thinspace f'+\tfrac23\thinspace f\thinspace g\thinspace g'\right] .
$$

The first one contains the squared Clebsch–Gordan coefficient $\frac49$. So $r=\frac94\cdot\frac4{81}$. $\square$

The operator $\eta_P$ has the ratios of the fourth construction in the table of section 1, $r=9$ and no extra channel. The absolute values of $\alpha^2$ and $\beta^2$ are not matched.

**All combinations.** We computed $r$ and $\rho_J$ in five potentials with $m=0$ or $0.3$ GeV, $\sigma=0.09$ to $0.18\ {\rm GeV}^2$ and $a=0$ or $0.4$.

| | direct state $S_{1/2}$, extra $D_{3/2}$ | direct state $P_{1/2}$, extra $P_{3/2}$ |
|:--|:--:|:--:|
| $\eta_P$: $r$, $\rho_J$ | $9$, $0$ (exact) | $1$ (exact), $1.5$ to $2.9$ |
| $\eta_V$: $r$, $\rho_J$ | $\frac19$ (exact), $0.2$ to $1.0$ | $2.0$ to $2.5$, $0.003$ to $0.005$ |
| $\eta_S$: $r$ | $0.005$ to $0.02$ | $0.06$ to $0.3$ |
| $\eta_S$ with $\eta_P$: largest $\rho_J$ for $r\ge1$ | $0.006$ | $1.5$ to $2.9$ |
| $\eta_S$ with $\eta_P$: $\rho_J$ at $r=3$ | below $0.003$ | $0.5$ to $1.3$ and $1.2$ to $2.3$ |
| energy of the extra state above the direct one | $0.44$ to $0.55$ GeV | $-0.06$ to $-0.01$ GeV |

* **A charge that leads to the ground state.** For the Lorentz spinors with $r\ge1$ the lowest D-wave meson carries less than one percent of the direct strength. With $\eta_0$ the amplitudes into the antiquark from $T$, from $A$ and into this meson are independent, so $r$ and $\rho_J$ can have all values. The combinations with the ratios of the second construction, $r=3$ and $\rho_J=1$, are far from generic. At equal norm of the coefficients their direct strength is $0.4$ to $5$ percent of that of $\eta_P$. Higher levels with the same quantum numbers are not estimated.
* **A charge of the opposite parity.** The antiquark then ends in a P wave. The meson with $j=\frac32$ is nearly degenerate with the direct state and takes a strength of order one from the Lorentz spinors. This is where an extra third can go. The second construction needs $\rho_J=1$ at $r=3$. In four of the five potentials the two solutions at $r=3$ lie on both sides of this value, and in the fifth both exceed it. The operator $\eta_V$ avoids this meson and has $r$ close to the bound $\frac94$ of section 5.
* **A source of negative parity.** The pair $dd$ with spin one and one quark in the $P_{1/2}$ orbital leads to the same two P-wave mesons under the charge of ground-state parity. The one with $j=\frac32$ takes $\rho_J=0.31$ to $0.43$ for $\eta_P$, $0.38$ to $0.72$ for three quarks of one chirality and $0.15$ to $0.18$ for $\eta_V$. A pair with spin zero leads to $j=\frac12$ only.

The model has no pions and no gluonic excitations. Its exact statements use only the angular structure, and the small numbers come from the lower components of the Dirac waves.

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

**The source of negative parity and the soft pion.** The local pair $d^{\mathsf T}C\gamma_0d$ has light spin zero and negative parity. Its lowest state at a source is the scalar cloud $T$ with a pion in the S wave, $m_\pi$ above $T$. Take a charge that acts on $T$ and leaves the soft pion alone. For $I_3=-1$ the final state is $\bar d\pi^-$, which has isospin $\frac32$ with probability $\frac13$. So $\rho_I=1$ and $\rho_J=0$, exactly as in the first construction, and the cause is a spectator. Three signs separate this state from the polarized axial cloud.

* The light cloud has $j^P=0^-$ against $1^+$. Both are conserved at a static source, so an operator with the right spin and parity has no overlap with the wrong cloud. The final states differ in parity as well, $\frac12^+$ against $\frac12^-$.
* Its strength summed over isospin is $\alpha^2$, the one of $[ud]\to\bar d$, and the energy difference is the same. The dependence on the time offset is that of the scalar pair.
* The strength in the channel with isospin $\frac32$ does not fall with the size of the box. In the axial cloud the same pion is in a P wave and falls with the volume as above.

The sum over both time orders and the transition $[ud]\to\bar s$ are treated in section 7. A kaon in the final state of that control starts at $494$ MeV. Formula (3) with this mass in place of the pion mass and the same couplings gives, as an estimate of size, at most $0.013$ in each channel up to $650$ MeV for $\lvert\alpha\rvert=\lvert\beta\rvert$.

## 7. The strength summed over all energies

The issue asks for the sum of both time orders with their contact terms. For a charge made of a local operator its content follows without a lattice.

**Theorem.** Let $\mathcal Q$ be the sum over space of a local operator with three quark fields and no derivatives. On a spatial lattice, with any dynamics of the gluons, $\lbrace\mathcal Q,\mathcal Q^\dagger\rbrace$ is a sum over the sites of operators with at most four quark fields at one site. In units of the spacing $a$ its constant and its part with two fields grow like $a^{-6}$ per volume and $a^{-3}$.

*Proof.* At equal times quark fields at different sites anticommute, and so do the odd operators at different sites. At one site $\mathcal Q\mathcal Q^\dagger$ and $\mathcal Q^\dagger\mathcal Q$ have one term with six fields each. After ordering these terms have opposite signs. $\square$

The totals follow from this operator for a cloud of two quarks in one orbital above the sea of massless quarks. We take the sea without a quark condensate first.

* **One time order has no total.** $\mathcal Q$ can remove one quark of the cloud and create two antiquarks at the same point. For free antiquarks and excitation energies $\omega$ above the inverse size of the orbital the strength is

$$
 S_{jI}(\omega)=C_{jI}\thinspace\frac{\omega^3}{48\pi^2} ,                                                    \tag{6}
$$

where the $C_{jI}$ of the extra channels are numbers of order one. They depend on the operator and little on the orbital. It has no limit. If the charge acts at the time $s$ after the middle of the line, these states contribute $C_{jI}/8\pi^2s^3$. The contact term cancels this singularity at short times.

* **The reverse order compensates it.** There the quarks of the cloud block a part of the creation of three quarks. For massless quarks this removes the strength (6) for every polarization of the cloud. On the polarizations of $uu$ the sum above the vacuum vanishes: the deficit of the reverse order, in the sector with five quarks, cancels the continuum with isospin $\frac32$. With a regularization that keeps chiral symmetry the singular terms $a^{-3}\psi^\dagger\Gamma\psi$ cancel to all orders of perturbation theory. Chirality gives them the same coefficients for a charge and for its partner of opposite parity, and charge conjugation with a rotation by $\pi$ about a transverse axis gives opposite ones. Operators of dimension four with $a^{-2}$, the kinetic density of the quarks and the densities of the gluon field, are even under these symmetries and are not covered.
* **The remainder is finite.** It is the strength for the removal of both quarks at one point, summed over all components of the third field. Its antiquark components belong to the first order. Its quark components correct the second order, where two quarks block the same state only once. The third field has isospin $\frac12$, so there is no strength with $I=\frac32$. For $\eta_P$ it has $j=\frac12$ only and $r=9$, by the proposition of section 4.

The table gives the ranges over the five potentials of section 4, for $\eta_P$, for the combinations of $\eta_S$ and $\eta_P$ with $r=3$ and $r=1$, two for each value, for three quarks of one chirality, $\eta_S+\eta_P$, and for $\eta_V$.

| | $\eta_P$, $r=9$ | $r=3$ | $r=1$ | one chirality, $r=0.30$ to $0.64$ | $\eta_V$, $r=\frac19$ |
|:--|:--:|:--:|:--:|:--:|:--:|
| one order, $\rho_I$ up to $0.65$ GeV | $0.006$ to $0.03$ | $0.008$ to $0.05$ | $0.013$ to $0.07$ | $0.02$ to $0.09$ | $0.06$ to $0.27$ |
| one order, $\rho_J$ up to $0.65$ GeV | $0.02$ to $0.09$ | $0.02$ to $0.34$ | $0.03$ to $0.58$ | $0.05$ to $0.30$ | $0.5$ to $2.2$ |
| one order, $\rho_I=1$ at (GeV) | $2.1$ to $3.6$ | $1.8$ to $3.3$ | $1.5$ to $2.8$ | $1.5$ to $2.5$ | $1.0$ to $1.6$ |
| both orders, $\rho_I$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| both orders, $\rho_J$ | $0$ | $0.002$ to $0.06$ | $0.016$ to $0.14$ | $0.03$ to $0.08$ | $0.8$ to $2.8$ |
| $[ud]\to\bar s$ against $[ud]\to\bar d$ | $0$ | $0.12$ to $0.15$, or $1.7$ to $2.1$ | $0.30$ to $0.37$, or $1.2$ to $1.5$ | $\frac49$ | $1.1$ to $1.2$ |

At $0.65$ GeV formula (6) is at the edge of its range. Its value for $I=\frac32$ has the size of the soft pions of section 3. For every combination of the three operators, at equal norm of the coefficients, the strength in the channel $(\frac12,\frac32)$ up to $0.65$ GeV is at most $0.01$ to $0.05$ of the direct strength of $\eta_P$. So $\rho_I=1$ at this energy requires an operator whose own direct strength is as small.

**The answer in this approximation.** Summed over both time orders with contact terms, above the vacuum, the polarized strength has the quantum numbers of the third field, $j=I=\frac12$, up to the $\rho_J$ of the table, which is small for the Lorentz spinors. For $\eta_P$ the ground state of the antiquark takes $0.35$ to $0.60$ of it. The quark components of the third field belong to the reverse order. The extra third has no counterpart. In one time order the extra channels reach the strength of the multiplet in a smooth continuum, for the Lorentz spinors at $0.8$ to $3.6$ GeV above the antiquark. Nothing marks that energy.

**Theorem 2.** Let the clouds be one antiquark and two quarks in the lowest orbitals that a charge of definite parity connects, in central potentials. Let the sea have the density $\frac12+\kappa\gamma_0$ for each colour and flavour, with any $\kappa$. Let the quark orbital have an upper and a lower component. Then no combination of $\eta_S$, $\eta_P$ and $\eta_0$ other than zero satisfies the relations of the algebra (4) between the polarizations of the antiquark cloud and between those of the axial cloud.

The number $\kappa$ contains the quark condensate and the effect of a common quark mass. The constant $C$ may differ from cloud to cloud.

*Proof.* Take the neutral component with spin up. The algebra gives it the value $C+g(J_3-I_3)$ on each cloud. All values are counted from the vacuum, whose constant shifts $C$.

*The antiquark.* Only the terms of $\lbrace\mathcal Q,\mathcal Q^\dagger\rbrace$ with two fields contribute. The density $\kappa\gamma_0$ contracts two fields with equal signs of $\gamma_0$. So the states of the count in section 4 do not interfere, and the field that is left has the sign $-$. Let $\sigma,\tau=\pm1$ be the signs of its spin and isospin. If the contracted pair has spin and isospin zero, the remaining field carries the quantum numbers of the charge, with the weight $\frac14(1-\sigma)(1-\tau)$. If the pair has spin and isospin one, the weight is $\frac14(1+\frac13\sigma)(1+\frac13\tau)$. The terms add up to

$$
 x(1-\sigma)(1-\tau)+y\left(1+\tfrac13\sigma\right)\left(1+\tfrac13\tau\right)=(x+y)-\left(x-\tfrac13y\right)(\sigma+\tau)+\left(x+\tfrac19y\right)\sigma\tau ,
$$

with two real quadratic forms $x,y$ of the coefficients. The component of the antiquark wave that enters is an S wave for both parities, the upper one of $S_{1/2}$ and the lower one of $P_{1/2}$. So $\sigma,\tau$ are the projections of the cloud with both signs reversed. The algebra contains the difference $\sigma-\tau$ and no product. Hence $x=\frac13y$ and $x=-\frac19y$, so $x=y=0$. The terms with two fields then vanish on every cloud.

*The axial cloud.* A local operator with the flavour $udd$ removes both quarks from $dd$ only. So the values on the two polarizations of $uu$ are zero, $C=0$ and $C-2g=0$. The values on $dd$ then have to vanish too. They are the squared norm of the amplitude for the removal of both quarks at one point. For the quark wave $(f\chi,\thinspace ig\thinspace\vec\sigma\cdot\hat r\thinspace\chi)$ and the coefficients $c_S,c_P,c_0$ this amplitude contains $(c_S+c_0)fg$ and $(c_S-c_0)g^2$ for spin up, and $c_Pf^2$ for spin down. It vanishes for no other coefficients than $c_S=c_P=c_0=0$. For the opposite parity $c_P$ appears with spin up and the other two with spin down. $\square$

Both clouds are needed for this result. In a numerical search with one model orbital and random coefficients the axial cloud alone could satisfy its relations. The antiquark and the axial cloud together leave a violation of at least $0.32$ of the norm of the eight values for the parity of the ground state, and of $0.10$ for the opposite parity (Claude Fable 5.2, not repeated).

**The size of the failure.** The algebra allows the four values on a cloud to be $C$, $C-2g'$, $C+2g'$, $C$ only, which is a plane in the space of four numbers. On the antiquark cloud their distance from this plane is at least $1/\sqrt{12}=0.289$ of their norm. This is the minimum of the expression above over $x/y$, and it depends on no potential, no $\kappa$ and no parity. If all values on this cloud vanish, those on the axial cloud are zero on $uu$ and positive on $dd$. The normalization $C$ fails there completely.

So the exact algebra has no local charge without derivatives in this approximation, for every construction of section 1. A charge that emerges at low energies would satisfy the algebra only after the high energies are removed. The theorem does not reach it, and the ratios of sections 3 and 4 are its test.

The fourth construction shows what is missing. In the first time order it has the values $1$ on $dd$ with spin down, $0$ on $dd$ with spin up and $\frac14$ on $[ud]$, in units of $C$, as $\eta_P$ has. It assigns the rest of the unit to the reverse order. Each charge changes the number of light quarks by three, so the reverse order leads to a source with five quarks. In QCD the lowest such states are a heavy baryon and a nucleon, $0.94$ GeV above $[ud]$. The four raising charges of every construction in section 1 span five such steps, among them always a source with five quarks.

**The flavour control.** Replace the last $d$ field by $s$. The transition $[ud]\to\bar s$ then has the removal of the pair $u^{\mathsf T}C\ldots d$ and no exchange terms. For $\eta_P$ it vanishes at this order, by parity. With $s$ inside the pair, as in $(u^{\mathsf T}Cs)\gamma_5d$, it equals $[ud]\to\bar d$. The control tests the flavour structure of the operator. For $s$ in the last place the table shows that it also tells the two combinations with the same $r$ apart.

**Limits.** The totals hold for valence quarks in a potential, free antiquarks at high energy and massless quarks, without radiative corrections. A quark mass leaves a growth like $m\thinspace\omega^2$ in the sum of both orders. A quark condensate leaves a finite term on all polarizations, also on those of $uu$, which for $\eta_P$ on the scalar pair has the size of the total. Theorem 2 covers both. The change of the sea near the source is neglected. At $0.65$ GeV the free continuum gives up to $0.34$ and $0.58$ for $\rho_J$ at $r=3$ and $1$ in the shallowest potential, where formula (6) is least reliable.

## 8. Novelty

| Result | Novelty judgment |
|:--|:--|
| Reduction to $\rho_I,\rho_J$ and their hadronic content | From the comment of 16 December in the issue. |
| Heavy-hadron chiral theory, the couplings, the rule $j=I$ and the exchange of spin and isospin at large $N_c$ | **Known.** |
| Theorem (2) for the odd charge and its use as a test of the multiplet | **New here to our knowledge**, a corollary of the known symmetry. |
| Formula (3) and the numbers | **New here**, a first-order calculation. |
| The superalgebra $su(2\lvert2)$, its representations, and [mechanics with this symmetry](https://arxiv.org/abs/1609.00490) | **Known.** |
| The three operators | **Known** as interpolating fields of the nucleon. |
| The proposition of section 4 and the strengths of the orbital mesons | **New here to our knowledge.** Elementary. |
| The sum of both time orders for a local charge, its channels, formula (6) and Theorem 2 | **New here to our knowledge.** Elementary. No systematic search was made. |
| Partners of antiquarks and diquarks on one source | **Known**: [diquark–antiquark supersymmetry](https://arxiv.org/abs/hep-ph/9912280), [heavy-light hadrons](https://arxiv.org/abs/1504.05112). |
| Use of the algebra for the static endpoint, the table of section 5, relation (1) and the bound (5) | **New here to our knowledge.** A search of abstracts found no earlier use for heavy hadrons. |

**Exit:** reached, as a quantified failure, in the approximation of valence quarks and first-order pions.

* *The current of three quarks of one chirality.* Its multiplet with 64 states needs $r=1$ and $\rho_I+\rho_J=4$. The calculation gives $r=0.30$ to $0.64$ and at most $0.4$ for the sum up to $650$ MeV.
* *Soft channels.* In one time order and up to $650$ MeV the channel with isospin $\frac32$ holds at most five percent of the direct strength at $r=3$ and $9$ for the Lorentz spinors, for soft pions and for the free continuum alike. Operators that reach the strength of the first construction have a direct strength reduced to a few percent by cancellation. The same holds for the lowest D-wave meson and the second construction. The P-wave meson with $j=\frac32$ takes a strength of order one from the Lorentz spinors with the opposite parity, and $0.15$ to $0.72$ from a source of negative parity.
* *The algebra.* The published splittings of $430$ and $635$ MeV exclude an exact multiplet of the clouds. In the approximation of valence quarks the normalization fails as well, for every local operator without derivatives, both parities and any quark condensate.

**What stays open.** The values of $r$, $\rho_I$ and $\rho_J$ on a lattice, for the three operators. A tuned charge on the lowest states, with the third in the D-wave meson. Charges with derivatives, gluon fields or a colour line, and corrections beyond valence quarks. The meaning of the parameter $g$ in QCD.
