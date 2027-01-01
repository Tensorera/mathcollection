# Chapter V, Theorem 2.33 — Extracting an analytic root

**Label:** Theorem 2.33, change of uniformizing parameter

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L370) · [Theorem 2.33](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L352)

**Status:** Solved

Let $c(U)=\sum_{i\ge0}c_iU^i$ be analytic with $c_0\ne0$, and choose $a_0$ satisfying $a_0^m=c_0$. In the coefficient of $U^i$ in $a(U)^m$, where $a(U)=\sum_{j\ge0}a_jU^j$ and $i>0$, the terms involving $a_i$ come from choosing $a_iU^i$ in one factor and $a_0$ in every other factor. Their sum is $ma_0^{m-1}a_i$. Every remaining term involves only $a_0,\ldots,a_{i-1}$. Thus

```math
a_i=\frac{c_i-\sum_{j_1+\cdots+j_m=i,\ 0\le j_\ell<i}a_{j_1}\cdots a_{j_m}}{ma_0^{m-1}}.
```

The denominator is nonzero, giving the claimed rational recursion and a unique formal root for the prescribed constant term.

Convergence follows rigorously from the analytic implicit function theorem applied to $A^m-c(U)$ at $(0,a_0)$, whose $A$-derivative is $ma_0^{m-1}\ne0$. Its analytic solution has exactly these Taylor coefficients by uniqueness. Consequently $T=Ua(U)$ is analytic with $T'(0)=a_0\ne0$, so it has an analytic local inverse. The identity $U^mc(U)=T^m$ gives the required parameter change.
