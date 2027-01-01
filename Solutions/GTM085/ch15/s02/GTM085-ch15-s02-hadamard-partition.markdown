# 15.2.4 (partition and uniqueness of representations)

**Label:** 15.2.4 (partition and uniqueness of representations)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L165-L192)

Choose a positive integer $d$ with $q^d>3$. Partition the positive sequence according to the index modulo $d$ and retain both signs of each selected term in its piece. Two successive positive terms in one piece have ratio at least $Q=q^d>3$.

Suppose two different asymmetric signed subsets from a piece have equal sums. Subtract their sums and cancel zeros. The result is a nontrivial relation $\sum\alpha_jm_j=0$ with distinct positive terms $m_1>m_2>\cdots$ of the piece and $\alpha_j\in\{\pm1,\pm2\}$. Then

```math
m_1\leq|\alpha_1m_1|\leq2\sum_{j>1}m_j\leq2m_1\sum_{r\geq1}Q^{-r}=\frac{2m_1}{Q-1}<m_1,
```

which is impossible. This proves uniqueness even without fixing the size, in particular $R_s(n,E_j)\leq1$. Each piece is Rider, making the whole set symmetric Stechkin and therefore Sidon. For a finite union of Hadamard sets perform this finite partition on each original set. The union is still a finite union of Rider sets, and its symmetric closure is unchanged. The same criterion applies.
