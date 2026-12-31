# Chapter 5 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L116-L136)

**Status:** Solved

Fix $z_0\notin W$. Compactness gives $d=\operatorname{dist}(z_0,W)>0$. For $|h|<d/2$ and $\zeta\in W$ the geometric expansion

```math
\frac{g(\zeta)}{\zeta-z_0-h}=\sum_{k=0}^{\infty}\frac{g(\zeta)h^k}{(\zeta-z_0)^{k+1}}
```

converges uniformly in $\zeta$, since its terms are bounded by $\|g\|_\infty 2^{-k}/d$. The integral functional is bounded in supremum norm by the length of $\alpha$, so the series may be integrated term by term. Thus

```math
f(z_0+h)=\sum_{k=0}^{\infty}h^k\int_\alpha\frac{g(\zeta)}{(\zeta-z_0)^{k+1}}\,d\zeta.
```

A convergent power series is infinitely differentiable inside its disk, with the $n$th derivative at its center equal to $n!$ times the $n$th coefficient. As $z_0$ was arbitrary, this yields the asserted formula for every $n\ge0$ throughout $\mathbb C\setminus W$.
