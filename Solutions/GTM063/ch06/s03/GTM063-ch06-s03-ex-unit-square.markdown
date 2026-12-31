# GTM063 · 6.3 · §3 — unit square verification

- **Label:** §3 — unit square verification
- **Statement:** [§3, line 62](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch06-s03-ramsey-theorems-in-algebra-and-geometry.tex#L62) and [Exercise 13](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch06-s04-ex01-exercises.tex#L94)
- **Status:** Solved

Write $x_{ij}=(e_i+e_j)/\sqrt2$ using the standard orthonormal basis. The monochromatic four-cycle supplied by $r(C^4,C^4)=6$ must include all four edges $12,23,34,41$. The sentence at line 62 lists only the first three, so the fourth is understood as part of the selected cycle.

Put $u=(e_3-e_1)/\sqrt2$ and $v=(e_4-e_2)/\sqrt2$. Both are unit vectors and their supports are disjoint, so $u\cdot v=0$. Starting at $x_{12}$ the four points in order are $x_{12},x_{12}+u,x_{12}+u+v,x_{12}+v$. They are exactly $x_{12},x_{23},x_{34},x_{14}$ and form a unit square. The four corresponding edges have the common cycle colour, so all four points do as well.
