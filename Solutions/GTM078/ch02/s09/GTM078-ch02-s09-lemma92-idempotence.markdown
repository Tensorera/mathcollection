# II§9 Lemma 9.2, idempotence verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s09-class-operators-and-varieties.tex#L28-L36)

**Label:** II§9 Lemma 9.2, idempotence verification

**Status:** Solved

A composite of surjective homomorphisms is a surjective homomorphism, so $H^2(K)\subseteq H(K)$. A subalgebra of a subalgebra is a subalgebra of the original algebra, so $S^2(K)\subseteq S(K)$. The reverse inclusions use the identity homomorphism and each algebra's being its own subalgebra.

For $IP$, suppose an algebra is isomorphic to $\prod_{i\in I}B_i$ with $B_i\cong\prod_{j\in J_i}A_{ij}$ and $A_{ij}\in K$. Taking the product of the coordinate isomorphisms and then sending a nested tuple $b$ to $((b_i)_j)_{(i,j)}$ gives an isomorphism to the product indexed by $\{(i,j):i\in I,j\in J_i\}$. All operations are coordinatewise and the index set is nonempty by the product convention. Thus $(IP)^2(K)\subseteq IP(K)$. The reverse inclusion follows by taking a one-factor product, which is isomorphic to its factor. Hence $H,S,IP$ are idempotent.
