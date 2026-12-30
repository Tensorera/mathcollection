# GTM176 · Problem 4-4

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

If $\nabla$ is any connection in $TM$, then by Proposition 4.13 $D(X,Y)=\nabla_XY-\nabla^0_XY$ is a $(1,2)$-tensor field, and $\nabla=\nabla^0+D$.

Conversely let $D\in\Gamma(T^{(1,2)}TM)$ and $\nabla_XY=\nabla^0_XY+D(X,Y)$. It is a smooth vector field. $D$ is $C^\infty(M)$-bilinear, so $\nabla_XY$ is $C^\infty(M)$-linear in $X$, $\mathbb R$-linear in $Y$, and

```math
\nabla_X(fY)=f\nabla^0_XY+(Xf)Y+fD(X,Y)=f\nabla_XY+(Xf)Y .
```

So $\nabla$ is a connection. Hence $\mathcal A(TM)=\lbrace \nabla^0+D\rbrace$. $\blacksquare$
