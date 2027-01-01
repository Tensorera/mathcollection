# Chapter 19 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L89-L121)

**Status:** Solved

Fix a finite $D$ outside the exceptional set. For $A\subset D$ give the sum $s_A$ weight $w_A=\prod_{\gamma\in A}t_\gamma\prod_{\gamma\in D\setminus A}(1-t_\gamma)$. The weights are nonnegative, sum to one and satisfy $\sum_{A\ni\gamma}w_A=t_\gamma$. Thus $\sum_D t_\gamma x_\gamma=\sum_Aw_As_A$ has norm at most $\max_{A\subset D}\|s_A\|<\varepsilon$.

Let $B=\sup_\gamma|\lambda_\gamma|$. For $B>0$ decompose $\lambda_\gamma/B$ into the difference of the two nonnegative parts of its real component plus $i$ times the analogous difference for its imaginary component. All four coefficients lie in $[0,1]$. Taking the original exceptional set for tolerance $\varepsilon/(4B)$ proves the weighted tail criterion, and completeness gives summability. The case $B=0$ is immediate.

Conversely take $\lambda_n$ to be the indicator of any subsequence's index set. Convergence of the weighted series gives convergence of that subseries, so F(ii) applies. The source switches between starting indices one and zero, which is harmless after adding or deleting one initial term.
