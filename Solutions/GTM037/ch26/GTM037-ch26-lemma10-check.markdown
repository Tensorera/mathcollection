# Lemma 26.10. — Partial isomorphisms from tuple pairs

**Label:** Lemma 26.10.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L165)

**Status:** Solved

Let $J_0,\ldots,J_n$ be the given tuple sequence. Every related pair at level $k$ extends to a terminal pair by repeated choices. Consequently it already agrees on all atomic formulas in its first $k$ positions. Equality makes the correspondence $x_i\mapsto y_i$ a well-defined injection. Substitution of coordinate variables into any required atomic formula gives preservation and reflection on its domain, so it defines a partial isomorphism $p_{x,y}$.

For $0\le m\le n$, take $I_m$ to contain all $p_{x,y}$ arising from $xJ_ky$ with $k\le n-m$. These sets contain the empty map and decrease with $m$. A map in $I_{m+1}$ has a representing pair with $k\le n-m-1$. Extending that pair to include a prescribed element on either side gives a map in $I_m$ extending it, as required.
