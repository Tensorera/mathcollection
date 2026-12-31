# §3.6.b, direct sums of schemes

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch03-s06-chow-s-lemma.tex#L51)

**Label:** §3.6.b, direct sums of schemes

**Status:** Solved

For finitely many summands the direct sum of section rings is their product. Restriction and gluing take place componentwise, so the displayed prescription is a sheaf, with the section in the second component at line 49 understood over $U_2$. Each $X_i$ is open and closed in the disjoint union and the restriction of this sheaf to it is $\mathcal O_{X_i}$. Their affine charts therefore form an affine cover of the union.

Over a common field or base, finite type follows from the finite union of finite-type covers. For separatedness, the product of the union with itself decomposes into the open-and-closed pieces $X_i\times X_j$. The diagonal restricts on a diagonal piece to the closed diagonal of $X_i$ and on a mixed piece to the empty closed subscheme. Thus it is closed. This proves the algebraic-scheme assertion.

If $X_i$ has a closed immersion into $\mathbf P^{n_i}$ over the base, use disjoint coordinate blocks of sizes $n_i+1$ in $\mathbf P^{\sum_i(n_i+1)-1}$. The corresponding coordinate projective subspaces are pairwise disjoint closed subschemes. Composing the given embeddings with their block inclusions gives a closed immersion from the disjoint union, as can be checked on the complements of all other blocks and on the complement of their union. Hence the direct sum is projective.
