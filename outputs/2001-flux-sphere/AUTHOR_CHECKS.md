# Checks on the bosonic probe

The initial submission has 17,679 o200k_base tokens and SHA-256 9b0911dcbbc9b8e77c34048903bbf4063a65298be845c55343e3b366a0c5fbbd. The [prediction registration](https://github.com/arivero/qcdstring/commit/13d34c7) precedes the numerical determinant test. The derivations of the embedded-surface comparison and the uniform normal bound are analytical extensions.

The [program](code/sphere.py) constructs finite deformations, preserving integrated flux by the choice of a smooth azimuthal potential. It differentiates the whole induced determinant, then solves a generalized eigenvalue problem with the measured kinetic norm. The function containing the predicted values enters the comparisons after this solution. The [printout](results/sphere.txt) has SHA-256 91e186426ffa93308e3b424c56d41da60480b27b9778bf8e8986ca58e24821b4.

- At one third charge the fitted latitude is 1.0471975527. The measured kinetic norm for a unit displacement is 0.9999999977 in the units of (17) and the first-harmonic flux divided by the normal amplitude is −1.9999999835. The quadrupole coefficients at squared masses 2 and 6 are 0.2500000050 and 0.0833333310.
- At half charge the vector has zero slow weight and the coefficient at squared mass 2 is 0.2500000026. The quadrupole has slow weight 0.0092592593.
- The six charge fractions include a conjugate pair. The sensitivity comparison covers three quadrature orders and four differentiation steps at one third charge. The quoted last digits trace the computational check. They give no estimate of the effects of other fields, quantum corrections or transmission from a source at the boundary.
- The check resolves the sums within degenerate groups. The separate analytic contributions at coincident mass and the local normal bound are derived in the text. No fermions or bulk transmission are simulated.

[Reproduction commands](README.md#reproduction)

The revised paper is 18,499 o200k_base tokens, SHA-256 57e64df4c817cfb5cfac8ecac73458e08f83de6b44c3ac0cdb8a856e7d5bc7e0, with a 20-page PDF. The separate [two-patch calculation](code/patches.py) and [control](results/patches.txt) address the first referee request on the same moving graph. The maximum difference over the sampled points was below $2\times10^{-15}$. GPT-6.1 Terra accepted the revision after text review. No human review.
