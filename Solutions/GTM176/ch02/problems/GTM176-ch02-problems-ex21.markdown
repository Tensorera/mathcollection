# GTM176 · Problem 2-21

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

The divergence is defined by $d(X\lrcorner dV_g)=(\mathop{\mathrm{div}}X)dV_g$ on an oriented manifold; the formula is local and does not change if the orientation is reversed, so we may take the coordinates on $U$ to be oriented. Put $G=\sqrt{\det g}$, $dV_g=G\thinspace dx^1\wedge\dots\wedge dx^n$. Then

```math
X\lrcorner dV_g=\sum_i(-1)^{i-1}X^iG\,dx^1\wedge\dots\wedge\widehat{dx^i}\wedge\dots\wedge dx^n,
```

```math
d(X\lrcorner dV_g)=\sum_i(-1)^{i-1}\partial_i(X^iG)\,dx^i\wedge dx^1\wedge\dots\wedge\widehat{dx^i}\wedge\dots\wedge dx^n=\sum_i\partial_i(X^iG)\,dx^1\wedge\dots\wedge dx^n .
```

Dividing by $G$: $\mathop{\mathrm{div}}X=\frac1G\partial_i(X^iG)$.

The Laplacian is $\Delta u=\mathop{\mathrm{div}}(\mathop{\mathrm{grad}}u)$, and $(\mathop{\mathrm{grad}}u)^i=g^{ij}\partial_ju$. So $\Delta u=\frac1{G}\partial_i(g^{ij}G\thinspace \partial_ju)$. On $\mathbb R^n$ with standard coordinates $G=1$, $g^{ij}=\delta^{ij}$, and we get $\mathop{\mathrm{div}}X=\sum\partial_iX^i$, $\Delta u=\sum\partial_i^2u$. $\blacksquare$
