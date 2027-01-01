# Proposition 9.59. (quotient verification)

**Label:** Proposition 9.59. (quotient verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L957) · [Proposition statement](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L951)

**Status:** Solved

Put $\Delta=\bigcup F$, so $A\in\Delta$ iff $[A]_\Gamma\in F$. The unit class belongs to the filter and contains $\Gamma$, hence $\Gamma\subseteq\Delta$. Every logical axiom has unit class. If $[A]_\Gamma$ and $[A\to B]_\Gamma$ are in $F$, their meet is below $[B]_\Gamma$, so $[B]_\Gamma\in F$. Consequently $\Delta$ is deductively closed and $\Delta\vdash A$ iff $A\in\Delta$.

The truth values of $(A\wedge B)\vee(\neg A\wedge\neg B)$ and $A\leftrightarrow B$ coincide, since both express equality of the two values. Their biconditional is therefore a theorem. In the Boolean algebra this identifies $[A\leftrightarrow B]_\Gamma$ with $[A]_\Gamma[B]_\Gamma+(-[A]_\Gamma)(-[B]_\Gamma)$.

Equality of the two classes modulo the filter means exactly membership of this Boolean equivalence element in $F$, by the ideal-filter correspondence and the quotient definition. This is equivalent to $A\leftrightarrow B\in\Delta$, hence to $\Delta\vdash A\leftrightarrow B$, which is equality of the classes modulo $\Delta$. Thus the map $[[A]_\Gamma]_F\mapsto[A]_\Delta$ is well-defined and injective. It is surjective because every target class has a representative. The definitions of the operations on representatives give preservation of joins, meets, complements and constants, proving the isomorphism.
