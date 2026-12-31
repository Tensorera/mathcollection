# §4.7 (6), Theorem 4.26

**Label:** §4.7 (6), Theorem 4.26

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L78-L104) · [Theorem 4.17](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L56)

Let $\xi$ record coordinate zero in the two-sided Bernoulli product. Its integer translates record all coordinates, so their join generates the product sigma-algebra. The shift is invertible, and Theorem 4.17 gives $h(T)=h(T,\xi)$.

For a word $w=(i_0,\ldots,i_{n-1})$, independence gives block probability $p_w=\prod_{j=0}^{n-1}p_{i_j}$. For positive-probability words, $-\log p_w=\sum_{j=0}^{n-1}-\log p_{i_j}$. Taking expectations, each summand has mean $-\sum_i p_i\log p_i$ by identical marginal distributions. Hence

```math
H\left(\bigvee_{j=0}^{n-1}T^{-j}\xi\right)=-n\sum_i p_i\log p_i.
```

After division by $n$ this proves the claimed entropy. Letters of probability zero may be removed, or retained using $0\log0=0$.
