# 13.9.1(5) (choice of enlarged intervals)

**Label:** 13.9.1(5) (choice of enlarged intervals)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L169-L186)

Write $l_i=|\Omega_i|$ and $L=\sum_i l_i<\infty$. For finitely many intervals use concentric enlargements of factor $11/2$, which satisfy (a)–(c), with (d) vacuous. The empty family needs no construction.

For infinitely many intervals, choose strictly increasing integers $N_k$ with $\sum_{i\geq N_k}l_i\leq L2^{-k-1}$ for $k\geq1$, possible by convergence of the series. Put $r_i=11/2+\sum_{k\geq1}1_{\{i\geq N_k\}}$. Each $r_i$ is finite and greater than five, and $r_i\to\infty$. Moreover Tonelli gives

```math
\sum_i r_il_i=\frac{11}2L+\sum_{k\geq1}\sum_{i\geq N_k}l_i\leq\frac{11}2L+\frac12L=6L.
```

Choose $\Omega_i'$ concentric with $\Omega_i$ and of length $r_il_i$. This gives every required property. No disjointness of the enlarged intervals is needed.
