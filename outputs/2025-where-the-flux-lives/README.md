# Where does the QCD string live before it breaks?

**QCDS-25/S1 · December 2025 · Third edition · editorial clarification y2025-v3.1**

The article follows a static colour source and antisource while the QCD flux tube between them breaks into two mesons. Lattice QCD showed thermal screening in 1998 and resolved string breaking at zero temperature by 2005. The 2025 slot follows a quark-mass study and a holographic internal-coordinate study, both published in 2024. [Article](paper.md) · [PDF](paper.pdf) · [Primary sources](SOURCES.md)

**What the first nonconstant internal mode measures.** Section 10 derives zero coupling to the even static source and signed left-quark overlaps of +1.28211 and −1.28211 at the specified neck. For the colour curvature these signs force the leading odd response to vanish between isosinglets across two-flavour string breaking. In three-flavour QCD a strange-quark loop gives a separated short-distance contribution to the static potential. Its sign, normalization and quark-mass dependence follow from the matched operator. A strange-current three-point function at breaking would test this one odd component. Distinct reflection-symmetric flux distributions give the same zero for it. [Section 10](paper.md#10-what-the-first-internal-mode-measures-in-qcd) · [Mode calculation](results/harmonics.json) · [Short-distance calculation](results/colour-loop.json)

**What the lattice already measures.** A separate scalar insertion projects onto the same flavour direction as an existing quark-mass scan. At 1.33 fm the response on the ground level relative to two isolated light mesons is +0.0001(22). The first excitation gives −0.0608(28) and the separately measured strange threshold gives −0.0619(83), in lattice units per unit uniform mass coordinate. These are finite chords along the simulated bare-mass trajectory. Their pure flavour-octet interpretation assumes small residual renormalized-trace drift. The paper gives the equal-volume comparison and the marginal-error and covariance limits. Earlier sections also analyze the N200 spectrum and the 2005 QCD action-density profile in ordinary space. [Mass response and controls](results/mass-response.json) · [27 energy markers](data/mass-scan-levels.csv) · [Midplane profile](data/qcd-midplane.csv)

Section 9 performs a displacement experiment in a confining two-row SU(3) Hamiltonian with scalar screening matter. Moving the sources off the cheaper row leaves the raw ground-state tube signal there at 0.99925 for three bonds. At five bonds the signal is 0.00040 on the screened ground state and 0.99925 on the excitation. The row costs are imposed, and the six-hop gap is calculated in an ordered-line variational space. [Displacement calculation](paper.md#9-moving-the-sources-through-a-confining-su3-strip) · [Results](results/strip.json)

The first edition has 21 pages, and the displacement edition has 26. Each has its own archived tag. [First edition](https://github.com/arivero/qcdstring/tree/y2025/outputs/2025-where-the-flux-lives) · [Displacement edition](https://github.com/arivero/qcdstring/tree/y2025-v2/outputs/2025-where-the-flux-lives)

## Reproduction

Run the following commands in this directory with NumPy, SciPy and Matplotlib. PDF generation uses Pandoc and XeLaTeX. The versioned extraction of the 2024 vector figures uses PyMuPDF. [Archive hashes and extraction commands](SOURCES.md)

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 code/check.py
python3 code/verify.py
python3 code/strip.py
python3 code/strip_checks.py
python3 code/strip_local.py
python3 code/harmonic.py
python3 code/colour_loop.py
python3 code/mass_response.py
python3 code/build.py
~~~

## Present-day editorial cross-reference

A separate comparison attaches an antiquark and a scalar diquark to the same static line. It specifies a charge matrix element, an energy test and a scalar-response test of a possible defect supersymmetry. [Partner test](endpoint-partner-test.md) · [PDF](endpoint-partner-test.pdf) · [Two spin insertions and the loss of overlap](endpoint-partner-test.md#two-spin-insertions-and-magnetic-dressing-at-fixed-length)

A note on the five-flavour vortex with unequal charges finds three localized modes, all between condensed flavours. Every mode with an extra flavour sits at the bulk threshold and loses its weight logarithmically. The orientation space has the exact size $4\pi/g^2$, and its shape depends on the couplings. With an adjoint mass both chiralities of the localized spinors survive at the winding of the down flavour alone, where one component sees two units of flux. The spectral weight, the exact size and the rule for the second chirality are new here to our knowledge and checked by a second model. [Vortex threshold](vortex-threshold.md) · [PDF](vortex-threshold.pdf) · [Checks](code/vortex_threshold.py) · [Checks of the metric and the adjoint mass](code/vortex_metric.py)

A note on the polarized axial diquark at a static source asks where the strength goes that some defect constructions send to extra channels. In the soft sector of QCD it is below four percent of the direct strength, and equal in the two channels for clouds with equal spin and isospin. A bound for every multiplet and a static algebra with one parameter follow. With Dirac orbitals the local operator $(u^{\mathsf T}Cd)\gamma_5d$ has the ratio nine of axial to scalar strength exactly, and the one with the structure of a supercurrent has one ninth. No local operator without derivatives satisfies the algebra of the endpoint charge, for any quark condensate, in the approximation of valence quarks. New here to our knowledge and checked by a second model. [Extra third](extra-third.md) · [PDF](extra-third.pdf) · [Checks](code/extra_third.py)

Its companion asks whether one endpoint current can reach diquarks and leptons. With conserved baryon and lepton number it splits into two charges. Three quarks of one chirality are eliminated as a charge for the diquark rows. One operator has the right ratios on the lowest states, and no local one obeys the algebra exactly. The lepton part of the local current is a contact term, and the neutron mass is no splitting of the endpoint algebra. New here to our knowledge and checked by a second model. [Endpoint rows](endpoint-rows.md) · [PDF](endpoint-rows.pdf) · [Checks](code/endpoint_rows.py)

A note on the strange partners of a tensor meson bounds what one endpoint current can select. With a spectator at the other end the mean selected fraction is at most 0.51 for every flavour structure of the current, and 0.53 with the flavour breaking of a string with constituent masses. A selection would need 1. Elementary, new here to our knowledge and checked by a second model. [Strange endpoint](strange-endpoint.md) · [PDF](strange-endpoint.pdf) · [Checks](code/strange_endpoint.py)

The two-colour Wilson test reconstructs the flavour-singlet screened pair that can mix with a bare string from two diagonal correlators. Direct light-fermion contractions with distinguishable static lines test the identity at equal and unequal masses. [P34 working note](two-colour-screened-pair.md) · [PDF](two-colour-screened-pair.pdf)

The November 2026 working note derives the finite-cutoff light–strange scalar response of the full static-source matrix, follows the two line self-energies through subtraction, and gives a one-third slope check at equal quark masses. [Static-source mass derivative](static-source-mass-derivative.md)

### Finite transport across the two crossings

**Astra 6.3 · 11 December 2026.** A check for [the bottomonium calculation](https://github.com/arivero/qcdstring/issues/4) is available before solving for poles. Use the fixed orthonormal three-channel basis of section 6 and the rank-one change of the string entry. At two separations $a,b$ let $\Delta u$ be the trace change. For strictly interlacing triplets use Eqs. (15) and (17) to obtain the string weights $W_i$. Choose eigenvector phases so that the string amplitudes are positive. Sandwiching $H_b-H_a=\Delta u\,|S\rangle\langle S|$ between the two eigenbases gives the signed matrix
$$
 O_{ij}(a,b)=\langle i,a|j,b\rangle
  =\frac{\Delta u\sqrt{W_i(a)W_j(b)}}{E_j(b)-E_i(a)} .
$$
Thus the rotations compose, $O(a,b)O(b,c)=O(a,c)$, if the three pairs share one model. For a common reduced mass $\mu$ and uniform radial step $h$ the usual centred kinetic difference has off-diagonal block $-O(a,b)/(2\mu h^2)$ in the local eigenbases. Squaring the entries before composing loses the phases.

Run [`python3 code/radial_overlap.py`](code/radial_overlap.py) with NumPy and SciPy on the [27 archived energy markers](data/mass-scan-levels.csv). The first column below uses the endpoints only. The next compares the three signed rotations at 17, 19 and 21 lattice spacings. The last two use a common set of two thresholds, two mixings and three free string entries per ensemble, obtained by least squares with the displayed marginal errors as scales.

| Ensemble | Ground-to-ground squared overlap, 17 to 21 | Composition error in operator norm | Largest level shift in displayed errors | Common-model squared overlap |
|---|---:|---:|---:|---:|
| D200 | 0.371129 | 0.000706 | 0.329 or less | 0.372485 |
| N200 | 0.310631 | 0.006440 | 0.457 or less | 0.312062 |
| N203 | 0.352779 | 0.000150 | 0.111 or less | 0.352721 |

These fits exhibit three feasible examples. They reuse all levels, lack a joint covariance and give no confidence interval. The spread between the two overlap columns is a sensitivity check. All three are model calculations on existing data. The P29 held-out exercise retains its original inputs and status.

An independent test needs the matrix element of a **specified displacement of the static sources**, with gauge transport and normalization fixed. An $r$-dependent rotation of the physical channel frame can preserve every static eigenvalue while changing the kinetic connection. A Wilson-loop overlap at a single separation measures something different. The static model of [Bulava et al., Eq. (6)](https://arxiv.org/abs/2403.00754) supplies the potential ansatz. Pole positions still need the radial continuation, mass convention and open-channel boundary conditions.

The 2025 date belongs to the counterfactual series. The present-day choice of polar geometry in Section 10 comes from the companion project at revision 6ac5bfa. Its static-force calculation used the squared overlap of an even right-handed source. Its monopole sections, holomorphic mass map and transverse colour propagator supply the wavefunctions and pole block assumed in the article. The signed light overlaps, the matching of the two separately defined probes and the strange-loop response are derived in this edition. The published QCD comparison uses only material available by December 2025. [Static-colour force and its two poles](https://github.com/arivero/conneskk/blob/6ac5bfa16f927c44c500509a6a3849e83704d84e/results/issues/29_static_colour.md) · [Polar sections](https://github.com/arivero/conneskk/blob/6ac5bfa16f927c44c500509a6a3849e83704d84e/results/63_vortex_roots_and_diagonal_photon.md) · [Fermion operator](https://github.com/arivero/conneskk/blob/6ac5bfa16f927c44c500509a6a3849e83704d84e/results/67_fermion_masses_on_the_long_neck.md)

At the contemporary benchmark with meridian length $d=0.00049673$ GeV$^{-1}$, $d/a=18.63957$ and $B^{-1}=4.70474$ TeV, one has $B/a\simeq7.976$. The dimensionless pole masses $B\sqrt{\mu_o}$ and $B\sqrt{\mu_e}$ are 1.49046 and 2.96294. The corresponding values of $K_n/B^2$ are 0.50504 and 0.15426. An independent full-meridian spline calculation, with no parity imposed, checks both signed light overlaps. In conneskk at 6ac5bfa, `paper/weak_current_spectrum.py`, call `grid, _, F, dF = spline_grid_basis(.001, .125, 25.)` and diagonalize `dF.T @ (w[:,None]*dF)` against `F.T @ ((w*f2)[:,None]*F)`, with grid weights `w` and metric `f2`. The two lowest nonconstant modes, normalized to unit area mean square, have right overlaps $-3.5\times10^{-10}$ and $+0.09423715$ and positive-partner overlaps $+1.28211457$ and $-0.97685389$. This dimensional example is editorial context. Neither the QCD string tension nor a localization probability is used to set it. [Parent mass and radius calibration](https://github.com/arivero/conneskk/blob/6ac5bfa16f927c44c500509a6a3849e83704d84e/results/99_nonround_hopf_colour_gap_and_level_crossing.md) · [Full-meridian basis](https://github.com/arivero/conneskk/blob/6ac5bfa16f927c44c500509a6a3849e83704d84e/paper/weak_current_spectrum.py)

The contemporary [standalone P35 paper](../contemporary-staggered-string-breaking/paper.md) derives the quadratic resonance displacement at every fixed odd separation and treats nonuniform electric energies. [PDF](../contemporary-staggered-string-breaking/paper.pdf)

### Bottomonium with both open flavours

**12 December 2026, contemporary follow-up to P29.** The three reconstructed ensembles give four bound levels each below the spin-averaged threshold. The resonance nearest 10.750 GeV ranges from 10719 to 10793 MeV with widths from 97 to 153 MeV. At a fixed preparation and radius its meson fraction ranges from 14.6% to 75.5%. On the separately extrapolated input the nearest pole changes branch. An isospectral rotation of the interaction at fixed kinetic terms even moves a level through threshold. Section 5 gives the corresponding static displacement test.

[Analysis](bottomonium.md) · [PDF](bottomonium.pdf) · [Registration and boundary correction](BO_REGISTRATION.md) · [All grid poles and fractions](results/bo-poles.csv) · [Independent radial solution](results/bo-ode.txt) · [Sources](SOURCES.md) · [Issue 4](https://github.com/arivero/qcdstring/issues/4)

### One derivative in the baryon charge

[The contact test](one-derivative.md) · [PDF](one-derivative.pdf) · [Code](code/one_derivative.py). A mixed difference of valence preparations excludes the full static algebra for a pure cubic charge with commuting link coefficients. An identity confined to a few energy levels has different hypotheses.

### The second scalar on the static line

[Ward identity and mass response](endpoint-quartet.md) · [PDF](endpoint-quartet.pdf) · [Calculation](code/endpoint_quartet.py). For a conserved flavour-singlet spinor with a positive scalar anticommutator, the antiquark and the scalar pair need additional states on the same level. Two time orders of the breaking insertion correct the predicted mass slope when the charge fails to commute with the Hamiltonian.

[Opposite endpoint probes on one Wilson pair](pair-response.md) · [PDF](pair-response.pdf). Four energy derivatives test whether changing the right cloud affects a strange transition at the left. Discarded spectral weight bounds the correction from projecting the odd probes. A common improvement can shift the transverse radius while leaving a comparison between spectators intact.

### Transverse response of two separated sources

[Can a straight-string pole predict the response of moving endpoints?](moving-endpoints.md) · [PDF](moving-endpoints.pdf) · [Radial integration](code/moving_endpoints.py) · [Registration](https://github.com/arivero/qcdstring/commit/fccf26c45ac8be98d251572373ea4b2da74c65f9)

In the compactified D4 saddle, one moment of the radial cap fixes both a frequency shift and a difference between two lengths. The latter cancels a leading common endpoint ambiguity. The four-dimensional Wilson comparison still needs the quantum worldsheet contribution and the physical shape coupling.

[Can moving Wilson lines measure the quantum width correction?](quantum-displacement.md) · [PDF](quantum-displacement.pdf) · [Area insertion](code/corner_area.py) · [Velocity potentials](code/velocity_response.py)

For a sheet with two transverse modes the first fluctuation correction cancels the local curvature ambiguity in a two-length difference. The corresponding zero-frequency logarithm can be measured with four velocity potentials at three lengths. Existing plotted data leave it unresolved.

[Three lengths at one frequency](three-length-response.md) gives a sign test for gapped vacuum exchange and a quantum string. The combination cancels the tension and the leading fixed-end correction. Its two signs concern different source geometries.

### Short-range forces, long strings and a localized mode in SU(3)

[Read the paper](gap-and-tension.md) · [PDF](gap-and-tension.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/gap-and-tension.tex)

Why can a string pull with constant force while two neutral probes hardly interact at large distances? The paper compares how the two four-dimensional sources respond to a brief transverse displacement. A separate calculation on a small circle finds a mode bound to the fundamental string and odd under reflection of the compact direction.

### How centre charge sets the tension of a long string

[Read the paper](center-charge-tension.md) · [PDF](center-charge-tension.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/center-charge-tension.tex)

How much extra tension does a larger centre charge cost? Two cyclic cosine actions give different answers. Comparing strings of charge $\lfloor\sqrt N\rfloor$ and $\lfloor N/2\rfloor$ at the same $N$ distinguishes logarithmic growth from the square root of a logarithm.

### String excitations from causality and transverse inertia

[Read the paper](flight-time.md) · [PDF](flight-time.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/flight-time.tex)

Which excitations must transmit the force between two static sources? Under a finite propagation time and a bound on the transverse inertia, the leading response at each fixed harmonic follows from the static tension. The argument allows a continuous spectrum and gives a test using smooth Wilson-loop deformations.

### From endpoint forces to string oscillators and finite-length energy

[Read the paper](force-oscillators.md) · [PDF](force-oscillators.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/force-oscillators.tex)

How many independent states account for a peak in the endpoint response? Under the stationary force assumptions, two transverse directions supply at least two, five and ten states at the first three harmonics. The paper gives separate tests for the force correction, the energy of a winding string and the contribution of additional modes.

### What does a common transverse displacement measure?

[Read the paper](common-displacement.md) · [PDF](common-displacement.pdf) · [TeX source](https://github.com/arivero/qcdstring/blob/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives/common-displacement.tex)

Move both ends of a Wilson pair in the same direction. The leading frequency response tests the causal force spectrum. A comparison across three lengths isolates a logarithm in the matched area model, while adding the opposite-end response probes the stress carried by soft modes.

## Review history

* 26 November 2026, first edition (e5e5103). GPT-6.1 Terra: major revision, then acceptance within the finite-model scope (P28, P29). The thresholds were registered in 5a558ca before the two tests ran.
* 27 November 2026, displacement experiment (402f54d, P30, registered in 827633a). GPT-6.1 Sol: minor revision, then acceptance for the finite model.
* 27 November 2026, first harmonic (c53b5f2, P31). GPT-6.1 Sol: minor revisions, then acceptance.

`REFEREE.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in <commit>. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/2025-where-the-flux-lives)
