# 1 PRIMES IN ARITHMETIC PROGRESSION

**Label:** §1 — Euler product for the character series

**Status:** Solved

[Source, line 101](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch01-primes-in-arithmetic-progression.tex#L101)

Put $a(n)=\omega^{\nu(n)}$ for $q\nmid n$ and $a(n)=0$ otherwise. Addition of indices modulo $q-1$ makes $a$ completely multiplicative. For real $s>1$, expand each factor of the finite product into its absolutely convergent geometric series. Unique factorization gives

$$\prod_{p\le N,\ p\ne q}(1-a(p)p^{-s})^{-1}=\sum_{P^+(n)\le N}a(n)n^{-s},$$

where $P^+(1)=1$ and $P^+(n)$ denotes the largest prime divisor otherwise. Every omitted integer exceeds $N$, so the absolute error is at most $\sum_{n>N}n^{-s}\le N^{1-s}/(s-1)$. This proves the asserted identity. Moreover $\sum_p\sum_{k\ge1}p^{-ks}/k$ converges by comparison with $\sum_p p^{-s}/(1-2^{-s})$. Exponentiating the corresponding convergent logarithmic series proves that the limiting product is nonzero.
