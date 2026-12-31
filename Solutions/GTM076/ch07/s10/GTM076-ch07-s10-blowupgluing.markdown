# §7.10, gluing monoidal transformations

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch07-s10-monoidal-transformations.tex#L45)

**Label:** §7.10, gluing monoidal transformations

**Status:** Solved

Let $\mathcal I$ be the ideal sheaf defining $Z$. On an affine open $U=\operatorname{Spec}R$ write $I=\Gamma(U,\mathcal I)$. For any $a\in R$, localization commutes with products of ideals and direct sums, hence $S(R,I)\otimes_RR_a\cong\bigoplus_{d\ge0}(IR_a)^dT^d=S(R_a,IR_a)$ as graded algebras. Taking Proj therefore identifies the inverse image of $D(a)$ in the local transformation with the transformation constructed directly on $D(a)$. This also follows by localizing each degree-zero chart at $a$.

These identifications preserve the structural map and commute with further restriction because they are induced by canonical localization maps. On an overlap of two affine charts, the two graded algebras are restrictions of the same quasi-coherent algebra $\bigoplus_{d\ge0}\mathcal I^dT^d$. Covering the overlap by affine subopens and using the preceding compatibility gives canonical isomorphisms between the two inverse images. On triple intersections both composites are induced by the identity on that restricted graded algebra, so the cocycle condition holds. Gluing the local schemes and their structural morphisms produces $Y\to X$ with the specified restrictions. Equivalently $Y=\operatorname{Proj}_X(\bigoplus_{d\ge0}\mathcal I^dT^d)$.
