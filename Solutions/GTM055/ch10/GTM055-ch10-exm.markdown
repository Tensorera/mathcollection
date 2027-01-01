# Chapter 10 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex10-problems.tex#L85) · [Definition of sigma-compact subsets](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L384)

**Status:** Solved

Suppose $E\subset V$ with $V$ open and $\overline V$ compact. Then $\mu(V)<\infty$. By inner regularity of $V\setminus E$ choose compact $K\subset V\setminus E$ with $\mu((V\setminus E)\setminus K)<\varepsilon$. The open set $V\setminus K$ contains $E$ with excess below $\varepsilon$. Thus $E$ is regular. If $E$ has a countable compact cover $K_n$ in $X$, each $E\cap K_n$ is contained in a topologically bounded open set by A and hence regular. Problem F(iii) gives regularity of their union. In particular this holds for all Borel sets if $X$ is sigma-compact.

For a direct sum, apply K to restrict the measure to the Borel sets. Given Borel $E$, its measure is the supremum of the finite sums of component trace measures. For any real number strictly below that measure choose a larger finite subsum, then by inner regularity in those finitely many components choose compact subsets of the traces with total mass still above the chosen number. Their union is compact in $E$. This proves inner regularity for the restricted sum, including when the mass is infinite. Zero mass needs only the empty compact set.

Finally for finite-measure $E$ choose compact $K_n\subset E$ with $\mu(E\setminus K_n)<1/n$. Then $H=\bigcup_n K_n$ is sigma-compact and $E\setminus H$ is null. For sigma-finite $E$ apply this to countably many finite-measure covering pieces inside $E$ and unite the resulting compact families. The uncovered part lies in the countable union of the null remainders and is null.
