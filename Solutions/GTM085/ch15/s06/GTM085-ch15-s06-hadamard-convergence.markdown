# 15.6 (square-summable Hadamard-gap series)

**Label:** 15.6 (square-summable Hadamard-gap series)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s06-pointwise-convergence-and-related-matters.tex#L6-L18)

For the indicated first assertion, square summability gives an $L^2$ function $f$ with Fourier coefficients $c_n$ by Riesz–Fischer. Here is a direct proof of convergence using the gaps. Write $q=\inf n_{j+1}/n_j>1$ and $S_j=s_{n_j}f$. Fejér means $\sigma_{n_j}f$ converge almost everywhere to $f$. Parseval gives

```math
\|S_j-\sigma_{n_j}f\|_2^2=\sum_{l\leq j}\frac{n_l^2}{(n_j+1)^2}(|c_{n_l}|^2+|c_{-n_l}|^2).
```

For each $l$, $\sum_{j\geq l}n_l^2/(n_j+1)^2\leq\sum_{d\geq0}q^{-2d}<\infty$ uniformly. Summing the displayed equality and using Tonelli shows $\sum_j|S_j-\sigma_{n_j}f|^2<\infty$ almost everywhere. Thus $S_j\to f$ almost everywhere. Every symmetric partial sum between two successive occupied frequencies equals the earlier $S_j$, proving convergence of the full sequence.
