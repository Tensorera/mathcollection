# Chapter 14 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L47-L65)

**Status:** Solved

(i) Any partition containing $1/2$ has two nonzero increments, one equal to one and one to minus one. All other partitions give zero variation sums. Thus $V=2$. A tagged Stieltjes sum is either zero or the difference of two values of $f$ at tags within the mesh of $1/2$. Uniform continuity makes this tend to zero.

(ii) For finitely many spikes, choose a partition containing them and a zero of the function between every consecutive pair, along with both endpoints. It gives twice the sum of the heights, and subadditivity gives the matching upper bound. For infinitely many spikes, every partition sum for a tail is bounded by twice the corresponding sum of heights, by applying the triangle inequality to the series of increments. Hence the finite partial sums converge in variation to $\alpha$. Continuity of the variation norm and the integral map from F gives $V(\alpha)=2\sum_n\delta_n$ and $\varphi_\alpha=0$.

(iii) The upper estimate is $\|\varphi_\alpha\|\leq V$. Fix a partition and choose unit scalars $u_j$ with $u_j\Delta_j\alpha=|\Delta_j\alpha|$. The ideal integrand is constant $u_j$ on each partition interval. Replace its jumps at interior partition points by straight-line interpolations on small disjoint intervals around those points, obtaining a continuous $f$ with $\|f\|_\infty\leq1$. For a continuous BV function the variation on intervals shrinking to a point tends to zero. Indeed the increasing function $v(t)=V(\alpha;0,t)$ has left jump $|\alpha(t)-\alpha(t-)|$ and right jump $|\alpha(t+)-\alpha(t)|$, as follows by inserting a point approaching $t$ into a partition and using additivity of variation. Both jumps vanish here. Choose the transition intervals with total variation below $\varepsilon$. By splitting the integral at their endpoints, the change from the sum $\sum_j u_j\Delta_j\alpha$ is at most $2\varepsilon$. Thus $\|\varphi_\alpha\|\geq\sum_j|\Delta_j\alpha|-2\varepsilon$. Take the supremum over partitions and let $\varepsilon\downarrow0$.

The subsequent rectangle criterion is false for complex variation defined using the complex modulus. For example let $\alpha$ be zero left of $1/2$, equal to $1$ at $1/2$, and equal to $1+i$ to its right. Its middle value lies in the indicated axis-parallel rectangle, but $V=2$ and the functional is $(1+i)f(1/2)$ of norm $\sqrt2$. Equality of the two jump lengths with the direct jump length requires the intermediate value to lie on the straight segment between the one-sided limits, by equality in the triangle inequality.
