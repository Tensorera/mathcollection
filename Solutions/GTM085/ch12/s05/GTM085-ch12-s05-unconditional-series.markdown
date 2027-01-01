# 12.5.3 (unconditional convergence)

**Label:** 12.5.3 (unconditional convergence)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s05-fourier-coefficients-and-fourier-series-of-distributions.tex#L26-L82)

Set $c_n=\widehat F(n)=F(e_{-n})$. A finite-order bound for $F$ gives $|c_n|\leq C(1+|n|)^m$ for some integer $m$. Repeated integration by parts gives $|\widehat u(-n)|\leq C_u(1+|n|)^{-m-2}$ for every smooth test function $u$. Thus $\sum_n|c_n\widehat u(-n)|$ converges.

For a finite set $E\subset\mathbb Z$, put $S_E=\sum_{n\in E}c_ne_n$. Then $S_E(u)=\sum_{n\in E}c_n\widehat u(-n)$. The symmetric sums tend to $F(u)$ because the Fourier series of $u$ converges in $C^\infty$ and $F$ is continuous. Absolute convergence implies that the net of sums over arbitrary finite subsets directed by inclusion has the same limit. Indeed once a finite set containing all but an $\varepsilon$-tail of the absolute series has been included, every larger sum differs from the limit by at most $\varepsilon$. This is unconditional distributional convergence and in particular permits any rearrangement.
