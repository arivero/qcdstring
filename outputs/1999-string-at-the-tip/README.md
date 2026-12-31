# QCDS-99/S1 · What does the string at the tip carry?

October 1999, odd-year supplement to QCDS-98/1. In the compactified D4 construction of 1998 the confining string sits at the tip of a cigar. The article derives its complete quadratic spectrum, fermions included, and follows the consequences for a long tube in two spin structures. The string clauses of the registered prediction P32 are reached at quadratic order. Its bulk clause is narrowed to the computed tower, and the lightest charge-one scalar across the coupled bulk sectors remains open. The route from this background to a pure four-dimensional polarized spectrum is narrowed. [Manuscript](paper.md) · [PDF](paper.pdf) · [Preregistration](https://github.com/arivero/qcdstring/commit/4557fb2)

| Result | Novelty judgment |
|---|---|
| Cigar doublet of mass $M_{\rm KK}$ and charge $\pm1$ | Known by the historical date: the January 1999 calculation in [5] (Greensite and Olesen) finds two massive bosons with mass parameter $4\pi^2T^2=M_{\rm KK}^2$. The identity for the whole family of D$p$ solitons, Eq. (10), is a reformulation. |
| Eight fermions of mass $M_{\rm KK}/2$ and charge $\pm\tfrac12$ from the four-form flux; the sum rule $\sum_Bm^2=\sum_Fm^2$ | Derived here at the counterfactual date. In the actual record the same mass relation appears for the D3-based three-dimensional model in November 1999 (Kinar, Schreiber, Sonnenschein, Weiss), and the full D4 spectrum with the sum rule in 2004 (Bigazzi, Cotrone, Martucci, Pando Zayas). No priority belongs to this programme. |
| Cigar doublet exactly at the two-fermion threshold, and the selection rule that forbids the direct two-fermion channel | The threshold equality is an elementary consequence of the sum rule. The selection rule (flat spin locked to sphere chirality at fixed charge) was pointed out by the referee and confirmed with explicit matrices; the three-body channel with a sphere quantum is allowed. Whether the charge-one level is stable depends on radiative shifts and is open. |
| $O(5)$ sigma model of the sphere coordinates, $1/g^2=\lambda/6\pi$, gap $\propto M_{\rm KK}(\lambda/9)^{1/3}e^{-\lambda/9}$, and the window of six light bosons | Derived here from standard ingredients (asymptotic freedom, the exact $O(N)$ gap). Conditional on an uncomputed threshold constant of order one and on the absence of a $\log\lambda$ in the matching. We know no publication that applies the gap to this string. Literature priority is unestablished. |
| Spin difference $(8M_{\rm KK}/\pi)\sum_{w\,{\rm odd}}K_1(wM_{\rm KK}L/2)/w$, the saddle condition $L>2\pi/M_{\rm KK}$, the three-length estimator and the realization of P21 | Derived here for free massive fields at quadratic order on the common $\tau$-cigar branch. The saddle comparison uses the published entropy law of near-extremal fivebranes. Significant inside the programme: it realizes the massive case of the 1986 diagnostic. |
| Bound $M>|n|M_{\rm KK}$ and the charged tensor glueball at $2.1775\,M_{\rm KK}$; no charged bulk emission in that tower | Derived here for the transverse-traceless polarization only; the bound was supplied by the referee. The neutral levels agree with the later tables of Brower, Mathur and Tan (2000). The registered clause about the lightest charge-one scalar needs the other coupled bulk sectors and remains open. |

All results are unreviewed by humans. The independent referee is a language model reading the paper as text. [Sources](SOURCES.md)

## Reproduction

From this directory use Python 3, NumPy, SciPy, SymPy, Matplotlib, Pandoc and XeLaTeX.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 code/tip_spectrum.py > /dev/null   # writes results/tip-spectrum.json
python3 code/figure.py
python3 code/check_article.py
python3 code/build.py
~~~

The program checks the geometry symbolically in the ten- and eleven-dimensional forms, builds the membrane mass operator from explicit $32\times32$ gamma matrices, counts the invariant couplings behind the selection rule, evaluates the Casimir sums, the three-length estimator and the $O(5)$ gap, and solves the radial equation of the bulk tensor mode with and without Kaluza–Klein charge, with node counts and end-point sensitivity. The same shooting code is tested on the radial equation printed in the 1998 glueball paper. [Stored printout](results/tip-spectrum.json) · [Figure](figures/tip-string.png)

## Review history

27 November 2026. P32 was committed (4557fb2) before `code/tip_spectrum.py` first ran. Claude Fable 5.2 wrote the registration and the first program; Claude Opus 5.5 extended the program and wrote the manuscript and the responses. GPT-6.2 Sol reviewed the text twice: major revision, then acceptance with minor corrections, carried out (36aa9ab). The report pointed out that the bulk clause of P32 needs the other coupled sectors, and supplied the direct-channel selection rule and the bound $M>|n|M_{\rm KK}$. `REFEREE.md`, `RESPONSE.md` and `AUTHOR_CHECKS.md` were removed in 7e208cc1. [Full texts](https://github.com/arivero/qcdstring/tree/101bf136c872e67c2b13fd76fe6d09b868eb3b77/outputs/1999-string-at-the-tip)

A cancellation noted in the second report: since $m_c=2m_F$, the even-winding fermion terms cancel the cigar doublet, $2E_B(M_{\rm KK},L)+4[E_F^{R}+E_F^{NS}] (M_{\rm KK}/2,L)=0$ for every $L$. While the sphere is massless, $E_0^{R,NS}(L)-\sigma L=-\pi/L\pm\Delta(L)/2$, with $\Delta$ the difference in Eq. (25), and the mean of the two three-length estimators is exactly $-\pi$.

## The tension unit after the 2004 calculation

[Issue 27](https://github.com/arivero/qcdstring/issues/27) · [QCDS-04/1, §2](../2004-pion-transmission/paper.md#21-the-closed-background-and-the-electric-tension). Keep $M=M_{\rm KK}$ fixed. At one loop on the infinite flat sheet each real oscillator contributes $\pm\frac12\int_{-\Lambda}^\Lambda (dp/2\pi)\sqrt{p^2+m^2}$. The expansion per boson is $[\Lambda^2+m^2/2+m^2\log(2\Lambda/m)]/(4\pi)$ up to terms vanishing with the cutoff. The six zero masses, two $M$ and eight fermions of mass $M/2$ cancel the quadratic and logarithmic terms. What remains is
$$
 \delta\sigma=-\frac{M^2\log2}{2\pi},\qquad
 \frac{\delta\sigma}{\sigma_{\rm cl}}=-\frac{27\log2}{4\lambda}.
$$
With $M=3m_0/2$ this reproduces [Bigazzi et al., (3.15)–(3.16)](https://arxiv.org/pdf/hep-th/0409205). In Table 5, changing units alone multiplies every mass entry by $1+27\log2/(8\lambda)$ to first order, and the length column by $1-27\log2/(8\lambda)$. These changes are about 12 percent at 20, 5.5 percent at $27\pi/2$ and 2.9 percent at 80. The first two shifts exceed the quoted rounding by a wide margin. The dimensionless inverse coupling is unchanged. For Table 3 at fixed physical $L$ the abscissa changes like a length, and the subtracted energies like masses. Holding the printed abscissa fixed instead requires reevaluating the functions at the new $ML$. At this order $\sigma=M^2$ would move from $27\pi/2$ to $27\pi/2+27\log2/4$ if only this term is retained.

This corrects the scale convention for the free determinant. It gives no correction to the mass numerators or to the matching of the interacting sphere gap. The historical tables retain their classical units.
