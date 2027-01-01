# Chapter 19 · Weak summability and copies of c₀

**Label:** Weak summability and copies of c₀

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L175-L177)

**Status:** Solved

For the stated converse let $U:c_0\to E$ be an isomorphism onto a closed subspace. For each $f\in E^*$, $fU\in c_0^*=\ell_1$, so $\sum_n|f(Ue_n)|<\infty$. Yet $\|Ue_n\|\ge1/\|U^{-1}\|$, which violates the norm tail criterion.

A closed subspace of a weakly sequentially complete space inherits that property. Indeed every weakly Cauchy sequence there is weakly Cauchy in the ambient space, its weak limit belongs to the weakly closed subspace, and Hahn–Banach extends every subspace functional. In $c_0$ the sequence $\sum_{n=0}^N e_n$ is weakly Cauchy by $c_0^*=\ell_1$, but coordinate evaluation forces any weak limit to have all coordinates one. Thus a weakly sequentially complete space cannot contain an isomorphic copy of $c_0$. The cited Bessaga–Pełczyński theorem now yields the stated norm summability conclusion. Reflexive spaces also exclude such a copy since closed subspaces of reflexive spaces are reflexive and $c_0$ is not.

Alternatively, the weak sequential completeness assertion follows directly from L. If a weakly summable family failed the norm criterion, E(i) would give disjoint finite blocks of sums $y_k$ with norms bounded below. For every functional $f$, $\sum_k|f(y_k)|\le\sum_\gamma|f(x_\gamma)|<\infty$. All subseries of $\sum_k y_k$ therefore have weakly Cauchy partial sums and hence weak limits. L would imply norm convergence, contradicting the lower bound on $\|y_k\|$.
