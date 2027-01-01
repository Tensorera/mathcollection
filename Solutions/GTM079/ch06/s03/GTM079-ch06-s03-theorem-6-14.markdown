# Theorem 6.14

**Label:** Theorem 6.14

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s03-interpretation-of-ergodicity-and-mixing.tex#L132-L158)

Put $P_n(x)=n^{-1}\sum_{i=0}^{n-1}\delta_{T^ix}$, using the index $i$ in the exponent in line 135. For every continuous $f$, $\int f\,dP_n(x)=A_nf(x)$. If $\mu$ is ergodic, Lemma 6.13 gives a single conull Borel set on which these integrals converge to $\int f\,d\mu$ for every $f$. That is exactly $P_n(x)\to\mu$ weak* almost everywhere.

Conversely assume this empirical convergence almost everywhere. Given $f\in C(X)$ and $g\in L^1(\mu)$, we have $g(x)A_nf(x)\to g(x)\int f\,d\mu$ almost everywhere. The integrable bound $\|f\|_\infty|g(x)|$ permits dominated convergence. Integrating and exchanging the finite sum and integral gives

$\frac1n\sum_{i=0}^{n-1}\int(f\circ T^i)g\,d\mu\to\int f\,d\mu\int g\,d\mu$.

Lemma 6.11(i) proves ergodicity.
