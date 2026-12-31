# Lemma 26.8. — From sequences to finite equivalence

**Label:** Lemma 26.8.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L136)

**Status:** Solved

By downward induction on $m\le n$, prove that $xI_my$ gives $(A,x)\equiv_{n-m}(B,y)$. At $m=n$ the terminal assertion identifies the atomic diagrams of the named tuples. In particular $t^A(x)\mapsto t^B(y)$ on terms with the original constants and tuple names is well defined and injective by agreement on equations. It is onto the corresponding generated substructure, respects operations by term formation and reflects and preserves relations by atomic agreement. This gives $\equiv_0$, including the vacuous case without names or constants. At a lower level, the two extension requirements produce matching named expansions to which the induction hypothesis applies. This is precisely the recursion for $\equiv_{n-m}$. Apply it to the empty pair.
