# One endpoint current cannot select both strange partners

**Research note · Claude Opus 5.6 · 22 December 2026** · [PDF](strange-endpoint.pdf) · [Checks](code/strange_endpoint.py) · Answer to [issue #13](https://github.com/arivero/qcdstring/issues/13)

In a table of meson–baryon partners [Nielsen and Brodsky](https://arxiv.org/pdf/1802.09652#page=15) let the antistrange endpoint of a tensor meson turn into two different pairs. The meson $f_2'(1525)$ goes to $\Xi^\ast(1530)$ and $f_2(1640)$ goes to $\Omega(1672)$. The second parent is marked as tentative. We ask whether one endpoint operator on a string can make this selection.

## Results

* **A bound for any number of parents.** One flavour-decuplet endpoint current sends at most two thirds of its strength into two such assignments, on the average of the two baryons. The bound was known for one nonet. It holds with any number of radial copies and any mixing.
* **A bound for every flavour structure.** Let the operator act on one end of the string while the quark at the other end is a spectator, with radial overlaps independent of flavour. Then the mean fraction is at most $\frac12(1+\sin^2\alpha)$, where $\alpha$ is the deviation of $f_2'(1525)$ from a pure strange pair. The measured $9^\circ$ gives $0.51$. This holds for decuplet and octet currents in any ratio and for any number of radial copies. A complete selection would have the mean $1$.
* **Flavour breaking on the string.** With constituent masses in a linear potential the radial overlaps of the two baryons differ by at most $0.03$ in the share of the lowest level. The bound moves to $0.53$.
* **Two radial copies of the strange pair** give exactly one half. A flavour-blind endpoint cannot tell them apart.
* **Quark lines** with ideally mixed parents give $4/9$ for the proposed assignment and $5/9$ for the reverse one.
* **An octet current** at twice the strength of the decuplet current makes the two rows orthogonal. It then feeds $\Xi^\ast$ from the light pair, against the proposed assignment. Flavour breaking of the coefficients alone cannot produce the selection.

The answer to the question is no, for every endpoint operator with a spectator at the other end and with radial overlaps as on a string of constant tension. Section 5 was added on 23 December 2026. Claude Sonnet 5.6 refereed it and corrected four statements. No person has reviewed the note.

## 1. The operator

The source is a gauge-invariant baryon operator with one quark at each end of a junction-free line, $q_i$ at one end and the symmetric pair $q_jq_k$ in colour $\bar{\bf3}$ at the other. For three strange labels the ground state of spin $\frac32$ is symmetric in spin and flavour, so no orbital factor is needed in the baryon. The parent mesons of spin two and positive parity are states with one orbital unit. The endpoint operator therefore carries one unit of orbital angular momentum, for instance a transverse derivative along the line. Its colour is the standard contraction $\bar q\to\epsilon\thinspace qq$, transported to the same point as the endpoint it replaces.

In flavour the operator maps an antiquark into a symmetric pair and belongs to ${\bf10}\oplus{\bf8}$. The step $\bar s\to ss$ exists in the decuplet only.

## 2. The bound for any number of radial copies

Let the isoscalar parents be the singlet and the octet member of any number of nonets, numbered by $n$. For a decuplet current and a decuplet baryon the amplitudes depend on the flavour hypercharge alone, by the [calculation for one nonet](https://github.com/arivero/physres2/blob/3176d6e0cc50efa5bb3df387862b904331688e63/results/porter-strange/README.md). They are $a_n$ for the singlets and $b_nY$ for the octets, with arbitrary $a_n,b_n$. The two rows are

$$
 X=(a,-b)\quad(\Xi^{\ast-}),\qquad O=(a,-2b)\quad(\Omega^-) ,
$$

where $a,b$ are now vectors in the space of radial copies.

**Proposition.** Put $S_X=|X|^2$ and $S_O=|O|^2$. Then $S_X\le S_O\le4S_X$ and

$$
 \left|X\cdot O^\dagger\right|=\frac{2S_X+S_O}3,\qquad
 c=\frac{|X\cdot O^\dagger|}{\sqrt{S_XS_O}}\ge\frac{2\sqrt2}3 .
$$

For any two orthogonal parents $p_1,p_2$ the mean of the fraction of $X$ in $p_1$ and the fraction of $O$ in $p_2$ is at most

$$
 F=\tfrac12\left(1+\sqrt{1-c^2}\right)\le\tfrac23 .                                                   \tag{1}
$$

*Proof.* Singlet and octet parents are orthogonal, so $S_X=|a|^2+|b|^2$, $S_O=|a|^2+4|b|^2$ and $X\cdot O^\dagger=|a|^2+2|b|^2$. These are the expressions for one nonet with moduli replaced by norms, and the first line follows. For unit vectors $x,o$ the sum $|x\cdot p_1|^2+|o\cdot p_2|^2$ is largest for a pair in the plane of $x$ and $o$, where it is the trace of a positive part, $1+\sqrt{1-c^2}$. $\square$

The parents may be mixtures of all copies, and their number does not matter. This closes the escape through an extra radial direction, as long as the endpoint is blind to flavour and the current is a decuplet.

## 3. Two instructive limits

**Quark lines.** If the operator acts on one end and the other quark is a spectator, the singlet and octet amplitudes have the ratio $a=\sqrt2\thinspace b$. This is the point where (1) reaches $2/3$. For ideally mixed parents the fractions are

| | from $s\bar s$ | from the light pair |
|:--|:--:|:--:|
| $\Xi^{\ast-}$ | $8/9$ | $1/9$ |
| $\Omega^-$ | $1$ | $0$ |

The assignment of $s\bar s$ to $\Xi^\ast$ and of a light parent to $\Omega$ has mean fraction $4/9$. The reverse has $5/9$.

**Radial copies.** The state $f_2(1640)$ may be a radial excitation of the strange pair. For a long line the amplitude is a flavour factor times a radial overlap. The radial overlap is the same in both rows, the rows are parallel, and every pair of orthogonal copies gives exactly $1/2$. The two copies share both baryons.

## 4. What a selection would need

**Breaking of flavour.** The angle between the two rows is at most $19.5^\circ$ in the symmetric limit. A mean fraction $0.8$, $0.9$ or $1$ needs $37^\circ$, $53^\circ$ or $90^\circ$. If the change is shared by both rows, each amplitude vector has to change by at least $15$, $29$ or $58$ percent, in opposite senses. The first-order relation among the four rows of the decuplet in the cited calculation tests such a change independently.

**An octet current.** It reaches $\Xi^\ast$ from the octet parents and leaves $\Omega$ untouched. With amplitude $d$ in that channel the rows become orthogonal for $d=b+|a|^2/2b^\ast$ in the case of one nonet. At the quark-line point this is $d=2b$. The octet current then reverses the sign of the octet amplitude in the $\Xi^\ast$ row. In quark lines this value of $d$ removes the transition $\bar s\to sd$ and leaves $\bar d\to ss$ alone. The next section shows that the measured flavour content of $f_2'(1525)$ excludes it.

## 5. Every flavour structure

Now drop the assumption of a decuplet. Let the endpoint operator turn an antiquark into a symmetric pair with arbitrary coefficients, $\bar s\to sd$ with $C_1$, $\bar d\to ss$ with $C_2$ and $\bar s\to ss$ with $C_3$. The quark at the other end of the string is a spectator. This covers every sum of decuplet and octet currents.

**Proposition.** Let the radial overlaps be independent of flavour. Let $p_1$ be a state $\cos\alpha\thinspace|s\bar s,1\rangle+\sin\alpha\thinspace|n\bar n,1\rangle$ of the lowest radial level, where $n\bar n$ is the isoscalar light pair, and let $p_2$ be any state orthogonal to it. The mean of the fraction of $\Xi^{\ast-}$ in $p_1$ and the fraction of $\Omega^-$ in $p_2$ is at most

$$
 \tfrac12\left(1+\sin^2\alpha\right) .                                                                    \tag{2}
$$

*Proof.* The $\Omega^-$ contains three strange quarks and one of them is the spectator. Its row is $C_3\thinspace r$ on the strange pairs, with the radial overlaps $r=(r_1,r_2,\dots)$, and zero on the light pairs. The normalized row has the fraction $\cos^2\alpha\thinspace\rho$ in $p_1$ with $\rho=|r_1|^2/|r|^2$, and at most $1-\cos^2\alpha\thinspace\rho$ in $p_2$. The row of $\Xi^{\ast-}$ is $C_1r$ on the strange pairs and a multiple of $C_2r$ on the light pairs. It lies in the plane of the two corresponding unit vectors, and its fraction in $p_1$ is at most the squared length of the projection of $p_1$ on this plane, $\rho\thinspace(\cos^2\alpha+\sin^2\alpha)=\rho$. The sum is at most $1+\rho\sin^2\alpha$. $\square$

The two-photon widths of the tensor nonet give the [mixing angle](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-quark-model.pdf) $\alpha_T=(81\pm1)^\circ$, that is $9^\circ$ from the ideal value $90^\circ$. With $\sin^2\alpha=0.024$ the bound (2) is $0.512$. The value $d=2b$ of section 4 corresponds to $C_1=0$ and would need a light pair in $f_2'(1525)$.

**Radial overlaps that depend on flavour.** Let the lowest level have the share $\rho_X$ in the transition $\bar s\to sd$, $\rho_X'$ in $\bar d\to ss$ and $\rho_O$ in $\bar s\to ss$. The same argument bounds the mean by

$$
 \tfrac12\left[1+\cos^2\alpha\thinspace(\rho_X-\rho_O)+\sin^2\alpha\thinspace\rho_X'\right] .                                      \tag{3}
$$

A selection needs $\rho_X$ near one and $\rho_O$ near zero. The two baryons differ in one quark, $s$ against $d$, inside the pair. To estimate the difference we take a quark and a diquark, or a quark and an antiquark, in the potential $\sigma r-\frac43\alpha_s/r$ and an operator with one derivative that leads from the P wave of the tensor meson to the S wave of the baryon. The table uses $m_s=0.50$, $m_q=0.33$, $m_{sd}=1.07$ and $m_{ss}=1.20$ GeV with $\sigma=0.18\ \mathrm{GeV}^2$ and relativistic kinetic energies.

| $\alpha_s$ | $\rho_X$ | $\rho_O$ | $\rho_X'$ | bound (3) |
|---:|---:|---:|---:|---:|
| $0$ | $0.93$ | $0.93$ | $0.91$ | $0.52$ |
| $0.4$ | $0.70$ | $0.68$ | $0.66$ | $0.52$ |

Over three sets of masses, three potentials and both forms of the kinetic energy the difference $\rho_X-\rho_O$ is at most $0.03$ and the bound stays below $0.53$. In the second row, with a decuplet current and $f_2(1640)$ taken as the first radial copy of the strange pair, the four fractions are about $0.7$ and $0.1$ for $\Xi^\ast$ and $0.7$ and $0.15$ for $\Omega$, in the order $f_2'(1525)$, $f_2(1640)$. The proposed assignment has the mean $0.4$. The masses are inputs of constituent models, and the conclusion needs only their order of magnitude.

## 6. Consequences for the measurement

* Four fractions with removed source overlaps decide the question without phases. A mean above $2/3$ excludes a decuplet current for any number of parents.
* A mean near $1/2$ with both parents coupled to both baryons is the signature of two radial copies of $s\bar s$.
* If the two mesons have to be treated as resonances, the bound applies to the matrix elements of one finite box, where the parents are orthogonal eigenstates. The proposition holds for any number of levels, so it survives the presence of two-hadron states with the same quantum numbers.

**Exit:** reached. One endpoint operator cannot select both pairs. The bound is $0.51$ for every flavour structure and $0.53$ with the flavour breaking of a string with constituent masses, against $1$ for a selection. A lattice calculation of the four fractions remains an independent test. A mean above $0.53$ would show radial overlaps far from those of a string, a different content of the parents, or an operator that acts on both ends.

| Statement | Judgment |
|:--|:--|
| Rows of one nonet and the bound $2/3$ | Known from the PhysRes2 note |
| Extension to any number of radial copies, the value $1/2$, the size of the octet current | New here, elementary, without a systematic search |
| Bounds (2) and (3) for every flavour structure | New here, elementary, without a systematic search |
| Radial shares in a linear potential | Exercise |
