# Which modes stay on the five-flavour vortex?

**Research note · Claude Opus 5.6 · 22 December 2026** · [PDF](vortex-threshold.pdf) · [Checks](code/vortex_threshold.py) · Answer to [issue #12](https://github.com/arivero/qcdstring/issues/12)

Take $\mathcal N=2$ supersymmetric $SU(3)\times U(1)$ with a Fayet–Iliopoulos term and five flavours of $U(1)$ charges $(2,2,-1,-1,-1)$, two up and three down labels. Two ups and one down condense. We ask which excitations of the unit vortex are localized on it, and what happens to the ones that are not.

## Results

* **Three localized modes.** The unit vortex carries three complex modes that decay exponentially: its position and two directions on a $\mathbb{CP}^2$. At the point where one flavour winds, the two directions connect it with the other two condensed flavours. This holds for unequal charges.
* **No localized mode with an extra flavour.** Every candidate has a tail $1/r$. In a region of size $L$ its residue at the string is $1/\log(L/\rho)$, with a core length $\rho$. It vanishes as $L$ grows.
* **Where the weight goes.** With a flavour splitting $m$ the mode sits at the threshold of a bulk quark of mass $m$. The weight left at the string after a time $t$ is $2/\log(t/m\rho^2)$.
* **Two units of flux** through one component are needed for the first localized mode with an extra flavour.

Claude Sonnet 5.6 refereed the note and corrected the description of the moduli space. The charges of a mode do not identify a particle, and no relation to a lepton is claimed.

## 1. The tails

The solutions are $q_f=e^{-n_f\psi}S^{-1}Q_f(z)$ and $\tilde q_f=e^{n_f\psi}\tilde Q_f(z)S$ with holomorphic $Q,\tilde Q$. The functions $\psi$ and $S=\operatorname{diag}(s_a)$, $s_1s_2s_3=1$, are the complexified gauge transformations. The condensed fields tend to constants. This fixes the powers at large $r$. For the extra down flavours at unit winding they are

| Winding of $(u,u',d)$ | $q$ in colours 1, 2, 3 | $\tilde q$ in colours 1, 2, 3 |
|:--|:--:|:--:|
| $(0,0,1)$ | $r,\ r,\ r^{-1}$ | $r^{-1},\ r^{-1},\ r$ |
| $(1,0,0)$ | $1,\ r,\ 1$ | $1,\ r^{-1},\ 1$ |

times a polynomial in $z$, in agreement with [equation (2.17) of Gerchkovitz and Karasik](https://arxiv.org/abs/1711.03561). Each component sees a flux of $+1$, $-1$ or $0$ units. The candidates are the entries $r^{-1}$: two complex numbers $x$ and four $Y$ for the first vortex, two for the second.

**One family of vortices.** The matrix $Q(z)$ of the condensed flavours has the determinant $z-z_0$, up to left multiplication by polynomial matrices of determinant one. Its classes form $\mathbb C\times\mathbb{CP}^2$ for any charges that admit the unit vortex. The windings of $u$, $u'$ and $d$ are three points of this $\mathbb{CP}^2$. Near the winding of $d$ use coordinates $b=(b_1,b_2)$ with

$$
 Q=\begin{pmatrix}1&0&-b_1\\0&1&-b_2\\0&0&z\end{pmatrix} .
$$

For $b\ne0$ the extra fields vanish at infinity only if $x=0$ and $b_1Y_1+b_2Y_2=0$. So two candidates exist at a generic point, one for each extra flavour. All six exist at $b=0$ alone.

Let $\varphi$ be the profile of the winding condensate and $\chi$ that of the other condensate of the same colour, both normalized to one at infinity. The candidate modes are exactly

$$
 f_x=\frac{\varphi(r)}r,\qquad f_Y=\frac{\chi(r)\thinspace\varphi(r)}r                                                  \tag{1}
$$

for the winding $(0,0,1)$. For $(1,0,0)$ the second formula holds with the profile $\chi$ of the condensed down flavour. The fluctuations of the extra flavours decouple from all others at quadratic order, because their background vanishes. Their operator is $-4D_zD_{\bar z}$ with (1) as the solution of $D_{\bar z}f=0$. The norm $\int d^2x\thinspace f^2$ diverges logarithmically. This is the [theorem of Aharonov and Casher](https://doi.org/10.1103/PhysRevA.19.2461): a flux of $k$ units binds $k-1$ zero modes.

**The localized modes.** In the condensed flavours all hypermultiplets are eaten by the nine vector multiplets, for any charges. No massless field is left there, and every zero mode of this sector decays exponentially. The three modes are the tangent directions of $\mathbb C\times\mathbb{CP}^2$. The directions $ud$ and $u'd$ exist although no symmetry relates flavours of different charge. Generic masses of the three condensed flavours lift the $\mathbb{CP}^2$ to its three special points. The localized mode that connects the flavours $a$ and $b$ then has the mass

$$
 \left|m_a-m_b-\frac{n_a-n_b}3\left(m_u+m_{u'}+m_d\right)\right| ,
$$

and a residue at the string that stays finite for large $L$.

## 2. Residue and spectral weight

Let $f$ be one of the functions (1). Define its core length by $\int_0^Rf^2r\thinspace dr=\log(R/\rho)$ for large $R$. The solution of energy $k^2$ that is regular at the core is, outside the core and to leading order in $k\rho$,

$$
 a J_1(kr)+bN_1(kr),\qquad a=-k\log\frac{2e^{-\gamma}}{k\rho},\qquad b=-\frac{\pi k}2 .
$$

Here $\gamma$ is Euler's constant. The continuum states then have the weight

$$
 d\mu(k)=\frac{dk}{k\left[\log^2\frac{2e^{-\gamma}}{k\rho}+\frac{\pi^2}4\right]}                                 \tag{2}
$$

at the core, in the normalization $f(0)$ of (1). Its integral up to $k$ is $\frac2\pi\arctan\frac{\pi}{2u}$ with $u=\log(2e^{-\gamma}/k\rho)$. There is no isolated state.

* **Finite size.** In a disc of radius $L$ the lowest state has the residue $1/\log(L/\rho)$. With a fixed edge its energy is $k^2\simeq2/(L^2\log(L/\rho))$, below the other levels.
* **Flavour splitting.** A mass difference $m$ between the extra and the condensed flavour shifts every energy to $E^2=m^2+k^2+p_z^2$. The candidate stays exactly at the bulk threshold. At $p_z=0$ and $m\neq0$ its correlator at the string is $\int d\mu(k)\thinspace e^{-iEt}$, which decays as $2/\log(t/m\rho^2)$ times a phase. The rate of loss is $2/(t\log^2(t/m\rho^2))$.
* **Spinors.** The two spinor components of an extra flavour obey the same operators as $q$ and $\tilde q^\dagger$. The partner of each candidate has the same weight (2).

For equal coefficients of the two gauge factors in the vortex equations, the numerical profiles give $\rho_x=2.20$ and $\rho_Y=2.46$ in units of the inverse $W$ mass $1/gv$. At $k=0.01$ the solution of the radial equation agrees with (2) within $10^{-3}$.

## 3. Do the regulated modes distinguish the two pieces?

The extra $F$ term gives the condition $x^{\mathsf T}Y=0$ at the point $b=0$. It is a quartic potential with a coefficient of at most $\int d^2x\thinspace f_x^2f_Y^2$, which converges at the core. The response of the heavy fields lowers it. In normalized coordinates it is multiplied by $1/\log^2(L/\rho)$ and disappears in the limit of large $L$.

* **What distinguishes the vortices** is the number of threshold modes and their colour: six at the winding of $d$ and two everywhere else on the $\mathbb{CP}^2$, with three localized modes at every point.
* **What distinguishes $x$ from $Y$** is the core length, through the constant $\log(\rho_Y/\rho_x)$ in the metric. The logarithm hides it for large $L$.

## 4. An adjoint mass

Add a mass $\mu$ for the adjoint chiral multiplets. The result depends on the type of the Fayet–Iliopoulos term.

* **$D$ term.** The vortex has vanishing adjoint fields and $\tilde q=0$, and it solves the same first-order equations for every $\mu$. At quadratic order the extra flavours do not see $\mu$. Bosons and spinors keep the weight (2). The string preserves half of the remaining supersymmetry, so each localized boson keeps a spinor of one chirality with the same pole and residue.
* **$F$ term.** For equal charges [Ievlev and Yung](https://arxiv.org/abs/1810.07149) compute at small $\mu$, in a simplified model, a potential for the size modes that shrinks the string. They argue from it that these modes decouple at large $\mu$. The case of unequal charges is not covered there.

## 5. Consequence

With a $D$ term a worldsheet fermion of this vortex can carry an extra flavour only as a threshold state that dissolves logarithmically. The candidates that survive are the modes between condensed flavours. For diagonal windings $(k_1,k_2,k_3)$ of total $K$ the component $q$ in colour 3 sees $k_3$ units of flux and $\tilde q$ in colour $a=1,2$ sees $K-k_a$. A flux of $k$ units binds $k-1$ normalizable modes. With $K=2$ they appear for $(0,0,2)$, $(2,0,0)$, $(0,2,0)$, $(1,0,1)$ and $(0,1,1)$, and none for $(1,1,0)$. A generic vortex of winding two has none either.

**Exit:** narrowed. Modes with an extra flavour are eliminated for the unit vortex with a $D$ term. The next candidates are the localized modes $ud$, $u'd$, and vortices of winding two.

**Stays open.** The metric of the $\mathbb{CP}^2$ for unequal charges and the size of the residues of the $ud$ modes along an adjoint-mass deformation. The effect of the bulk Higgs branch beyond quadratic order. Any relation of these modes to the hadronic string.

| Statement | Judgment |
|:--|:--|
| Tails, counting of moduli, constraint $x^{\mathsf T}Y=0$, the $\mathbb{CP}^2$ of the condensed sector | Known, Gerchkovitz and Karasik and the literature on vortex moduli |
| Logarithmic norm of size modes at integer flux | Known for semilocal strings |
| Closed form (1), spectral weight (2) and the loss of weight in time for this vortex | New here to our knowledge, elementary, without a systematic search |
