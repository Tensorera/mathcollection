# 12.3.8 (verification of (12.3.6))

**Label:** 12.3.8 (verification of (12.3.6))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s03-convergence-of-distributions.tex#L176-L187) · [Extension of measures](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s02-definition-and-examples-of-distributions-and-measures.tex#L125-L145)

A measure extends uniquely to a bounded linear functional on $C(T)$, so the supremum over its closed unit ball is finite and nonnegative. Scaling any nonzero $u$ by $\|u\|_\infty^{-1}$ gives $|\mu(u)|\leq\|\mu\|_1\|u\|_\infty$, and the bound is automatic for $u=0$. Conversely every admissible bound dominates the supremum, proving the least-constant characterization.

If the norm is zero the functional vanishes on every continuous function, hence on every smooth test function, so it is the zero measure. Absolute homogeneity follows by taking the supremum of $|c||\mu(u)|$, and $|(\mu+\nu)(u)|\leq|\mu(u)|+|\nu(u)|$ on the unit ball gives the triangle inequality.

Finally, for continuous $u$ with $\|u\|_\infty\leq1$, its Fejér means are smooth, have supremum norm at most one, and converge uniformly to $u$. Continuity of the extended functional shows that the same supremum is obtained using only smooth test functions. This also proves equivalence of the two stated forms of the bound.
