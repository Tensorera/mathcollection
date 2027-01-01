# 16.8.4(2) (the measure representation (16.8.14))

**Label:** 16.8.4(2) (the measure representation (16.8.14))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s08-direct-sum-decompositions-and-idempotent-multipliers.tex#L177)

By the cited idempotent-measure theorem, $S_i$ differs by a finite set from a periodic set $P$ of period $a\geq1$. Write $P=\bigcup_{k\in R}(k+a\mathbb Z)$ with $R\subset\{0,\ldots,a-1\}$. The discrete probability measure $\mu_a=a^{-1}\sum_{j=0}^{a-1}\delta_{2\pi j/a}$ has transform $a^{-1}\sum_{j=0}^{a-1}e^{-2\pi inj/a}=1_{a\mathbb Z}(n)$ by the finite geometric sum.

Thus $\widehat{e_k\mu_a}(n)=1_{k+a\mathbb Z}(n)$. Set $u=\sum_{k\in R}e_k$ and $v=\sum_{n\in S_i\triangle P}(1_{S_i}(n)-1_P(n))e_n$. Then $u$ has the required zero-one coefficients, $v$ is a polynomial, and $\widehat{u\mu_a+v\,dm}=1_P+(1_{S_i}-1_P)=1_{S_i}$. Fourier uniqueness gives (16.8.14). The measure $\mu_a$ is invariant under its cyclic subgroup because its translations permute the $a$ atoms.
