# 16.6.3 (the question (16.6.7) at p = 1, 2 and ∞)

**Label:** 16.6.3 (the question (16.6.7) at p = 1, 2 and ∞)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s06-banach-algebras-applied-to-multipliers.tex#L76)

For $p=2$ the multiplier norm is the supremum norm. Finite-support sequences belong to $\mathcal FL^1$ and are uniformly dense in $c_0$. The reverse inclusion follows from Riemann–Lebesgue, so $\mathfrak m_2=c_0$ and (16.6.7) holds.

For $p=1$, convolution by a measure $\mu$ has norm $\|\mu\|_M$. The upper bound is Young's inequality. For the reverse bound use Fejér kernels $F_N$ of unit norm and the weak-star convergence $\mu*F_N\to\mu$, which gives $\|\mu\|_M\leq\liminf_N\|\mu*F_N\|_1$. Duality gives the same norm for $p=\infty$. Thus at both endpoints the closure of $\mathcal FL^1$ is itself, since absolutely continuous measures are closed in variation.

A nonzero measure supported on a null set of strict multiplicity with Fourier coefficients tending to zero exists by the result cited in 12.12.8 and here. Such a measure is singular. Its transform belongs to $(1,1)\cap c_0=(\infty,\infty)\cap c_0$ but cannot equal the transform of an $L^1$ density by uniqueness. This disproves (16.6.7) at both endpoints.
