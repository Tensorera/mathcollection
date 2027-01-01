# Chapter 7 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L102-L132)

**Status:** Solved

**(i)** The measurable sets $E_i$ partition $X$. Set $s=\sum_i t_i\chi_{E_i}$. It is integrable since $\mu(X)<\infty$. On $E_i$, $0\le s-f=t_i-f<t_i-t_{i-1}\le\varepsilon$. The bounded measurable function $f$ is integrable too. Integrating the inequalities gives

```math
0\le\sum_i t_i\mu(E_i)-\int_Xf\,d\mu\le\varepsilon\mu(X).
```

**(ii)** The two-sided grid increases strictly and has limits $-\infty,+\infty$ at its two ends, so the measurable sets $E_n$, $n\in\mathbb Z$, again partition $X$. Define $s(x)=t_n$ on $E_n$. This countably valued function is measurable and satisfies $0\le s-f\le\varepsilon$. Since $\mu(X)$ is finite, $s-f$ is integrable. Thus $s$ is integrable exactly when $f$ is.

The nonnegative finite sums $\sum_{|n|\le N}|t_n|\chi_{E_n}$ increase to $|s|$. By monotone convergence,

```math
\int_X|s|\,d\mu=\sum_{n\in\mathbb Z}|t_n|\mu(E_n).
```

This proves the absolute convergence criterion. When the sum is finite, applying the same argument separately to positive and negative coefficients gives $\int_Xs\,d\mu=\sum_n t_n\mu(E_n)$, independently of the ordering. Integrating $0\le s-f\le\varepsilon$ now yields the asserted error bound in the general case.
