# One backtrack in the tuned string-breaking gap

**26 December 2026 · Supplement to [the one-flavour calculation](paper.md#13-limits-of-the-expansion-and-a-next-coefficient)** · [Local calculation](backtrack.py) · [Symbolic checks](check_backtrack_formula.py) · [Independent colour resolvents](check_nlo_fock.py) · [PDF](backtrack.pdf)

In the static one-dimensional open chain of [issue 17](https://github.com/arivero/qcdstring/issues/17), put $R=2k+1$, $d=4K/3$ and minimize over $b=2m$ near $Rd$. The first correction is
$$
 \Delta_R=\frac{2|t|}{\sqrt3(k!)^2}
 \left(\frac{|t|}{2d}\right)^{2k}
 [1+c_R(t/K)^2+O_R((t/K)^4)] .
$$
Here $c_1=79/864$. For $R\ge3$ let $H_k=\sum_{l=1}^k 1/l$. Then
$$
 \boxed{c_R=C(R)-\frac{9(2R-3)}{16R(2R+3)}H_k}
$$
where
$$
\begin{aligned}
 C(R)={}&-\frac{21}{4(4R+5)}+\frac{3}{2(4R+5)^2}
 +\frac{9}{4(2R+3)}+\frac{45}{16(2R+3)^2}\\
 &+\frac{27}{32(R+1)}+\frac{45}{32(R+1)^2}
 +\frac{3}{64(R-1)}-\frac{3}{32(R-1)^2}
 -\frac{45}{64R}+\frac{9}{64R^2}.
\end{aligned}
$$
In particular $C(R)=45/(32R^2)+O(R^{-3})$. The relative coefficient is
$-9(\log(R/2)+\gamma_{\rm E})/(16R)+O(\log R/R^2)$.
This is the large-distance limit of a coefficient. Its derivation takes small hopping at fixed $R$ first.

## 1. Removing the displacement of the minimum

Use $K=1$ below. Let $T$ be the unit hop, $N$ the odd occupation, $P$ the unperturbed doublet and $G=(1-P)(Rd-H_0)^{-1}(1-P)$ on its complement. Write $s,h$ for the string and screened vectors of [equation (2)](paper.md). Set
$$
 A=\langle s,TGTs\rangle,\qquad B=A-\langle h,TGTh\rangle,
 \qquad L_j=\|GTj\|^2\quad(j=s,h).
$$
Use the analytic two by two Hamiltonian obtained by projecting the two basis vectors on the isolated spectral plane and orthonormalizing by the positive inverse square root of the overlap matrix. Denote its diagonal difference by $D$ (screened minus string) and its real off-diagonal by $X$. Hopping parity makes $D$ even and $X$ odd in $t$. Across each cut the off-diagonal requires net transport one. This count also applies to products of spectral projections by their resolvent expansion, so $X=O(t^R)$.

At $t=0$, $\partial_bD=1$. The diagonal crossing has $b_c=Rd+Bt^2+O_R(t^4)$ and common energy $E_c=Rd+At^2+O_R(t^4)$. Minimize the analytic square $D^2+4X^2$. Its derivative gives $D=-4X\partial_bX/\partial_bD$ at the minimum, which is unique locally by the positive second derivative at zero hopping. For $R\ge3$ the shift from $b_c$ is $O_R(t^{2R})$ and affects the gap only at relative order $t^{2R}$. For $R=1$ the leading off-diagonal $t/\sqrt3$ is independent of $b$, so the displacement is $O(t^4)$. A trial $b=d+\beta t^2$ would add $3(\beta-B)^2/8$ to the one-bond relative coefficient. At larger separations leaving the fourth-order detuning in place can contaminate even the leading splitting. In the following calculation the centre is tuned to all orders. Only its first displacement enters the relative coefficient.

One independent evaluation uses the energy-dependent complementary resolvent. In its leading path replace each $G$ by $G+zG(BN-A)G$ and call the resulting off-diagonal coefficient $g(z)$. The extra-hop term is the same complementary sum with $R+2$ hops. The leading diagonal energy derivatives are $-t^2L_j$. Thus the linearized two-level secular equation divides the mixing by $\sqrt{(1+t^2L_s)(1+t^2L_h)}$. Equivalently, writing $j_l=(GT)^lj$, the three terms for the relative correction are
$$
 \frac{\langle s_{k+1},T h_{k+1}\rangle}{g(0)}
 +\frac{g'(0)}{g(0)}
 -\frac{L_s+L_h}{2}.
$$
The second argument below recovers the normalization and tuning terms from the boundaries of an ordered integral. At one bond direct contraction gives $A=-8/9$, $B=-7/18$, $L_s=8/27$, $L_h=3/16$. The three terms are $1/3,0,-209/864$.

## 2. Two disconnected loops and a local integral

For $R\ge3$ assign positive one-hop weights $s_j,h_j$ to the two states at each bond $1\le j\le R$. From the singlet, octet, conjugate fundamental and sextet projections of [section 5](paper.md#5-where-to-tune-the-mass), with $a=(R-1)d$,
$$
 s_o=\frac1{3a}+\frac8{3(a+3)},\qquad
 s_e=\frac1{Rd}+\frac2{a+10/3},\qquad
 h_j=(3-\mathbf1_{j=1}-\mathbf1_{j=R})h_0,\quad h_0=\frac1{(R+1)d}.
$$
Here $s_j=s_o$ or $s_e$ by parity. Replacing each energy denominator by its square gives the corresponding contributions to $L_s,L_h$. We have $A=-\sum s_j$ and $B=\sum(h_j-s_j)$.

For an auxiliary duration $T_0$ expand $\langle h|\exp[-(H-E_c)T_0]|s\rangle$ at fixed $R$. Take the coefficient of $T_0$ in the large-duration polynomial at each of orders $R,R+2$. Excited exponentials decay, with all cutoff Taylor derivatives, by isolation. The two spectral-plane end factors are the square root of the overlap matrix. Its diagonal entries are $1-t^2 L_j/2+O_R(t^4)$ by the first-order complementary vectors. Its off-diagonal starts at order $R$. The doublet exponential has linear coefficient minus the off-diagonal matrix at the exact crossing, with no diagonal term. The ratio of the two linear coefficients is therefore $c_R-(L_s+L_h)/2$. In particular no replacement of the true minimum by a bare truncated detuning enters the calculation.

For a minimal history put $\sigma_j=(-1)^{j+1}$ and $e_j=(R\sigma_j-1)d$. Its event times $t_j$ obey the alternating inequalities of [section 4](paper.md#4-the-integral-over-the-order-of-the-hops). Its weight is proportional to $\exp(\sum e_j t_j)$. The extra orders have a single repeated bond. Subtract from these histories the following **independent** loops on each such bond $j$, using a labelled primary hop at $t_j$.

* On the string side insert an independent out-and-back before $t_j$. A one-hop state of norm squared $w$ and excess $E$ contributes $w[t_j/E-(1-e^{-Et_j})/E^2]$ after integrating its two times.
* On the screened side insert the corresponding loop after $t_j$, replacing $t_j$ by $T_0-t_j$.

These subtraction histories allow intervening neighbours even if the actual fermion hop would be blocked. Add the integrals just given back to the minimal history. The shift of energy and mass contributes $AT_0-B(T_0-\sum\sigma_j t_j)$. The terms proportional to $T_0$ in the integrand cancel. The endpoint exponentials have bounded integrated contributions after factoring out the leading ordered weight, so they give no linear term. The two constant pieces give $-L_s-L_h$. Restoring the spectral-plane normalization leaves $-(L_s+L_h)/2$.

The remaining first moment is $\sum_j(s_j-h_j+B\sigma_j)t_j$, whose coefficients sum to zero. The adjacent time differences are independent signed exponentials after quotienting time translation, with mean $1/\sum_{j\le i}e_j$ for $t_{i+1}-t_i$. Summing by parts and pairing opposite ends gives
$$
 F_{\rm time}=-\frac{k}{d}(6h_0-s_o-s_e)+\frac{h_0}{d}H_k .
$$
There is no contribution from lost duration at the two ends: the translation-independent moment has integrable absolute first moment, and the length available for translation divided by $T_0$ tends to one.

## 3. The finite rule for the connected part

Remove all time differences outside the repeated bond and its immediate neighbours. Their integrals cancel against the leading path. The events left are $1,2,3$ on $j$ in this order and one event on each existing neighbouring bond, denoted left and right. The three possible words of hop directions are $++-,+-+,-++$. Set $v$ equal to the intermediate Casimir after the first event. It can be $0,3$ for a right hop and $4/3,10/3$ for a left hop. Immediately before the last right hop the flux must be fundamental to finish in the singlet. Before a last left hop it must be conjugate fundamental. Thus the second intermediate Casimir is always $d$.

For a word $(w_1,w_2,w_3)$ the three energy increments are
$$
 \sigma_j w_1 Rd+v-d,\quad \sigma_j w_2 Rd+d-v,\quad
 \sigma_j w_3 Rd-d .
$$
The left neighbour receives the sum of all earlier spatial increments $\sum_{i<j} e_i$ and the right receives $\sum_{i>j} e_i$. Call these $l,r$. They vanish at an absent neighbour. This assignment follows by writing each integrated-out time as its adjacent time plus the difference variable. The remaining integrand depends only on the relative order of these at most five events. Its coefficient is the signed colour contraction divided by the leading one, minus any independent loop coefficient for that order.

For clarity, the following algorithm specifies all coefficients without a symbolic fit.

1. For an even central bond use the middle bond of a three-bond chain. For an interior odd bond use the middle of five, crossing the two outer odd bonds first. For an endpoint use the corresponding end of three. Indeed only the one-hop neighbouring bonds touch a central site. The more distant one-hop operators commute with all the central hops and their cut projector. Moving them up to their adjacent events and contracting from the ends fixes one transported colour on each shortened tail. At each eliminated full or empty site the incoming and outgoing indices coincide by the final occupation. Their signs multiply the leading and repeated words identically. Equivalently the prefix generator acting on a shortened tail is the generator on its one free colour index by the intertwining identity for a colour-singlet hop. Removing two sites therefore preserves the normalized contraction and the initial occupancy at the retained end.
2. On these short chains act with the actual signed Fock hops in chronological order. After the first central event insert $(C_j-v')/(v-v')$ for the other possible eigenvalue $v'$, using the prefix Casimir $C_j$. The second projection is automatic by the final bra. The other cuts carry their initial or final representations because they are crossed only once. The leading contraction has magnitude three before the common external normalization.
3. For an independent string loop the primary is event 3. If its alternating inequalities with both neighbours hold, subtract the numerator weights of $s_j$ with their indicated first Casimirs, using $+-+$ for odd and $-++$ for even. For the screened loop the primary is 1. Subtract $h_j/h_0$ in the $v=0$ term using $++-$ for odd and $+-+$ for even, again testing only the primary inequalities.
4. Combine identical terms **before** dividing. The zero-cost intervals at an intermediate return to the original doublet cancel at this stage. In each remaining order multiply the coefficient by $|l|,|r|$ for the neighbours present and divide by every nonfinal partial sum of the ordered increments. This integrates the positive time gaps and divides by the two remaining leading gap integrals. The prefix costs are strictly positive. [The rational check](check_backtrack_formula.py) verifies this on the entire domain by substituting the two nonnegative integer distances from the ends at fixed parity into each affine cost.

There are 16, 20 and 4 surviving terms for an interior odd, interior even and endpoint bond. Summing the orderings gives
$$
\begin{aligned}
 L_o(j)&=\frac{108R-81}{16(R-1)(R+1)(4R+5)}
 -\frac9{16(R+1)}\left(\frac1{j-1}+\frac1{R-j}\right),\\
 L_e(j)&=\frac{54R+27}{16R(R+1)(2R+3)}
 -\frac{9(2R-3)}{16R(2R+3)}
 \left(\frac1j+\frac1{R+1-j}\right),\\
 L_{\rm end}&=\frac{9(4R-7)}{8(R-1)(R+1)(4R+5)} .
\end{aligned}
$$
Sum these over bonds and add $F_{\rm time}-(L_s+L_h)/2$. The odd harmonic sum $H_{k-1}$ combines with the time moment to leave a rational term. The even bonds give the surviving harmonic number in the boxed result. This computation uses the full octet and sextet even though the final answer has only one harmonic sum.

## 4. Independent checks and range

The [independent complementary-resolvent code](check_nlo_fock.py) uses a heavy fermion at each end and polynomial projection on the possible representations of every crossed cut. It checks the three separate columns of the issue through seven bonds. The two calculations have different decompositions of the first two columns, and agree on the sum.

| $R$ | $c_R$ |
|---:|---:|
| 1 | $79/864$ |
| 3 | $-1775/1331712$ |
| 5 | $-3147433/54080000$ |
| 7 | $-266282803/3509209088$ |
| 9 | $-608799707/7591127040$ |
| 11 | $-1481645819/18593344000$ |

The eleven-bond value was [registered](../../PREDICTIONS.md) from the local formula before its independent colour-resolvent check. Run the following in this directory.

```sh
python3 backtrack.py
python3 check_backtrack_formula.py
python3 check_nlo_fock.py 1 3 5 7 9 11
```

Only the middle program needs SymPy. The checks use exact rational arithmetic for the coefficients.

**A conservative joint regime.** For fixed $R$ analyticity of the isolated doublet suffices. For a rough uniform estimate take $|t|/K<\rho_R=c/R^2$ with a sufficiently small absolute $c$, and temporarily set $K=1$. On a fixed isolation contour the resolvent series converges for $R(|b-Rd|+|t|)$ small by the norms in section 2 of the paper. The reduced matrix relative to $Rd$ is bounded independently of $R$ there, using the contour with the central energy subtracted. Its diagonal difference is $(b-Rd)+O(R^2|t|^2)$, with $b$ derivative error $O(R^3|t|^2)$ by Cauchy on the larger $b$ disk. The off-diagonal is $O((C R |t|)^R)$ by the cut count and Cauchy. On $|b-Rd|=c'/R$ these bounds and the derivative of the squared splitting give one simple zero inside by comparison with $2(b-Rd)$ for small enough $c$. Thus the stationary branch is analytic throughout the smaller hopping disk. For large $R$ the ratio $D/X=-4\partial_bX/\partial_bD$ on that branch has a removable continuation wherever $X=0$. The signed half gap $X\sqrt{1+4(\partial_bX/\partial_bD)^2}$ is bounded there. Finitely many small sizes can be handled by decreasing $c$.

Writing $g_R=1/[\sqrt3(2d)^{R-1}(k!)^2]$ with $K=1$, the relative tail after $c_R t^2$ is therefore $O(|t|^4/(g_R\rho_R^{R+4}))$ for $|t|\le\rho_R/2$. For example $|t|^2=o(|c_R|g_R\rho_R^{R+4})$ suffices for the tail to be smaller than the correction at growing $R$. This is a sufficient regime with a very large loss. The coefficient by itself gives no control at fixed nonzero hopping as $R$ grows. The continuum trajectory, the source-free spectrum and the four-dimensional string question remain separate.
