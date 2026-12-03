# Two spacetime holonomies for a wound electric flux tube

Contemporary working note, 3 December 2026.

The spatial and temporal boundary conditions of the regular wrapped-D5 geometry provide two ways to interrogate a once-wound electric string. Two spatial rotation angles induce a quadrupole on the string. The mixed fourth derivative of its ground energy has a leading coefficient fixed by a transition to the nine-dimensional multiplet. A rotation around Euclidean time gives a separate experiment that measures both the energy and the dimension of each of the first two multiplets. A two-dimensional simulation of the leading angular worldsheet gives dimensions $4.04(4)$ and $8.86(28)$ from this second experiment. The gauge-invariant sources exist in ten dimensions. The numerical tests retain the spatial angular modes and treat the other string fields through leading-order matching.

## Physical sources

Use the string-frame metric of the regular Maldacena–Núñez D5 solution, the four-dimensional coordinates of Eq. (16), $b^2=N\alpha'$, $g_0=e^{\Phi(0)}$, and $\sigma=g_0/(2\pi\alpha')$. A low-energy electric F-string sits on a round tip $S^3$ of metric $g_0 b^2 ds^2_{S^3}$. Its two-derivative angular stiffness is $K=\sigma b^2=\lambda_t/(2\pi)$. Take an ordinary spatial circle of circumference $L=12b$, one unit of F-string winding, vanishing ordinary momentum, and antiperiodic spacetime fermions on the circle. Work in the probe limit with $g_0\ll1$ and $K\gg1$. [Maldacena and Núñez, Eqs. (16)–(18)](https://arxiv.org/pdf/hep-th/0008001#page=9)

Write $g=n_0\mathbf 1+i n_a\sigma_a$ for a point of the unit three-sphere. The two exact rotations act as $g\mapsto U_L g U_R^\dagger$. Both extend over the complete geometry and preserve its RR flux. In the description by fluctuating fields a Killing vector $\xi$ sources $\delta g_{\mu i}=A_\mu\xi_i$ together with $\delta C_{\mu i}=A_\mu\mu_i$, where $d\mu=\iota_\xi F_3$, up to potential and sign conventions. Constant flat holonomies have a more direct implementation. Divide the complete solution by a spatial translation by $L$ composed with the chosen internal rotation. The spatial translation acts freely. The quotient carries the original local metric, dilaton and flux, with the appropriate pullbacks in periodic coordinates. Choose the antiperiodic spin lift continuously from zero angles. This construction needs no normalizable zero-mass four-dimensional vector. Dividing the winding-sector trace by the unwound vacuum trace with the same holonomies removes the disconnected bulk response at probe order. [Bianchi and de Paula, §§3.2 and 4.1, Eqs. (27) and (51)–(52)](https://arxiv.org/pdf/1003.2536#page=10)

Choose $U_L=\exp(i\theta_L\sigma_a)$ and $U_R=\exp(i\theta_R\sigma_b)$. These generators have period $2\pi$ and unit Killing-vector norm on the unit tip. Spread each connection uniformly along the circle and use a periodic field $g(x)$. The angular derivative in the F-string area becomes

$$
 D_xg=\partial_x g+i(\theta_L/L)\sigma_a g-i(\theta_R/L)g\sigma_b.
$$

The bosonic F-string has no direct RR two-form coupling. Its metric coupling fixes the potential for a slow uniform orientation through second order in the angles,

$$
 V(g)=\frac{K}{2L}\,[\theta_L^2+\theta_R^2-2\theta_L\theta_R D_{ab}(g)],
 \qquad D_{ab}(g)=\tfrac12\operatorname{tr}(g^\dagger\sigma_a g\sigma_b).
$$

Thus $-L\,\partial_{\theta_L}\partial_{\theta_R}V/(2K)=D_{ab}/2$. For example, $D_{33}/2=(n_0^2-n_1^2-n_2^2+n_3^2)/2$, exactly a unit-Frobenius-norm P36 quadrupole. The nine choices span $(1,1)$. Their Haar covariance is $\langle D_{ab}D_{cd}\rangle=\delta_{ac}\delta_{bd}/3$. A spatial rotation by a single factor gives the orientation-independent quadratic energy $K\theta^2/(2L)$. Two independently varied rotation factors are needed to see the quadrupole.

## A gap and a static fourth derivative

The spatially resolved Gaussian expansion supplies a way to calculate the relevant energy slope without assuming a particle Hamiltonian on $S^3$. For one local tangent coordinate the Euclidean action is $K\int d\tau\,dx\,(\partial\eta)^2/2$. Its spatial average has increment variance $|\tau|/(KL)$. The nonzero spatial Fourier modes have frequencies $2\pi |n|/L$. To first order in $1/K$ their self-contractions renormalize the normalization of a spatially averaged operator. Integrating a contraction connecting two linearized insertions over both spatial locations projects to momentum zero. Expanding a smooth angular harmonic $f$ in the tangent displacement and averaging the orientation gives, for $L\ll |\tau|\ll KL$,

$$
 \frac{-\partial_{|\tau|} C_f}{\langle f^2\rangle}
 =\frac{1}{2KL}\frac{\langle |\nabla f|^2\rangle}{\langle f^2\rangle}
 +o\big((KL)^{-1}\big).
$$

For $f=n_A$ and $f=D_{ab}/2$ the gradient ratios are $3$ and $8$. The corresponding overlap weights are $1/4$ and $1/12$. At a fixed $L/b$ the only soft angular configurations in the weak-curvature limit come from the sphere of uniform embeddings. Functions on this sphere contain one $(j,j)$ for each $j=0,\tfrac12,1,\ldots$. The finite gap to the other modes and the unique singlet fast vacuum give one leading line in each selected representation. This identifies the linear Euclidean slopes with $KL\Delta_1=3/2$ and $KL\Delta_2=4$. The numerical experiments below measure both slopes without using these values in the transfer operator or fit.

A static observable is the energy $E(\theta_L,\theta_R)$ of one winding unit above the vacuum with the same twists. Ordinary second-order perturbation theory in the mixed insertion gives the coefficient of $\theta_L^2\theta_R^2$,

$$
 -\frac{K^2}{L^2}\frac{\langle D_{ab}^2\rangle}{\Delta_2}
 =-\frac{K^3}{12L}\,[1+o(1)].
$$

Consequently the measurable energy derivative is

$$
 \boxed{\displaystyle -\frac{L}{K^3}
 \left.\partial_{\theta_L}^2\partial_{\theta_R}^2 E\right|_{0}
 \longrightarrow \frac13.}
$$

Take the derivatives at finite $K$ before the large-$K$ limit. Perturbation theory in the mixed source requires $K^2|\theta_L\theta_R|\ll1$. The two linear spatial currents integrate to zero at first order in a periodic fluctuation about a uniform string. Their terms quadratic in canonically normalized fluctuations have order $K^0$, while the mixed metric insertion has order $K$. With oscillator denominators of order $1/L$, the current terms can renormalize the effective mixed coupling at relative order $1/K$. Direct quartic terms in the classical area have order $Kb^2/L^3$. The $K^3/L$ term uses the small quadrupole energy denominator. The full static energy derivative is independent of the choice of trivialization for the quotient. A time-dependent pair of vector sources would additionally require the field-strength terms of the driven ten-dimensional solution.

## A separate measurement of the multiplicities

At zero spatial twist, introduce a flat left rotation $U$ around Euclidean time of extent $\beta$. Denote the wound trace relative to the bulk vacuum by $Z(U,\beta)$. Project to left spin $j$ with normalized group measure,

$$
 Z_j(\beta)=(2j+1)\int dU\,\chi_j(U)^* Z(U,\beta).
$$

The factor $2j+1$ makes this the trace of the projector. The ratio $Z_j/Z_0$ measures the dimension $d_j$ and the lowest excitation energy as $d_j\exp(-\beta\Delta_j)$ when higher states with the same left spin are suppressed. Choosing $\beta/(KL)$ fixed and positive suppresses all nonzero worldsheet momenta as $K$ increases. Projecting on one of the two groups leaves the multiplicity associated with the other group to be measured. A simpler center quotient $U=-\mathbf1$ distinguishes odd from even harmonics through $[Z(1)-Z(-1)]/[Z(1)+Z(-1)]$.

In the angular lattice calculation, cut the temporal seam, sample the resulting open cylinder, and restore the seam analytically. For each configuration set $q=\sum_x g_{\mathrm{first},x}g_{\mathrm{last},x}^\dagger$, a quaternion, $s=K|q|$ and $v=q/|q|$. The seam contributes $\exp[K\operatorname{Re}\operatorname{tr}(Uq)/2]$. Character orthogonality and the single SU(2) integral then give

$$
 \frac{Z_j}{Z_0}=
 (2j+1)\frac{\big\langle I_{2j+1}(s)\chi_j(v)/s\big\rangle_{\rm open}}
 {\big\langle I_1(s)/s\big\rangle_{\rm open}}.
$$

The Bessel function enters only in the integral over the final temporal bond. All other spatial and temporal links are sampled. In particular, the calculation allows different spins at each of the four spatial sites.

## Numerical measurements

The square lattice has one unit quaternion at each site and weight $\exp[K\sum_{\langle ij\rangle}n_i\cdot n_j]$. Its spatial lattice length is $N_s$. Closing the spatial bond in the presence of the holonomies gives $\operatorname{Re}\operatorname{tr}(g_x^\dagger e^{i\theta_L\sigma_a/N_s}g_{x+1}e^{-i\theta_R\sigma_b/N_s})/2$. The mixed derivative gives the spatial average of $\operatorname{Re}\operatorname{tr}(g_x^\dagger\sigma_a g_{x+1}\sigma_b)/4$ for the normalized probe. This is a bond observable at finite spacing. The independent static estimate differentiates the complete spatially twisted partition function, retaining all contact terms and exchanges of two linear currents.

Closed temporal simulations used $N_t=10KN_s$ with 6,144 stored measurements per grid and one single-cluster update algorithm. Each measurement was separated by a fixed number of updates selected after thermalization. Fits use both free gaps and free amplitudes, average the time origin and the symmetry-related components, and include the periodic image. The time windows in units of $KN_s$ are $0.11$–$1.25$ for the vector and $0.11$–$0.65$ for the quadrupole. The quoted errors are statistical, from a correlated fit and delete-one jackknife with 64 measurements per block. Doubling the block size and raising the lower fit time to $0.19KN_s$ gives a gap ratio $2.672(13)$ at $K=48$.

| $N_s$ | $K$ | $KL\Delta_1$ | $KL\Delta_2$ | vector weight | holonomy bond weight | $\Delta_2/\Delta_1$ | $-L E_{LLRR}/K^3$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 12 | 1.576(9) | 4.203(28) | 0.23783(19) | 0.07597(19) | 2.667(5) | 0.2976(27) |
| 4 | 24 | 1.545(11) | 4.131(32) | 0.24425(19) | 0.07997(19) | 2.674(6) | 0.3121(34) |
| 4 | 48 | 1.513(11) | 4.037(33) | 0.24726(19) | 0.08170(20) | 2.669(8) | 0.3276(33) |
| 8 | 24 | 1.563(9) | 4.178(26) | 0.24065(18) | 0.07698(17) | 2.674(5) | 0.3041(30) |
| Leading limit | | 1.5 | 4 | 0.25 | 0.08333 | 2.66667 | 0.33333 |

A linear fit in $1/K$ through the three four-site closed ensembles gives $KL\Delta_1=1.497(13)$, $KL\Delta_2=4.003(39)$ and $-LE_{LLRR}/K^3=0.335(4)$ at zero inverse stiffness. The individual fits have one residual degree of freedom. This extrapolation assumes higher powers are small on that sequence. In the P36 normalization it gives $\lambda_t b\Delta_1=0.784(7)$ and $\lambda_t b\Delta_2=2.096(21)$, against $\pi/4$ and $2\pi/3$. These are fixed-regulator extrapolations.

The temporal character measurement used independent ensembles with $N_s=4$, $K=48$. Each of five time extents had 65,536 open-cylinder measurements. Fits in $\beta/(KN_s)$ left the dimension and gap free in each representation. The standard errors propagate independently estimated projection errors at the five lengths. A 512-measurement block was used for each ratio estimate.

| $\beta/(KN_s)$ | $Z_{1/2}/Z_0$ | $Z_1/Z_0$ |
|---:|---:|---:|
| 0.2500 | 2.757(15) | 3.333(50) |
| 0.4010 | 2.197(16) | 1.796(43) |
| 0.5521 | 1.740(17) | 1.008(32) |
| 0.7188 | 1.383(20) | 0.549(36) |
| 0.9010 | 0.993(22) | 0.262(28) |

The fits give $d_{1/2}=4.036(38)$ and $KL\Delta_1=1.520(22)$, with $\chi^2/\mathrm{dof}=1.53$. For $j=1$ the fits give $d_1=8.86(28)$ and $KL\Delta_2=3.933(84)$, with $\chi^2/\mathrm{dof}=0.43$. Algebraic checks by direct Pauli-matrix multiplication, direct fourth differentiation of a finite sample partition function, and numerical integration of the seam kernel have maximum absolute discrepancies below $5\times10^{-14}$.

## Which microscopic states have been tested

The physical gaps in the registered units are $b\Delta_1=1/(8K)$ and $b\Delta_2=1/(3K)$ at $L=12b$. Here $b\pi/L=\pi/12$ for an individual antiperiodic Goldstino, and a bosonic state made of two opposite-momentum Goldstinos costs $bE=\pi/6$ at quadratic order. The first nonconstant bosonic Fourier momentum also has $b|p|=\pi/6$. The three normal bosons have $bm_B=2\sqrt2/3$ and the six massive fermions have $bm_F=2/3$ before adding spatial momentum. Two ordinary center-of-mass translations are fixed to zero momentum. The antiperiodic vacuum has no fermion zero-mode multiplet. Its singlet line over $S^3$ admits no Berry character of the diagonal $SU(2)$ stabilizer. Renormalization of the stiffness and source by the omitted fields affects the finite-$K$ numbers. [Aharony and Karzbrun, §5.3](https://arxiv.org/pdf/0903.1927#page=39)

The registered transverse-traceless bulk channels in the matching $(\tfrac12,\tfrac12)$ and $(1,1)$ representations start at $bM=2$ and $3$ on the unmodified throat. A different physical bulk channel is provided by the single fibre isometry vector sourcing one spatial angle. The transverse equation for this metric–RR combination has radial weight $p=e^{2\Phi}H$, proportional to $\sinh(2\rho)\sqrt H$. Its mass equation is $-(pu')'=b^2M^2 p u$. The regular-end quadratic-form estimate $p'/p>2$ and wide wave packets at large radius give its continuum edge $bM=1$. Inserting $u=v/\sqrt p$ shows that the transformed potential includes the square $[(\log\sqrt p)']^2$ that tends to one. This exact vector channel and the tensor thresholds concern the undeformed throat. The list supplies no universal lower bound on all channels that can mix at finite string coupling. A flat quotient inserts a boundary holonomy and does not require the absorption of an on-shell bulk particle at the tiny rotor frequency. [Bianchi and de Paula, Eqs. (110)–(117)](https://arxiv.org/pdf/1003.2536#page=19)

Finite-volume angular energies and twisted principal chiral fields have an extensive prior literature. The two-angle $O(4)$ model has published twisted thermodynamic Bethe ansatz equations, and known finite-volume energies test its Casimir dependence. The contribution here is the identification of exact ten-dimensional holonomies on the wrapped electric string, the normalization of a physical fourth derivative by its tension and curvature, and two spatially resolved measurements of its leading angular sector. The finite lattice study has no continuum or Ramond–Ramond worldsheet extrapolation. A full P36 result still calls for the normal bosons, antiperiodic Green–Schwarz fermions and physical ultraviolet matching in the same resolved calculation or dual flux-sector spectroscopy. [Ahn et al., §3](https://arxiv.org/pdf/1108.4914#page=9) · [Niedermayer and Weisz, §3.3](https://arxiv.org/pdf/1801.06858#page=12)

## Reproducing the static estimator

Let $A,J_L,J_R,D$ be sums over all spatial links and Euclidean times, including the factor $K$, for the coefficients of $1,i\sigma_a,-i\sigma_b$, and one insertion on each side in the twisted link. In link-angle variables $u=\theta_L/N_s$, $v=\theta_R/N_s$, the exact exponent relative to zero twist is

$$
 P=A(\cos u\cos v-1)+J_L\sin u\cos v+J_R\cos u\sin v+D\sin u\sin v.
$$

Independent rotations reversing the two axes make the ensemble averages even in each angle. Differentiating $\log\langle e^P\rangle$ gives

$$
 \begin{aligned}
 \partial_u^2\partial_v^2\log Z\big|_0={}&
 \left\langle A-2(J_L^2+J_R^2)+2D^2+4D J_LJ_R\right\rangle\\
 &+\operatorname{Cov}(J_L^2-A,J_R^2-A).
 \end{aligned}
$$

Dividing this expression by $N_tN_s^3K^3$ gives the reported positive static estimator. The program averages the two independent rotation axes exactly for each configuration. The temporal estimator samples different open-cylinder ensembles and has its own normalization. The reproducible packet contains the source, fits, exact-source checks and fixed-seed block averages. [Simulation](holonomy_worldsheet.cpp) · [Closed-cylinder analysis](analysis.py) · [Temporal character analysis](analyze_seam.py) · [Matrix and group-integral checks](source_check.py) · [Run instructions](REPRODUCE.md)
