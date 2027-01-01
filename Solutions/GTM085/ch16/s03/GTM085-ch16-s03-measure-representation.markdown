# 16.3.2

**Label:** 16.3.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L83)

For $U:C\to C$, the functional $f\mapsto U\check f(0)$ is bounded and is represented by a finite measure $\mu$ by the Riesz representation theorem. Thus $Uf(0)=\int f(-y)\,d\mu(y)$. Applying this to $T_{-x}f$ and using translation commutation gives $Uf(x)=\int f(x-y)\,d\mu(y)$.

For $U:L^1\to M$, let $F_j$ be Fejér kernels. The measures $UF_j$ have norm at most $\|U\|$. Weak-star compactness and separability of $C$ yield a subsequence converging weak-star to a measure $\mu$. If $\phi$ is the symbol of $U$, then $\widehat\mu(n)=\lim_j\phi(n)\widehat F_j(n)=\phi(n)$ along that subsequence. Thus $Uf=\mu*f$ by uniqueness.

Conversely, measure convolution preserves continuity and satisfies $\|\mu*f\|_\infty\leq\|\mu\|_M\|f\|_\infty$ and $\|\mu*f\|_1\leq\|\mu\|_M\|f\|_1$. The second output is also a measure. Both commutation properties hold by associativity and translation invariance. Since the symbol is $\widehat\mu$, both multiplier classes equal $\mathcal FM$.
