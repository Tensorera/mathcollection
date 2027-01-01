# Chapter 17 · Proposition 17.13.

**Label:** Proposition 17.13.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L758-L762)

**Status:** Solved

Finite-valued mappings supported on finite-measure sets are closed under linear combinations by refining their finite partitions and taking unions of their supports. For $\Phi\in L_p(X;E)$ with $p<\infty$, each $\{\|\Phi\|>1/n\}$ has measure at most $n^p\|\Phi\|_p^p$. Their union covers its nonzero set. Lemma 17.12 gives simple integrable $\Sigma_n\to\Phi$ almost everywhere with $\|\Sigma_n\|\le2\|\Phi\|$. Thus $\|\Phi-\Sigma_n\|^p\le3^p\|\Phi\|^p$, and dominated convergence proves density.

For separability take a countable dense family $\mathcal C$ of finite-measure sets modulo symmetric difference and a countable norm-dense set $V\subset E$. Finite sums of $\chi_Bw$ with $B\in\mathcal C$, $w\in V$ form a countable family. For an individual term,

$$\|\chi_Av-\chi_Bw\|_p\le\mu(A)^{1/p}\|v-w\|+\mu(A\triangle B)^{1/p}\|w\|.$$

First choose $w$ close to $v$, then $B$ close to $A$. Applying the estimate termwise to a finite simple mapping and using the triangle inequality proves density of the countable family.
