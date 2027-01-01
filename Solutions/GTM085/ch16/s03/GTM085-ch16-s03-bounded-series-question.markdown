# 16.3.7 (bounded partial sums multiplier problem)

**Label:** 16.3.7 (bounded partial sums multiplier problem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L192)

The required symbols are exactly $\phi=\widehat\mu$ for finite measures $\mu$ satisfying $\sup_N\|D_N*\mu\|_1<\infty$.

Indeed, put $K_N=\sum_{|n|\leq N}\phi(n)e_n$. The partial sums are $K_N*f$. Their boundedness for every $f\in C$ gives $\sup_N\|f\mapsto K_N*f\|_{C\to C}<\infty$ by uniform boundedness. This operator norm equals $\|K_N\|_1$. The upper bound is Young's inequality and the lower bound follows by evaluating at zero and using the variation norm of the measure with density $K_N(-y)$. Thus $K_N\,dm$ has a weak-star convergent subsequence in $M$, with limit $\mu$. For each fixed $n$, its coefficient is eventually $\phi(n)$, hence $\widehat\mu(n)=\phi(n)$ and $K_N=D_N*\mu$.

Conversely, such a measure gives $\|K_N*f\|_\infty\leq(\sup_j\|D_j*\mu\|_1)\|f\|_\infty$. This proves the characterization.
