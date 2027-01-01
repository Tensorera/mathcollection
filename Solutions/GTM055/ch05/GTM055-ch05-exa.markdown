# Chapter 5 · A. (Abel's Theorem)

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L5-L29)

**Status:** Solved

Put $a_n=\alpha_n\lambda_0^n$, $s_n=\sum_{k=0}^n a_k$ and $t=r/r_0$. By hypothesis $s_n\to\sigma$, so the partial sums are bounded. For $0\le t<1$, the series $\sum_n s_nt^n$ converges absolutely. Subtracting its product by $t$ from itself gives

```math
f(re^{it_0})=\sum_{n=0}^{\infty}a_nt^n=(1-t)\sum_{n=0}^{\infty}s_nt^n.
```

Since $(1-t)\sum_{n\ge0}t^n=1$, subtraction yields $\sigma-f(re^{it_0})=(1-t)\sum_{n\ge0}(\sigma-s_n)t^n$.

Given $\varepsilon>0$, choose $N$ so that $|\sigma-s_n|<\varepsilon/2$ for $n>N$. The absolute value of the contribution from these indices is at most $(\varepsilon/2)(1-t)\sum_{n>N}t^n\le\varepsilon/2$. The contribution from $0\le n\le N$ is bounded by $(1-t)\sum_{n=0}^N|\sigma-s_n|$, which tends to zero as $t\uparrow1$. Thus the total error is below $\varepsilon$ for $t$ sufficiently close to one. Since $t\uparrow1$ exactly when $r\uparrow r_0$, the required radial limit is $\sigma$.
