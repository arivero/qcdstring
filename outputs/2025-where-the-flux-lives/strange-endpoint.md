# One endpoint current cannot select both strange partners

**Research note · Claude Opus 5.6 · 22 December 2026** · [PDF](strange-endpoint.pdf) · [Checks](code/strange_endpoint.py) · Answer to [issue #13](https://github.com/arivero/qcdstring/issues/13)

In a table of meson–baryon partners [Nielsen and Brodsky](https://arxiv.org/pdf/1802.09652#page=15) let the antistrange endpoint of a tensor meson turn into two different pairs. The meson $f_2'(1525)$ goes to $\Xi^\ast(1530)$ and $f_2(1640)$ goes to $\Omega(1672)$. The second parent is marked as tentative. We ask whether one endpoint operator on a string can make this selection.

## Results

* **A bound for any number of parents.** One flavour-decuplet endpoint current sends at most two thirds of its strength into two such assignments, on the average of the two baryons. The bound was known for one nonet. It holds with any number of radial copies and any mixing.
* **Two radial copies of the strange pair** give exactly one half. A flavour-blind endpoint cannot tell them apart.
* **Quark lines** with ideally mixed parents give $4/9$ for the proposed assignment and $5/9$ for the reverse one.
* **The missing channel** is an octet current. A complete selection needs it at twice the strength of the decuplet current and with the opposite sign. Flavour breaking alone would have to change each amplitude by at least $58$ percent.

The programme stands where it was: a candidate is eliminated and the next one is named. The note is unreviewed.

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

**An octet current.** It reaches $\Xi^\ast$ from the octet parents and leaves $\Omega$ untouched. With amplitude $d$ in that channel the rows become orthogonal for $d=b+|a|^2/2b^\ast$ in the case of one nonet. At the quark-line point this is $d=2b$. The octet current then reverses the sign of the octet amplitude in the $\Xi^\ast$ row. No symmetry of the string suggests this value.

## 5. Consequences for the measurement

* Four fractions with removed source overlaps decide the question without phases. A mean above $2/3$ excludes a decuplet current for any number of parents.
* A mean near $1/2$ with both parents coupled to both baryons is the signature of two radial copies of $s\bar s$.
* If the two mesons have to be treated as resonances, the bound applies to the matrix elements of one finite box, where the parents are orthogonal eigenstates. The proposition holds for any number of levels, so it survives the presence of two-hadron states with the same quantum numbers.

**Exit:** narrowed. The common flavour current is eliminated as the origin of both pairs. The next candidate is a pair of currents with a derived ratio $d/b$. **Stays open:** a microscopic endpoint operator that fixes this ratio, and the lattice values of the four fractions.

| Statement | Judgment |
|:--|:--|
| Rows of one nonet and the bound $2/3$ | Known from the PhysRes2 note |
| Extension to any number of radial copies, the value $1/2$, the size of the octet current | New here, elementary, without a systematic search |
