# 16.2.7 (differential operators, summability and translations)

**Label:** 16.2.7 (differential operators, summability and translations)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s02-operators-commuting-with-translations-and-convolutions-m-operators.tex#L122)

For $P(D)=\sum_{j=0}^kc_jD^j$, integration by parts gives $\widehat{P(D)f}(n)=P(in)\widehat f(n)$, where $P(z)=\sum c_jz^j$. Moreover $\|P(D)f\|_\infty\leq\sum_j|c_j|\|f^{(j)}\|_\infty$. Thus this is an m-operator from $C^k$ to $C$, with kernel $\sum_jc_jD^j\delta_0$.

A finite weighted Fourier sum $\sum_n w_{N,n}\widehat f(n)e_n$ is convolution by $K_N=\sum_n w_{N,n}e_n$. Each such operator is bounded on $L^1$ by $\|K_N\|_1$ and is an m-operator. This includes partial sums, Fejér means and finite matrix averages of partial sums. The same argument applies to integrable infinite-series kernels, for example the Poisson kernel with coefficients $r^{|n|}$ for $0<r<1$. No uniform norm bound in the summation parameter is needed for individual membership. Finally $T_af=\delta_a*f$ has symbol $e^{-ina}$ and is an m-operator on every translation-stable space with the stated continuity assumptions.
