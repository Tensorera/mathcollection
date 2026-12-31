# §2, Examples of finite graphs

**Label:** §2, Examples of finite graphs

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s03-examples.tex#L44)

**Status:** Solved

Examples include an interval with its two endpoints as vertices, a circle with one chosen vertex and one loop edge, the boundary of a triangle with its three corner vertices, and a figure eight with one common vertex and two loop edges. A further example is the union of three arcs joining the same two vertices and otherwise disjoint, giving three parallel edges. Each is Hausdorff with closed discrete vertex set, and its finitely many closed edges are ordinary arcs or circles. The closed-edge test follows by taking a finite union of closed traces.

The accompanying embedding assertion also follows constructively. Subdivide every original edge with two new interior vertices of its own. This removes loop edges and multiple edges from the resulting finite abstract graph without changing its underlying space. Place the resulting vertices at distinct points $(t,t^2,t^3)$ of the moment curve in $\mathbb R^3$ and join adjacent vertices by straight segments. No three chosen points are collinear and no four are coplanar, by the Vandermonde determinant. Thus nonincident segments cannot cross, and incident segments meet only at their common endpoint. The resulting continuous bijection from the compact finite graph to its Hausdorff image is a homeomorphism.
