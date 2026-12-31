# §1.1 Examples (10)

**Label:** §1.1 Examples (10)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s03-examples-of-measure-preserving-transformations.tex#L48-L56)

Given the target probability space, $\mathcal B_1=\{T^{-1}B:B\in\mathcal B_2\}$ is a sigma-algebra because inverse images commute with complements and countable unions. Surjectivity implies that equality of preimages forces equality of sets and disjointness of preimages forces disjointness of sets. Consequently $m_1(T^{-1}B)=m_2(B)$ is well-defined and countably additive. Its total mass is one, and preservation holds by construction.

Conversely let $\mathcal B_2=\{B\subseteq X_2:T^{-1}B\in\mathcal B_1\}$. The same inverse-image identities make this a sigma-algebra. For disjoint $B_j$, their preimages are disjoint, giving $m_2(\bigcup_jB_j)=\sum_j m_1(T^{-1}B_j)=\sum_jm_2(B_j)$ under the proposed definition. The total mass is one and preservation is automatic. This direction works even without surjectivity.
