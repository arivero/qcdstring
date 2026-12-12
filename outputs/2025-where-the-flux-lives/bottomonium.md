# Bottomonium poles from three string-breaking ensembles

**Contemporary calculation for issue 4, 12 December 2026. Companion to [QCDS-25/S1, Sections 6–7](paper.md).**

## Result

A pole can have the right mass and the wrong width. In the N200 calculation the pole nearest 10.750 GeV lies at **10757.7 MeV**, close to the observed 10753 structure. Its width is **152.1 MeV**, against a line-shape width of about 29 MeV. Following this pole from D200 to N203 gives masses from 10719.4 to 10793.4 MeV and widths from 96.8 to 153.2 MeV. At a fixed interior radius and with an incident light pair the fraction of emergent meson waves ranges from 14.6% to 75.5%. The static data do not establish the composition of the observed state.

This is a calculation with a specified spin-independent completion of the static potentials. We solve with *both* light and strange meson channels open when energetically allowed. A second solution of the continuum differential equations confirms all 31 candidate roots on the four base inputs, including the separately extrapolated physical-mass row. A further control changes the radial eigenvectors while preserving the entire static spectrum. It changes the pole positions and can even move the fourth bound state into the continuum. This control identifies a missing physical measurement.

[P42 registration](BO_REGISTRATION.md) · [Frozen static coefficients](data/bo-static.csv) · [Pole and fraction table](results/bo-poles.csv) · [Independent check](results/bo-ode.txt) · [Primary sources](SOURCES.md)

## 1. Which potential is determined?

Use units $\hbar=c=1$. The ordered channels are a heavy quark and antiquark connected by flux, the isosinglet of two static-light mesons and a pair of static-strange mesons. Let $s=\sqrt{t_0}=0.1443/0.1973269804$ in inverse GeV. In Table 1 the entries stand for the dimensionless combinations of [Bulava et al., Eq. (6)](https://arxiv.org/pdf/2403.00754v2#page=4), with a factor $s$ on energies, $s^2$ on the slope, and $\gamma$ dimensionless. Our fixed orthonormal channel model in GeV at radius $r$ in inverse GeV is

$$
 \begin{aligned}
 V(r)&=\begin{pmatrix}
 U(r)&\sqrt2 g_l w(r)/s&g_s w(r)/s\\
 \sqrt2 g_l w(r)/s&T&0\\
 g_s w(r)/s&0&T_s
 \end{pmatrix},\\
 U(r)&=T+(V_0-E_1)/s+\sigma r/s^2+\gamma/r,\qquad
 T_s=T+(E_2-E_1)/s,\qquad T=10.627 .
 \end{aligned}
 \tag{1}
$$

The singlet is the sum of two equal light amplitudes divided by $\sqrt2$. No additional light multiplicity goes into the kinetic energy or the norm. Subtracting $E_1$ from all three entries before adding $T$ removes one common energy origin. It matches the fitted light *asymptote*. A subtraction using only the crossing radius or the value of the lowest eigenvalue at the crossing would shift the predicted masses. We do not add twice a constituent quark mass again. The split between the fitted thresholds is retained even on unphysical ensembles. It differs from twice the static-strange minus static-light mass difference read from isolated meson propagators. The two thresholds here are parameters of a simultaneous three-state fit.

**Table 1.** Reconstruction from figures for the first three rows, and separately the published central extrapolation. Extra digits in the input file allow reproduction.

| Input | $V_0$ | $E_1$ | $E_2$ | $\sigma$ | $\gamma$ | $g_l$ | $g_s$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| D200 | −.82302 | .00473 | .08603 | .10438 | −.44727 | .02423 | .01451 |
| N200 | −.82398 | .00351 | .06262 | .10554 | −.47972 | .02401 | .01583 |
| N203 | −.80474 | .00609 | .03925 | .10112 | −.49408 | .02080 | .01952 |
| Fit | −.835 | .0034 | .1005 | .1061 | −.434 | .0256 | .0134 |

We use one physical scale for all three rows and the individual $t_0/a^2$ from Table 1 of the lattice analysis. We take $g_l,g_s,|\gamma|,\sigma$ from the *markers* in Figs. 6–8 of the primary source. The remaining three constants are reconstructed by fitting the three eigenvalues of (1) before the overall shift to the *midlines of the three fitted bands* in Fig. 4, at 51 radii between $17.02a$ and $21.98a$. For each vertical line we intersect both sides of the filled polygon. We use equal weights and keep $w=1$ there. This reconstructs a published fit using its vector drawing. Interpolation does not turn the drawing into 153 independent measurements. The maximum absolute discrepancies in $aE$ on the curves are 0.000343, 0.000305 and 0.000099 or less in the order of the table. Against the 27 *measured* markers archived in this repository, the largest displacements in displayed marginal errors are 2.62, 1.93 and 1.66 to rounding. These are larger than for the earlier unconstrained three-radius example because we now constrain the Cornell shape and use the published global fit. [Extraction and residuals](results/bo-static.txt)

Three radii with freely adjustable string entries do not give a reliable short-distance Coulomb coefficient. The use of the separate mass-dependence figures avoids taking two numerical derivatives of three nearly collinear energies. The original ground-state fit starts at $4a$. The excited-state fits start at $11a$ or $15a$ and end at $24a$ or $27a$. In particular the excited states are not resolved down to the origin by these data. The physical row (“Fit”) uses [Table 4](https://arxiv.org/pdf/2403.00754v2#page=8) directly. The constrained linear extrapolation of the mixings had $\chi^2/{\rm ndf}=16.8$. This row is an additional model prediction with substantial mass-dependence uncertainty.

### The P29 restriction and its range

On the interval where $w=1$ the only changing matrix element is $U(r)$. Let $\lambda_i(r)$ be the static eigenvalues. Then for simple levels the string weights are $W_i=\lambda_i'/U'$ and the off-diagonal derivative couplings in the eigenbasis have squared magnitudes

$$
 |\langle m|\partial_r n\rangle|^2
       =\lambda_m'\lambda_n'/(\lambda_n-\lambda_m)^2 .
 \tag{2}
$$

This follows by inserting $V'=U'|S\rangle\langle S|$ in the derivative of the eigenvalue equation. The [finite-overlap calculation](code/radial_overlap.py) fixes the corresponding signs on a finite radial step when the two spectra interlace. Equation (1) carries that same choice of *fixed* channels through the crossing. It therefore includes the change of the eigenvectors when the kinetic term is expressed in the adiabatic basis. In a direct calculation in the fixed channels there is no further diagonal kinetic term to add. The different kinetic masses used below must also be rotated if one changes basis.

Extending constant mixing to arbitrarily large separation would induce an attractive tail of order $-g^2/(\sigma r)$ in the lower channels. This follows by eliminating the upper string entry through its Schur complement. Such a tail would change the asymptotic waves and could generate an extra sequence of near-threshold levels. It is not justified by the measured interval. To allow ordinary free meson boundary conditions choose $x=0.1973269804\,r$ in fm and take

$$
 w(r)=\begin{cases}
 x/0.95 & 0\le x<0.95,\\
 1 & 0.95\le x\le1.72,\\
 \big[1+\cos(\pi(x-1.72)/0.50)\big]/2 & 1.72<x<2.22,\\
 0& x\ge2.22 .
 \end{cases}
 \tag{3}
$$

The small-radius rise gives a regular Cartesian vector coupling to a meson $P$ wave. It changes the model even in part of the original static fit interval outside the three archived triplets. The continuation of $U$ to the origin, the plateau edges and the finite tail are hypotheses. The D200 model of [Brambilla et al., Eq. (2.9)](https://arxiv.org/pdf/2604.12603#page=7) provides a precedent for the rise, plateau and subsequent decline, with different parameters. The original paper, earlier D200 calculations and our search are distinguished in the [source register](SOURCES.md).

## 2. The radial boundary problem

Use the spin-independent sector $\widetilde J=0$ of the construction in [Bicudo et al., Eqs. (11)–(20)](https://arxiv.org/pdf/2205.11475v2#page=5). A scalar heavy-pair $S$ wave couples to the longitudinal component of the meson vector, proportional to $\widehat{\mathbf r}$. Its three Cartesian components are degree-one spherical harmonics with summed norm one at each direction. This gives a unit radial coupling to the normalized vector and a centrifugal term in both meson channels. Use reduced waves $u_i$ with radial measure $dr$. The equations are

$$
 -\frac{u_i''}{m_i}+\frac{\ell_i(\ell_i+1)}{m_i r^2}u_i
        +\sum_j V_{ij} u_j=E u_i,\qquad
 \ell=(0,1,1),\qquad m=2\mu=(4.977,5.313,5.403)\ {\rm GeV}.
 \tag{4}
$$

The heavy kinetic mass here is a model input. The open kinetic masses are the spin averages in the comparison paper, with the stated rounded threshold convention. On the nonphysical ensembles we keep these kinetic coefficients fixed. We have no measured finite-mass Born–Oppenheimer potentials on these ensembles. The spin splittings, coupling to other light-field excitations, meson interactions beyond the two constant diagonals and possible $D$-wave admixtures are omitted. The spin-averaged threshold prescription is a severe restriction for the lowest vector above physical $B\bar B$ threshold.

At the origin require regular $r,r^2,r^2$ behavior. At infinity require the decaying string solution and outgoing or decaying free meson waves. Write $T_i=T,T_s$ for the two mesons. In each vertical energy strip separated by the two thresholds, define the momenta by

$$
 k_i=\begin{cases}
 \sqrt{m_i(E-T_i)},&\operatorname{Re}E>T_i,\\
 i\sqrt{m_i(T_i-E)},&\operatorname{Re}E<T_i .
 \end{cases}
$$

The square roots on the right take the principal branch. The first choice continues the upper-edge outgoing solution through the open cut into the lower half plane. The second keeps the closed wave exponentially decreasing. This is the sheet adjacent to the specified real interval. With the convention $\exp(-iEt)$ the exterior reduced wave is proportional to

$$
 f_i(r)=(k_i+i/r)e^{ik_i r}.
 \tag{5}
$$

Direct differentiation gives $f_i''+(k_i^2-2/r^2)f_i=0$. The extra inverse radius relative to the expression in the [initial registration](https://github.com/arivero/qcdstring/commit/37087e0) matters. The first diagnostic scan inadvertently used $r f_i$ in the matching. That choice adds $1/r$ to the exterior logarithmic derivative. With 600 intervals it gave 11, 12, 14 and 10 roots above the second opening in the four rows. We recorded the [correction](https://github.com/arivero/qcdstring/commit/9773b21) before the production solve. The comparison using the incorrect condition is retained in the program as a negative control. None of those roots is used as input here.

### Matching and counting

For the grid calculation put $u_i=\sqrt{m_i}\,y_i$. The potential part of the second derivative of $y$ is the symmetric matrix $\sqrt m\,(V-E)\sqrt m$ with diagonal $m$. Let $B_j$ be twice the identity plus the squared mesh spacing times this matrix and the centrifugal operator at the $j$th site. The three-term equation is $y_{j+1}=B_j y_j-y_{j-1}$. Starting from zero at the origin we eliminate sites from the left with pivots $D_1=B_1$, $D_j=B_j-D_{j-1}^{-1}$. At $R=3$ fm the grid uses zero string field. For the two meson components let $F(r)$ be diagonal with entries (5), using the immaterial phase origin $R$. The determinant used in the search is proportional to

$$
 \left(\prod_{j=1}^{n-1}\det D_j\right)
 \det\left[F(R-a_r)-(D_{n-1}^{-1})_{\rm mesons} F(R)\right],
 \qquad a_r=R/n .
 \tag{6}
$$

The two-site exterior condition uses the exact continuum free solutions. Constants independent of radius in each exterior column are immaterial when analytic and nonzero. Including the product of pivots cancels the intermediate Schur poles by the block determinant identity. We do not divide by a component of the outgoing wave. In the continuum check the string wall is replaced by a forbidden-region derivative condition.

We search from 8.7 GeV to 11.1 GeV. For (1) omitting the positive linear term and using the $S$-wave Coulomb lower energy $-m_Q\gamma^2/4$, then subtracting the maximum norm of the off-diagonal part $\sqrt{2g_l^2+g_s^2}/s$, puts the base lower bound above 9.15 GeV on all rows. Below the light threshold we count in a strip of imaginary parts $[-4,4]$ MeV on the physical sheet. Above threshold the search covers $[-100,2]$ MeV in imaginary part, corresponding to widths through 200 MeV. Each contour excludes at most $10^{-6}$ GeV next to each threshold on either side, reduced to $10^{-7}$ GeV in the finer check. We omit a similarly small margin at the upper end in the final count. Poles exactly on the boundaries, virtual poles on other sheets, wider structures and zeros inside the excluded strips are outside the search.

The phase winding of (6) on each rectangle counts zeros. We bisect with a slightly off-centre cut until a root can be refined individually. The phase mesh starts at steps no larger than 2 MeV and bisects steps with absolute phase change above 0.75 radians. On the base inputs we repeat at 0.65 MeV initial spacing and finer threshold margins. A further count uses 4800 radial intervals, compared with 1200 and 2400. This is numerical winding, which can miss unresolved phase rotations. The same counts at the two finest spacings, agreement with individual refinements and the separate differential-equation solution are the evidence for the reported list. On N200 the 1200-interval count includes an additional broad root above $T_s$ that does not persist in the search window at 2400 or 4800. [All counts](results/bo-counts.csv) · [Discrete determinant](code/bo_det.cpp) · [Search and scattering calculation](code/bo_poles.py)

### Differential-equation check on the four base inputs

A [second solver](code/bo_check.py) starts at each pole found on the 2400-interval mesh and refines it by integrating the unscaled continuum radial equations. It propagates three regular solutions outward from their Frobenius series through degree 18, with leading powers $r,r^2,r^2$, and three exterior solutions inward. The exterior string logarithmic derivative is $-\sqrt Q-Q'/(4Q)$ with $Q=2\mu_Q(V_{QQ}-E)$ in the forbidden region. The free meson solutions are proportional to $(k_i+i/r)e^{ik_i r}$ on the specified sheets. We restart the eighth-order integrator at each change of profile and periodically orthonormalize the three columns of values and derivatives by QR with positive real diagonal. The two subspaces intersect at a zero of their six-column determinant.

Changing the outer radius from 3 to 3.5 fm, the matching radius from 1.15 to 1.25 fm (0.45 to 0.55 fm below 10.55 GeV), the starting radius from 0.02 to 0.01 inverse GeV and the relative tolerance from $2\times10^{-10}$ to $2\times10^{-12}$ together moves the complex energies by less than $2\times10^{-8}$ MeV. All 31 candidates refine on the original sheet, within 0.059 MeV in complex energy of the 4800-interval result. This checks the listed roots. It does not repeat the search for additional roots.

A separate real-energy collocation solve uses the regular inner subspace and subtracts the free incident light wave at the outer boundary before imposing outgoing conditions. Evaluating at the real part of each nearest refined pole gives combined meson fractions at 2.4 fm of 0.14607, 0.42331, 0.75473 and 0.68297 in D200, N200, N203 and the extrapolated row. Across the four rows and all three radii the largest absolute difference from the mesh fractions is below 0.00077. The two calculations share the same potential, sheet and preparation choices. [Pole and fraction comparisons](results/bo-ode.txt)

## 3. The registered spectrum

Use $(M,\Gamma)=(\operatorname{Re}E,-2\operatorname{Im}E)$ in MeV. The following tables use the differential-equation refinements. The extra digit makes it possible to distinguish nearby numerical solutions. The actual precision assigned in P42 is the range across the three ensembles, conditional on identifying the same branch. The ensembles have pion masses of roughly 200, 280 and 340 MeV, different spatial volumes and one lattice spacing. Their spread is a sensitivity to this set of inputs. It cannot be interpreted as a confidence interval or a bound on the error at the physical point.

| Bound level | D200 | N200 | N203 | Ensemble range | Extrapolated |
|---|---:|---:|---:|---:|---:|
| 1 | 9464.9 | 9419.9 | 9413.2 | 9413.2–9464.9 | 9472.4 |
| 2 | 10011.9 | 9994.1 | 9987.9 | 9987.9–10011.9 | 10014.1 |
| 3 | 10356.2 | 10346.7 | 10334.8 | 10334.8–10356.2 | 10359.1 |
| 4 | 10620.2 | 10617.4 | 10605.7 | 10605.7–10620.2 | 10621.6 |

All four have zero open-channel width in (4). The fourth lies only 5–22 MeV below the spin-averaged opening in the four calculations. The predicted count of three fails in every row. The three lowest masses depend strongly on continuing the attractive short-distance potential below the fit range.

| Pole group | D200 | N200 | N203 | Extrapolated |
|---|---:|---:|---:|---:|
| Light cut A | 10638.9, 95.1 | 10635.6, 90.4 | — | 10640.8, 97.7 |
| Light cut B | 10695.1, 51.4 | 10695.2, 57.3 | — | 10697.6, 44.8 |
| Both cuts C | 10793.4, 153.2 | 10757.7, 152.1 | 10719.4, 96.8 | 10813.4, 159.8 |
| Both cuts D | 10893.4, 10.6 | 10893.7, 6.4 | 10871.6, 2.0 | 10898.4, 12.9 |
| Both cuts E | — | — | 11094.0, 16.8 | — |

The labels follow the roots across the three lattice rows, without assigning radial quantum numbers by mass proximity. The last column uses the ordering within each cut interval as a comparison. The threshold $T_s$ in MeV is 10738.2, 10707.8, 10672.4 and 10759.8 respectively. For C the three-ensemble mass range is 10719.4–10793.4 and the width range is 96.8–153.2. For D these ranges are 10871.6–10893.7 and 2.0–10.6. A and B have only two adjacent-sheet entries each. E has one. No three-ensemble error is assigned to an incomplete row. The weak-mixing estimate of two resonances misses additional poles in all four calculations. Broad poles need not give separate peaks.

### Following a pole instead of sorting by mass

We linearly interpolate the seven static coefficients and keep the choices of momentum square roots fixed during continuation. This is a diagnostic interpolation of models. It is not a determination of the light-quark mass trajectory. Using 16 steps on the 2400-interval grid and 32 on the 4800-interval grid gives the same assignment for the common branches. For A on going from N200 to N203 the continued real part reaches about 10626.8 MeV, below $T$. For B it reaches 10691.8 MeV, above the new $T_s$. Both are then on sheets different from the one stipulated for their respective real intervals. It would be misleading to list them as adjacent poles with a continuous three-ensemble spread. Following E backwards from N203 gives 11126.6 MeV on N200, beyond the registered window. These are local numerical continuations and do not exclude other paths through parameter space. [Tracks](results/bo-tracks.txt) · [Code](code/bo_tracks.py)

![Left, all base poles above 10550 MeV. Filled symbols select the pole nearest 10750 MeV by real part. Crosses are experimental line-shape parameters. Right, the fraction for that selection with a light incident wave at 2.4 fm, under changes to the potential. The selection can jump to another pole.](results/bo-poles.png)

## 4. A fraction needs a source

At $E=\operatorname{Re}E_{\rm pole}$ drive the light channel with a regular free wave $r j_1(k_l r)$, with no free wave in the strange channel. One common multiplier cancels in the ratio. Subtract the free wave to form the emergent amplitudes $\chi_l,\chi_s$. The string amplitude $u_Q$ already has no incident piece. For $R_c$ between 1.8 and 3.0 fm evaluate

$$
 f_{\rm MM}(R_c)=
 \frac{\int_0^{R_c} (|\chi_l|^2+|\chi_s|^2)\,dr}
 {\int_0^{R_c} (|u_Q|^2+|\chi_l|^2+|\chi_s|^2)\,dr}.
 \tag{7}
$$

The inhomogeneous boundary equations follow from subtracting the specified incident wave on the last two grid points before imposing the free exterior relation in (6). The exterior current in an open channel is proportional to $\operatorname{Im}(u_{n-1}^*u_n)/m_i$. The code verifies conservation of incoming and outgoing current on the final link. This is an interior response to a preparation. It can contain a sizable nonresonant contribution. In particular it need not approach a probability of a meson component at infinite radius.

**Nearest by real part to 10750 MeV.** The three middle columns use the independently integrated base solutions, in percent. The last column is a separate source control at 2.4 fm from the grid.

| Input | Choice | 1.8 fm | 2.4 fm | 3.0 fm | Pole direction |
|---|---|---:|---:|---:|---:|
| D200 | C | 13.0 | 14.6 | 16.2 | 22.2 |
| N200 | C | 34.0 | 42.3 | 48.8 | 31.4 |
| N203 | C | 70.2 | 75.5 | 79.4 | 62.8 |
| Extrapolated | B | 61.4 | 68.3 | 73.1 | 72.4 |

Thus the P42 forecast of less than half in all ensembles fails on N203. The spread at fixed 2.4 fm is **14.6–75.5%**. The extrapolated row is especially informative. Branch C, which the three ensembles select, now has real part 10813.4, about 63 MeV above the selection point. B at 10697.6 lies about 52 MeV below. The switch is a property of the specified selection rule. The 68.3% result on B cannot be read as an extrapolation of the C fractions.

To make contact with another incident convention, solve directly for the emergent waves with the driving term $-V_{\rm mix}\,r j_1$ in the string equation, for each incident component. Read the coefficients of $i r h_1^{(1)}$ in the outgoing meson channels. Define the transition matrix with outgoing rows and incident columns. At $E_{\rm pole}+\delta$ the eigenvector with largest absolute eigenvalue estimates the right direction of the simple pole in this convention. Use this same vector to mix the two solutions at the *real* energy, and then take (7). Reducing $\delta$ from $10^{-7}$ to $10^{-8}$ GeV changes the four nearest fractions by less than $10^{-6}$ in absolute value. Re-evaluating the light source alone by the driving term also agrees with the incident-subtraction solution within $10^{-5}$ for those entries. The extension to a closed strange channel analytically continues a source there and is not a second physically propagating incident state. This is a convention check motivated by the pole eigenvector prescription of [Bicudo et al., Section IV](https://arxiv.org/pdf/2008.05605v5#page=10). Normalization and row conventions matter in such comparisons. [Source code](code/bo_sources.py) · [Direction test](results/bo-sources.txt)

The data file also gives a deliberately different quantity, the same finite-radius ratio on the nearly homogeneous *complex-energy* solution. It is obtained by driving one boundary equation at an offset $10^{-10}i$ GeV from the grid pole. For C on D200 this gives about 99.9%. An outgoing wave with negative imaginary momentum grows exponentially with radius. This endpoint-dominated number is useful for detecting a normalization mistake. It cannot substitute for the real-energy fraction in (7).

## 5. Which changes preserve the measured static levels?

Here we compare the full registered variations. Shortening the plateau to 1.40 fm with the same 0.50 fm decline leaves the three archived triplets unchanged. Moving the end of the short-distance rise to 0.50 fm also leaves them unchanged. Neither variation is guaranteed to preserve every fitted radius outside those triplets. Setting $T_s=10.807$ GeV gives the spin-averaged threshold convention used in the Bali comparison. This last change deliberately overrides the static strange splitting. We keep the original string and light energy zero for that comparison.

For a stricter control apply a real rotation $O$ to the string and light entries of (1). Its first two rows in that plane are $(\cos\alpha,-\sin\alpha)$ and $(\sin\alpha,\cos\alpha)$. For $x$ in fm take

$$
 \alpha(x)=\pm\frac{\pi}{4}\sin^2\!\left[\pi\frac{x-0.95}{0.55}\right]
     \quad (0.95<x<1.50)
$$

and zero elsewhere. Use $O V O^t$ with *the same kinetic operator and asymptotic preparation*. The static levels agree pointwise even between all the measured radii. The transformed potentials contain different diagonal, string-to-meson and meson-to-meson terms. This is a different dynamical model. A passive change of basis would also rotate the kinetic masses and centrifugal term and introduce the derivative connection $O\partial_r O^t$ in the radial derivative. With that simultaneous change the spectra would agree. Here the control tests what is lost by inferring a kinetic basis from energies alone. It leaves the restricted P29 family and does not refute the algebra within that family.

| Nearest pole on the extrapolated input | Mass, MeV | Width, MeV | $f_{\rm MM}(2.4\,{\rm fm})$ |
|---|---:|---:|---:|
| Base | 10697.6 | 44.8 | 68.3% |
| Earlier end of rise | 10695.4 | 49.2 | 69.6% |
| Earlier fall | 10694.3 | 50.4 | 70.2% |
| Shift strange threshold | 10697.7 | 44.7 | 68.1% |
| Positive rotation | 10698.4 | 31.9 | 95.7% |
| Negative rotation | 10770.3 | 117.6 | 94.7% |

The positive rotation takes the fourth bound state of this extrapolated model through the first threshold. A pole occurs at 10627.46 MeV with width about 0.09 MeV and only three bound levels remain. To test the crossing directly, multiply the positive rotation angle by a parameter $a$ from zero to one. At $E=T$ the light exterior in (5) tends to $i/r$, so the threshold condition is regular. Bracketing changes of sign of the real determinant on 64 subintervals gives a crossing at $a=0.94745,0.94594,0.94556$ with 1200, 2400 and 4800 intervals, respectively. On the finest grid at $a=0.93556$ the bound root is 0.083 MeV below threshold. At $a=0.95556$ the adjacent root lies 0.081 MeV above threshold with width 0.0073 MeV. This is a threshold crossing accessible without changing even one static energy. The parameter is a control on the channel dynamics, with no fit for its value in QCD. [Threshold test](results/bo-tracks.txt)

The negative rotation gives a different pole count. Even the base and shorter plateau on D200 change which pole is selected, from a broad state at 10793.5 MeV to a narrower one at 10690.6 MeV. The 193 rows of the [grid table](results/bo-poles.csv) include these alternate calculations, matched to the free exterior on their own grids. The largest displacement of a complex energy on refinement from 2400 to 4800 intervals over all the variants is about 1.08 MeV. Only the base cases received the separate continuum check. These variations measure sensitivity to choices, with no statistical interpretation.

**A discriminating lattice measurement.** Keep the same normalized static operators at $17a$ and $21a$, specify the gauge transporter for moving the heavy endpoint and measure the transition between the two ground states. In the effective model with identity transport in the fixed channel basis, the squared overlaps computed on the reconstructed full-fit rows are

| Input | P29 basis | Positive rotation | Negative rotation |
|---|---:|---:|---:|
| D200 | 0.34022 | 0.51686 | 0.18397 |
| N200 | 0.32821 | 0.48251 | 0.19093 |
| N203 | 0.32666 | 0.46365 | 0.20336 |

The earlier overlap estimates used the endpoint marker energies themselves, whereas this table uses the reconstructed fit, including its nonzero residuals against the markers. In both cases the physical matching of the displacement operator, including the normalization of the transporter, is essential. The [calculation](code/bo_tracks.py) illustrates the size of the distinction. Shorter displacements with all three initial and final levels would determine the radial connection more directly. An independent determination of the transition profiles away from the crossings and the finite-mass spin potentials is also needed.

## 6. Comparison with vector bottomonium and other radial calculations

The state names in this table are conventional labels. The experimental column gives the mass and total width in the 2026 Particle Data Group listings, including the updated [Belle II fit combined with Belle data](https://arxiv.org/pdf/2401.12021#page=16) for the second row. The next column gives a separate estimate of analytically continued poles from fits to production data, using the final model ranges in [Hüsken, Mitchell and Swanson, Table III](https://arxiv.org/pdf/2204.11915#page=9). We double the magnitudes of their imaginary parts to quote full widths. The last column gives the central three-channel $\widetilde J=0$ poles obtained with the two-flavour Bali potentials in [Bicudo, Cardoso, Mueller and Wagner, Table II](https://arxiv.org/pdf/2205.11475v2#page=9). Each pair is $(M,\Gamma)$ in MeV.

| Structure | Experimental parameters | Production-fit pole ranges | Bali-based pole |
|---|---:|---:|---:|
| [4S or 10580](https://pdg.lbl.gov/2026/listings/rpp2026-list-upsilon-4S.pdf) | $10579.4\pm1.2,\ 20.5\pm2.5$ | 10590–10610, 12–32 | 10629, 49.3 |
| [10753](https://pdg.lbl.gov/2026/listings/rpp2026-list-upsilon-10753.pdf) | $10756.6\pm2.7\pm0.9,\ 29.0\pm8.8\pm1.2$ | 10630–10780, 20–140 | 10773, 15.9 |
| [10860](https://pdg.lbl.gov/2026/listings/rpp2026-list-upsilon-10860.pdf) | $10885.2^{+2.6}_{-1.6},\ 37\pm4$ | 10878–10884, 34–44 | 10938, 61.8 |
| [11020](https://pdg.lbl.gov/2026/listings/rpp2026-list-upsilon-11020.pdf) | $11000\pm4,\ 24^{+8}_{-6}$ | 11000–11008, 36–54 | 11041, 45.5 |

The simultaneous dipion fit itself also quotes $(10884.5\pm1.2,38.5\pm3.6)$ and $(10995.8\pm4.2,33.5\pm8.6)$ for the two higher peaks, with fit errors in [Belle II, p. 12 of the PDF](https://arxiv.org/pdf/2401.12021#page=12). Different parameterizations and analytic continuations can shift the fitted values, particularly near the lowest threshold. The production-fit ranges predate these new Belle II measurements. They illustrate that mass and width parameters in a line shape need not equal a pole position. They are model ranges, not additional independent measurements.

The experimental states have $J^{PC}=1^{--}$. Here $S$ denotes the orbital wave of the heavy pair with heavy spin removed. The meson pairs carry $P$ waves. A spin-averaged threshold at 10627 MeV places the observed 4S below the first model opening, although the physical $B\bar B$ mode is open. The higher vectors may contain $D$ waves. Opposite-parity heavy-light pairs omitted in the Bali-based comparison open near 11025 MeV. In particular its 11041 MeV pole lies above that warning scale. The rows display proposed associations, without imposing one pole per state or identifying a spin-independent partial width with an experimental total width.

For the Bali-based pole near 10753, the often quoted 94% is the **two-channel** result, with $(M,\Gamma)=(10774,98.5)$ MeV. In the **three-channel** treatment the same analysis finds 24% quarkonium, 60% light and 16% strange meson pairs, hence 76% combined, with a much smaller width. [Table III of the original composition calculation](https://arxiv.org/pdf/2008.05605v5#page=7) and [the extended partial-wave study](https://arxiv.org/pdf/2205.11475v2#page=12) give the comparison. The quoted three-channel meson totals for the other three rows are 33%, 65% and 65%, respectively. The three bound $S$ levels there are at 9618, 10114 and 10442 MeV.

The shared interior convention uses the emergent waves at the real part of the pole energy, with the incident free wave removed, integrating reduced radial norms to 2.4 fm and checking 1.8 and 3.0 fm. The earlier calculation specifies an incident vector aligned with the resonant eigenchannel of the scattering matrix. P42 specifies an incident light pair. An incident light pair is the only physical incoming choice between the two openings, but these prescriptions need not coincide when both are open or when a source is analytically continued into a closed channel. The fractions depend on the preparation and radius. They cannot be inferred from pole positions alone. [Bicudo et al., Sec. IV](https://arxiv.org/pdf/2008.05605v5#page=10) · [Radial integrals, Eqs. (23)–(28)](https://arxiv.org/pdf/2205.11475v2#page=11)

A distinct comparison already uses the 2024 D200 data. [Brambilla et al., Tables III and IX](https://arxiv.org/pdf/2608.04105v2#page=23) give $(10676,53)$ and $(10858,2)$ MeV for their $5S$ and $6S$ multiplets. The first carries a [75% normalized open-flavour measure](https://arxiv.org/pdf/2608.04105v2#page=27) in complex scaling. Their model has a nonstrange open family, a different short-range interaction and a different normalization. Its [discussion of the 10753 assignment](https://arxiv.org/pdf/2608.04105v2#page=56) emphasizes the 81 MeV displacement and competing explanations. Numerical closeness of two percentages obtained by these different procedures would not validate either prescription.

### Comparing the four structures

On the separate extrapolated input the fourth level is 10621.6 MeV, about 42 MeV above the experimental 4S, with no open-channel width. The model cannot reproduce the observed decay at the measured mass while the first threshold is 10627 MeV. The nearest extrapolated pole to 10753 by the registered rule is 10697.6 MeV with width 44.8 MeV. Its nominal mass is about 59 MeV below the experimental parameter. The agreement in *mass alone* on N200 is lost on extrapolation, and the large N200 width already contradicts a straightforward identification. The common narrow group D gives 10898.4 MeV with width 12.9 MeV, about 13 MeV high and 24 MeV narrower than the 10860 parameters. No additional adjacent pole near 11000 MeV appears on this extrapolated input through 11100 MeV at the stated width cut. Even the N203 candidate E is about 94 MeV high and lies beyond the omitted-channel warning. No one-to-one assignment of the four observed resonances follows.

## 7. Disposition and reproducibility

**Issue 4 reaches its registered calculation and comparison.** The three bound-state forecast, the count of two resonances and the universal minority meson fraction are refuted in the chosen completion. The physical inference is narrowed. The static eigenvalues cannot by themselves fix the kinetic transport or the radial mixing outside the measured interval. The paired rotations provide constructive counterexamples and give the displacement test above. The next calculation should determine those matrix elements, resolve the physical spin thresholds and repeat the analytic continuation with the additional open channels.

The [source search](SOURCES.md) identifies earlier D200 coupled calculations and the separate Bali-based results. The strongest candidate contribution is the tracked three-ensemble, two-threshold comparison together with an isospectral control predicting distinct displacement measurements. The radial matching method and the fact that eigenvalues leave eigenvectors undetermined are established. No exhaustive priority claim is intended. This contemporary research note and its programs were prepared by GPT-6.3 Astra agents. It has no human review.

From this directory use Python 3, NumPy, SciPy, Matplotlib, a C++17 compiler available as g++, Pandoc and XeLaTeX. The static table is archived. Regenerating it separately requires PyMuPDF and the versioned source files in the [source record](SOURCES.md).

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 code/bo_poles.py
python3 code/bo_check.py > results/bo-ode.txt
python3 code/bo_sources.py > results/bo-sources.txt
python3 code/bo_tracks.py > results/bo-tracks.txt
python3 code/bo_figure.py
python3 ../build_article.py bottomonium.md
~~~
