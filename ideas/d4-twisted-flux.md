# Electric flux and the vacuum angle on the compactified D4 cigar

**Contemporary calculation, 12 December 2026.** [Issue 11](https://github.com/arivero/qcdstring/issues/11) · [P46](https://github.com/arivero/qcdstring/commit/b29b4cc) · [Branch prediction](https://github.com/arivero/qcdstring/commit/88de5c2) · [Calculation](../numerics/d4_twisted.py) · [Printout](../numerics/d4_twisted.txt)

One unit of magnetic twist changes **which object carries the electric flux**. A sector labelled by $k$ needs $k+j$ units of oriented string winding modulo $N$ on vacuum branch $j$. For $k=-1$ a change of vacuum can replace the whole string. We derive the projection from the finite three-form algebra on the M-theory torus, and minimize the membrane area at fixed winding. In the leading homogeneous saddle and probe approximation the wide-box gap inherits the ordinary string tension near zero angle. Close to $\theta=\pi$ the same conclusion fails in one orientation, in an angular interval shrinking as the inverse transverse area.

The normalized second and fourth derivatives on the wide branch are
$$
 -N^2 D_1''(0)/D_1(0)=4a^2,\qquad
 \frac{D_1(0)D_1^{(4)}(0)}{[D_1''(0)]^2}=\frac92,
 \qquad a=\frac{\lambda_4}{4\pi^2}.
$$
Together with $D_2/D_1\to2$ they test the mechanism in [P43](twisted-flux-response.md). The two calculations apply to distinct dynamical regimes. Our result concerns the strongly coupled compactification with its extra modes. The matching to pure Yang–Mills with four colours still requires a lattice measurement.

## The box and the competing fillings

Take a rectangular spatial three-torus with sides $L_1,L_2,L_3=L$, transverse area $A_\perp=L_1L_2$ and Euclidean time period $\beta$. Use periodic spin structure on these spatial cycles, the ordinary thermal trace, and send $\beta$ to infinity. The auxiliary D4 circle $x^4$ of period $2\pi/M$ has antiperiodic fermions, where $M=M_{\rm KK}$. The M-theory circle has period $2\pi R_y$ with $R_y=g_s\ell_s$, and periodic fermions. Take the spatial cycles long and confine the discussion to the soliton with the auxiliary circle capping off. The Neveu–Schwarz two-form has a fixed flat centre holonomy through the 12 torus. We will also turn on temporal twists and then Fourier project. There is no fundamental matter that could terminate a unit string.

Use the background of [Bigazzi, Cotrone and Sisca, equations (2.3)–(2.10), (3.8) and (3.29)](https://arxiv.org/pdf/1506.03826#page=5), with the branch integer reversed relative to their $k$. Write
$$
 \lambda_4=2\pi g_sN\ell_s M,\quad R^3=\pi g_sN\ell_s^3,\quad
 \theta_j=\theta-2\pi j,\quad \Theta_j=a\theta_j/N .
$$
Here $\lambda_4$ is the coupling in the tension convention of [QCDS-99/S1](../outputs/1999-string-at-the-tip/paper.md). The coupling called $\lambda$ in the background paper is twice $\lambda_4$. Its classical energy density on a branch is an input,
$$
 f(\theta_j)=-F(1+\Theta_j^2)^{-3},\qquad
 F=\frac{2N^2\lambda_4 M^4}{3^7\pi^2}.
 \tag{1}
$$
This is the homogeneous on-shell action density continued to a flat torus by translation invariance. Its normalization matters when comparing branches. The branch construction and the interpretation of the wrapped D6 as a domain wall originate in [the large-colour vacuum-angle solution](https://arxiv.org/abs/hep-th/9807109).

In angular coordinates $\phi=Mx^4$ and $\psi=y/R_y$ of period $2\pi$, write the asymptotic torus connection in the form $d\psi-(\theta/2\pi)d\phi$. In the regular chart of branch $j$ the circle coordinate is $\psi_j=\psi-j\phi$, and the connection at infinity is $d\psi_j-(\theta_j/2\pi)d\phi$. At the cap its potential goes to zero in this chart. Consequently it is the integral cycle $c+j y$ which bounds the disk, where $c$ means a turn in $\phi$ and $y$ a turn in $\psi$. This is a statement about the filling. The horizontal line at infinity of a connection with generic holonomy need not be a closed cycle. All the indicated meridians have the bounding spin structure.

In the family of flat boundary tori filled by planar eleven-dimensional solitons, the shortest bounding cycle favours the most negative action. This follows by scaling the AdS soliton radius with the inverse contractible period, giving an action density proportional to minus the inverse sixth power of that period in six boundary dimensions. In particular a cycle $p c+j y$ has squared period $(2\pi p/M)^2+R_y^2(2\pi j-p\theta)^2$ in the asymptotic metric after stripping the common warp. For $p=1$ the relative sixth power gives precisely (1). When $R_yM=\lambda_4/(2\pi N)$ is small, cycles with $|p|\ge 2$ are longer by order one near the principal minimum. Cycles with additional spatial winding are also longer in the box used here, and a time meridian is disfavoured as $\beta\to\infty$. A purely spatial or M-theory circle has the wrong spin structure to cap off by itself. A finite number of flux tubes of cost $O(\lambda_4 M^2 L)$ cannot offset an order-$N^2$ extensive difference of vacuum densities in a wide box.

We retain the nearby $p=1$ fillings and their oriented string sectors. The competition *within* this family occurs at order $N^0$ in the vacuum density for fixed $\theta_j$, so one must do the electric projection before choosing a vacuum for each energy. We neglect tunnelling of domain walls, string splitting and backreaction in this approximation. We assume the confining branch is gapped in the bulk and has no further degenerate topological sector carrying electric flux. We will indicate where additional low states could change the answer.

## A phase from the shrinking cycle

The order-$N$ centre field can be represented by a three-form holonomy of the M-theory lift on a product of an ordinary two-cycle and the $y$ circle, or by the dimensionless fundamental-string two-form holonomy after reduction. For the discrete flux in brane constructions see [Guralnik, sections 1–3](https://arxiv.org/pdf/hep-th/9903014#page=2). For this computation we use the six-dimensional boundary polarization of [Witten, section 4, equations (4.1)–(4.3)](https://arxiv.org/pdf/hep-th/9812012#page=28). The $N$ units of four-form flux on $S^4$ give the level-$N$ topological action $-iN\int C\wedge dC/(4\pi)$ in the seven-dimensional bulk, with $C$ in membrane holonomy units. Quantizing this term gives a finite Heisenberg algebra on the boundary three-cycles. Only its flux sector is used below. Local massive fields can be integrated separately at the homogeneous saddle. The flat boundary data have zero local field strength, so there is no classical local stress from this deformation.

Let $X=T^4$ comprise Euclidean time and the three physical spatial coordinates. Use the paired components $H^2(X,\mathbb Z_N)$ on each circle of the extra two-torus. The other components of $H^3(X\times T^2,\mathbb Z_N)$ are symplectically orthogonal to these and carry no source in this test. Write $(b_1,b_2)=\int_X b_1\smile b_2$ using integral lifts, and $\zeta=\exp(2\pi i/N)$. In the polarization fixing the centre background $B$ of the simply connected theory, a $y$ holonomy acts by multiplication and the other holonomy acts by translation,
$$
 [Y(x)\Psi](B)=\zeta^{(x,B)}\Psi(B),\qquad
 [P(x)\Psi](B)=\Psi(B+x).
$$
The phase in their commutator is $\zeta^{(x,x')}$ for $P(x)$ and $Y(x')$. $x$ is the dual of an ordinary two-cycle. The flat data of interest have periods $2\pi B/N$ and hereafter $B$ denotes the discrete class. We take the quadratic refinement $\mathfrak q(B)=(B,B)/2\bmod N$. Integral lifts exist on $T^4$ and changing a lift by $N z$ changes this half-square by $N(B,z)+N^2(z,z)/2$, divisible by $N$ since the torus intersection lattice is even. This prescription and the assignment of zero electric label to the untwisted $j=0$ vacuum fix our background counterterm convention. We can restrict to even $N$ for the large-colour sequence.

On an empty cap the holonomy on a bounding cycle acts trivially in the flat topological sector. For $c+j y$ the corresponding commuting operators have the representation
$$
 [P_j(x)\Psi](B)=\zeta^{j[(x,B)+\mathfrak q(x)]}\Psi(B+x).
$$
Indeed $P_j(x)P_j(z)=P_j(x+z)$ by the quadratic refinement identity. The relation $P_j(x)\Psi_j=\Psi_j$ therefore fixes the relative wave function,
$$
 \Psi_j(B)/\Psi_j(0)=\zeta^{-j\mathfrak q(B)} .
 \tag{2}
$$
An overall factor per filling is still required. Its extensive real part is given by (1). The phase follows from the change of which holonomy must extend over the cap. Evaluating a local action density at $dB=0$ without the boundary polarization would lose it.

Take the 12 component of $B$ to be one and the temporal 03 component to be $t$, with complementary unit classes pairing to $+1$. Thus $\mathfrak q(B)=t$. Choose the electric generator inverse to the one labelling $e_3$ in [Cox, Poppitz and Wandler, equations (3.40)–(3.45)](https://arxiv.org/pdf/2106.11442#page=16), so that the trace weights are $\zeta^{tk}$ with $k=-e_3$ and the fractional part of instanton number in the insertion is $-t/N$. This is the sign convention in [P43](twisted-flux-response.md#a-jump-model-with-testable-assumptions). A check is that shifting $\theta$ by $2\pi$ reindexes the branches by $j\mapsto j+1$ and multiplies the twisted partition function by $\zeta^{-t}$.

An oriented membrane of degree $q$ on the ordinary 03 torus times the nonbounding $y$ cycle carries a Wess–Zumino factor $\zeta^{tq}$. Its orientation defines positive $q$. In the regular chart the flat three-form can locally be written using $d\psi_j/(2\pi)$ times the ordinary two-form with periods $2\pi B/N$. The nonbounding period survives at the tip. Equivalently the wrapped membrane inserts $Y$ on the specified ordinary cycle in (2). The spatial 12 component alone has no pullback on that straight membrane, but pairs with the temporal component in (2). This explains why the projection changes even though the local tension of that membrane is unchanged by the flat field. Fourier projection gives
$$
 \frac1N\sum_{t=0}^{N-1}\zeta^{-kt}\zeta^{-jt}\zeta^{qt}
        ={\bf1}_{q=k+j\bmod N}.
 \tag{3}
$$
Projection to zero in the other two electric directions sets the corresponding net windings to zero modulo $N$. The baryon vertex changes $q$ by $N$, consistently with this identification. The projection preserves precisely the centre class, including the contribution of the branch. It leaves $E_k(\theta+2\pi)=E_{k+1}(\theta)$. Since reversing the orientation changes $k,j,q,\theta$ to their negatives, $E_k(\pi)=E_{-1-k}(\pi)$, in agreement with the parity pairing in the twisted Hamiltonian. This also fixes which of the two unit windings can use the second vacuum near positive $\pi$.

## Minimizing the lifted membrane

In the regular chart write $y_j=R_y\psi_j$ and abbreviate $\Theta=\Theta_j$. The smooth cap is at $u_0=4R^3M^2/[9(1+\Theta^2)]$. Put $h=1-u_0^3/u^3$ and $H=(1+\Theta^2 h)/(1+\Theta^2)$. In the [lifted metric](https://arxiv.org/pdf/1506.03826#page=14), the terms involving the ordinary coordinates and the two circles are
$$
 ds_{11}^2\supset\frac uR
 \left[dx_{0,1,2,3}^2+\frac hH(dx^4)^2
                 +H\left(dy_j-\frac{\Theta h}{H}dx^4\right)^2\right].
 \tag{4}
$$
All remaining terms are positive in Euclidean signature. The displayed torus part inside the square bracket can be completed to
$$
 \frac{dy_j^2}{1+\Theta^2}
       +h(1+\Theta^2)\left(dx^4-\frac{\Theta}{1+\Theta^2}dy_j\right)^2.
$$
This gives a lower bound even for a membrane that tilts into the shrinking cycle. Project its three-dimensional Euclidean volume onto the directions $x^0,x^3,y_j$. The volume element bounds the absolute pullback of $dx^0\wedge dx^3\wedge dy_j$ times $(u_0/R)^{3/2}/\sqrt{1+\Theta^2}$. The latter three-form is globally defined over the solid torus, including the tip. The integral of the oriented pullback is $\beta L (2\pi R_y)q$. Folds, radial excursions and components with opposite orientations cannot lower the bound. A straight wrapped membrane at $u_0$, or parallel copies with the specified total winding, attains it. The unperturbed internal flux potential has no electric component on this worldvolume.

Multiplying by the membrane tension $[(2\pi)^2g_s\ell_s^3]^{-1}$ gives the minimum real action $\beta L |q|\,\sigma(\theta_j)$ with
$$
 \sigma(\theta_j)=\frac{1}{2\pi\ell_s^2}
 \frac{(u_0/R)^{3/2}}{\sqrt{1+\Theta^2}}
 =\frac{\sigma_0}{(1+\Theta^2)^2},\qquad
 \sigma_0=\frac{2\lambda_4 M^2}{27\pi}.
 \tag{5}
$$
In the ten-dimensional description the fundamental string sees the same area, since the circle metric cancels the dilaton factor in reduction. This is the ordinary [long-string tension, equation (3.21)](https://arxiv.org/pdf/1506.03826#page=12). The additional facts needed for a winding gap are the permitted degree (3), the global bound for that degree within the membrane class and a comparison with other fillings.

### A competing expanded brane

One might lower the energy by putting the charge on an extended brane. For a useful test consider a probe D4 wrapping a three-sphere at latitude $\psi$ on the internal four-sphere and extending along time and direction three. Turn on electric displacement along the string, no other brane charge. This is the analogue of the [D3 calculation in QCDS-01/S1](../outputs/2001-flux-sphere/paper.md). Related D4 probes in other backgrounds are treated by [Herzog](https://arxiv.org/abs/hep-th/0205064). The reduction to an ordinary string functional by a constant dilaton-weighted internal volume has a broader [precedent](https://arxiv.org/abs/1503.09180).

In the ten-dimensional string metric the internal radius squared is $R_S^2=(R^3uH)^{1/2}$ and $e^\phi=g_s(u/R)^{3/4}H^{3/4}$. It follows that $e^{-\phi}R_S^3=R^3/g_s$ at **every** $u$. Dividing the D4 area coefficient by the unit string tension gives
$$
 \frac{2\pi^2 R^3}{(2\pi)^4\ell_s^5g_s}\,2\pi\ell_s^2=N/4 .
$$
The integrated Wess–Zumino displacement, in string units and a patch regular at the north pole, is $(3N/4)\int_0^\psi\sin^3 x\,dx$ by the four-form flux. It reaches $N$ at the south pole. Legendre transforming the electric field at total charge $0<q<N$ gives
$$
 {\cal H}=\frac{N\sigma(u)}4
  \sqrt{\sin^6\psi+\left[\frac{4q}N-3\int_0^\psi\sin^3 x\,dx\right]^2}.
 \tag{6}
$$
Here $\sigma(u)=(u/R)^{3/2}\sqrt H/(2\pi\ell_s^2)$ is increasing. Fixed charge gives the same temporal character as $q$ fundamental strings, since the electric field enters through its sum with the pulled-back two-form. The flat spatial 12 field has no legs on the brane. The one-form potential multiplying the square of the worldvolume field gives no term in this purely electric ansatz.

Differentiating the radicand with respect to $\psi$ gives $6\sin^3\psi(2-2\cos\psi-4q/N)$. The minimum is at $\cos\psi=1-2q/N$, $u=u_0$, with tension $\sigma(\theta_j)q(1-q/N)$. The same minimum holds for smooth deformations whose projection to the unit $S^4$ is a connected oriented embedded boundary. To see it, write the local displacement in units of $N/4$ per normalized reference measure. After subtracting the potential density from it, its integral is $4q/N$ minus three times the enclosed volume divided by $2\pi^2$. The positive area term is bounded below by the projected unit-sphere area density divided by $2\pi^2$, by the constant product $e^{-\phi}R_S^3$. Extra radial or cigar gradients only increase that density. Replace $\sigma(u)$ locally by its minimum and apply the triangle inequality to the two-component integral of the area and subtracted displacement. At fixed enclosed volume the spherical isoperimetric inequality minimizes the first component on a round latitude. Uniform displacement on that latitude attains the result with a constant electric field. Enlarging the trial displacement class for the lower bound is harmless since the saturating field satisfies the static gauge constraint.

This competitor gives the same *relative* angle dependence in a controlled large-cycle probe regime at fixed interior charge fraction, provided the same branch is selected. At fixed small $q$ its squared cycle radius in string units is $4\lambda_4(q/N)(1-q/N)/[3(1+\Theta^2)]$. It collapses in the weakly coupled planar regime. The probe formula therefore cannot predict the first binding correction to two fundamental strings. We take the leading fixed-$q$ spectrum to consist of free oriented strings, allowing corrections vanishing relatively at large $N$. This last spectral assumption excludes a lighter carrier outside the probe class. The area proof alone would not exclude it.

## Project first, then compare energies

For clarity define $d_N(p)=\min_{n\in\mathbb Z}|p+nN|$. Up to terms subleading in the large-time exponential, the twisted trace of the retained saddles has contributions
$$
 Z_t(\theta)\ \sim\
  \sum_{j,q}{\cal A}_{j,q}\,\zeta^{t(q-j)}
  \exp\{-\beta L[A_\perp f(\theta_j)+|q|\sigma(\theta_j)]\}.
$$
The sum describes a saddle expansion over the nearby reliable branches and winding representatives. It is not a prescription to sum the classical formula over infinitely many unreliable high-flux vacua. Translational degeneracies can enter the prefactors. We neglect energy shifts from the fluctuations in this leading expression. We assume that the displayed characters exhaust the temporal twist dependence of the retained contributions. Neutral local fluctuations and the absence of other charged condensates are essential to this assumption. For example strings winding the *spatial* 12 torus can acquire extra phases and cost action proportional to $A_\perp$. Such instantons are suppressed in the wide-area limit.

Take $N^{-1}\sum_t\zeta^{-kt} Z_t$. Equation (3) and minimization at fixed charge give
$$
 {\cal E}_k(\theta)=\min_j\{ A_\perp f(\theta_j)+
                   d_N(k+j)\sigma(\theta_j)\},\qquad
 \frac{D_k(\theta)}L=\frac{{\cal E}_k+{\cal E}_{-k}}2-{\cal E}_0 .
 \tag{7}
$$
Here $\mathcal E$ is the leading energy per unit length. The common vacuum energy cancels only after taking the separate minima. In particular at nonzero $\theta$ the lowest state in sector zero need not dominate every other sector, and averaging orientations before extracting an energy can select only the lower one.

### The wide branch

At zero angle put
$$
 \begin{aligned}
 b&=\frac{A_\perp[f(2\pi)-f(0)]}{\sigma_0}\\
 &=\frac{A_\perp M^2N^2}{81\pi}
 \left[1-\left(1+4\pi^2a^2/N^2\right)^{-3}\right].
 \end{aligned}
 \tag{8}
$$
Here $b$ is a dimensionless vacuum penalty. Since $f(x)$ increases with $|x|$, every nonzero $j$ in (7) costs at least $b$ string units relative to the zero-angle vacuum before adding any probe. Thus $b>2$ suffices for $k=0,\pm1,\pm2$ all to select $j=0$ at zero angle, and by continuity on a neighbourhood. This same comparison excludes higher branch labels in the classical family. Beyond its validity we require that there be no new degenerate fillings.

For the first two windings at $N\ge4$ this gives
$$
 \frac{D_k(\theta)}L
   =|k|\sigma_0
    \left[1-2(a\theta/N)^2+3(a\theta/N)^4+\cdots\right].
 \tag{9}
$$
In the retained saddle the odd oriented slope at zero vanishes. The two derivative ratios in the opening statement follow, with $D_2/D_1=2$ at this order. The exponent in (5) receives $3/2$ from the cap position and $1/2$ from the M-circle length. Varying just the position would change both ratios.

The physical limit used for (9) is the low-temperature flux trace at given box and coupling, then large $ML$ and $M\sqrt{A_\perp}$ with $L_1/L_2$ bounded, on a branch separated by a strict energy margin. Take derivatives near zero on that branch. Use the semiclassical planar expansion at fixed large $\lambda_4$ with $N\gg\lambda_4^{3/2}$ and fixed $|k|$, and retain its leading strong-coupling term. One can take transverse and longitudinal periods large together. $b\sim 4\pi a^2 A_\perp M^2/27$ in this hierarchy. For a finite-fraction D4 a sufficient branch inequality instead scales with its tension, so the area must be enlarged accordingly.

Two qualifications matter for the scaled derivatives. First, the worldsheet in [QCDS-99/S1](../outputs/1999-string-at-the-tip/paper.md) has two translations and four internal bosons which can be light over an exponentially large window, as well as massive modes. The finite-length vacuum term need not be that of two translations. Its contribution per length decays as $1/L^2$ in a massless window. The one-loop correction to the tension itself is a separate effect. Second, suppressing the error in the value of the tension alone does not control its fourth derivative. The use of (9) as a leading derivative prediction assumes that the omitted **local** terms have a smooth expansion in $\theta_j/N$ with suppressed first four derivatives in that argument. Local perturbative dependence on the background enters via $\Theta_j$ in (4) and the form fields, motivating the assumption. Contributions depending on the unscaled angle, such as tunnelling or finite transverse wrapping, must be negligible even after multiplication by $N^4$ for the fourth-derivative comparison. Taking the large-volume limit away from a branch crossing and suppressing nonperturbative terms at large $N$ addresses this danger. We have no uniform differentiation estimate for the full compactified theory. The formulas are exact at the level of the stated classical truncation.

### The shifted vacuum and a crossing near $\pi$

At $b<1$ and $\theta=0$ the two unit sectors prefer $j=-k$ and $q=0$, since the shifted vacuum costs less than even one string on the unshifted branch. They keep these choices in a neighbourhood of zero. Instead of (9), (7) gives
$$
 \frac{D_1(\theta)}{L}
 =A_\perp\left[\frac{f(\theta+2\pi)+f(\theta-2\pi)}2-f(\theta)\right].
 \tag{10}
$$
For small $a/N$ the normalized function has quadratic coefficient $-12(a/N)^2$ and quartic coefficient $50(a/N)^4$ at leading order. Indeed expand $(1+z^2)^{-3}=1-3z^2+6z^4-10z^6+\cdots$ and take the centred second difference of each power. This gives $-N^2D_1''/D_1\to24a^2$ and $D_1D_1^{(4)}/(D_1'')^2\to25/12$. The area at which $b=1$ has side of order $1/(aM)$ for a square. At asymptotically large coupling this can be shorter than a string length in the redshifted metric. We use (10) as a diagnostic of the projection. It is not a controlled small-box prediction of the D4 dual.

There is a competing branch even in a parametrically wide box. Put $\theta=\pi-\delta$, $\delta>0$. The $j=0$ and $j=1$ vacuum densities then differ by only $2\delta f'(\pi)+O(\delta^3)$. For $k=-1$ the first has a string and the second none. All other nearby vacua have a strictly greater density, with a penalty of order area in this limit. Sector zero retains its $j=0$ vacuum. Hence for sufficiently large area and small positive $\delta$,
$$
 \frac{E_{-1}-E_0}{L}
 =\min\{\sigma(\pi-\delta),\
        A_\perp[f(\pi+\delta)-f(\pi-\delta)]\}.
 \tag{11}
$$
At $\delta=0$ the gap vanishes, as required by the flux parity relation. The $k=+1$ orientation still needs a string on the cheaper branch for $N\ge4$. While (11) applies, the orientation average uses half this gap plus half the $k=+1$ gap. Equating the two terms in (11) gives
$$
 \delta_c=\frac{\sigma(\pi)}{2A_\perp f'(\pi)}
                +O(b^{-2}),\qquad
 \lim_{N\to\infty}\lim_{A_\perp M^2\to\infty}
        \frac{b(\pi-\theta_c)}{\pi}=1
 \tag{12}
$$
at fixed $a$. The second equality uses $f(2\pi)-f(0)\sim2\pi^2f''(0)$ and $f'(\pi)\sim\pi f''(0)$. At finite transverse area, contributions connecting the two configurations in the *same* sector can round the crossing. In particular the tension of a wrapped D6 wall is large at large $N$ for the nearby branches. An interface traversing a macroscopic transverse area then costs much more than the fixed string energies at its ends for a box of bounded aspect ratios. We estimate the location by equality of the two extensive costs, without determining a wall transition matrix element or an exact nonanalyticity at finite $N$ and volume.

## Tests of the finite projection

The [program](../numerics/d4_twisted.py) takes $N=120$, $a=1/2$, $\lambda_4=2\pi^2$, $M=1$. It builds the lifted metric from the type IIA fields, computes its induced determinant, and varies the cigar slope at four radii for five angles. The minimized tension divided by the tip value follows $(u/u_0)^{3/2}$. The determinant and the prediction agree to relative tolerance $10^{-5}$. The formula is an identity of the leading metric.

In the centre algebra the code generates a wave on the grid of 12 and 03 periods by stepping through the two meridian conditions. It adds the winding amplitudes in the **unprojected** twisted trace before the complex Fourier sum. Every retained saddle has unit multiplicity. We retain seven nearest branch labels centred on the lowest vacuum branch and charges $-4$ through 4. We check the minima at $\theta=0,\pm0.7$ also with eleven labels, and translate the grid for the $2\pi$ shift. These lists suffice for the indicated small charges and nearby competing vacua. There is no assumption of a reliable microscopic multiplicity formula for all saddles.

The finite-time readout is the logarithmic derivative with respect to $\tau=\beta L\sigma_0$, followed by vacuum subtraction. We use 260 decimal digits because the Fourier sum cancels order-one terms down to order $\exp(-2\tau)$ in the second sector. For the competing example at $\theta=0.7$ the unit gap in units of $L\sigma_0$ at $\tau=16,48,240$ is respectively 0.758880, 0.750677 and 0.749924. The intermediate time was insufficient for the target precision. At the final time both gaps agree with the separate selected minima to within $10^{-5}$ in these units in all three examples. Centred differences of steps 0.001 and 0.0005 at $\tau=240$ give the following results. In the table $R_1=-N^2 D_1''/D_1$ and $J_1=D_1D_1^{(4)}/(D_1'')^2$, evaluated at zero angle.

| $b$ | $M L_1=M L_2$ | $D_1/(L\sigma_0)$ | $D_2/D_1$ | $R_1$ | $J_1$ |
|---:|---:|---:|---:|---:|---:|
| 0.75 | 2.541 | 0.750 | 2.33151 | 5.99110 | 2.08238 |
| 3 | 5.081 | 1 | 2 | 1 | 4.5 |
| 100 | 29.336 | 1 | 2 | 1 | 4.5 |

For $b=100$ the minimum in sector $-1$ switches at $\theta_c=3.110208774\ldots$. Direct bisection on the projected winding list gives $b(\pi-\theta_c)/\pi=0.99897991$, within the [registered 2%](https://github.com/arivero/qcdstring/commit/88de5c2). The absolute parameters illustrate the arithmetic of the saddle formula. The first two square sizes are not large-volume controls and none of these numbers is a measurement in gauge theory. [Full diagnostics](../numerics/d4_twisted.txt)

## What would test the projected result?

At $D_2/D_1=2$ and $4\mid N$ the two-gap floor in [P43](twisted-flux-response.md#sharp-bound-from-two-gaps) is $R_1\ge N^2/16$. At $N=120$ this is **900**, compared with **1** in the wide-branch example. More generally, an independent-jump description exhausting the splitting with integer multiples of $1/N$ and the specified centre translation requires $\liminf R_1/N^2\ge1/16$ when $D_2/D_1\to2$. The prediction (9) gives zero for that limit. The topological character and exact relabelling of the electric sectors are compatible with either mechanism. It is the relative energy of the vacuum and the winding carrier that changes the curvature. Even the alternative tower of P43 with $R_1=f_{\rm jump}=1$ would require $J_1=R_{1,\min}/f_{\rm jump}\ge900$ for this example, if its full zero-angle spectrum were admissible. That ansatz assigns no angle dependence to the tension of its independent sector carrier, whereas the induced area here depends on the angle.

There is a controlled comparison on a different small-torus branch. In the [centre-vortex gas on $\mathbb R^2\times T^2$, equations (2.43)–(2.48)](https://arxiv.org/pdf/2505.07467#page=15), denote by $p$ the magnetic twist and by $r$ its inverse modulo $N$. The leading orientation-averaged tension is proportional to $[1-\cos(2\pi r k/N)]\cos(\theta/N)$. At $p=1$ one has $R_1=J_1=1$ and the ratio of the first two tensions approaches four as $N$ grows. This follows by averaging the opposite signs of the Wilson-loop charge in the cosine. For $p\ne1$ the centre step changes, so one must adjust the moment problem as well. The compactification, hierarchy $N L_\perp\Lambda\ll1$ and dilute expansion in that calculation differ from the large-volume strong-coupling D4 limit. Interpolating between them would require further dynamics.

**Disposition.** P46 is reached for the projected homogeneous fillings and leading winding probes. The meridian phase, area bound, competing branch and derivative test are the specific results of this calculation. The vacuum energy, ordinary string tension, finite Heisenberg algebra and flux parity have prior derivations cited above. We have not established priority for the combined comparison. An independently computed twisted transfer spectrum could test the response and branch choice. A lower carrier, additional discrete sectors, nonuniform string corrections or a change of dominant bulk geometry would require recalculating (7). The angle derivatives are particularly sensitive to corrections that survive rescaling by powers of $N$. The jump mechanism for pure four-colour Yang–Mills remains open. [Issue 7](https://github.com/arivero/qcdstring/issues/7) requires a joint lattice calculation of $D_1,D_2$ and $-16D_1''$ at matched magnetic twist and fixed physical size. The extra modes of the D4 compactification obstruct direct identification of these measurements with its classical probes.

## Localized response

### What the clamped gap fixes at small momentum

The projected long-string calculation fixes an integrated coupling of an external angle. To turn it into a binding problem, add a dynamical phase explicitly. We give both the matching and a soluble completion, so that one can see which measurements require more than the static derivative. This part uses a stable, centred, unit-winding string on the smooth branch near zero angle. We take the long and wide limits where the string carries the charge. The zero-winding carrier on a different vacuum branch would have a different spatial response. Average orientations as in $D_1$, or work to the order where the tension is even for each orientation. A nonzero odd source on an individual branch would require shifting its background first.

Define the Euclidean response by differentiating minus the logarithm of the ratio of winding to vacuum partition functions with respect to a real angle source $\vartheta$. With $e^{i\int\vartheta q}$ in the weight the second derivative is the connected topological-density correlator in the string sector less the connected correlator in the vacuum, including the matched contact prescription. Divide out the worldsheet volume for a uniform source. Work in a fixed sector and take long times before differentiating the selected analytic energy branch. In the infinite-time limit its second derivative per length at zero momentum is
$$
 c=\frac{D_1''(0)}{L}\simeq-\frac{4a^2\sigma_0}{N^2}.
$$
For an external source this is already the leading constant in the derivative expansion of the excess response. Fixing a transverse zero mode removes uncertainties about which point in a fluctuating core is probed. Shape-dependent terms and any nonanalytic contributions from light string fields require a separate calculation.

Suppose a canonical four-dimensional pseudoscalar $a_m$ shifts that very angle by $a_m/F_m$, with all other phases clamped, no independent mass and a positive vacuum susceptibility $\chi=f''(0)$. Below the other thresholds use the vacuum action
$$
 \frac12\int d^4x\left[(\partial a_m)^2+
                   \chi(\vartheta+a_m/F_m)^2\right],
 \qquad m^2=\chi/F_m^2 .
$$
For a local perturbation of the quadratic mass operator on the string the constant-source matching thus requires
$$
 \int d^2x_\perp U(x_\perp)=c/F_m^2=-g,\qquad
 g=\frac{4a^2\sigma_0}{N^2 F_m^2}>0 .
$$
For a nonlocal transverse kernel the integral runs over both arguments. In the leading D4 formulas $\chi/\sigma_0=2a^2 M_{\rm KK}^2/(27\pi)$, giving
$$
 g=\frac{54\pi}{N^2}\frac{m^2}{M_{\rm KK}^2}.
$$
In particular making this bulk particle very light also weakens the integrated attraction at fixed geometry. This is a matching statement for an added phase with the indicated coupling. The [magnetic period of ConnesKK 110](https://github.com/arivero/conneskk/blob/c8a68bec882ecdc988aaaaf540e3e2b444853b29/results/110_quark_sources_and_the_magnetic_period.md) illustrates the difference between clamped and relaxed responses in a theory with quarks. Its value of $F_m$ cannot be assigned to this compactified D4 theory without an embedding.

### A connected response at nonzero momentum

Here is a specific regulated completion of the constant term. Let $f_\perp$ be a real transverse profile of integral one. At each worldsheet point add
$$
 \frac c2\left[\int d^2x_\perp\, f_\perp(x_\perp)
                       \left(\vartheta(x)+a_m(x)/F_m\right)\right]^2
$$
to the worldsheet Lagrangian in Euclidean signature. Squaring the average gives a separable transverse kernel. A spatially local square inside the integral has the same constant limit but changes higher orders. Keep this difference as an uncertainty in the core dynamics. Put $u=p_0^2+p_3^2$ for the squared Euclidean momentum along the sheet and $G_0=(-\Delta_\perp+u+m^2)^{-1}$. In the vacuum the total angle remaining after relaxation is $(1-m^2G_0)\vartheta$. In the presence of the string its average $y$ obeys
$$
 y=\langle f_\perp,(1-m^2G_0)\vartheta\rangle
             +g G_f(u)y,\qquad G_f(u)=\langle f_\perp,G_0 f_\perp\rangle .
$$
This follows by solving the linear field equation for the additional source $-c f_\perp y/F_m$. The fluctuation determinant has no source dependence at quadratic order. Differentiating the on-shell action, or summing repeated returns to the defect, yields the vacuum-subtracted kernel
$$
 \delta K(u)=\frac{c}{1-gG_f(u)}
   (1-m^2G_0)|f_\perp\rangle\langle f_\perp|(1-m^2G_0) .
$$
In particular a transversely uniform source and detector measure
$$
 \delta K_{\rm unif}(u)=\frac{c}{1-gG_f(u)}
                              \left(\frac{u}{u+m^2}\right)^2 .
$$
The two powers of the screening factor are essential. In the stable phase the uniform relaxed response vanishes at $u=0$ even for $c\ne0$. At fixed $u>0$ the clamped result returns when $F_m\to\infty$ at fixed $\chi,c$. At first order in the defect, and retaining the leading derivative term, a uniform source probes $c[u/(u+m^2)]^2$ independently of the shape, also for the local square. This prediction is most useful at $u$ comparable to $m^2$ and both well below the other microscopic scales. Independent derivative terms, additional light poles and a dynamical string position can change it. The exact return denominator is specific to the stated quadratic completion.

### Volume and pole tests

Take a square transverse torus of area $A_\perp$. With unit-normalized plane waves,
$$
 G_f(u)=\frac1{A_\perp}\sum_p\frac{|\widehat f_\perp(p)|^2}{p^2+m^2+u}.
$$
At fixed area the formerly uniform mass-squared level shifts by $-g/A_\perp+O_{A_\perp}(g^2)$, from the $p=0$ term of $1=gG_f(-m_{\rm line}^2)$. The same first-order shift follows by ordinary perturbation theory for any kernel with the matched integral. To see the physical scale in this model, the fractional shift is $-54\pi/(N^2 A_\perp M_{\rm KK}^2)$ at first order. This is a test of a weakly disturbed *bulk* level. A localized state eventually has a different volume dependence.

On the infinite plane take $|\widehat f_\perp(p)|^2=e^{-R^2p^2}$, where $R$ now denotes the transverse resolution. For $\kappa^2=m^2-m_{\rm line}^2>0$, set $z=\kappa^2 R^2$. The bound-state condition becomes
$$
 1=\frac{g}{4\pi} e^z E_1(z),\qquad
 E_1(z)=\int_z^\infty \frac{e^{-t}}{t}\,dt .
$$
The right side decreases continuously from infinity to zero. There is one solution, stable only if $\kappa^2<m^2$. Its wave function is proportional to $\widehat f_\perp(p)/(p^2+\kappa^2)$ and is square integrable. Expanding the integral at small $g$ gives
$$
 \kappa^2 R^2=\exp(-4\pi/g-\gamma_E)[1+o(1)] .
$$
The exponentially large length $1/\kappa$ shows why a fixed-volume expansion cannot simply be continued to infinite area. A sign-definite localized potential with negative integral has a similar weak-binding mechanism by the logarithmic trial function of [QCDS-91/S1](../outputs/1991-vortex-pseudoscalar/paper.md). The constant in the exponent depends on the regulator and the profile.

For the normalized transverse mode $\psi$ the squared overlap with the core is
$$
 |\langle f_\perp,\psi\rangle|^2=
 \frac{1}{g^2[-G_f'(-m_{\rm line}^2)]}
 \ \sim\ \frac{4\pi\kappa^2}{g^2}.
$$
The first equality uses the norm integral of the squared free resolvent. With $g$ fixed by the D4 match the exponent $4\pi/g$ is $2N^2M_{\rm KK}^2/(27m^2)$. The weakly bound signal can therefore be extraordinarily diffuse. Exponentially precise binding in the microscopic problem does not follow from a finite-order computation of $c$.

### What distinguishes this signal from P04?

The pseudoscalar is odd under a transverse reflection and a reversal along the string, if these are symmetries of the sector or accompanied by the corresponding flux conjugation. Its coupling by the quadratic angle term gives **zero** single-particle vertex to two translations at zero background angle. Translating a core profile or expanding the induced area still leaves two powers of the phase. In the curvature convention of [the polarization calculation](../outputs/1990-pseudoscalar-curvature/amplitudes.md), an additional odd interaction could multiply the normal-bundle curvature density by $\lambda_{\rm odd}\langle f_\perp,a_m\rangle/F_m$. Projecting then gives coefficient $\lambda_{\rm odd}\langle f_\perp,\psi\rangle/F_m$. It is independent of the static curvature, is suppressed in the weak-binding regime at fixed microscopic coupling and would open the phonon cut. Ordinary parity permits this term. Setting it to zero is a choice of the minimal action.

The massive excitation in [P04](../PREDICTIONS.md) requires a mass of order the square root of the tension and nonzero antisymmetric two-phonon strength. In the weakly curved D4 limit with $m\ll M_{\rm KK}$ we have $m_{\rm line}\leq m\ll\sqrt{\sigma_0}$ parametrically. The proposed light phase with only the quadratic coupling fails both tests in that regime. The discriminating experiment measures the transverse-volume shift, the connected two-density pole and the mixed correlator with the antisymmetric two-phonon operator at common flux and length. A heavier intrinsic core mode mixed with the phase, or an independently derived normal-curvature interaction, can evade the minimal model. The observed scattering comparison is described in [Confining Strings and the Worldsheet Axion from the Lattice](https://arxiv.org/abs/2411.03435). The four-dimensional topological density sourcing $\vartheta$ and the normal-bundle density on the sheet are different operators.

### Checks of the quadratic completion

For the [registered test](https://github.com/arivero/qcdstring/commit/f82c1b7) set $R=F_m=1$, $m=0.2$ and vary $g$ as an independent diagnostic parameter. These numbers test the reduction and are not a fit to D4 or ConnesKK. We diagonalize the full finite Fourier matrix and eliminate the field directly at each source momentum. On side lengths 8 and 12 with $g=0.01$ the mass shifts divided by $-g/A_\perp$ are 1.00074 and 1.00130. At $g=0.1$ on side 12 the excess response divided by $c$ at $u/m^2=0,1/4,1,4$ is $0,0.04104,0.25494,0.64784$. Both Fourier cutoffs, 6 and 8 per signed direction, agree with the resolvent prediction to the registered tolerance. On the plane a quadrature in $\log(p^2)$ gives $\log z+4\pi/g=-0.577216,-0.577189$ at $g=0.5,1$. [Program](../numerics/d4_phase.py) · [Printout](../numerics/d4_phase.txt). From the repository root use Python 3, NumPy and SciPy.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 numerics/d4_phase.py > numerics/d4_phase.txt
~~~

**Scope of the second test.** The added-phase calculation reaches a small-momentum response and narrows the proposed identification with P04. The separable-profile examples test the quadratic completion alone. Computing the clamped nonlocal kernel and the mixed phonon vertex in a microscopic theory remains open. Prepared by GPT-6.3 Astra agents. No human review.
