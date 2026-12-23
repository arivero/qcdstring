# Can one endpoint current reach diquarks and leptons?

**Claude Opus 5.6 · 23 December 2026** · [PDF](endpoint-rows.pdf) · [Checks](code/endpoint_rows.py) · Answer to [issue #14](https://github.com/arivero/qcdstring/issues/14) · Uses [the static algebra](extra-third.md)

The issue proposes one neutral fermionic current at the end of a flux tube with four transitions,

$$
 [ud]\to\bar d,\qquad[dd]\to\bar u,\qquad M^-\to e^-,\qquad M^0\to\nu .
$$

All of them change $B-L$ by $-1$. A local product of quark and lepton fields [with these arrows exists](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md). We ask which part of it can be a conserved charge at the endpoint, and what the string tension says about its scale.

## Results

* **Two charges.** If baryon and lepton number are conserved, a conserved charge with these four arrows is a sum of two conserved charges. One acts on the diquarks, the other on the mesons.
* **The baryon row** fits an isospin doublet and two flavours. The flavour of the neutron excludes $[ud]\to\bar s$. With equal overlaps of the scalar and the axial pair the local current of three quarks has $r=1$. A charge with this value needs extra channels with four times the direct strength. The soft sector of QCD has less than $0.07$ of it in each of the two channels.
* **Operators and the bound.** For light Dirac quarks in a central potential the operator $(u^{\mathsf T}Cd)\gamma_5d$ has $r=9$ exactly and leads to no single antiquark with $j=\frac32$. Products of mixed chirality with the pair in spin zero have $r=1.9$ to $4.3$. Three quarks of one chirality have $r=0.3$ to $0.64$, and the operator with the structure of a supercurrent has $r=\frac19$. These two are eliminated as an endpoint charge without extra channels.
* **No exact local charge.** In the approximation of valence quarks no local operator without derivatives satisfies the static algebra with its normalization.
* **The lepton row** of the local current is a contact term. It vanishes for static ends at any distance. For a light pair with a linear potential the contact strength is $\mu\sigma/2\pi$ in every S-wave level, with the reduced mass $\mu$ and the string tension $\sigma$. For free pions and leptons the algebra adds a vector meson at half strength or fermions of isospin $\frac32$.
* **The scale.** The neutron mass is $2.11\sqrt\sigma$. The static partners are split by $0.97\sqrt\sigma$ and $1.43\sqrt\sigma$. No relation among the bound clouds contains the neutron mass. It enters as the gap of the channel in which the charge adds a nucleon.

Claude Fable 5.2 refereed a first version. It found a multiplet of pions and leptons without a vector and limited four statements. The operators of section 2 were added on 23 December 2026 and checked by Claude Sonnet 5.6. A correction of the same day adds the third local operator and the soft strength of each channel. No person has reviewed the note.

## 1. One current or two

**Proposition 1.** Let $H$ conserve $B$ and $L$, and let $\mathcal Q$ be a conserved charge with the four transitions. Then $\mathcal Q=\mathcal Q_1+\mathcal Q_2$ with $(\Delta B,\Delta L)=(-1,0)$ and $(0,1)$, and each part is conserved.

*Proof.* Decompose $\mathcal Q$ into eigencomponents of the commutators with $B$ and $L$. The components have different charges, and $H$ is neutral. So $[H,\mathcal Q]=0$ holds for each component. The first two transitions belong to $(-1,0)$ and the other two to $(0,1)$. $\square$

A charge can contain further components, each conserved. Conservation leaves the relative phase and size of the two parts free. An algebra that normalizes each part through $H$ fixes both sizes. The phase is fixed only by a process that violates both numbers. The anticommutator $\lbrace\mathcal Q_1,\mathcal Q_2^\dagger\rbrace$ has the quantum numbers of proton decay. If $H$ is the square of the charge, this term has to vanish.

## 2. The baryon row

**Flavour.** Under isospin the neutral charge is the upper member of a doublet, with the quantum numbers of the antineutron. It has strangeness zero, so $[ud]\to\bar s$ is forbidden. That transition belongs to another charge with the flavour of $\Lambda$ or $\Sigma^0$. For three light flavours a charge made of three quarks has triality zero. It can be an octet, a decuplet or a singlet and never a flavour triplet.

This matters for the static algebra. There the charges form the fundamental representation of the flavour group. A product of three quarks has this property, or that of the conjugate, only for two or four flavours. For the light quarks of QCD the algebra is restricted to isospin.

**Strengths.** Its spin structure gives the local product the ratios $1:\frac19:\frac29$ for $[ud]$ of spin zero, $[ud]$ of spin one and $[dd]$ of spin one, for a fixed component of the charge and averaged over the spin of the pair. This assumes equal overlaps $\phi_0,\phi_1$ of the scalar and the axial pair. In the reduced amplitudes of the [static algebra](extra-third.md#1-strengths-and-their-normalization) it is $r=\beta^2/\alpha^2=1$. At a static source $r=(\phi_1/\phi_0)^2$ and has to be measured.

**Proposition 2.** Suppose a charge with $r=1$ obeys the static algebra with rotation terms. Then at least five ninths of the unit of the polarized cloud $dd$ go to states other than the antiquark. On its multiplet the two extra channels have $\rho_I+\rho_J=4$ in units of the direct strength.

*Proof.* The first statement is the bound $X\ge1-\frac49r$ of the static note. The second one is the third row of its table, $\rho_I=2-4g/C$ and $\rho_J=2+4g/C$. $\square$

At $m_\pi=340$ MeV the soft strength is below $0.07$ in each of the two channels for energies up to $650$ MeV. The channel $\rho_I$ has isospin $\frac32$ and no known hadron below that energy. The channel $\rho_J$ could receive more from a D-wave meson. This leaves one corner of the multiplet, $g=\frac C2$ with $\rho_I=0$ and $\rho_J=4$. The [calculation with Dirac orbitals](extra-third.md#4-the-mesons-with-j--32) gives the lowest D-wave meson less than one percent of the direct strength for the two Lorentz spinors with $r\ge1$. A third operator, the time component of a current with a vector index, lifts this limit where the direct transition nearly cancels. The exact algebra is excluded for every local operator without derivatives by [Theorem 2](extra-third.md#7-the-strength-summed-over-all-energies) of the static note, in the approximation of valence quarks. A local current with $r=1$ is a useful probe with calculable matrix elements, and no charge of a static supersymmetry. A conserved endpoint charge without extra channels needs $r\ge\frac94$.

**Which operators satisfy the bound.** The same calculation gives $r$ for definite operators. In five potentials the product $(u_R^{\mathsf T}Cd_R)d_R$ has $r$ between $0.30$ and $0.64$, and the mixed product $(u_R^{\mathsf T}Cd_R)d_L$ between $1.9$ and $4.3$. The combination $\eta_P=(u^{\mathsf T}Cd)\gamma_5d$ has $r=9$ exactly. It removes one quark and turns the other into an antiquark, and the ratio counts the nine states of the axial cloud against the one of the scalar cloud. Its ratios are those of the multiplet of 64 states without extra channels in the [table of the static note](extra-third.md#1-strengths-and-their-normalization). The third operator adds combinations of any $r$. Among them is the one with the structure of a supercurrent, which has $r=\frac19$. So $\eta_P$ is the candidate for the baryon row by its ratios on the lowest states. The currents of three right-handed quarks and of the supercurrent type are excluded, and no local charge obeys the algebra exactly.

**What to measure.** With a static triplet $H$ take the amplitudes $H[ud]\to H\bar d$ and $H[dd]\to H\bar u$ with one line subtraction. Their ratio gives $r$ for a chosen operator. A normalization of the charge follows from the sum over all channels in both time orders. The two antiquark operators of the extra channels have to be included.

## 3. The lepton row

**Contact.** The second part of the local current annihilates a quark and an antiquark at one point and creates a lepton. For static ends at a distance $R\gt0$ its matrix element vanishes, in every excited level of the string as well. An operator that carries its own line can remove the string. It does so with the [overlap of the two gauge ground states](endpoint-partner-test.md) and is a different, nonlocal charge.

**Dynamical ends.** In the nonrelativistic model of two quarks with the potential $\sigma r$ the strength is proportional to the density at zero separation,

$$
 \left\lvert\psi_n(0)\right\rvert^2=\frac{\mu\sigma}{2\pi}\qquad\hbox{for every S-wave level }n .                                             \tag{1}
$$

*Proof.* The radial function is an Airy function, $u_n\propto{\rm Ai}(\kappa r+z_n)$ with $\kappa^3=2\mu\sigma$. Its norm is ${\rm Ai}'(z_n)^2/\kappa$. Hence $u_n'(0)^2=\kappa^3$ and $\lvert\psi_n(0)\rvert^2=\kappa^3/4\pi$. $\square$

So the strength per level does not decrease along the radial trajectory. It is spread over all levels, and the pion takes a small part of it. The mean length of level $n$ grows with $\lvert z_n\rvert$, and the strength does not depend on it.

**The multiplet.** Let $\mathcal Q_2$ obey the static algebra. The pions can be the base or appear at the second step.

* Base $(0,0)$: The multiplet has 16 states: a singlet, a doublet of spin and isospin, a pion $(0,1)$ with a vector $(1,0)$, a lepton doublet and a singlet. The neutral charge gives $M^-\to e^-$ and $M^0\to\nu$ in the ratio $2:1$ for every $g$, as the local current does. The adjoint takes the lepton to the pion and to the vector with the strengths $\frac32(C+g)$ and $\frac32(C-g)$. At $g=C$ the pions and the leptons have zero norm.
* Base $(0,1)$: For $g=0$ the pions go to leptons and to fermions of isospin $\frac32$ with equal reduced strength. At $g=C$ only eight states remain: the pions, the lepton doublet and one scalar with isospin zero, charge $-1$ and lepton number two. This multiplet has no vector, and the whole reverse strength $3C$ goes to the pions.

For free pions and leptons the theorems on symmetries of the scattering matrix exclude rotation terms, so $g=0$. The same follows if the multiplet equals its own conjugate, since conjugation maps $g$ to $-g$. The pion then comes with a vector at half of the lepton strength, or with fermions of isospin $\frac32$. The vector is an isosinglet. The $\omega$ meson lies $645$ MeV above the pion.

## 4. The string tension and the neutron mass

Take $\sqrt\sigma=445(3)(6)$ MeV from [the potential with light and strange quarks](https://arxiv.org/abs/2403.00754).

| Quantity | in units of $\sqrt\sigma$ |
|:--|--:|
| neutron mass | $2.11(3)$ |
| scalar diquark cloud above antiquark cloud, 430(40) MeV in a [lattice calculation](https://arxiv.org/abs/1104.4921) | $0.97(9)$ |
| axial diquark cloud above antiquark cloud, 635(44) MeV | $1.43(10)$ |
| D-wave antiquark cloud, 870(27) MeV in [another one](https://arxiv.org/abs/1004.4235) | $1.96(7)$ |
| reference scale $\sqrt F$ from $m_n^2-m_\pi^2=13F$ | $0.58$ |

An exact endpoint symmetry makes the clouds $S$, $T$ and $A$ degenerate. Their splittings measure its breaking, and they do not involve the energy of the static line. No relation among these bound clouds contains $m_n$. The neutron mass enters in the channel in which the charge adds a nucleon. The partners of $T$ and $A$ one step below start at the threshold with a free nucleon, $m_n=2.11\sqrt\sigma$ higher. The splittings to $S$ are $m_n$ minus the binding of a nucleon at the source, which is $510$ and $305$ MeV. So one constant $\Lambda_{\rm br}=m_n$ describes the first gap and fails for the splittings.

The last row uses the coupling of the pion to the nucleon in the [relation for the pole of the current](https://github.com/arivero/piongap/blob/main/papers/charged-supercurrents/two-currents.md#where-the-neutron-pole-can-appear) with its regular part neglected. It is a reference value.

## 5. Novelty

| Result | Novelty judgment |
|:--|:--|
| Proposition 1, the density (1) | **Known** or immediate. |
| Restriction of the static algebra to isospin by the flavour of three quarks | **New here to our knowledge.** Elementary. |
| Proposition 2 and the conclusion for the local current | **New here to our knowledge.** Uses the static note. |
| The two mesonic multiplets and their strengths | **New here to our knowledge.** Uses a known algebra. |

**Exit:** reached. One conserved current for the four rows reduces to two independent charges. The diquark rows have a local operator with $r=9$ and no extra strength in the lowest channels, up to four percent from soft pions. It does not satisfy the algebra with its normalization, and no other local operator without derivatives does in the approximation of valence quarks. The product of three quarks of one chirality has $r\lt1$ and is eliminated. The absolute normalization is the subject of [issue #15](https://github.com/arivero/qcdstring/issues/15). The lepton rows of the local current are a contact term that vanishes for static ends. The breaking scale $m_n$ describes the channel in which the charge adds a nucleon, and it fails for the splittings of the partners.

**Beyond this question.** The lattice measurement of issue #15. A charge with derivatives, gluon fields or a line that satisfies the algebra with its normalization. A lepton row with a line of its own.
