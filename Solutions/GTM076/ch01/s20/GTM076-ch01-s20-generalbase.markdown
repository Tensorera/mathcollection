# §1.20, gluing products over a general base

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch01-s20-product-of-s-schemes.tex#L102) · [Gluing conditions](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch01-s17-glueing-schemes.tex#L4)

**Label:** §1.20, gluing products over a general base

**Status:** Solved

Write $P_i=X_i\times_{S_i}Y_i$. Its inverse image of $S_i\cap S_j$ represents the pairs of maps into $X,Y$ with common structure map factoring through that intersection. Consequently $f_{ij}:V_{ji}\to V_{ij}$ is the unique identification preserving both projections. This gives the identity for repeated indices and $f_{ji}=f_{ij}^{-1}$. On the inverse image of the triple intersection the composite and direct identification preserve the same pair, so coincide. These directions follow the explicit formula at line 102, resolving the inconsistent indices of §1.17.a.

The resulting $Z$ restricts over $S_i$ to $P_i$, because every other chart over $S_i$ has been identified with its matching overlap in $P_i$. For an $S$-scheme $T$ and two $S$-maps to $X,Y$, restrict to $T_i=T\times_S S_i$. Each pair induces a unique map $T_i\to P_i$. These maps agree on overlaps by the defining identification and hence glue to a unique map $T\to Z$. This proves the universal property at line 104.
