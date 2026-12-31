# Recent Developments and Open Problems §3 Problem 5

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s03-decidability-questions.tex#L27)

**Label:** Recent Developments and Open Problems §3 Problem 5

**Status:** Partial

The answer is affirmative with the additional hypothesis of semisimplicity. By IV§13 Theorem 13.8 such a variety is directly representable. Choose its finitely many finite directly indecomposable algebras $D_1,\ldots,D_s$ up to isomorphism. Every finite member is a finite product of these by repeated splitting, and all such products belong to the variety.

For each quantifier rank $q$ there is an effective finite bound on the multiplicities needed to test products. Here is a direct argument. For fixed tuples of $k$ product elements, group coordinates by their factor type and the $k$-tuple of values at that coordinate. Compare two products by requiring that corresponding counts agree after truncation at $M_q$, where $M_0=1$ and $M_{j+1}=dM_j$ with $d=\max(1,|D_1|,\ldots,|D_s|)$. At rank zero equal supports give agreement on every atomic equation and hence every open formula. Choosing a new tuple entry splits each old coordinate class into at most $d$ new classes. If the old counts are equal and small, copy the split exactly. Otherwise both counts are at least $dM_j$. Copy all new counts less than $M_j$ and give each remaining class at least $M_j$, placing any surplus in one large class. This is possible because there are at most $d$ classes, and at least one is large. The resulting counts agree after truncation at $M_j$. This works in both directions, proving agreement through $q$ quantifiers by induction.

For a sentence of rank $q$ one may therefore truncate the multiplicity of each $D_i$ at $M_q$ and test the finitely many products by direct evaluation. The singleton is included separately. The argument covers semisimple arithmetical varieties. It does not settle the question for all finitely generated arithmetical varieties.
