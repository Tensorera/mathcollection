# §6.2 — Measurability and the induced map on M(X)

**Label:** §6.2 — Measurability and the induced map on M(X)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s02-invariant-measures-for-continuous-transformations.tex#L4-L6)

The Borel sets whose inverse images under $T$ are Borel form a sigma-algebra, since inverse image commutes with complements and countable unions. This sigma-algebra contains every open set by continuity. It therefore contains the entire Borel algebra.

For $\mu\in M(X)$ define $\widetilde T\mu(B)=\mu(T^{-1}B)$. This is nonnegative and has total mass one because $T^{-1}X=X$. Disjoint Borel sets have disjoint inverse images, giving countable additivity. Thus $\widetilde T$ is a well-defined map from $M(X)$ to itself. The notation $\mu\circ T^{-1}$ denotes this pushforward and requires no pointwise inverse of $T$. Iterating gives $(\widetilde T^j\mu)(B)=\mu(T^{-j}B)$ and in particular $\widetilde T^j\delta_x=\delta_{T^jx}$.
