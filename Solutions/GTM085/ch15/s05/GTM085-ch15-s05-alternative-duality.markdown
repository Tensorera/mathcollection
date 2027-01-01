# 15.5.4, Remark (1)

**Label:** 15.5.4, Remark (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L142-L161)

Assume (f). The operator $R:L^{p'}\to\ell^2(E)$ given by coefficient restriction has closed graph. Indeed convergence in either norm implies convergence at every relevant coefficient or coordinate. Thus $\|Rf\|_2\leq C\|f\|_{p'}$. For every $g\in\mathbf T_E$,

```math
\left|\int f(x)g(-x)\,dm(x)\right|=\left|\sum_{n\in E}\widehat f(n)\widehat g(n)\right|\leq\sum_{n\in E}|\widehat f(n)\widehat g(n)|\leq C\|f\|_{p'}\|g\|_2.
```

Taking the supremum over $\|f\|_{p'}\leq1$ gives $\|g\|_p\leq C\|g\|_2$ by $L^p$ duality and invariance under reflection. For $p>2$ this is type $(2,p)$ and proves (a). Conversely (e) implies (f) even without $p>2$ because continuous interpolants have square-summable coefficients.

**Source defects.** The absolute value of the coefficient sum can be strictly smaller than the sum of the absolute values, so the corresponding displayed equality must be an inequality. The norm obtained by duality at line 158 is $\|g\|_p$, rather than $\|g\|_{p'}$.
