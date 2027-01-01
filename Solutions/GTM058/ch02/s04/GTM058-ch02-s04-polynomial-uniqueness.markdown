# Chapter II, §4, embedded uniqueness claim for Bernoulli polynomials

**Label:** Chapter II, §4, embedded uniqueness claim for Bernoulli polynomials

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch02-s04-bernoulli-distributions.tex#L91) · [Distribution formula](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch02-s04-bernoulli-distributions.tex#L25)

**Status:** Solved

Fix $k\ge0$ and suppose a polynomial $P\in\mathbb Q_p[X]$ gives a distribution by assigning $p^{N(k-1)}P(a/p^N)$ to each canonical interval. Subdivision requires

```math
P(X)=p^{k-1}\sum_{b=0}^{p-1}P((X+b)/p).
```

Initially this holds at $X=a/p^N$ for every canonical $a,N$. These include infinitely many distinct points, so it is a polynomial identity. If $P$ has degree $d$ and leading coefficient $c\ne0$, comparison of leading coefficients gives $c=p^{k-d}c$, hence $d=k$.

The generating function in §4 shows $B_k(X)$ is monic of degree $k$, and the proposition proves it satisfies the identity. Therefore $P-cB_k$ is another solution of degree less than $k$ unless it vanishes. The degree argument forces it to vanish. This proves uniqueness up to multiplication by a scalar, including the zero polynomial.
