# Theorem 6.9

**Label:** Theorem 6.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s02-invariant-measures-for-continuous-transformations.tex#L40-L48)

Let $\mu_n=n^{-1}\sum_{i=0}^{n-1}\widetilde T^i\sigma_n$ and let $\mu_{n_j}\to\mu$ weak*. For every $f\in C(X)$, Lemma 6.6 and telescoping give

$\int(f\circ T-f)\,d\mu_n=\frac1n\int(f\circ T^n-f)\,d\sigma_n$.

The absolute value is at most $2\|f\|_\infty/n$ because each $\sigma_n$ is a probability. This estimate is uniform in the starting probability, which may vary with $n$. Along the converging subsequence, continuity of $f\circ T-f$ shows $\int(f\circ T-f)\,d\mu=0$. Theorem 6.8 implies $\mu\in M(X,T)$. Since the argument applies to every convergent subsequence, every limit point is invariant.
