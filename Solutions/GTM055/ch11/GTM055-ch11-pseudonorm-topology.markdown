# Chapter 11 · Topology induced by a pseudonorm

**Label:** it is also easy to see that the topology induced by the pseudometric defined by a pseudonorm $\sigma$ on $\mathcal{E}$

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L532-L558)

**Status:** Solved

For a pseudonorm $\sigma$ the formula $d(x,y)=\sigma(x-y)$ has zero diagonal, is symmetric by homogeneity at $-1$, and satisfies the triangle inequality by subadditivity. Translation cancels from the difference, and $d(\lambda x,\lambda y)=|\lambda|d(x,y)$ by homogeneity. Conversely an invariant pseudometric gives $\sigma(x)=d(x,0)$ and $d(x,y)=\sigma(x-y)$. The triangle inequality gives $\sigma(x+y)\le\sigma(x)+\sigma(y)$, and the displayed scaling property is equivalent to absolute homogeneity by taking $y=0$ and then using differences.

The reverse triangle inequality gives $|\sigma(x)-\sigma(y)|\le d(x,y)$, proving continuity. For addition, $d(x+y,u+v)\le d(x,u)+d(y,v)$. For scalar multiplication, $d(\alpha x,\beta y)\le|\alpha|d(x,y)+|\alpha-\beta|\sigma(y)$. At fixed $(\beta,y)$ the first factor $|\alpha|$ stays bounded near $\beta$, so the right side tends to zero in the product topology. These estimates prove joint continuity even when distinct vectors have pseudodistance zero.
