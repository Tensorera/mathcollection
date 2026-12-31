# 6 DIRICHLET'S CLASS NUMBER FORMULA

**Label:** §6 — Lattice points in an expanding ellipse

**Status:** Solved

[Source, lines 232–246](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch06-dirichlet-s-class-number-formula.tex#L232-L246)

For the positive definite form $Q$ the symmetric matrix has determinant $D/4$, where $D=|d|$. Its positive square root sends $Q\le N$ to a disk of radius $\sqrt N$, so the ellipse has area $2\pi N/\sqrt D$. Its perimeter is $O_Q(\sqrt N)$ by dilation.

Tile the plane by half-open squares of side $D$ centered at the points of the prescribed residue class. The union of squares with centers in the ellipse differs from the ellipse only within distance $D\sqrt2$ of its boundary. Divide the boundary into arcs of length at most $D$. Each arc's neighborhood is contained in a disk of radius $(1+\sqrt2)D$, so the total discrepancy in area is $O_{Q,D}(\sqrt N+1)$. Dividing by $D^2$ gives $2\pi N/D^{5/2}+O_{Q,D}(\sqrt N+1)$ points. Excluding the origin changes the count by at most one.
