# 6.12 — Translation property of S′

**Label:** Embedded verification of the translation property of S′

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch06-s12-comparison-of-the-integral-and-the-sum.tex#L22)

**Status:** Solved

Put $t=\sum_i x_i$ and take $n_j=-\lfloor x_j-t/\mu\rfloor$ for $j<\mu$, followed by $n_\mu=-\sum_{j<\mu}n_j$. The total coordinate sum remains $t$ and each of the first $\mu-1$ translated deviations belongs to $[0,1)$. Each such integer is uniquely forced by that half-open interval, and the sum condition forces the last integer. Thus $\mathfrak S'$ has the required property. Adding a common real number to every coordinate leaves the deviations unchanged.

For the integral in the same paragraph, both coordinate choices $(x_1,\ldots,x_{\mu-1},t)$ and $(x_1-t/\mu,\ldots,x_{\mu-1}-t/\mu,t)$ have absolute Jacobian 1, the second being a shear of the first. The resulting integral is $\int_0^\infty\lambda^{-(s-1)t}\,dt=1/((s-1)\log\lambda)$. The first occurrence of $\mathfrak S'$ in the pair of changes of variables on source line 40 should read $\mathfrak S$.
