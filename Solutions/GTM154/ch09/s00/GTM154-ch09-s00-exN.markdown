# GTM154 · Chapter 9 · N.

- **Statement:** [ch09-ex01-problems.tex · N.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch09-ex01-problems.tex)
- **Status:** Solved

(i) Compactness gives both properties. Conversely reduce an open cover to a countable one and then a finite one.

(ii) For every basic set contained in some covering member choose one such member. These countably many choices cover since each point has such a basic neighborhood.

(iii) Closed subspaces are Lindelöf by adjoining their open complements to ambient covers. For disjoint nonempty closed $E,F$, regular shrinking and this fact give countable open covers $U_n,V_n$ of them respectively with each closure missing the opposite set. Repeat entries if needed. From $U_n$ remove the first $n$ closed $\bar V_i$ and from $V_n$ the first $n$ closed $\bar U_i$. The remainders stay open and still cover their respective sets. Any two opposite remainders are disjoint since the later index removes the earlier set. Take unions. Empty cases are immediate.

(iv) A countable cover without finite subcover gives decreasing nonempty closed complements of its initial unions with empty intersection. Conversely complements of a failing closed sequence form such a cover. A decreasing nonempty closed sequence is a filter base, and for a countable base the finite initial intersections of member closures are nonempty by refinement. A common point is adherent. In metric spaces apply this to tails of any sequence. An adherent point yields a convergent subsequence by increasing indices within $1/n$, proving compactness by metric sequential compactness.

(v) Above any starting ordinal choose successively strictly larger points from the closed cofinal sets, scheduling each infinitely often. Their supremum is countable and is the limit of every scheduled subsequence by the order topology. Thus it belongs to all sets, proving cofinality and closedness follows by intersection. For decreasing nonempty closed sets either all are cofinal or a tail lies inside a bounded closed segment $[0,\beta]$. Such segments are compact by ordinal induction on endpoints. A covering member at the endpoint covers a final portion leaving at most a smaller segment, with zero immediate. Hence the tail has common intersection. Apply (iv). The open proper initial rays cover $W$ without a finite subcover, so it cannot be metrizable.
