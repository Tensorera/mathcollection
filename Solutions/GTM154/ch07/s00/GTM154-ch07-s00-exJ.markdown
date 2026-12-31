# GTM154 · Chapter 7 · J.

- **Statement:** [ch04-s07-ex01-problems.tex · J.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s07-ex01-problems.tex)
- **Status:** Solved

Norm balls are convex since the distance of a convex combination from the center is bounded by the weighted sum of endpoint distances. On each closed gap interpolation is continuous by its affine formula.

At $c\in C$ choose $r>0$ such that Cantor points within $2r$ map within the desired tolerance of $\phi_0(c)$. For points within $r$ in gaps shorter than $r$ both endpoints qualify, hence so does the interpolant by convexity. Only finitely many disjoint gaps have length at least $r$ in the unit interval. Shrink the neighborhood to avoid their closures when these miss $c$, and use continuity on each remaining closed gap at $c$. This covers every nearby point.
