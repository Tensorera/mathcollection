# Chapter V, §2 — The center of a valuation on a projective curve

**Label:** §2, independence of the projective center

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L412)

**Status:** Solved

Let $R$ be a proper valuation ring of the complex curve function field containing $\mathbb C$, with maximal ideal $\mathfrak m$ and residue field $\mathbb C$. Choose an index $j$ for which all ratios $x_i/x_j$ belong to $R$. Such an index exists by choosing minimum valuation among the finitely many nonzero ratios $x_i/x_k$ for an initial nonzero coordinate $x_k$. Coordinates identically zero cause no difficulty. Reducing the ratios modulo $\mathfrak m$ gives a nonzero tuple because its $j$th entry is one. Every homogeneous relation of the curve remains zero after dividing by the appropriate power of $x_j$ and reducing, so the tuple represents a point of the curve.

If $k$ is another admissible index, both $x_j/x_k$ and its inverse lie in $R$. Thus their residues are nonzero inverses, and the tuple from $k$ is the tuple from $j$ multiplied by the nonzero scalar residue of $x_j/x_k$. The projective point is independent of the choice. The order and residue map are intrinsic to $R$, proving the center assertion.

In each admissible chart the restriction of the residue map to the coordinate algebra is onto $\mathbb C$ because constants are present. Its kernel is therefore a maximal ideal, namely the point ideal of the center. A coordinate ratio of strictly positive order reduces to zero, placing the center on the corresponding coordinate hyperplane.
