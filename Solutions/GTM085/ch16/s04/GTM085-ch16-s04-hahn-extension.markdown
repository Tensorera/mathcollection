# 16.4.9(3) (extension to arbitrary sequences and intermediate exponents)

**Label:** 16.4.9(3) (extension to arbitrary sequences and intermediate exponents)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L431)

Let $\phi_N=\phi1_{[-N,N]}$ and $\psi_N=\psi1_{[-N,N]}$. For each fixed $n$, $\sum_j|\phi(j)\psi(n-j)|\leq\|\phi\|_p\|\psi\|_{p'}$ by Hölder. Dominated convergence for counting measure gives $(\phi_N*\psi_N)(n)\to(\phi*\psi)(n)$. This remains valid when $p=1$ and $\psi\in\ell^\infty$, although its truncations need not converge in supremum norm.

The finite-support estimate bounds the multiplier norms at $r_p$ uniformly by $\|\phi\|_p\|\psi\|_{p'}$. On polynomial inputs the outputs converge uniformly by coefficientwise convergence. Passing to limits and using density in $L^{r_p}$ proves the bound for the full convolution. Duality gives it at $r_p'$. The convexity theorem 16.4.2 then gives the same bound at each intermediate exponent, including the endpoints.
