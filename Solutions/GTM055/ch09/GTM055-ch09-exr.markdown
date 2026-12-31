# Chapter 9 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L307)

**Status:** Solved

The infinite-atom summand must be allowed to be absent. For example a finite measure space is localizable by Q and has no infinite atom.

Order families of pairwise almost disjoint measurable sets of positive finite measure by inclusion. The union of a chain is another such family, so Zorn's lemma gives a maximal family $\{D_\gamma\}$. By localizability choose a supremum $A$ modulo null sets and put $B=X\setminus A$. If $E\subset A$ is measurable and positive, then $\mu(E\cap D_\gamma)>0$ for some $\gamma$. Otherwise $A\setminus E$ would still be an upper bound for the family, contradicting minimality of $A$. Thus every positive measurable subset of $A$ contains a positive finite-measure subset. Problem O(i) applied to the restriction in both roles proves local finiteness on $A$.

Every measurable subset of $B$ is almost disjoint from all $D_\gamma$, so maximality excludes any subset of positive finite measure there. Consequently either $B$ is null or $\mu(B)=\infty$ and every measurable subset has measure zero or infinity. In the latter case it is an infinite atom in the book's sense. In the former case absorb $B$ into $A$, which preserves local finiteness. The two disjoint measurable pieces give a direct sum since measurability and additivity are checked on the two restrictions.
