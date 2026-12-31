# Chapter 15 · Let {xₙ} be a sequence in the unit ball (ℓₚ)₁

**Label:** Let {xₙ} be a sequence in the unit ball (ℓₚ)₁

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L578)

**Status:** Solved

For $1<p<\infty$ every coordinate of the unit ball is bounded by one. Successively extract subsequences converging in coordinates zero, one, and so forth, always retaining convergence already obtained. The diagonal subsequence $y_n$ is eventually a subsequence of each chosen row and thus converges in every coordinate to some $b=(\beta_j)$. For every $m$, $\sum_{j=0}^m|\beta_j|^p=\lim_n\sum_{j=0}^m|y_n(j)|^p\leq1$, giving $b\in B_{\ell_p}$.

For $a\in\ell_q$, where $1/p+1/q=1$, the first $m+1$ terms of the pairing with $y_n-b$ tend to zero. Hölder bounds the remaining terms by $2\|(a_j)_{j>m}\|_q$, uniformly in $n$. Taking $m$ large proves weak convergence. On the unit ball this argument also shows that coordinate convergence induces the weak topology, since every dual pairing is a uniform limit there of its finite-coordinate truncations. The coordinate topology is metrized by $\sum_{j\geq0}2^{-j-1}\min(1,|x_j-y_j|)$. Thus sequential compactness gives compactness. Under $\ell_p=(\ell_q)^*$ the weak-star tests are the same $\ell_q$ pairings, proving the stated weak-star compactness as well.
