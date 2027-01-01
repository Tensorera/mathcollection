# Appendix A.3, Theorem A11(b) positive integrable function

**Label:** Appendix A.3, Theorem A11(b) positive integrable function

**Status:** Solved

[Construction requested](../../../../ConvertedLatex%28EN%29/GTM068/chapters/back01-s04-a-3-measurable-functions-and-sets.tex#L18)

Let $K_n=[-n,n]^m$. Each box has finite measure. Define

```math
h_N(x)=\sum_{n=1}^N\frac{2^{-n}}{1+\rho(K_n)}\chi_{K_n}(x),\qquad h(x)=\lim_{N\to\infty}h_N(x).
```

These elementary functions increase pointwise and are bounded by one. Every point belongs to some $K_n$, so $h(x)>0$ everywhere. Moreover $\int h_N\,d\rho\leq\sum_{n=1}^N2^{-n}\leq1$. The definition of $T_1$ therefore gives $h\in T_1\subset T_2$. The construction works without any bound on the total measure of the ambient space.
