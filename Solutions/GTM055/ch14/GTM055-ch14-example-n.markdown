# Chapter 14 · Example N.

**Label:** Example N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L758-L764)

**Status:** Solved

For $0<p<1$ put $q(x)=\sum_j|x_j|^p$. The inequality $(a+b)^p\leq a^p+b^p$ for nonnegative $a,b$ gives the triangle inequality. Also $q(\lambda x)=|\lambda|^p q(x)$, which gives the scalar continuity requirements, and $q$ vanishes only at zero.

There is a scaling error in the printed ball argument. The radius-$\varepsilon$ ball contains $\varepsilon^{1/p}e_j$, whereas $q(\varepsilon e_j)=\varepsilon^p$ can exceed $\varepsilon$. For $n\geq1$ the average $x_n=\varepsilon^{1/p}(e_0+\cdots+e_{n-1})/n$ belongs to its convex hull and satisfies $q(x_n)=\varepsilon n^{1-p}\to\infty$. Consequently every convex zero-neighborhood contains vectors of arbitrarily large quasinorm, so no such neighborhood can lie in the unit ball. Local convexity fails.

Nevertheless $|x_j|\leq q(x)^{1/p}$ makes each coordinate functional continuous. Distinct sequences differ in some coordinate, so these functionals separate points.
