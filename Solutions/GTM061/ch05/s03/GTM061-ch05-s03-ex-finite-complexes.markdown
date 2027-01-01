# Chapter V, §3, finite-complex test question

**Label:** Chapter V, §3, finite-complex test question

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch05-s03-weak-homotopy-equivalence-andlinebreakcw-approximation.tex#L109) · [Aspherical classification and example](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch05-s04-aspherical-spaces.tex#L78)

**Status:** Solved

The answer for free homotopy classes is negative. Let $G$ be the group of permutations of $\mathbb Z$ with finite support and $H$ the subgroup supported on the nonnegative integers. Choose a map $BH\to BG$ of classifying CW-complexes inducing inclusion. It is not a weak homotopy equivalence because $H\ne G$ on fundamental groups.

For a connected finite CW-complex $K$, free homotopy classes of maps to $BL$ are homomorphisms $\pi_1K\to L$ modulo conjugacy. This is the aspherical-space classification. The fundamental group of $K$ is finitely generated. Thus the image of any homomorphism to $G$ has support in a finite set, the union of the supports of the generator images. A finite permutation moves that set into the nonnegative integers, giving a conjugate homomorphism into $H$.

For injectivity suppose two homomorphisms to $H$ are conjugate by $g\in G$. Let $S$ be the union of the supports of the first image. Both $S$ and $gS$ are finite subsets of the nonnegative integers. The bijection $g|S:S\to gS$ extends to a permutation of their finite union by matching the remaining points bijectively. Extend it by the identity elsewhere to obtain $h\in H$. Then $h^{-1}g$ fixes $S$ pointwise and commutes with every element supported on $S$. Thus $h$ induces the same conjugation. This proves bijectivity on free classes, component by component for disconnected finite complexes as well.

The use of free classes is essential. Based sphere tests would directly detect the failure of the inclusion on $\pi_1$.
