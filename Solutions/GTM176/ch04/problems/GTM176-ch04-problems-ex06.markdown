# GTM176 · Problem 4-6

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

**(a)** $\tau$ is $\mathbb R$-bilinear and antisymmetric. For $f\in C^\infty(M)$, $[fX,Y]=f[X,Y]-(Yf)X$, so

```math
\tau(fX,Y)=f\nabla_XY-f\nabla_YX-(Yf)X-f[X,Y]+(Yf)X=f\tau(X,Y).
```

By antisymmetry it is also linear over $C^\infty(M)$ in $Y$. By the tensor characterization lemma (Lemma B.6) $\tau$ is a $(1,2)$-tensor field.

**(b)** In a coordinate frame $[\partial_i,\partial_j]=0$, so $\tau(\partial_i,\partial_j)=(\Gamma_{ij}^k-\Gamma_{ji}^k)\partial_k$. As $\tau$ is a tensor, $\tau\equiv0$ if and only if all these components vanish in every chart.

**(c)** $\nabla^2u(Y,X)=\nabla^2_{X,Y}u=X(Yu)-(\nabla_XY)u$ by Proposition 4.21. So

```math
\nabla^2u(Y,X)-\nabla^2u(X,Y)=[X,Y]u-(\nabla_XY-\nabla_YX)u=-\tau(X,Y)u .
```

If $\tau=0$, $\nabla^2u$ is symmetric for all $u$. If $\nabla^2u$ is symmetric for all $u$, then $\tau(X,Y)u=0$ for all $u\in C^\infty(M)$, so $\tau(X,Y)=0$.

**(d)** In standard coordinates the coefficients of $\overline\nabla$ are zero, and (by (b); vanishing of $\tau$ in one chart covering $\mathbb R^n$ suffices) $\overline\nabla$ is symmetric. $\blacksquare$
