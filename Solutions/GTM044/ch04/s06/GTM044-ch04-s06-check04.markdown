# Chapter IV, Definition 6.4 — Projective order and dehomogenization

**Label:** Definition 6.4, projective order and dehomogenization

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s06-multiplicity.tex#L136)

**Status:** Solved

Let $p$ be homogeneous of degree $d$, let $A$ be the vector subspace representing the projective linear space, and let $a\in A\setminus\{0\}$. For $c\ne0$ and displacement $u\in A$,

```math
p(ca+u)=c^d p(a+c^{-1}u).
```

Its homogeneous Taylor term of degree $j$ in $u$ is multiplied by $c^{d-j}$ relative to the one at $a$. Hence the least nonzero degree is independent of the representative.

Choose a chart $L\ne0$, normalize $L(a)=1$, and put $U=A\cap\ker L$. Every nearby vector of $A$ is uniquely $(1+s)a+u$ with $u\in U$. The dehomogenized restriction is $g(u)=p(a+u)$. If $g=\sum_j g_j$ is its homogeneous expansion, then

```math
p((1+s)a+u)=(1+s)^d g(u/(1+s))=\sum_j(1+s)^{d-j}g_j(u).
```

If $g_m$ is the first nonzero term, the lowest total-degree term in $(s,u)$ is exactly $g_m(u)$, because the other contributions have higher degree. Identically zero restrictions agree as well. This proves equality with the order in every dehomogenization containing the point.
