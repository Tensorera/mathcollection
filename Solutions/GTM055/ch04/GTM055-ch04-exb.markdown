# Chapter 4 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L42)

**Status:** Solved

Applying the triangle inequality first through $x_0,y_0$ and then in reverse through $x_n,y_n$ gives

```math
|\rho(x_n,y_n)-\rho(x_0,y_0)|\le\rho(x_n,x_0)+\rho(y_n,y_0).
```

The right side tends to zero under the given hypotheses, proving continuity of the distance along these sequences.

Since $A\subseteq\overline A$, we have $\operatorname{diam}A\le\operatorname{diam}\overline A$. If $\operatorname{diam}A=+\infty$ this already proves equality. Otherwise, for arbitrary $x,y\in\overline A$, choose $x_n,y_n\in A$ with $\rho(x_n,x)<1/n$ and $\rho(y_n,y)<1/n$. Every $\rho(x_n,y_n)$ is bounded by $\operatorname{diam}A$, so the limit $\rho(x,y)$ is also bounded by it. Taking the supremum over all such $x,y$ proves the reverse inequality.
