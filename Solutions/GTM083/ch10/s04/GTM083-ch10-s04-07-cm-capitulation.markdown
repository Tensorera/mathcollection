# 10.7

**Label:** 10.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch10-s04-ex01-exercises.tex#L65)

## Solution

Let $c$ be complex conjugation and define $\delta:E\to W$ by $\delta(u)=u/c(u)$. The quotient is an algebraic unit all of whose conjugates have absolute value one, hence a root of unity by Kronecker's theorem. The kernel is $E^+$ and $\delta(W)=W^2$. Thus the hypothesis gives $[\delta(E):W^2]=2$. The cyclic group $W$ has even order, so $[W:W^2]=2$, forcing $\delta(E)=W$.

Suppose a fractional ideal $I$ of $K^+$ becomes principal, $I\mathcal O_K=(\alpha)$. This ideal is stable under $c$, so $\alpha/c(\alpha)$ is a unit. All its complex conjugates have absolute value one, since complex conjugation commutes with embeddings of a CM-field in the sense $\sigma(c\alpha)=\overline{\sigma(\alpha)}$. It therefore lies in $W$. Choose $u\in E$ with $u/c(u)=\alpha/c(\alpha)$. Then $\beta=\alpha/u$ is fixed by $c$ and belongs to $K^+$. We have $I\mathcal O_K=(\beta)\mathcal O_K$. Extension is injective on fractional ideals by prime factorization, so $I=(\beta)$ in $K^+$. This proves injectivity on ideal classes.
