# Theorem 6.16

**Label:** Theorem 6.16

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s04-relation-of-invariant-measures-to-non-wandering-sets-periodic-points-and.tex#L34-L56)

Let $\nu_N=N^{-1}\sum_{i=0}^{N-1}\delta_{T^ix}$. Since $\widetilde T\delta_y=\delta_{Ty}$, cancellation gives $\widetilde T\nu_N-\nu_N=N^{-1}(\delta_{T^Nx}-\delta_x)$. Thus $\nu_N$ is invariant exactly when the two point masses agree. They agree precisely when $T^Nx=x$, since singletons are Borel. If the least period is $p$ dividing $N$, the displayed average is the uniform probability on its $p$-point orbit.

Now let $\mu$ be purely atomic. Its positive point masses form an at most countable set, because only finitely many can exceed any fixed positive threshold. On a compact metric Borel space every positive measure atom is concentrated at a point, as follows by successively refining finite Borel partitions of mesh tending to zero and choosing the unique piece carrying the atom's full mass. The resulting nested intersections have full atom mass and at most one point.

Every point of positive mass is recurrent by the full-measure recurrence result, or directly by applying Poincaré recurrence to its singleton. Thus every such point is periodic. For a cycle $x_0,\ldots,x_{p-1}$, invariance gives $\mu(\{x_{i+1}\})=\mu(T^{-1}\{x_{i+1}\})\ge\mu(\{x_i\})$ cyclically. The inequalities force equality throughout. Distinct cycles are disjoint, so grouping the atoms by cycle gives $\mu=\sum_O\mu(O)\nu_O$, where $\nu_O$ is the uniform orbit probability, the positive coefficients sum to one, and the sum is finite or countable. Conversely any such convex combination is invariant by countable additivity.
