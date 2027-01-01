# Theorem 26.24 — Lindström's compactness characterization

**Label:** Theorem 26.24

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L736)

**Status:** Solved

Suppose $L\not\subseteq L_{fo}$. By 26.23 and downward Löwenheim–Skolem there is an $L$-elementary class $C$ in an expanded signature whose reduct to a unary predicate $P$ has finite nonempty $P$ in every member and realizes every positive finite size of $P$. For each $n>0$ let $C_n$ be the class in the same expanded signature asserting existence of $n$ pairwise distinct elements of $P$. These classes are $L$-elementary since first-order logic is included in $L$.

Every finite subcollection of $\{C\}\cup\{C_n:n>0\}$ has a common member by choosing the largest required size, or size one if no bound occurs. Countable compactness gives a common member of the entire collection. Its $P$ is infinite, contradicting membership in $C$. Therefore $L\subseteq L_{fo}$, and the assumed reverse inclusion gives equivalence.
