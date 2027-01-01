# Chapter 19 · Note.

**Label:** Note.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L324)

**Status:** Solved

For a summable family on $\mathbb N$, every finite threshold set lies in an initial segment $\{1,\ldots,N\}$. All subsequent initial segments contain that threshold, so the ordered series converges to the family sum. The same argument applies to $\mathbb N_0$ and to symmetric segments of $\mathbb Z$. For primary convergence on $\mathbb Z$ in a Banach space, apply the disjoint-tail criterion to each half separately. In a general normed space the half-series are Cauchy but may lack limits in that space.

For failure of the converse take $x_n=(-1)^{n+1}/n$. The ordered scalar series converges by the alternating-series test. Outside any given finite set the positive odd-index terms have divergent sum, so a finite subsum disjoint from that set can exceed one. This contradicts the necessary family Cauchy criterion. The same example can be shifted to $\mathbb N_0$ or extended by zeros on the negative integers.

For the completeness qualification on the bilateral assertion, let $E=c_{00}$ with the supremum norm and take $x_n=e_n/n$, $x_{-n}=-e_n/n$ for $n\ge1$, $x_0=0$. The family sums to zero since including both signs for $n\le N$ leaves every coordinate of a later sum bounded by $1/(N+1)$. Neither half-series converges in $c_{00}$ because its coordinatewise limit has infinite support. Thus the primary-convergence version of the remark needs completeness or a separate existence assumption.
