# 16.3.8(1)

**Label:** 16.3.8(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L227)

Suppose $Uf=\mu*f$ with $m=\sup_N\|D_N*\mu\|_1<\infty$. Young's inequality gives $\|Uf\|_{L_b^\infty}=\sup_N\|(D_N*\mu)*f\|_\infty\leq m\|f\|_\infty$. Convolution is linear, commutes with translations and satisfies $U(t*f)=t*Uf$ by associativity. Hence it defines the required m-operator.

Conversely, by 16.3.1(4) write $Uf=A*f$ for a distribution $A$. Put $K_N=D_N*A$. Boundedness gives $\|K_N*f\|_\infty\leq\|U\|\|f\|_\infty$. Evaluating at zero and using the norm of the functional represented by $K_N(-y)\,dm(y)$ gives $\|K_N\|_1\leq\|U\|$. A weak-star cluster point $\mu$ of $K_N\,dm$ is a finite measure. At each fixed frequency the coefficients eventually equal $\widehat A(n)$, so $\mu=A$ by uniqueness. This proves the representation and (16.3.15). The two estimates also give $m=\|U\|$.
