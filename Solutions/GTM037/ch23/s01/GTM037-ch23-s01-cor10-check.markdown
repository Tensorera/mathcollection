# Corollary 23.10. — A maximal atomless part and infinitely many atoms

**Label:** Corollary 23.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch23-chapter-23-generalized-products.tex#L213)

**Status:** Solved

Let $a$ be a maximal nonzero atomless element of a Boolean algebra $B$, meaning that no atom lies below $a$. The join of two atomless elements is atomless, since an atom below their join lies below at least one of them. Thus $a$ contains every atomless element. Every nonzero $x\le\neg a$ must contain an atom, since otherwise $a\vee x$ would be a larger atomless element. All atoms of $B$ lie below $\neg a$.

The map $x\mapsto(x\wedge a,x\wedge\neg a)$ is an isomorphism from $B$ onto the product of its relative Boolean algebras below $a$ and below $\neg a$, with inverse given by join. The first is nontrivial atomless and the second is infinite atomic. By 21.7 and 21.34 the respective factors of any two such decompositions are elementarily equivalent. Theorem 23.4 gives elementary equivalence of the original algebras, proving completeness.

Atomicity of a point is first-order definable. Hence so are the assertion that an element contains no atom and the assertion that it is maximal with that property. Add the Boolean algebra axioms and the effective scheme requiring at least $n$ distinct atoms for every $n$. Consistency follows from a product of a nontrivial atomless Boolean algebra and $\mathcal P(\omega)$. Completeness and effective proof search give decidability.
