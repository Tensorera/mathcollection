# 24.3.1. Theorem. The atomic cases of (1′).

**Label:** 24.3.1. Theorem. The atomic cases of (1′).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s24-ss24-the-local-theorems.tex#L32)

**Status:** Solved

Let $D$ be the ultrafilter-large set of indices containing the free object parameters. By structural induction on a term, its evaluation on each $A_i$ with $i\in D$ is the global evaluation and belongs to $A_i$. Therefore an equality of two terms has local truth set either $D$ or the empty set according to its global truth. The same conclusion holds for a fixed signature predicate such as $S$, since its interpretation on a subsystem is the restriction.

For a variable predicate $P$, write $\mathbf b$ for the global tuple of term values. Its local truth set is the intersection of $D$ with $\{i:\mathbf b\in A_i^r, P_i(\mathbf b)\}$. Intersecting with $D$ does not affect ultrafilter membership. By the definition of $P_0=\lim P_i$ this set belongs to the ultrafilter exactly when $P_0(\mathbf b)$ is true. This establishes both implications even for arbitrary $P_i$, which is the generality required beyond the restriction example at line 38.
