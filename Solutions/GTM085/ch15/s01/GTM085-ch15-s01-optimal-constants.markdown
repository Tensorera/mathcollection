# 15.1.4, Remark (6)

**Label:** 15.1.4, Remark (6)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L211-L223)

**Source defect.** In (d) and (e) the outer infimum and inner supremum must be interchanged. For $E=\{0\}$ and any prescribed nonzero constant coefficient, adding arbitrary multiples of $e_1$ to a representative preserves that coefficient and makes its norm unbounded. Thus both printed expressions are infinite, although the Sidon constant is one.

For the corrected assertions write $B=B_E$. For $f\in L_E^\infty$ apply the polynomial inequality to $F_N*f$. Monotone convergence of the Fejér weights gives $\|\widehat f\|_1\leq B\|f\|_\infty$. The inclusions $\mathbf T_E\subset C_E\subset L_E^\infty$ therefore make (a), (b) and (c) equal.

For bounded $\phi$ on $E$, the functional $\sum a_ne^{-inx}\mapsto\sum a_n\phi(n)$ on finite sums has norm at most $B\|\phi\|_\infty$. Hahn–Banach and Riesz representation give an interpolating measure of that norm or less. Conversely choosing $\phi$ to cancel the phases of any finite $a$ shows that every uniform interpolation constant bounds $B$. Thus the supremum over nonzero data of the infimum over measure representatives of the norm ratio equals $B$.

For $L^1$ interpolation let $U:L^1\to c_0(E)$ be restriction and $Q=L^1/\ker U$. The induced bijection $V:Q\to c_0(E)$ has inverse norm precisely the corrected expression (e), by the quotient norm definition. The adjoint $V'$ is identified isometrically with $a\mapsto\sum a_ne^{-inx}$ into $(\ker U)^\perp$. Therefore $\|(V^{-1})'\|=\sup_{a\ne0}\|a\|_1/\|\sum a_ne^{-inx}\|_\infty=B$ by finite-sequence approximation. Equality of an operator norm and its adjoint norm proves (e).
