# Theorem 31.17 — The lexicographic order on a tree

**Label:** Theorem 31.17. — (vi) ⇒ (ii), (2)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L519)

**Status:** Solved

Represent each node $x$ by the sequence of its predecessors in order of level, followed by $x$ itself. Order these sequences lexicographically using the auxiliary well-order of nodes, with a proper initial segment preceding its extensions. This is precisely the stated order. Two distinct sequences are comparable by the initial-segment rule or their least differing coordinate. For transitivity compare the first differences of three sequences, regarding an ended sequence as having a terminal symbol below every node. The earlier difference decides the outer comparison, and at equal first differences transitivity of the auxiliary alphabet order decides it. Thus this is a strict linear order.

All sequences properly extending a fixed sequence form a convex set. A sequence failing to extend it either ends at or before that prefix or first differs within the prefix, placing it before all proper extensions or after all of them. Consequently $u<x$, $u<z$ and $x<''y<''z$ imply $u<y$, proving (2).

By (vi) select a size-$m$ subset enumerated in strictly increasing or decreasing lexicographic order as $(l_i)_{i<m}$. For each level $\alpha$, all but fewer than $m$ selected nodes have height at least $\alpha$. Partition those by their ancestor at level $\alpha$. Regularity and the small level size give an ancestor $t_\alpha$ belonging to $m$ selected paths. Their indices are cofinal in $m$ and convex by the prefix property, so eventually every $l_i$ extends $t_\alpha$. For two levels take an index beyond both eventual bounds. Both ancestors lie on that path and are comparable. The $t_\alpha$ therefore form a chain of size $m$. This also covers the reverse well-order case.
