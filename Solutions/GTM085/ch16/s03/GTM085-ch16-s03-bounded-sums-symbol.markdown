# 16.3.8(2)

**Label:** 16.3.8(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L236)

For each $N$ set $K_N=\sum_{|n|\leq N}\phi(n)e_n$. The partial sums in question are the continuous functions $K_N*f$. If they are uniformly bounded in $N$ for each $f\in C$, the uniform boundedness principle on $C$ gives $\sup_N\|K_N*\|_{C\to C}<\infty$. The norm of convolution by $K_N$ is $\|K_N\|_1$, by Young's inequality and evaluation at zero followed by the Riesz representation theorem.

The measures $K_N\,dm$ therefore have a weak-star convergent subsequence with limit $\mu$. Character testing gives $\widehat\mu(n)=\phi(n)$ since each coefficient stabilizes. Thus $K_N=D_N*\mu$ and (16.3.15) holds. Conversely, this condition gives $\|K_N*f\|_\infty\leq m\|f\|_\infty$ for all $N$, which is precisely the desired boundedness.
