# GTM154 · Chapter 9 · S.

- **Statement:** [ch09-ex01-problems.tex · S.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch09-ex01-problems.tex)
- **Status:** Solved

For $x_n=n$ use $N(k)=\lceil k/2\rceil$. This eventually exceeds any fixed bound but repeats values, so the subnet is no subsequence.

(i) Every eventual neighborhood condition persists since subnet indices eventually stay above its threshold.

(ii) If a subnet converges, choose an index late enough both to reach the neighborhood and to exceed any prescribed original threshold, using directedness. Conversely direct pairs $(\lambda,V)$ of indices and neighborhoods of the cluster point by increasing index and shrinking neighborhood. Choose $N(\lambda,V)\ge\lambda$ with term in $V$ using clustering. These indices eventually dominate each original threshold and the terms converge by the neighborhood coordinate.

(iii) In a compact space the closures of net tails have the finite intersection property by directedness. A common point is a cluster point, so (ii) applies. Conversely for a cover without finite subcover direct its finite subfamilies by inclusion and choose points outside their unions. Every point has a covering neighborhood eventually avoided, so no cluster point exists.
