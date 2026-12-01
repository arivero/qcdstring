---
title: "Which screened static pairs couple to a two-colour string?"
subtitle: "Contemporary research note on prediction P34"
date: 1 December 2026
---

In two-colour gauge theory with two equal-mass fundamental Dirac fermions, a charged pair of static-light hadrons measures exactly the same Euclidean correlator as a particular neutral pair. This determines the flavour-singlet correlator that can mix with a bare string from two diagonal measurements. The equality holds at each separation, including the region where the string breaks. It follows from a light-flavour symmetry at the two fixed endpoints and requires no fitted breaking distance, mixing angle or light-hadron mass.

## Two distinguishable sources and the screening operators

Work at zero quark chemical potential with flavour-blind boundary conditions and a symmetry-invariant state. Put a distinguishable static colour probe at each of $x,y$ with $R=|x-y|>0$. Use the same temporal action in all channels and factor out heavy spin. For $SU(2)$, the invariant tensor $\epsilon_c=i\sigma_2$ identifies the fundamental with its conjugate, so two external anticolour sources can represent a static source and antisource. Only the light fields transform under the global symmetry below. The probes carry no light quark number.

At each end use a common Weyl projection $P$ of the light quartet
$$
\Psi=P(u,d,\tilde u,\tilde d),\qquad \tilde q=\epsilon_c C\bar q^{\mathsf T}.
$$
Here $C\gamma_\mu^{\mathsf T}C^{-1}=-\gamma_\mu$. A quark and its charge conjugate have light quark numbers $+1,-1$. The colour indices of the four fields transform identically. Positive equal Dirac masses and the flavour-degenerate Wilson term preserve the compact symplectic group $Sp(4)$ acting on this quartet. This is the same symmetry underlying the known pion/diquark identity. In a Weyl basis the quark mass and the Wilson Laplacian pair the quartet indices through the invariant antisymmetric form $J$; the covariant kinetic term is flavour diagonal. The Wilson propagator obeys $S=K S^{\mathsf T}K^{-1}$ with $K=C\otimes\epsilon_c$ and the transpose interchanging all site, colour and spin labels. [Lewis, Pica and Sannino, Eqs. (4)–(5) and (11)–(15)](https://arxiv.org/pdf/1109.3513)

Write $B_{AB}$ for the ordered product of the colour-singlet fields $h_x\Psi_A(x)$ and $h_y\Psi_B(y)$, $1\leq A,B\leq4$. Fix the order of the fields and reverse it in the adjoint. Spin projections and covariant smearing can differ between $x$ and $y$ but must agree between flavour partners at each end. Exchange of **flavour indices** keeps positions, spins and source labels fixed. Write $e_{AB}$ for the coefficient tensor selecting $B_{AB}$ and set $E_{AB}=(e_{AB}-e_{BA})/\sqrt2$. These tensors have unit Frobenius norm. This normalization fixes the relative coefficients of the operators before any ensemble measurement.

## The correlator identity and the singlet projection

Use phases $J_{13}=J_{24}=1$, $J_{31}=J_{42}=-1$ and zero otherwise. The antisymmetric product of two quartets contains one singlet and one irreducible five-dimensional representation:
$$
\wedge^2\mathbf4=\mathbf1\oplus\mathbf5,\qquad
S=J/2=(E_{13}+E_{24})/\sqrt2.
$$
The kernel of contraction with $J$ is the $\mathbf5$. Under vector isospin and light quark number it decomposes as $\mathbf3_0\oplus\mathbf1_{+2}\oplus\mathbf1_{-2}$. The normalized neutral member $N=(E_{13}-E_{24})/\sqrt2$ has $I=1,I_3=0$. The charged member $D=E_{12}$ has $I=0$ and light quark number $+2$. Both members have the same fermion parity.

For coefficient tensors $v,w$ let $C_{v,w}(R,T)$ be the two-point function of the selected pair operators, including both static transporters. Write $C_v=C_{v,v}$. The tensor of correlators commutes with the simultaneous flavour transformation of its two endpoint indices. On the irreducible fiveplet it is proportional to the identity, and its matrix element between the fiveplet and singlet vanishes. This argument also holds for different common choices of sink and source profiles, since it intertwines two copies of the same flavour representation. With matching profiles one obtains
$$
C_D=C_N,\qquad C_{S,N}=C_{N,S}=0,\qquad
\boxed{C_S=2C_{E_{13}}-C_D}.
$$
The last equality follows from $E_{13}=(S+N)/\sqrt2$. Thus measuring an antisymmetrized, one-flavour neutral source together with a charged pair removes the fiveplet exactly. Using a single ordered $B_{13}$ in this subtraction would also admit the symmetric ten-dimensional representation. The subtraction requires the full two-point functions, including same-slice annihilation contractions. In an infinite-time transfer representation the equality for all integer $T/a$ makes the two matched positive spectral measures equal: their moments on the compact transfer interval determine the measures. A level must have overlap with the specified source to appear in either measure.

Let $F$ be a light-flavour-blind open spatial Wilson string with the same two external probes and let $M_{AB}$ denote its transition correlator to $B_{AB}$. This invariant two-index tensor has the form $M=mS$. Consequently
$$
M_{13}=M_{24}=-M_{31}=-M_{42}=\tfrac12 M_S,\qquad
M_D=M_N=0,
$$
where $M_S=\sum_{AB}S_{AB}^*M_{AB}$. Each of the four ordered components has one quarter of the squared singlet amplitude when $M_S\ne0$. This ratio is an overlap of specified normalized operators. The total transition magnitude and its dependence on $R$ remain dynamical. Only the singlet of these screened sources can enter a variational mixing matrix with $F$. This identifies which channels to combine when resolving the string and broken-string levels.

## Direct contraction in a noncommuting link background

P34 was entered in the project ledger before this numerical contraction. On a $4\times2\times2\times5$ lattice the calculation draws one independent Haar $SU(2)$ matrix for each positively directed link, with seed 20261201. It solves the four-dimensional Wilson equation with four Dirac components and two colours per site for each light flavour. We use $r_{\rm Wilson}=1$, periodic space, antiperiodic fermionic time and bare masses in lattice units. The two endpoints select spin components 0 and 1 of the first Weyl block. At the source the adjoint uses $\bar q\gamma_4$. The numerical contraction forms all three Wick pairings of four Grassmann fields and multiplies by the two actual temporal Wilson lines. A spatial link product joined by $\epsilon_c/\sqrt2$ provides the bare string. Neither the symplectic Clebsch coefficients of the mixing tensor nor the singlet subtraction is imposed on the calculated correlator matrix. [Contraction code](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/code/two_colour_endpoints.py)

| $(am_u,am_d)$ | $(R/a,T/a)$ | $\lvert C_D-C_N\rvert/\max(\lvert C_D\rvert,\lvert C_N\rvert)$ | $\lvert M_{13}/M_S\rvert^2$ |
|---|---:|---:|---:|
| $(0.25,0.25)$ | $(1,1)$ | $3.27\times10^{-16}$ | 0.250000 |
| $(0.25,0.25)$ | $(2,2)$ | $8.83\times10^{-16}$ | 0.250000 |
| $(0.25,0.85)$ | $(1,1)$ | 0.009236 | 0.316746 |

The independent reconstruction of $C_S$ from the two diagonal channels has relative residuals $6.71\times10^{-16}$ and $3.49\times10^{-16}$ at equal masses. Changing one mass gives a residual of $0.247$. A fixed link field need not be invariant under time reflection, so individual contractions can be complex. Gauge averaging with the two degenerate determinants preserves the exact identities. This single configuration checks the operators and contractions. A dynamical ensemble with a variational source basis and increasing Euclidean time would determine the physical singlet mixing and its avoided-crossing scale. [Numerical values](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/results/two-colour-endpoints.json)

## Relation to the QCD string programme

The Gemini QCD conversation (pp. 15–19) suggests two-colour matter as a direct test of pion–diquark pairing and dynamical screening. The companion *Vacuum-Immune Spectral Gap Criteria* (Remark 4.4, p. 11) emphasizes equality of the ordinary light-hadron correlators. Their Wilson-fermion realization is established in the literature. Here we transport two distinguishable external charges and use the charged member to reconstruct the neutral singlet which a string can actually mix with. Simulations of two-colour gauge theory with dynamical staggered matter in $2+1$ dimensions have separately measured the flattening of the static potential at twice the static-light mass. That measurement fixes a screening threshold in its own theory. The present $3+1$-dimensional Wilson calculation isolates the flavour of the screening operators and supplies no physical value for the threshold. [Trottier and Wong, static potential and local colour fields](https://arxiv.org/abs/hep-lat/0408028)

**P34 is reached for the finite two-colour correlator identities.** At three colours the antifundamental light cloud and the scalar diquark at a single heavy source have opposite grading and a baryon-number transition between them. The conserved odd charge, if it exists, requires an independent construction. The two-colour test uses an ordinary flavour generator acting on two screened endpoints and leaves both this three-colour question and P12's physical breaking distance open. [Three-colour endpoint test](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/endpoint-partner-test.md)

From this note’s directory, reproduce the contraction with

~~~sh
OPENBLAS_NUM_THREADS=1 python3 code/two_colour_endpoints.py
~~~
