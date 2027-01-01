# 16.3.1(1) (convergence in (16.3.4))

**Label:** 16.3.1(1) (convergence in (16.3.4))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L44)

Suppose $A_i\to A$ distributionally and put $B_i=A_i-A$. The functionals $B_i$ are pointwise bounded on $C^\infty$, hence equicontinuous by uniform boundedness. They converge uniformly to zero on every compact subset of $C^\infty$. Indeed, cover the compact set by finitely many translates of an equicontinuity neighborhood and use pointwise convergence at the finitely many centers.

For fixed smooth $f$ and integer $r\geq0$, the set of test functions $y\mapsto f^{(r)}(x-y)$ as $x$ runs over the circle is compact in $C^\infty$, being the continuous image of the circle. Accordingly $\sup_x|B_i(f^{(r)}(x-\cdot))|\to0$. This is $\|(B_i*f)^{(r)}\|_\infty\to0$ for every $r$, exactly (16.3.4). The distributional limit previously identified as $Uf$ must therefore equal $A*f$.
