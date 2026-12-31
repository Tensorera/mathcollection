# §8.3 Example of a homeomorphism without a measure of maximal entropy

**Label:** §8.3 Example of a homeomorphism without a measure of maximal entropy

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L8-L14)

Line 14 corrupts the compactification point and several summation limits. Write $x_\infty$ for the added point, fix it under $T$, and use $\rho(x,x_\infty)=\sum_{i=n}^\infty i^{-2}$ for $x\in X_n$. Keep the printed finite cross-component distance $\sum_{i=n}^p i^{-2}$ for $n<p$.

For three different ordered components, the longest interval sum is bounded by the sum of the other two, whose common endpoint is counted twice. This holds also with infinite endpoint. Within $X_n$ the diameter is at most $n^{-2}$, and distances to any external point are constant on $X_n$ and at least $n^{-2}$. These observations prove the triangle inequality in all cases. Every sequence has a subsequence in one compact component, a constant subsequence at infinity, or a subsequence with indices tending to infinity and hence converging to $x_\infty$. Each component is open, and both $T$ and its inverse preserve component indices, proving continuity also at infinity.

For invariant $\mu$, write $p_n=\mu(X_n)$ and normalize each positive-mass restriction to obtain $\mu_n$. Then $\mu=\sum_{n\geq1}p_n\mu_n+(1-\sum_{n\geq1}p_n)\delta_{x_\infty}$. An ergodic probability must be supported on one component or the fixed point. Hence Corollary 8.6.1 gives $h(T)=\sup_n\log\beta_n=\log2$. Every ergodic component measure has entropy **at most** $\log\beta_n$, correcting the equality in line 14, and the fixed point has entropy zero. None attains $\log2$. Theorem 8.7(iii) excludes every maximizer.
