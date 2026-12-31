# Chapter 6 — Borel probabilities, point masses and convexity

**Label:** Chapter 6 — Borel probabilities, point masses and convexity

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-invariant-measures-for-continuous-transformations.tex#L4-L12)

A sigma-algebra contains an open set exactly when it contains its closed complement. The sigma-algebras generated respectively by all open and all closed sets therefore coincide.

For $x\in X$, the assignment $\delta_x(B)=1_B(x)$ is nonnegative, gives mass one to $X$, and is countably additive because at most one member of a disjoint family can contain $x$. Distinct points give distinct probabilities since singletons are closed and $\delta_x(\{x\})=1$ while $\delta_y(\{x\})=0$ for $y\ne x$. Thus the point-mass map is injective. In the weak* topology introduced below it is continuous because $\int f\,d\delta_x=f(x)$ for every continuous $f$. The target is Hausdorff by separation of measures by continuous functions, so compactness makes this a topological embedding.

For $p\in[0,1]$ and probabilities $m,\mu$, the combination $pm+(1-p)\mu$ is nonnegative, countably additive by linearity of sums, and has total mass $p+(1-p)=1$. This proves convexity.
