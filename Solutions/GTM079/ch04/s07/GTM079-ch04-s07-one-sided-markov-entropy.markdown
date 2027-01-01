# Observation after Theorem 4.27

**Label:** Observation after Theorem 4.27

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L132) · [Theorem 4.18](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L72)

For the one-sided stationary Markov shift the partition $\xi$ recording coordinate zero generates the product sigma-algebra by its nonnegative inverse iterates. Theorem 4.18 identifies $h(T)$ with $h(T,\xi)$.

The initial $n$ coordinates have word probabilities $p_{i_0}P_{i_0i_1}\cdots P_{i_{n-2}i_{n-1}}$. The contribution of the first coordinate to block entropy is $H(p)$. Each transition contributes $-\sum_{i,j}p_iP_{ij}\log P_{ij}$, because the adjacent pair has law $p_iP_{ij}$ at every time by stationarity. Hence division by $n$ and passage to the limit give $h(T)=-\sum_{i,j}p_iP_{ij}\log P_{ij}$, with the continuous zero-term convention. The calculation uses only nonnegative coordinates.
