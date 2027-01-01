# Theorem 30.1 — disk separation verification

**Label:** Theorem 30.1 — disk separation verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch30-polyhedral-interpolation-theorems.tex#L18)

**Status:** Solved

Write $A=f^{-1}(C)$ and $B=f^{-1}(D)$. They are disjoint compact subsets of the disk. One boundary arc $B_1$ from $P'$ to $Q'$ misses $A$, and the complementary arc $B_2$ misses $B$. It suffices to work with a polygonal disk. Take sufficiently fine finite closed polyhedral neighborhoods $A',B'$ of $A,B$ inside the disk, disjoint from one another, with $A'$ missing $B_1$ and $B'$ missing $B_2$. Their existence follows from the positive distances between these compact disjoint pairs.

For a finite planar polyhedron in a disk, separation of two boundary points forces some connected component of the polyhedron to separate them. One proof doubles the disk across its boundary, joining each polyhedral component to its reflection where they meet. If the points were connected off the doubled set, folding the joining path back would give a path in the original complement. In the sphere a finite disjoint union of compact connected polyhedra separates two points only if one of them does: triangulate their disjoint regular neighborhoods and use the boundary circles of the complementary region containing the first point. One of those circles separates the two points, and the connected neighborhood that carries it can be shrunk to its component, preserving separation by compactness of any proposed avoiding path. Components wholly away from the seam and their reflections obstruct no boundary arc. The doubled components lying over $A'$ all miss $B_1$, while those lying over $B'$ miss $B_2$. None can separate the two points. Thus neither can their union.

Consequently $P',Q'$ lie in the same component of the relatively open complement of $A'\cup B'$, which is locally path connected. A path there misses $A\cup B$ as well. Its image under $f$ gives the required path in $X-(C\cup D)$.
