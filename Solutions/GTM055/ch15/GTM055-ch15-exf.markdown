# Chapter 15 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L52-L70)

**Status:** Solved

If $r^n\|a_n\|\leq M$, then for $w=\lambda-\lambda_0$ with $|w|<r$ we have $\sum_n\|w^na_n\|\leq M\sum_n(|w|/r)^n<\infty$. Completeness gives convergence. Put $R=1/\limsup_n\|a_n\|^{1/n}$ with the usual reciprocal conventions for zero and infinity. The root test gives absolute convergence for $|w|<R$ and failure of the terms to tend to zero for $|w|>R$. The center always gives the value $a_0$, and no general boundary assertion is needed.

For $R>0$, applying $f\in E^*$ to the sum gives the scalar power series $\sum_n f(a_n)w^n$, analytic in the same open disc. Example E makes the vector-valued sum analytic, including the entire case $R=\infty$.

Conversely, let $\Phi$ be analytic and choose any circle of radius $r>0$ about $\lambda_0$ whose closed disc lies in $\Delta$. Norm continuity gives a finite bound $M_r$ for $\|\Phi\|$ on the circle. Repeated application of E gives $(f\circ\Phi)^{(n)}=f\circ\Phi^{(n)}$. Scalar Cauchy estimates thus yield $|f(\Phi^{(n)}(\lambda_0)/n!)|\leq\|f\|M_r/r^n$. Taking the supremum over $\|f\|\leq1$ bounds the vector Taylor coefficient by $M_r/r^n$. The first part gives absolute norm convergence inside that circle. Applying each $f$ to the sum gives the scalar Taylor series, which equals $f(\Phi(\lambda))$. Separation by the dual identifies the sum with $\Phi(\lambda)$. Varying $r$ proves the assertion throughout the largest contained open disc.

An analytic continuation to a domain containing $D_R(\lambda_0)$ has the same derivatives at the center. The same estimates apply on every smaller circle, so the original Taylor series has radius at least $R$.
