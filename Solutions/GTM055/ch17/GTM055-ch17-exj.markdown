# Chapter 17 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L136)

**Status:** Solved

Write $m=\mu(X)<\infty$. For $p'<\infty$, Hölder with exponents $p'/p$ and $p'/(p'-p)$ gives $\|f\|_p\le m^{1/p-1/p'}\|f\|_{p'}$. For $p'=\infty$ integrate the essential-supremum bound to obtain the same formula with $1/p'=0$. The constant function one attains the ratio when $m>0$. If $m=0$, both spaces are zero and the inclusion has norm zero. Bounded simple functions lie in every $L_{p'}$ here and are dense in $L_p$ by Problem D.

For $n\ge1$ let $B_n=\{f\in L_{p'}:\|f\|_{p'}\le n\}$ viewed inside $L_p$. These are closed in $L_p$. Indeed, an $L_p$-convergent sequence has a subsequence converging almost everywhere by Problem C. Fatou's lemma gives the bound for finite $p'$, and a common conull set gives the essential bound for $p'=\infty$.

Unless the space is a finite union of atoms modulo null sets, there are sets of arbitrarily small positive measure. Otherwise a uniform positive lower bound on such measures would give a finite upper bound on the size of a disjoint positive-measure family. A family of maximal size would then consist of atoms and cover modulo null sets. For small positive-measure $A$, the ratio $\|\chi_A\|_{p'}/\|\chi_A\|_p=\mu(A)^{1/p'-1/p}$ is arbitrarily large. If some $B_n$ contained an $L_p$ ball of radius $\delta$, subtracting its center would put the zero ball of radius $\delta$ in $B_{2n}$. Scaling the indicator tests contradicts the unbounded ratio. Thus all $B_n$ are nowhere dense and $L_{p'}=\bigcup_n B_n$ is first category. On finitely many atoms the spaces are the same finite-dimensional vector space with the corresponding weighted norms.

Finally Hölder gives $|\int_Xf\,d\mu|\le m^{1-1/p}\|f\|_p$ for $1<p<\infty$. The endpoint bounds are $\|f\|_1$ and $m\|f\|_\infty$. Integration is therefore bounded and linear for all stated exponents.
