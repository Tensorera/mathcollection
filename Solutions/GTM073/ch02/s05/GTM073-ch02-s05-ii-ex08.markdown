# 8.

**Label:** 8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex05-exercises.tex#L47)

Write $|G|=\prod_{i=1}^r p_i^{a_i}$ for distinct primes and choose Sylow subgroups $P_i$ of orders $p_i^{a_i}$. Each is normal by hypothesis. For $i\ne j$, the commutator of an element of $P_i$ with an element of $P_j$ belongs to both normal subgroups. Their intersection is trivial by coprimality, so the factors commute elementwise.

Inductively the product of the first $k$ factors has order $\prod_{i=1}^k p_i^{a_i}$, since it intersects the next factor trivially by coprimality and the subgroup product formula applies. Thus the product of all factors is $G$. The multiplication homomorphism $\prod_iP_i\to G$ is surjective between finite groups of equal order, hence an isomorphism. This proves the internal direct product assertion.
