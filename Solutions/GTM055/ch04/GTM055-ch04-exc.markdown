# Chapter 4 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L47-L75) · [Example A](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L265-L275)

**Status:** Solved

**(i)** For two product points write $a,b$ for the respective coordinate distances. Each proposed distance is nonnegative, symmetric and zero exactly when both coordinates agree. For three points the two coordinate triangle inequalities give componentwise bounds by the sums of the corresponding distances along the two legs. Adding them proves the triangle inequality for $\rho_1$. Taking maxima and using $\max(a+c,b+d)\le\max(a,b)+\max(c,d)$ proves it for $\rho_\infty$. For $\rho_2$ use the Euclidean triangle inequality in $\mathbb R^2$ on the two vectors of nonnegative coordinate distances.

Since $\rho_\infty\le\rho_2\le\rho_1\le2\rho_\infty$, all three metrics are equivalent and their convergence is exactly coordinatewise convergence. The maximum-metric ball of radius $r$ is the product of the two coordinate balls of radius $r$. Such products form a neighborhood base for the product topology, since one can take the smaller of any two prescribed radii.

**(ii)** For finitely many factors take the maximum of the coordinate distances. The same proof gives a metric whose balls form a product neighborhood base. The empty product is a singleton and is metrizable.

**(iii)** The displayed series converges because its terms are bounded by $2^{-n}$. Symmetry and nonnegativity are immediate. Its vanishing forces each coordinate distance to vanish, and summing the coordinate triangle inequalities proves the triangle inequality. Each coordinate satisfies $\rho_n(x_n,y_n)\le2^n\rho(x,y)$, so all projections are continuous. Conversely, for $\varepsilon>0$ choose $N$ with $\sum_{n>N}2^{-n}<\varepsilon/2$. Requiring $\rho_n(x_n,y_n)<\varepsilon/2$ for $1\le n\le N$ defines a product neighborhood contained in the $\rho$-ball of radius $\varepsilon$. Hence the topologies coincide. For arbitrary countably many metric spaces first replace each metric $d$ by the equivalent bounded metric $d/(1+d)$ of Example A, then use this construction.
