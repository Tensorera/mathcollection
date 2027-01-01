# Chapter V, §11, direct verification that U is g-unitary

**Label:** Chapter V, §11, direct verification that U is g-unitary

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch10-alternate-scalar-products.tex#L207)

**Status:** Solved

The nondegenerate subspaces give orthogonal decompositions $V=S_i\oplus S_i^\perp$. Let $M:S_1\to S_2$ and $N:S_1^\perp\to S_2^\perp$ be the given form-preserving bijections. Define $(u+v)U=uM+vN$ in the first decomposition. This is a linear bijection, with inverse given by the direct sum of the two inverses.

For $u,u'\in S_1$ and $v,v'\in S_1^\perp$, orthogonality in the target and preservation by $M,N$ give

```math
\begin{aligned}
 g((u+v)U,(u'+v')U)&=g(uM,u'M)+g(vN,v'N)\\
 &=g(u,u')+g(v,v')=g(u+v,u'+v').
\end{aligned}
```

Thus $U$ is $g$-unitary and its restriction to $S_1$ is precisely $M$.
