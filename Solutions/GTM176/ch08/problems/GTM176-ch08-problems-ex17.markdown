# GTM176 · Problem 8-17

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

**(a)** By Problem 7-13 and the skew-adjointness of $\mathrm{ad}$ (Problem 5-8(a))

```math
\sec(X,Y)=\langle R(X,Y)Y,X\rangle=\tfrac14\langle[Y,[X,Y]],X\rangle=-\tfrac14\langle[X,Y],[Y,X]\rangle=\tfrac14|[X,Y]|^2 .
```

This is constant on $G$ and $\ge0$. Every plane in $T_pG$ is spanned by the values of two orthonormal elements of $\mathop{\mathrm{Lie}}(G)$. So all sectional curvatures are $\ge0$.

**(b)** Let $H\subseteq G$ be a Lie subgroup. For $X,Y\in\mathop{\mathrm{Lie}}(H)\subseteq\mathop{\mathrm{Lie}}(G)$, $\nabla_XY=\frac12[X,Y]\in\mathop{\mathrm{Lie}}(H)$ is tangent to $H$ along $H$. So the second fundamental form satisfies $\mathrm{II}(X,Y)=0$ for left-invariant $X,Y$ on $H$, and as these span the tangent spaces and $\mathrm{II}$ is a tensor, $\mathrm{II}\equiv0$. So $H$ is totally geodesic. (If $H$ is not embedded, the statement is local on $H$.)

**(c)** If $G$ is abelian, $[X,Y]=0$ for left-invariant fields and $R=0$ by Problem 7-13. If $G$ is flat, then by (a) $[X,Y]=0$ for all $X,Y\in\mathop{\mathrm{Lie}}(G)$, and a connected Lie group with abelian Lie algebra is abelian (Problem 4-11). $\blacksquare$
