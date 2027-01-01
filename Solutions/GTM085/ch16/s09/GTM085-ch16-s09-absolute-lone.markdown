# 16.9.2(i)

**Label:** 16.9.2(i)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s09-absolute-multipliers.tex#L6)

If $\varphi\in\ell^1$, then $\sum_n|\varphi(n)\widehat f(n)|\leq\|\varphi\|_1\|f\|_1$ for every integrable $f$. Conversely, if the coefficient product is summable for every $f\in L^1$, the linear map $Tf=\varphi\widehat f$ from $L^1$ to $\ell^1$ has closed graph. Indeed convergence in either space implies convergence of the relevant coordinates. Therefore $\|Tf\|_1\leq C\|f\|_1$ by the closed graph theorem.

Apply this to the nonnegative Fejér kernels $F_N$ of unit norm. Then $\sum_n|\varphi(n)|\widehat F_N(n)\leq C$. The factors increase pointwise to one, so monotone convergence gives $\sum_n|\varphi(n)|\leq C$. This proves necessity and shows that the multiplier norm into $A$ equals $\|\varphi\|_1$.
