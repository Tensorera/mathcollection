# Proposition 1.14 — embedding of the Grassmannian

**Label:** Proposition 1.14 — embedding of the Grassmannian

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch01-s01-manifolds.tex#L312)

Write $p_I$ for the maximal minors of a row basis. A change of basis multiplies every $p_I$ by the same nonzero determinant. Over $p_I\ne0$ normalize the $I$ columns to $I_k$. Every remaining matrix entry is a signed ratio $p_{I-\{i\}+\{j\}}/p_I$ by expansion along the unchanged identity columns. Thus these ratios recover the plane and are holomorphic inverse coordinates. All other normalized minors are polynomials in those entries, so the image on this affine chart is a graph and the map is a holomorphic embedding there. These charts cover the target, hence the image is closed and the local inverses agree globally.

For algebraicity, let $B_I$ have $I$ columns $p_I I_k$ and remaining entries the signed replacement minors just described. For each $I,J$ impose $\det (B_I)_J=p_I^{k-1}p_J$ for $k\ge1$. These homogeneous equations hold on the chart $p_I\ne0$ and on all planes by density of that chart, since the nonzero minor condition is dense among full-rank matrices. Conversely at least one $p_I$ is nonzero, and dividing $B_I$ by it recovers a matrix with the prescribed projective minors. For $k=0$ the source and target are points.
