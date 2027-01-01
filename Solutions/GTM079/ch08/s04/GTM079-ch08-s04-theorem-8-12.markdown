# Theorem 8.12

**Label:** Theorem 8.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-entropy-of-affine-transformations.tex#L102-L154)

The target of $\pi$ in line 102 is $X$. Take a compact $\widetilde K$ of diameter less than $\delta$. Projection is an isometry there. Conversely any nonempty compact $K\subset X$ of diameter less than $\delta$ lifts isometrically to such a compact set by choosing a lift of one point and using the inverse ball isometry.

Choose $0<\varepsilon<\delta$ sufficiently small that lifted distances at most $\varepsilon$ imply next lifted distance less than $\delta$, using uniform continuity of $\widetilde T$. All sufficiently small scales work. For two points of $\widetilde K$, their initial distance equals the projected distance. As long as the lifted distance is at most $\varepsilon$, the next pair lies in a common isometry ball, so its distance again equals the projected distance by intertwining. Induction shows that the first time the distance exceeds $\varepsilon$ is the same upstairs and downstairs. The same argument with strict inequalities covers the alternative separation convention.

Projection thus preserves both cardinality and separation of subsets of $\widetilde K$ in both directions. Their maximal separated cardinalities agree for every $n$ and all sufficiently small scales, giving equal compact-set entropy rates. Every compact set in either space is a finite union of compact pieces of diameter less than $\delta$, by a finite cover with sufficiently small closed balls. The entropy of a finite union is the maximum of the individual rates, since separated cardinalities lie between the largest and the sum. Taking suprema over compacta on both sides proves the equality.
