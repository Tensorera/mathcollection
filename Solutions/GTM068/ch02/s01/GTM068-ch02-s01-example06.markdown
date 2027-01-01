# Section 2.1, Example 6

**Label:** Section 2.1, Example 6

**Status:** Solved

[Omitted details](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch02-s01-convergence-and-completeness.tex#L250) · [Theorem 2.1](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch02-s01-convergence-and-completeness.tex#L192)

For $\rho$-measurable functions on $M$, $|f+g|^2\le2(|f|^2+|g|^2)$ gives closure and $2|fg|\le |f|^2+|g|^2$ gives integrability of mixed products. Integrating $\bar f g$ gives a Hermitian sesquilinear form with null space the functions zero almost everywhere, hence a scalar product on equivalence classes.

From a Cauchy sequence choose increasing indices $n_j$ with $\|f_{n_{j+1}}-f_{n_j}\|_2\le2^{-j}$. For measurable representatives let $d_j=f_{n_{j+1}}-f_{n_j}$. Finite sums of $|d_j|$ have norm at most $\sum 2^{-j}=1$ by the triangle inequality. Monotone convergence of their squares gives $\sum|d_j|\in L^2$, finite almost everywhere. Therefore $f=f_{n_1}+\sum d_j$ exists almost everywhere and lies in $L^2$. The same estimate on tails gives $\|f-f_{n_k}\|_2\le\sum_{j\ge k}2^{-j}\to0$. The Cauchy property gives convergence of the full sequence. If a limit was already specified it agrees with $f$ almost everywhere by uniqueness, so the subsequence converges almost everywhere to that limit. Changing representatives affects only a countable union of null sets.
