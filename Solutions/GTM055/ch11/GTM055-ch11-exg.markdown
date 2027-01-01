# Chapter 11 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L51-L61)

**Status:** Solved

(i) For partial sums $s_n$ and $m>n$, $\|s_m-s_n\|\le\sum_{j=n+1}^m\|x_j\|$. Convergence of the nonnegative numerical series makes these tails uniformly small, so $s_n$ is Cauchy and converges by completeness to some $s$. Continuity of the norm and $\|s_n\|\le\sum_{j\le n}\|x_j\|$ give $\|s\|\le\sum_j\|x_j\|$.

(ii) An invariant metric satisfies $\rho(x,y)=v(x-y)$ and $v(x+y)\le v(x)+v(y)$ by the metric triangle inequality and translation invariance. Consequently $\rho(s_m,s_n)\le\sum_{j=n+1}^m v(x_j)$. Completeness again gives a limit $s$. Since $|v(s_n)-v(s)|\le\rho(s_n,s)$, passage to the limit in the finite sum bound gives $v(s)\le\sum_j v(x_j)$. No homogeneity of the value is needed.
