# Theorem 17.4 — verification

**Label:** Theorem 17.4 — verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s17-the-pl-schonflies-theorem-in-r-3-17.tex#L68) · [Push property](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s17-the-pl-schonflies-theorem-in-r-3-17.tex#L52)

**Status:** Solved

Write $F$ for the given face, $J=\partial F$, $a$ for the opposite vertex and $b$ for an interior point of $F$. Extend the line segment $ba$ a little at both ends to points $b',a'$. The bipyramid $P=b'*F\cup a'*F$ can be chosen inside the prescribed closed polyhedral neighborhood $N$.

Here is justification even when $N$ narrows at $J$. In a large compact box take the distance in the maximum norm to the closure of the complement of $N$. It is piecewise linear there, since the complement closure is a finite union of polyhedra and distance to each convex polytope in a polyhedral norm is piecewise linear. On the original tetrahedron this function is positive off $J$. Triangulate so that both it and the barycentric weight $s$ of the axial point in the decomposition $J*[b,a]$ are linear. Comparing values at the finitely many vertices gives a lower bound $cs$ with $c>0$. Extending either axial endpoint by less than $c$ moves a point with axial weight $s$ by less than $cs$. This proves the inclusion, with the rim fixed.

Triangulate $\partial P$ by joining each rim edge to $a'$ and $b'$. Cone this boundary triangulation first to the interior point $b$ and then to the interior point $a$. The simplicial map fixing the boundary vertices and taking $b$ to $a$ is a PL homeomorphism of $P$. It carries $b*J=F$ to $a*J$, the other three faces of the original tetrahedron. Extending it by the identity outside $P$ proves the push property.
