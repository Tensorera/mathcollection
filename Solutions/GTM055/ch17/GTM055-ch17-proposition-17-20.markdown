# Chapter 17 · Proposition 17.20.

**Label:** Proposition 17.20.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1007-L1025)

**Status:** Solved

For one arc $\alpha_j:[a_j,b_j]\to K$, composition $\Phi\mapsto\Phi\circ\alpha_j$ is linear and contractive for supremum norms. Proposition 17.19 then makes its line integral a bounded linear map with norm at most $\operatorname{Var}(\alpha_j)=\ell(\alpha_j)$. For $\alpha=\sum_j\alpha_j$, the triangle inequality gives $\|\int_\alpha\Phi\,d\zeta\|\le\sum_j\ell(\alpha_j)\|\Phi\|_\infty=\ell(\alpha)\|\Phi\|_\infty$. Formal addition concatenates the finite sums of integrals, proving additivity in the chain.

For a bounded linear $T:E\to F$, Proposition 17.16 applied to the integrand $\Phi\circ\alpha_j$ gives $T(\int_{\alpha_j}\Phi\,d\zeta)=\int_{\alpha_j}T\circ\Phi\,d\zeta$. Summing the finite identities and using linearity of $T$ gives the asserted formula on $\alpha$.
