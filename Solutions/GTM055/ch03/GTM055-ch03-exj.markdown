# Chapter 3 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L88) · [Subnet definition](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-part-ipreliminaries.tex#L78)

**Status:** Solved

Every subsequence of a convergent sequence has the same limit and can serve as its own further subsequence. If a sequence fails to converge to $y$, some neighborhood $V$ of $y$ misses infinitely many terms. Selecting those indices increasingly gives a subsequence entirely outside $V$, with no further subsequence converging to $y$.

For nets, eventual membership in each neighborhood passes to every subnet by eventual domination of the original indices. Conversely if $x_\lambda$ fails to converge to $y$, some neighborhood $V$ is missed arbitrarily far out. For each $\lambda$ choose $N(\lambda)\ge\lambda$ with $x_{N(\lambda)}\notin V$. For each threshold $\lambda_0$, all $\lambda\ge\lambda_0$ satisfy $N(\lambda)\ge\lambda_0$, so this is a subnet in the book's sense. Every further subnet stays outside $V$ and therefore fails to converge to $y$. This proves both equivalences.
