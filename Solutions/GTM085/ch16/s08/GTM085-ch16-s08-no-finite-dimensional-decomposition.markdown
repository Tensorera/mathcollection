# 16.8.4(2) (impossibility of exclusively finite-dimensional summands)

**Label:** 16.8.4(2) (impossibility of exclusively finite-dimensional summands)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s08-direct-sum-decompositions-and-idempotent-multipliers.tex#L199)

A spectral subspace indexed by $S_i$ has dimension $|S_i|$ when this set is finite, and contains infinitely many independent characters otherwise. Suppose every $S_i$ were finite. Then $T_r=\bigcup_{i\in I_r}S_i$ is finite and $\lambda_r$ has density $\sum_{n\in T_r}e_n$. Since $T_r$ increases to $\mathbb Z$, its cardinality $k_r$ tends to infinity.

On $C$ and $L^1$ the operator norm of convolution by this density is its $L^1$ norm. The uniform boundedness principle applied to the converging grouped projections would give $\sup_r\|\lambda_r\|_1<\infty$. But the lower bound cited in 12.7.4(4)(ii) for sums of distinct characters gives $\|\lambda_r\|_1\geq c\log k_r$ for large $k_r$. This diverges, a contradiction.
