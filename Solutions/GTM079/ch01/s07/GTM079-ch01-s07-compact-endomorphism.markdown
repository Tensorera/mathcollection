# §1.7 Examples (4), Theorem 1.28

**Label:** §1.7 Examples (4), Theorem 1.28

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L96-L110) · [Measure-preserving hypothesis](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s03-examples-of-measure-preserving-transformations.tex#L10-L16)

Let $A$ be the continuous surjective group endomorphism acting on normalized Haar measure, as required for these measure-preserving mixing notions. Strong mixing implies weak mixing by Cesàro averaging, and weak mixing implies ergodicity by testing invariant sets. It remains to deduce strong mixing from ergodicity.

For an irreducible finite-dimensional unitary representation $\pi$ of $G$, $\pi\circ A$ remains irreducible by surjectivity. The operation $[\pi]\mapsto[\pi\circ A]$ on equivalence classes is injective since an intertwiner valid on $A(G)$ is valid on $G$.

No nontrivial irreducible class can be periodic. Otherwise if $\pi\circ A^k$ is equivalent to $\pi$, its character $\chi$ satisfies $\chi\circ A^k=\chi$. The sum of the characters in its finite orbit is $A$-invariant. By Schur orthogonality it is orthogonal to constants and has strictly positive norm, contradicting ergodicity. Injectivity then implies that every nontrivial forward orbit consists of distinct classes.

For a matrix coefficient $f$ of a nontrivial irreducible representation and any irreducible matrix coefficient $g$, the coefficient $f\circ A^n$ belongs to a class different from that of $g$ for all but at most one $n$. Schur orthogonality gives $\langle U_A^nf,g\rangle=0$ eventually. Constants supply the product-of-means term. Finite linear combinations of coefficients are dense in $L^2$ by Peter–Weyl. Cauchy–Schwarz and the isometry of $U_A$ give uniform approximation in the correlation, extending the limit to all $f,g$. Applying it to indicators proves strong mixing.

This includes the nonabelian case omitted from the source proof. In the abelian case the coefficients reduce to characters. A nonsurjective endomorphism of a compact group does not preserve normalized Haar measure, since its proper closed image has an open complement of positive Haar measure.
