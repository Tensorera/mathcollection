# Chapter 5 · N. (Dixon [19])

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L257-L270)

**Status:** Solved

Let $W$ be the union of the arc ranges. The winding number is locally constant on $\mathbb C\setminus W$, so its zero set $V$ is open. On $U\cap V$, expansion of the divided difference gives

```math
\frac1{2\pi i}\int_\gamma g(\zeta,\lambda)\,d\zeta=\frac1{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-\lambda}\,d\zeta-f(\lambda)w_\gamma(\lambda).
```

The last term vanishes, proving agreement. The second defining formula is analytic on $V$ by [Problem G](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L116-L136) applied to each arc.

On $U$, joint continuity of $g$ follows from [Problem M](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L244-L250). On $W$ times any compact disk inside $U$ it is uniformly continuous, so the length bound proves continuity of the first formula in $\lambda$. For each fixed $\zeta\in W$, the function $\lambda\mapsto g(\zeta,\lambda)$ is analytic away from $\zeta$, and its Taylor expansion at $\zeta$ fills the removable singularity with $f'(\zeta)$. For any triangle $T$ with closed interior in $U$, [Problem L](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L203-L239) gives

```math
\int_{\partial T}h(\lambda)\,d\lambda=\frac1{2\pi i}\int_\gamma\left(\int_{\partial T}g(\zeta,\lambda)\,d\lambda\right)d\zeta=0.
```

The inner integral vanishes by the triangular Cauchy theorem, applied on a neighborhood of $T$. Morera's theorem now gives analyticity on $U$. Agreement on the overlap proves local analyticity on $U\cup V$.
