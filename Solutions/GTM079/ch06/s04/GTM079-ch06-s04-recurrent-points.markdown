# Remark after Corollary 6.15.1 — Recurrent points

**Label:** Remark after Corollary 6.15.1 — Recurrent points

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s04-relation-of-invariant-measures-to-non-wandering-sets-periodic-points-and.tex#L32)

Choose a countable open base $(U_j)$. Poincaré recurrence applied to each $U_j$ gives a null exceptional subset of $U_j$ consisting of points with only finitely many positive returns to $U_j$. Outside the union of these countably many exceptional sets, every basic neighborhood of a point is visited infinitely often by its forward orbit. For each $k$ choose a basic neighborhood containing the point and contained in its ball of radius $1/k$. Successively choose increasing return times to these neighborhoods. The corresponding orbit points converge to the starting point, proving $\mu(R(T))=1$.

The recurrent set is Borel because it equals $\bigcap_{r,N\ge1}\bigcup_{n\ge N}\{x:d(T^nx,x)<1/r\}$. Each recurrent point is non-wandering since each neighborhood contains both the point and some positive iterate of it.

For the source's alternative complement formula, if every neighborhood admits at least one positive return of $x$, then either $x$ is periodic or a smaller neighborhood can exclude any prescribed finite list of positive iterates. Thus there are arbitrarily late returns. Consequently the nonrecurrent points are precisely the union of $U_j\cap\bigcap_{k\ge1}T^{-k}(X\setminus U_j)$ over the countable base. The upper indices printed as $r$ in line 32 are infinite here.
