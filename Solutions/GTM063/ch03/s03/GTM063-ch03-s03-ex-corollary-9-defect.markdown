# GTM063 · 3.3 · Corollary 9 — defect form

- **Label:** Corollary 9 — defect form
- **Statement:** [§3, line 101](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch03-s03-matching.tex#L101) and [Corollary 9](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch03-s03-matching.tex#L93)
- **Status:** Solved

Let the nonnegative integer demands be $d_i$, put $D=\sum_{i=1}^m d_i$, and let $d\ge0$ be an integer. There is a subgraph $H$ with $d_H(x_i)\le d_i$, $d_H(y_j)\le1$ and $e(H)\ge D-d$ precisely when every $S\subseteq V_1$ satisfies $|\Gamma(S)|\ge\sum_{x_i\in S}d_i-d$.

Indeed at most $d$ units of total demand remain unmet, and all edges from $S$ require distinct neighbors, proving necessity. Conversely add $d$ new vertices to the second class, each adjacent to every vertex of the first class. Every nonempty set gains $d$ neighbors, and the empty set already satisfies the exact condition. Corollary 9 gives an exact realization in the enlarged graph. Removing the new vertices loses at most $d$ edges. In particular the least attainable defect is $\max_{S\subseteq V_1}(\sum_{x_i\in S}d_i-|\Gamma(S)|)$, which is nonnegative by the empty set.
