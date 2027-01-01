# 13.1.4 (disjoint representation)

**Label:** 13.1.4 (disjoint representation)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s01-measure-spaces.tex#L61-L72)

Suppose $f=\sum_{k=1}^nc_k\chi_{M_k}$ with $\mu(M_k)<\infty$. For each nonempty subset $J\subset\{1,\ldots,n\}$ let

```math
B_J=\left(\bigcap_{j\in J}M_j\right)\setminus\bigcup_{k\notin J}M_k.
```

These measurable sets are pairwise disjoint, are of finite measure, and partition the union of the $M_k$. On $B_J$ the value of $f$ is $\sum_{j\in J}c_j$. Thus $f=\sum_{J\ne\varnothing}(\sum_{j\in J}c_j)\chi_{B_J}$, with empty sets and zero coefficients removable. This gives the required disjoint representation and immediately implies membership in every stated $L^p$.

For $0<p<\infty$ and $f\in L^p$, first restrict to $\{1/j\leq|f|\leq j\}$, a finite-measure set by the lower bound on $|f|$. Dominated convergence of the $p$th powers shows that the discarded part tends to zero in $L^p$. On each remaining finite-measure set, quantize the bounded real and imaginary parts on a sufficiently fine grid to obtain simple approximants with arbitrarily small $L^p$ error. For $p=\infty$ on a finite-measure space the same quantization on the entire space gives uniform essential approximation.
