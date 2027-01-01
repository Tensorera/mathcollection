# GTM063 · 2.3 · §3 — multigraph extension

- **Label:** §3 — multigraph extension
- **Statement:** [§3, line 151](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch02-s03-vector-spaces-and-matrices-associated-with-graphs.tex#L151)
- **Status:** Solved

Index coordinates and incidence columns by individual edges, retaining repeated columns for parallel edges with the same orientation. Opposite orientations give opposite columns. A loop, if admitted, gives a zero column and a one-edge cycle. Two parallel edges give a two-edge cycle with the appropriate orientation signs. Define a cut vector by signed crossing of the partition, counting every edge separately. A loop never crosses. The telescoping proof of orthogonality still holds.

Take a spanning tree in each component. Every extra edge has its unique fundamental cycle using the tree path, possibly of length zero or one. Its coordinate on that extra edge can be normalized to one and its other extra-edge coordinates vanish. Likewise each tree edge gives a fundamental cut having just that tree coordinate nonzero among tree coordinates. This proves the same independence and dimension arguments. A circulation supported on a forest vanishes by leaf removal, so the cycle vectors span the kernel exactly. The reduced incidence determinant argument uses the same leaf expansion, and Cauchy–Binet counts distinct choices of parallel edges separately. In $BB^t$ off-diagonal entries count negative multiplicities and the diagonal counts nonloop incidences, so a loop convention must cancel its contribution in $D-A$.

The cycle-matrix current formula is unchanged whenever the resistance form is positive definite on the cycle space. In particular this holds for positive ordinary resistances and an acyclic set of zero-resistance generator edges. The connectivity assertion at line 149 alone would not suffice if zero-resistance edges themselves contained a cycle.
