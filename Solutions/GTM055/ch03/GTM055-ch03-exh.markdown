# Chapter 3 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L76)

**Status:** Solved

Inverse images preserve arbitrary unions, finite intersections, the whole space and the empty set. Consequently the subsets of the quotient whose inverse images are open form a topology, and the projection is continuous by construction.

Set $\widetilde f([x])=f(x)$. This is independent of the representative because $f$ agrees on equivalent points. It satisfies $f=\widetilde f\circ\pi$ and is unique because $\pi$ is onto. For every open $V\subseteq Y$,

```math
\pi^{-1}(\widetilde f^{-1}(V))=f^{-1}(V).
```

The left side is open in $X$ exactly when $\widetilde f^{-1}(V)$ is open in the quotient. Taking all open $V$ proves equivalence of the two continuity statements.
