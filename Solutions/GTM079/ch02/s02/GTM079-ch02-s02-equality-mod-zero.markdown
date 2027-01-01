# §2.2 — equality modulo zero

**Label:** §2.2 — equality modulo zero

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s02-isomorphism-of-measure-preserving-transformations.tex#L56-L62)

Suppose $T_1,T_2$ agree outside a measurable null set $N$. Let $\mathcal W$ be the countable set of all finite compositions of $T_1$ and $T_2$, including the identity, and put $N'=\bigcup_{W\in\mathcal W}W^{-1}N$. Each composition preserves measure, so $N'$ is measurable and null. Since $W\circ T_i\in\mathcal W$, we have $T_i^{-1}N'\subseteq N'$ for both $i$.

Let $M=X\setminus N'$. Then $T_i M\subseteq M$. The maps agree on $M$, so its identity bijection implements an isomorphism. Conversely, an identity isomorphism on a conull domain states exactly that the two maps agree there. This proves the characterization of equality modulo zero.

**Source defect.** Line 56 reverses the inclusion after taking complements. The correct relation is $T_i^{-1}M\supseteq M$, equivalent to the required forward invariance. The finite-word construction also gives an unambiguous interpretation of the union on line 59.
