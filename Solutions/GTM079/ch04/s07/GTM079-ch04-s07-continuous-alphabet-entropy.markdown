# §4.7 (8)

**Label:** §4.7 (8)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L112-L120)

The two-sided shift on $(0,1]^{\mathbb Z}$ preserves the product of Lebesgue probabilities because preimages shift the coordinates in each finite cylinder without changing its product probability.

For each $n\ge1$, let $\xi_n$ record the interval $((i-1)/n,i/n]$ containing coordinate zero. These intervals partition $(0,1]$ and each has probability $1/n$. The join of $r$ consecutive observations of $\xi_n$ has $n^r$ atoms, each of probability $n^{-r}$, since the observations inspect distinct independent coordinates. Its entropy is $r\log n$. Therefore $h(T,\xi_n)=\log n$.

The transformation entropy is at least the rate of every finite partition. The lower bounds $\log n$ are unbounded, and hence $h(T)=+\infty$. No individual partition in this family needs to generate the full sigma-algebra.
