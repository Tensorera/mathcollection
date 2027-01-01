# 11.3.2 (continuous case of (11.3.1))

**Label:** 11.3.2 (continuous case of (11.3.1))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L28-L34)

Write $M=\sup_n|\widehat f(n)|$ for $f\in C(\mathbb T)$. For $k\geq2$, Fourier coefficients and Cauchy–Schwarz for convolution give

```math
M^k\leq\|f^{*k}\|_\infty\leq\|f\|_2\|f^{*(k-1)}\|_2\leq\|f\|_2^2 M^{k-2}.
```

The last inequality follows by summing $|\widehat f(n)|^{2(k-1)}$ and applying Parseval. Taking $k$th roots gives the desired limit $M$ when $M>0$. If $M=0$, Fourier uniqueness gives $f=0$.
