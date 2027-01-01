# 15.1.4, Remark (1)

**Label:** 15.1.4, Remark (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L180-L184)

Let $X=C_E$ with its supremum norm. This is a closed subspace of $C(T)$ because it is the intersection of the kernels of the continuous coefficient functionals indexed by $n\notin E$. It is therefore Banach. For each finite $F\subset E$ and numbers $|u_n|\leq1$ form the continuous functional $L_{F,u}(f)=\sum_{n\in F}u_n\widehat f(n)$.

For fixed $f$, the supremum of $|L_{F,u}(f)|$ over these choices is $\sum_{n\in E}|\widehat f(n)|$. Indeed one may choose the conjugate phase at every nonzero coefficient in a finite set and then exhaust $E$. By (c) this supremum is finite for each $f$. The uniform boundedness principle gives $\sup_{F,u}\|L_{F,u}\|=B<\infty$. Taking the same supremum after applying the norm inequality yields $\|\widehat f\|_1\leq B\|f\|_\infty$, proving (15.1.6).

For $X=L_E^\infty$ the coefficient maps are again continuous, now in the essential supremum norm. Their common kernels define a Banach subspace, and (b) supplies pointwise boundedness. The identical argument proves the asserted extension.
