# Chapter IV, §7 — Independence of the generating set of the relation ideal

**Label:** Chapter IV, §7, verification of independence of the generators of the relation ideal

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex08-exercises.tex#L54)

**Status:** Solved

Let $R$ be the relation ideal at $\xi=(\xi_1,\ldots,\xi_m)$ and let $X$ generate it. Write $d_g$ for the linear functional with coefficients $\partial g/\partial x_j$ evaluated at $\xi$. Every $f\in R$ has a finite expression $f=\sum_i h_ig_i$ with $g_i\in X$. The product rule gives

```math
d_f=\sum_i\bigl(h_i(\xi)d_{g_i}+g_i(\xi)d_{h_i}\bigr)=\sum_i h_i(\xi)d_{g_i},
```

because every $g_i(\xi)=0$. Hence the $P$-span of the functionals from all of $R$ is contained in the span from $X$. The reverse inclusion follows from $X\subseteq R$. Thus every generating set produces the same subspace, and consequently the same annihilator of admissible derivative values.
