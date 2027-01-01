# Chapter 14 · Proposition 14.6.

**Label:** Proposition 14.6.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L506-L548)

**Status:** Solved

Let $p$ be subadditive and positively homogeneous and let $f\leq p$ on the real subspace $M$. For $x_0\notin M$ choose a value $r$ for the extension at $x_0$. The necessary lower and upper bounds are

$$\sup_{y\in M}(f(y)-p(y-x_0))\leq r\leq\inf_{z\in M}(p(z+x_0)-f(z)).$$

They are consistent because $f(y)+f(z)=f(y+z)\leq p(y+z)\leq p(y-x_0)+p(z+x_0)$. Both indexing sets are nonempty, and a single member from either side bounds the other, so a finite real $r$ exists. Set $g(y+tx_0)=f(y)+tr$, well defined by uniqueness of the decomposition. For $t>0$ use the upper bound at $y/t$ and multiply by $t$. For $t<0$ use the lower bound at $y/(-t)$ and multiply by $-t$. Both give $g(y+tx_0)\leq p(y+tx_0)$, and the zero case is the original hypothesis.

Order all dominated extensions by graph inclusion. The union along a chain is a well-defined linear extension on the union of its domains, still dominated by $p$. Zorn's lemma gives a maximal extension. The preceding one-vector construction rules out a proper domain, completing the proof.
