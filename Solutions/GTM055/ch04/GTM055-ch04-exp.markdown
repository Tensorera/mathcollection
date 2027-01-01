# Chapter 4 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L220) · [Total boundedness](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L303)

**Status:** Solved

Suppose $X$ is totally bounded. Starting with all positive indices, at step $k$ cover $X$ by finitely many sets of diameter below $1/k$. Some one of them contains terms with infinitely many of the remaining indices. Retain those indices as $I_k$, so $I_{k+1}\subseteq I_k$. Choose $n_k\in I_k$ strictly increasing. If $i,j\ge k$, both indices belong to $I_k$, giving $\rho(x_{n_i},x_{n_j})<1/k$. Thus the selected subsequence is Cauchy.

Conversely, if total boundedness fails, there exists $\varepsilon>0$ for which no finite family of open $\varepsilon$-balls covers $X$. Choose $x_1$ and recursively choose $x_{n+1}$ outside the balls about all preceding points. Distinct terms are at least $\varepsilon$ apart, so no subsequence is Cauchy. This proves the equivalence, with the empty space satisfying both conditions vacuously.
