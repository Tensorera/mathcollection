# Chapter 19 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L5)

**Status:** Solved

Put $I=\{\gamma:\mu(E_\gamma)>0\}$. For $1\le p<\infty$, disjointness gives $\|\sum_{\gamma\in D}f_\gamma\|_p^p=\sum_{\gamma\in D}\mu(E_\gamma)$ for each finite $D$. Convergence requires these quantities to be bounded, since they increase with inclusion and the net eventually has bounded norm. Conversely, if their supremum is finite, choose a finite set whose sum is within $\varepsilon^p$ of it. All disjoint finite tails then have norm below $\varepsilon$. Thus the condition is $\sum_\gamma\mu(E_\gamma)<\infty$. In that event each level $\mu(E_\gamma)\ge1/k$ has only finitely many indices, so $I$ is countable. Countable additivity gives the sum as $\chi_{\bigcup_{\gamma\in I} E_\gamma}$ in $L_p$.

For $p=\infty$ every nonzero term has norm one. The finite-tail criterion therefore requires $I$ finite, which also suffices and gives the same formula. Omitting the null terms matters because an uncountable union of null sets need not be null or even measurable.
