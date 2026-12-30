# GTM176 · Problem 5-8

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** $\langle\mathrm{Ad}(\varphi)Y,\mathrm{Ad}(\varphi)Z\rangle=\langle Y,Z\rangle$ for $\varphi=\exp^GtX$ (Proposition 3.12). Differentiate at $t=0$, using $\frac d{dt}|_ 0\mathrm{Ad}(\exp^GtX)=\mathrm{ad}(X)$: $\langle\mathrm{ad}(X)Y,Z\rangle+\langle Y,\mathrm{ad}(X)Z\rangle=0$.

**(b)** For left-invariant $X,Y,Z$ the functions $\langle Y,Z\rangle$ etc. are constant, and Koszul's formula gives

```math
2\langle\nabla_XY,Z\rangle=-\langle Y,[X,Z]\rangle-\langle Z,[Y,X]\rangle+\langle X,[Z,Y]\rangle .
```

By (a), $-\langle Y,[X,Z]\rangle=\langle[X,Y],Z\rangle$, and $\langle X,[Z,Y]\rangle=-\langle X,[Y,Z]\rangle=\langle[Y,X],Z\rangle=-\langle[X,Y],Z\rangle$. The middle term is $\langle[X,Y],Z\rangle$. So $2\langle\nabla_XY,Z\rangle=\langle[X,Y],Z\rangle$, and since left-invariant fields span, $\nabla_XY=\frac12[X,Y]$.

**(c)** Let $\gamma(t)=\exp^GtX$; it is an integral curve of the left-invariant field $X$. So $D_t\gamma'=\nabla_XX|_ {\gamma(t)}=\frac12[X,X]=0$, and $\gamma$ is a geodesic with $\gamma(0)=e$, $\gamma'(0)=X_e$. As every vector of $T_eG$ is $X_e$ for some $X\in\mathfrak g$, by uniqueness the geodesics starting at $e$ are exactly the one-parameter subgroups. Hence $\exp_e(X_e)=\gamma(1)=\exp^GX$.

**(d)** On $\mathbb R^+$, left translation by $c$ is $t\mapsto ct$, under which $t^{-2}dt^2$ is invariant. The group is abelian, so the metric is bi-invariant. The one-parameter subgroup with initial velocity $c\thinspace \partial/\partial t$ at $1$ is $s\mapsto e^{cs}$. By (c) the exponential map at $1$ is $c\thinspace \partial/\partial t\mapsto e^c$. $\blacksquare$
