# §7.3 — One-sided versions and reducible Markov chains

**Label:** §7.3 — One-sided versions and reducible Markov chains

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L84)

For a nonempty one-sided subshift the length-$n$ cylinder partition has exactly $\theta_n$ nonempty members. Its cover entropy gives the lower bound $\lim_n n^{-1}\log\theta_n$. This limit exists because $\theta_{n+m}\le\theta_n\theta_m$. Every open cover is refined by initial cylinders of some common length $L$, so its $n$-time join has a subcover of at most $\theta_{n+L-1}$ members. The same limit gives the upper bound. For an irreducible graph all finite paths extend indefinitely to the right, so the Perron–Frobenius count of Theorem 7.13 applies unchanged.

For a reducible matrix permute the vertices into strongly connected components, making $A$ block triangular. Its spectral radius $\rho$ is the largest spectral radius of a diagonal block. If the shift is nonempty, some component contains a cycle and $\rho\ge1$. A cyclic component attaining $\rho$ defines a subshift of entropy $\log\rho$, giving a lower bound in either the bilateral or unilateral case. The number of occurring words is at most $\sum_{i,j}(A^{n-1})_{ij}$. By equivalence of finite-dimensional matrix norms and the spectral radius formula, the upper exponential rate of this sum is $\rho$. This proves the matching upper bound. An acyclic graph gives an empty shift, so the logarithmic formula with $\rho=0$ is outside the nonempty-space convention.
