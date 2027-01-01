# 0.8 — Embedded exercise

[Source](../../../../ConvertedLatex%28EN%29/GTM013/chapters/ch00-preliminaries.tex#L162)

**Status:** Solved

A lattice isomorphism preserves and reflects order because $x\le y$ means $x\wedge y=x$, and $f(x\wedge y)=f(x)\wedge f(y)$ with $f$ injective. Thus both maps preserve order.

Conversely, if both maps preserve order, $f(x\vee y)$ bounds $f(x),f(y)$ above. Every upper bound $u$ of these images pulls back to an upper bound $f^{-1}(u)$ of $x,y$, so $x\vee y\le f^{-1}(u)$ and $f(x\vee y)\le u$. This proves preservation of joins. Reversing the inequalities proves preservation of meets.

For the preceding suggested example, inclusion of closed intervals into the power set preserves order, but the join of $\{0\}$ and $\{1\}$ is $[0,1]$ among intervals and $\{0,1\}$ among subsets.
