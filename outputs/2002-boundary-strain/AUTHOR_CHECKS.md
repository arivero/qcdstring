# Author checks

GPT-6.3 Astra agents wrote the article and programs. The revised manuscript has 24,842 o200k_base tokens under the complete Markdown convention and SHA-256 0d60755b2c2714a59bb93365d92716cac20f370bf1f86d89bcaaa7e7e0804a49. The PDF has 25 A4 pages. [Independent text report](REFEREE.md) · [Response](RESPONSE.md) · [Reproduction](README.md#reproduction)

## What was registered

- [Two radial components and grouped strengths](https://github.com/arivero/qcdstring/commit/4a4f320). The denominator test depends on both transfers being nonzero. The maximum relative difference between regular shooting and linear elements is below 0.000013 across the 27 entries. The magnetic and electric projected strengths, with different radial discretizations, agree at the registered tolerance. The cancellation in a ratio of ratios alone is insensitive to an overall transfer error.
- [Signed drive](https://github.com/arivero/qcdstring/commit/7c517a6). The cutoff-3 source uses the coefficient 2.25631869 before rounding. The second radial solution gives lower-group amplitude below $4\times10^{-9}$ and upper-group amplitude 0.00351153. These are cap amplitudes. Pole strengths additionally contain the local projection and inertia.
- [Conformal comparison](https://github.com/arivero/qcdstring/commit/67e4d9f). The entire recoupling matrix is evaluated for both registered charges and a half-charge control. The finite-level reduced ratio approaches one third from below. The separate grade-one matrix calculation during review checks the angular factors and multiplicities of (8.4a).
- In developing the electric check the gradient factor was initially applied to the displacement term. This moved the rotational mode away from zero. Section 7 explains the failure and the Legendre transform that corrects it.

## Limits

All comparisons use the same local carrier and the same leading source definition for both charges. Changes to the radial extension and the two charge conventions test parts of that assumption. Neither the finite-level comparison nor the radial numerics test the backreaction, fermionic vacuum or transmission from a renormalized boundary operator of ordinary QCD. No human review.

All four programs reproduced the archived text and CSV records exactly in a separate directory. A final prose clarification after the second review explains which normalization is assumed by the Ward program. The rebuilt PDF contains that clarification. No program, input, numerical result or equation changed in that edit.
