# GTM176 · Problem 2-27

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** $\beta(X)=X\lrcorner dV_g$ is linear over $C^\infty(M)$, so it is a smooth bundle homomorphism. If $X\lrcorner dV_g=0$ at $p$ and $X_p\ne0$, complete $X_p$ to a basis $(X_p,Y,Z)$; then $dV_g(X_p,Y,Z)\neq0$, a contradiction. So $\beta$ is injective on fibers. Both bundles have rank $3$, so $\beta$ is a bundle isomorphism.

**(b)** *Left square:* $(\mathop{\mathrm{grad}}f)^\flat=df$ by definition. *Middle square:* $\beta(\mathop{\mathrm{curl}}X)=d(X^\flat)$ by the definition of $\mathop{\mathrm{curl}}$. *Right square:* $d(\beta(X))=d(X\lrcorner dV_g)=(\mathop{\mathrm{div}}X)dV_g=\ast (\mathop{\mathrm{div}}X)$. So the diagram commutes.

The vertical maps are isomorphisms. $\beta(\mathop{\mathrm{curl}}\mathop{\mathrm{grad}}f)=d(df)=0$, so $\mathop{\mathrm{curl}}(\mathop{\mathrm{grad}}f)=0$. $\ast (\mathop{\mathrm{div}}\mathop{\mathrm{curl}}X)=d\beta(\mathop{\mathrm{curl}}X)=d\thinspace d(X^\flat)=0$, so $\mathop{\mathrm{div}}(\mathop{\mathrm{curl}}X)=0$.

**(c)** On $\mathbb R^3$, $\beta(X)=X^1dx^2\wedge dx^3+X^2dx^3\wedge dx^1+X^3dx^1\wedge dx^2$, and for $X^\flat=X^1dx^1+X^2dx^2+X^3dx^3$

```math
dX^\flat=(\partial_2X^3-\partial_3X^2)dx^2\wedge dx^3+(\partial_3X^1-\partial_1X^3)dx^3\wedge dx^1+(\partial_1X^2-\partial_2X^1)dx^1\wedge dx^2 .
```

So $\mathop{\mathrm{curl}}X=(\partial_2X^3-\partial_3X^2)\partial_1+(\partial_3X^1-\partial_1X^3)\partial_2+(\partial_1X^2-\partial_2X^1)\partial_3$. $\blacksquare$
