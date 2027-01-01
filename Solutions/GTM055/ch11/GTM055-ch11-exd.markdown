# Chapter 11 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L26-L28)

**Status:** Solved

Pointwise linear combinations of bounded continuous maps remain bounded and continuous. The supremum of their pointwise norms is finite, vanishes only for the zero map, and is absolutely homogeneous and subadditive by the corresponding pointwise facts.

If $E$ is complete and $f_n$ is uniformly Cauchy, then $f_n(x)$ converges to some $f(x)$ for each $x$. Passing to the limit in $\|f_n(x)-f_m(x)\|<\varepsilon/2$ for all $m,n\ge N$ gives $\sup_x\|f_n(x)-f(x)\|\le\varepsilon/2$. Thus $f$ is bounded and continuous by uniform convergence. Conversely constant maps embed $E$ isometrically since $X$ is nonempty. A Cauchy sequence of constant maps in a complete function space converges, and evaluation at any fixed point yields the required limit in $E$. Taking $E=\mathbb C$ proves the scalar assertion.

Every map continuous for a coarser domain topology remains continuous for the original one. Uniform limits of maps continuous for the coarser topology are continuous for it, so the indicated linear manifold is closed.

For the accompanying extension observation, let $A$ be closed in a normal space and $|f|\le M$ on $A$, first for real $f$. Separate the disjoint closed sets $\{f\le-M/3\}$ and $\{f\ge M/3\}$ by a continuous function on $X$ with range $[-M/3,M/3]$ taking the respective endpoint values. Its error on $A$ is at most $2M/3$. Iterate on the residuals with successive bounds $M(2/3)^j$. The correction series converges uniformly by its geometric bound, giving a continuous extension bounded by $M$. For complex functions extend the two components separately and compose with radial projection onto the closed disk of radius $M$, which fixes the original values. The case $M=0$ uses the zero extension.
