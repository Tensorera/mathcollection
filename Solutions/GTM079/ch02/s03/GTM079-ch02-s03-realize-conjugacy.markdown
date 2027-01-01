# Theorem 2.6

**Label:** Theorem 2.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s03-conjugacy-of-measure-preserving-transformations.tex#L32-L40) · [Realization theorem](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L34-L52)

Let $\Phi$ be the conjugating measure-algebra isomorphism. By Theorem 2.2 for Polish Borel spaces, or its Lebesgue-space counterpart, it is realized by an isomorphism $\phi:D_1\to D_2$ between measurable conull sets.

On a conull domain where both compositions are defined, $\phi T_1$ and $T_2\phi$ induce the same inverse-image homomorphism because $P_1\Phi=\Phi P_2$. They therefore agree almost everywhere. To see this directly, choose a countable family separating points of a conull standard Borel model of the target. The preimages of each member under the two compositions differ by a null set. Remove their countable union and the preimages of the exceptional target set. The remaining points have identical membership tests and hence identical images.

Choose a measurable conull $A\subseteq D_1\cap T_1^{-1}D_1$ on which the equality holds. Put $M_1=\bigcap_{n\ge0}T_1^{-n}A$ and $M_2=\phi(M_1)$. The first set is conull by preservation and is forward invariant by construction. The second is measurable and conull by the isomorphism of the original domains. Intertwining gives $T_2M_2\subseteq M_2$. The restricted bijection $\phi:M_1\to M_2$ now intertwines pointwise and retains both measure-preserving directions, as required.
