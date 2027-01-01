# 16.3.1 Remark (2)

**Label:** 16.3.1 Remark (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L73)

Suppose $F,G$ are Banach spaces and $C^\infty$ is dense in $F$. If $A*f\in G$ for every $f\in F$, convolution by $A$ has closed graph. Indeed, $f_j\to f$ in $F$ and $A*f_j\to g$ in $G$ imply $\widehat g(n)=\widehat A(n)\widehat f(n)$ for every $n$. Thus $g=A*f$. The closed graph theorem gives the stated norm bound, in particular on smooth inputs.

Conversely, assume the bound on $C^\infty$. Choose smooth $f_j\to f$ in $F$. The bound makes $A*f_j$ Cauchy in $G$, with a limit $g\in G$. Taking Fourier coefficients gives $\widehat g=\widehat A\widehat f$, so $A*f=g\in G$. Passing to the limit proves the same bound on all of $F$. The optimal constant is the operator norm by density.
