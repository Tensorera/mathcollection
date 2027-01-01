# Chapter 19 · Proposition 19.7.

**Label:** Proposition 19.7.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L379-L409)

**Status:** Solved

Write $s_N(a)=\sum_{n=0}^N a_nx_n$ and $s_{-1}=0$. Linearity of limits makes $\mathcal L$ a vector subspace of the space of scalar sequences. The converted symbol $\varnothing$ for the ambient space cannot literally mean the empty set.

The linear map $a\mapsto(s_N(a))$ takes values in the Banach space $c(E)$ of convergent sequences with the supremum norm. Indeed, a uniform limit of convergent sequences is Cauchy in its sequence index and hence converges in $E$. The map is injective since $s_n-s_{n-1}=a_nx_n$ and $x_n\ne0$. Its induced norm is exactly (3). Its range consists precisely of sequences $s$ satisfying $s_n-s_{n-1}\in\mathbb Cx_n$ for every $n$, as follows by recovering the coefficients and telescoping. These are closed conditions since each line is closed. Thus the range and therefore $\mathcal L$ are complete. Also $|a_n|\le 2\|a\|/\|x_n\|$.

For primary bilateral convergence use the two convergent sequences of partial sums on the negative and nonnegative sides, with the maximum of their norms. This is equivalent to the supremum over intervals $[-M,N]$ by addition and subtraction of partial sums. For symmetric convergence use the sequence of symmetric sums instead. Its initial value belongs to $\mathbb Cx_0$ and its successive differences belong to $\operatorname{span}\{x_{-n},x_n\}$. These spaces are closed and independence gives unique, continuous coefficient recovery on each finite-dimensional space. The same closed-range argument applies.
