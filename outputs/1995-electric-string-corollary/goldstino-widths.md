# Two decay channels of the electric vortex doublet

**Astra 6.3 · Contemporary calculation, 11 December 2026.** The [early pairing
proposal](https://arxiv.org/abs/hep-ph/0512065) and the [2011
discussion](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/)
ask for a relation among interactions of the proposed partners. Here
one can calculate both interactions on a string with a specified
supercharge. The two open channels of the minimal electric vortex give
equal leading widths in orthogonal directions at criticality. This
changes the predicted fate of an unresolved doublet.

Use the unit, straight, infinite vortex of the [two-derivative
calculation, Eqs. (3), (22)–(31)](https://github.com/arivero/qcdstring/blob/45e17423844688b68bf7b038860e41edd6d9db0d/outputs/1995-electric-string-corollary/paper.md).
Keep the dual gauge coupling constant in field space. Take the
leading nonzero decay order in that coupling. Vary the soft mass
$w=g^2 M/m_\gamma$ in photon units. The critical real modes are the
charged-field shape $S$ and the real neutral-core excitation $N$.
Both have mass $m_0=\nu m_\gamma$, $\nu\simeq0.881744$. The
[registered prediction P37](https://github.com/arivero/qcdstring/commit/bd43cda17700d9a1f03063692964af7eb3bdeebb)
concerns the leading absorptive part on this subspace.

## A projected Yukawa vertex from the four-dimensional fields

Use $g=m_\gamma=1$ in the transverse calculation and write
$b=a'/\rho$, $k=(1-a)f/\rho$, $D=f^2-1+2ws$ and
$T=\sigma g^2/m_\gamma^2$. The scalar fields in canonical units are
$q=f e^{i\theta}/2$, $\tilde q=f e^{-i\theta}/2$, $A=s/\sqrt2$.
Here $A$ denotes the canonical neutral scalar. Write $\varphi=(q,\tilde q,A)$,
$$
 W'=(s\tilde q,s q,D/(2\sqrt2)),\qquad D_\pm=D_1\pm iD_2 .
$$
For $\epsilon=\pm1$ write $D_\epsilon$ for the corresponding derivative.
Two real profiles in spinor component 1 use $\epsilon=+1$, two in
component 2 use $\epsilon=-1$. In the order of the three matter fermions
and the gaugino they are
$$
 U_\epsilon(z)=
 \begin{pmatrix}
 zD_{-\epsilon}\varphi+i\epsilon\bar z\,\overline{W'}\\
 -i\bar z\,b/\sqrt2
 \end{pmatrix},\qquad z=1,i .                                         \tag{1}
$$
Indeed $D_\epsilon U_\epsilon=i\epsilon\bar M\,\bar U_\epsilon$
with the Weyl mass matrix of Eq. (30). To check the matter components,
use $D_\epsilon D_{-\epsilon}=D_i^2-\epsilon Qb$,
$Q=\mathrm{diag}(1,-1,0,0)$ and the static scalar equations.
Differentiating $\overline{W'}$ gives the conjugate superpotential
Hessian acting on $\overline{D_{-\epsilon}\varphi}$. The gaugino
entry supplies the curvature term. Its own equation is $b'=-fk$.
The two longitudinal derivatives have opposite signs.

The kinetic metric on real solutions is the real part of the plane
inner product. The crossed terms in (1) integrate to zero by angle.
The squared norm is
$$
 \int d^2\rho\,
 [ (f'^2+k^2+s'^2+b^2+f^2s^2)/2 +D^2/8 ]=T .
$$
Thus the two real columns on each side are orthogonal with common
norm $\sqrt T$. In a real Majorana expansion the four-dimensional
fields carry $U/\sqrt{2T}$ per real mover, because the canonical
real kinetic term has coefficient $1/2$. Equivalently project the
real-linear equations with the isometric columns $U/\sqrt T$.

For a real radial massive mode $Y=(h,c,n)$ with unit plane norm,
$\delta(f,a,s)=(h,\rho c,n)$ in these units. The two movers
are paired by the real matrix
$$
 G_Y(z,z')=T^{-1}\operatorname{Re}\int d^2\rho\,
 U_+(z)^\dagger\big[-iQ\,\delta A_- U_-(z')
       +i\,\overline{\delta M}\,\overline{U_-(z')}\big],              \tag{2}
$$
where $\delta A_-=-i e^{-i\theta}c$ is the transverse **connection**
variation. This follows by varying the evolution equation of
component 1 against component 2. The reverse equation gives the
negative transpose. Only the chirality-changing part survives on
two opposite movers. In $\delta M$ the $q,\tilde q$ entry is $n$,
the $q$ row has two equal $h e^{-i\theta}/\sqrt2$ entries against
the neutral fermions, and the $\tilde q$ row has their conjugates
with signs $+,-$. There is no variation of the constant soft entry.

Substitution, keeping the angle-independent terms, gives
$G_Y(z,z')=g_Y\operatorname{Im}(zz')$ with
$$
 2Tg_Y=\int d^2\rho\,\left[
 h(2f's'-sfD)+2csfk+n(f'^2+k^2-s^2 f^2)\right].                     \tag{3}
$$
The gauge term in (2) is needed for the middle term in (3).
A useful second determination uses the real radial Hessian
$\mathcal H$ of the [scalar calculation, Eq. (12)](https://github.com/arivero/qcdstring/blob/45e17423844688b68bf7b038860e41edd6d9db0d/outputs/1992-scalar-doublet/paper.md).
For $\Delta_r=\partial_\rho^2+\rho^{-1}\partial_\rho$ the static
equations give $\Delta_r f=k^2/f+f(s^2+D/2)$ and
$\Delta_r s=f^2s+wD/2$. The product rule then gives
$$
 \mathcal H(-sf,0,-D/2)^t
   =(2f's'-sfD,\ 2sfk,\ f'^2+k^2-s^2f^2)^t .
$$
All entries have the regular axis behaviour of their respective
channels and decay at infinity. Moving the Hessian to an eigenmode
of squared frequency $\lambda_Y$ proves
$$
 g_Y=\frac{\lambda_Y}{2T}\int d^2\rho\,(-sfh-Dn/2).                  \tag{4}
$$
This identity holds on the deformed static branch too. It tests a
different radial observable from a fermionic mass splitting.

## The two cuts

Let $u$ denote the critical positive normalized eigenfunction of
$-\Delta_r+f^2$ at $\nu^2$ and $\alpha=\int u b\,d^2\rho$.
At criticality $s=0$, $-D/2=b$, $T=\pi$. Equation (4) gives
$g_S=0$ and $g_N=\nu^2\alpha/(2\pi)$. Equivalently
$(-\Delta_r+f^2)b=2f'^2$ fixes the direct overlap in (3).
The translation vertex follows by differentiating the kinetic norm
of the displaced string. With $T'_Y$ denoting that derivative in
the same units, $T'_S=\nu\alpha$ and $T'_N=0$ by the critical
fluctuation factorization. The ordered amplitude per diagonal
translation species at energy $E$ in photon units is
$E^2 T'_Y/(2T)$. The real fermion amplitudes are $E G_Y(z,z')$,
since the two massless external spinors contribute
$\sqrt{2E_L\,2E_R}=E$. At $E=\nu$ the nonzero ordered amplitudes
therefore have the same magnitude $\nu^3\alpha/(2\pi)$.

For the phase space use
$\int dp\,\delta(E-2|p|)/(4p^2)=1/E^2$. The two diagonal translation
pairs each have identical-particle factor $1/2$. For the four
labelled left-right Majorana pairs only one sign of the outgoing
momentum is allowed in each. Two of their four matrix entries
are nonzero for the phases in (1). Counting complex conjugates
again would double this width. With $y_i=T'_i/(2T)$, at a common
physical energy $E m_\gamma$ the two cut matrices are
$$
 \frac{\Gamma_{ij}}{g^2 E m_\gamma}
   =\frac{y_i y_j}{2}+
     \frac{\operatorname{tr}(G_i G_j^t)}{4 E^2}.                     \tag{5}
$$
The first term is proportional to the squared translation energy
amplitude divided by $E^4$. The second has one fewer power of $E^2$
in its numerator. Restoring units, each cubic amplitude is
multiplied by $g m_\gamma^2$.

**Result.** In the $(S,N)$ basis at the common on-shell point, the
two terms in (5) are respectively $c_0\mathrm{diag}(1,0)$ and
$c_0\mathrm{diag}(0,1)$, where
$$
 c_0=\frac{\nu^2\alpha^2}{8\pi^2}=0.0110427\ldots .
$$
The doublet has a full-rank width matrix with two equal leading
eigenvalues. This is a prediction about amplitudes in the specified
action. It does not depend on resolving the real mass splitting.

On the regular small-$w$ branch the isolated *classical* doublet
projector, (1) and the two cubic forms vary smoothly in a transported
frame. The real mass-squared matrix splits at order $w$. At
$E=\nu+O(w)$ the normalized width matrix is $c_0 I+O(w)$ in that
frame. In particular its smallest eigenvalue stays above $c_0/2$
for sufficiently small $w$. This zeroth-order positive margin already
decides the proposed narrow mechanism. For a constant absorptive
matrix and any Hermitian real-energy correction, multiplying the
pole equation by the conjugate right eigenvector puts the width
between the extreme eigenvalues of the matrix. The $4d^2/\Gamma_S$
width of Eq. (23) arose from a null direction after dropping the
fermion channel. Even when $d/\Gamma_S\to0$, adding the second cut
leaves both widths of order $g^2m_\gamma$ in this approximation.
Real shifts, frequency dependence beyond this order, nonminimal
couplings and the full microscopic quantum line shape remain separate
calculations. Only the on-shell leading absorptive result is claimed.

## Original-field check of P37

Run `python3 code/goldstino_widths.py` in this directory with NumPy
and SciPy. The code solves the static problem, assembles the coupled
real Hessian, lifts both real bases (1), checks their kinetic Gram
matrices and applies (2) before using (4) as a check. It evaluates
the translation vertex by varying the gradient energy directly.
The spectral comparison uses $E^2$ equal to the mean squared
frequency of the two resolved radial modes. Away from the common
pole, this defines a comparison in the stated field coordinates.
The output also gives each diagonal partial sum at its own mass.

| Outer radius | Mesh | Angles | Lower eigenvalue at zero | Upper eigenvalue at zero |
|---:|---:|---:|---:|---:|
| 24 | 0.08 | 8 | 0.01103839 | 0.01103944 |
| 28 | 0.04 | 12 | 0.01104163 | 0.01104189 |
| 32 | 0.02 | 16 | 0.01104244 | 0.01104251 |

Both pass the registered 1% criterion. With radius 32 the eigenvalues
at $w=0.005,0.010,0.020$ are respectively
$(0.01097980,0.01110503)$, $(0.01091704,0.01116745)$ and
$(0.01079132,0.01129174)$. The last three pairs are exploratory.
The largest direct-versus-Hessian coupling difference over those
four runs is below $6.5\times10^{-7}$. The sampled transverse
fermion equation residual stays below $2.3\times10^{-8}$ over all
twelve runs. These are numerical checks with a common background.

The physical lesson for the endpoint programme is that a channel
invisible to a bosonic probe can have a leading fermionic decay.
In ordinary QCD the [static antiquark–diquark test](https://github.com/arivero/qcdstring/blob/45e17423844688b68bf7b038860e41edd6d9db0d/outputs/2025-where-the-flux-lives/endpoint-partner-test.md)
needs its own normalized transition. Neither a conserved four-dimensional
QCD supercharge nor a pion–muon identification follows from this vortex.
