# 16.1.3 (characterization by tempered sequences)

**Label:** 16.1.3 (characterization by tempered sequences)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L62)

Polynomial growth of $\phi$ preserves rapid decrease of $\widehat f$ for every smooth $f$, giving a smooth output by termwise differentiation of the Fourier series. This proves sufficiency for both targets.

If $\phi$ has no polynomial growth bound, recursively choose strictly increasing absolute frequencies $|n_j|\geq2^j$ with $|\phi(n_j)|>|n_j|^j$. Such violations occur arbitrarily far out for each exponent, since finitely many exceptions could be absorbed into a constant. Define $\widehat f(n_j)=|n_j|^{-j/2}$ and set all other coefficients to zero. For each $r$, the series $\sum_j|n_j|^{r-j/2}$ converges, so $f$ is smooth. The product at $n_j$ exceeds $|n_j|^{j/2}$ in modulus, contradicting the polynomial growth of distribution coefficients. Hence both multiplier classes equal the tempered sequences.

The exponents written as $\pm1/2\,k$ in the source must be interpreted as $\pm k/2$ for the argument to work.
