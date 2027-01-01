# Chapter 6 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L109) · [Example B](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L418) · [Problem 1W](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L209)

**Status:** Solved

Fix $\alpha<\Omega$. Choose a sequence of positive indices $j_k$ in which each positive integer occurs infinitely often, for example by concatenating $1$, then $1,2$, then $1,2,3$, and so on. Recursively choose $\xi_k\in F_{j_k}$ greater than $\alpha$ and all previously chosen terms, possible by unboundedness. The supremum $\beta=\sup_k\xi_k$ is a countable ordinal by Problem 1W. The increasing sequence converges to $\beta$ in the order topology, because every initial bound strictly below $\beta$ is eventually exceeded. For each $m$ a subsequence in $F_m$ has the same supremum and limit. Closedness gives $\beta\in F_m$ for all $m$. As $\beta>\alpha$, the intersection is unbounded and is closed as an intersection of closed sets. Repeating two sets gives the two-set assertion.

Let $\mathcal D$ be all closed unbounded subsets of $W$. It contains $W$ and is closed under countable intersections by the argument above. Example B implies that the sets $A$ for which $A$ or its complement contains a member of $\mathcal D$ form a sigma-algebra. Every closed subset $F$ belongs to this family. If unbounded it is itself a member of $\mathcal D$, and if bounded by $\alpha$ its complement contains the closed unbounded tail $[\alpha+1,\Omega)$. Thus the sigma-algebra contains every Borel set. The alternatives cannot both hold because two closed unbounded sets must intersect.
