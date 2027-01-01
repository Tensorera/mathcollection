# I§4 Theorem 4.11, partition lattice verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s04-complete-lattices-equivalence-relations-and-algebraic-lattices.tex#L106-L114)

**Label:** I§4 Theorem 4.11, partition lattice verification

**Status:** Solved

For a partition $\pi$, belonging to the same block is reflexive because the blocks cover $A$, and symmetric by definition. If $x,y$ share a block and $y,z$ share a block, the two blocks intersect at $y$ and therefore coincide. This proves transitivity. Its equivalence classes are exactly the blocks of $\pi$. Conversely the classes of an equivalence relation form a partition by Theorem 4.9, and two elements share a class exactly when they are equivalent. These constructions are inverse bijections, also for the empty set.

If $\pi_1$ refines $\pi_2$, each pair sharing a $\pi_1$-block shares a $\pi_2$-block, so $\theta(\pi_1)\subseteq\theta(\pi_2)$. Conversely, given this inclusion, fix an element of any $\pi_1$-block. Every member of that block is related to the chosen element under $\theta(\pi_2)$, so the whole block lies in its $\pi_2$-block. Thus the bijection preserves and reflects order. The order axioms and arbitrary meets and joins transfer from the complete lattice $\operatorname{Eq}(A)$ via this order isomorphism.
