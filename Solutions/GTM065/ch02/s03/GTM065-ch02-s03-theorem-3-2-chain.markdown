# Theorem 3.2 — upper bounds for chains

**Label:** Theorem 3.2 — upper bounds for chains

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch02-s03-cohomology-theory.tex#L42)

The statement that every chain has a maximal element is false. Take $X=\mathbf N$ discrete with its singleton cover and a zero section. The lifts on the first $n$ points form a chain with no maximal member. Zorn's lemma requires an upper bound in the partially ordered set.

For a chain $(b_\lambda,S_\lambda)$ put $S=\bigcup_\lambda S_\lambda$. This is a union of members of a locally finite closed cover and therefore closed. Each selected covering member $S_i$ lies inside some $S_\lambda$, and restricting $b_\lambda$ defines a section on $S_i$ independently of the choice. The restrictions agree wherever two such members meet, by comparability. They glue on $S$ by the locally finite closed pasting lemma applied to their continuous maps into the étalé space. Their lift property holds pointwise. Thus $(b,S)$ bounds the chain. The empty chain is bounded by the lift on the empty set.

For completeness, if a maximal lift misses a point, select a covering member $S_i$ containing that point and a local lift $b_i$ there. On $S\cap S_i$ the difference of the two lifts comes from a section of the kernel sheaf. Softness extends this section globally, so correcting $b_i$ by its image makes it agree with $b$. Closed pasting extends the lift to $S\cup S_i$, a contradiction. This proves the theorem with the corrected upper-bound claim. The literal chain assertion remains false.
