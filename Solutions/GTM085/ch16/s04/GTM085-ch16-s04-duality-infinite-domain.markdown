# 16.4.1(2)

**Label:** 16.4.1(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L65)

Let $p=\infty$ and $q>1$. For $g\in L^{q'}$, the functional $f\mapsto\int(A*f)(x)g(-x)\,dm(x)$ restricted to $C$ has norm at most $\|A\|_{\infty,q}\|g\|_{q'}$. Riesz representation, with reflection of the measure, gives $\nu_g\in M$ such that this functional equals $(f*\nu_g)(0)$. Testing on characters gives $\nu_g=A*g$ and $\|A*g\|_M\leq\|A\|_{\infty,q}\|g\|_{q'}$.

Since $q'<\infty$, choose polynomials $g_j\to g$ in $L^{q'}$. Then $A*g_j$ are polynomial densities and converge to $A*g$ in variation by the measure estimate. The subspace of absolutely continuous measures is closed in variation, so $A*g\in L^1$ and $\|A*g\|_1\leq\|A\|_{\infty,q}\|g\|_{q'}$. This proves the required inclusion.

There is a source error in the final norm inequality at line 65. Its right side should be $\|A\|_{p,q}$, as follows from the original hypothesis and the argument above.
