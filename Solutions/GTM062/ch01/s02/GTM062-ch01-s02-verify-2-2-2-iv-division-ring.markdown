# 2.2.2. Examples. (IV). Division-ring factorization

**Label:** 2.2.2. Examples. (IV). Division-ring factorization

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss02-generating-sets.tex#L120)

**Status:** Solved

Let $K$ be a division ring and $A\in\mathbf{GL}_n(K)$. For $n=1$ take $d(\beta)=A$. Otherwise the first row is nonzero. If $a_{12}=0$, add a column with nonzero first entry to column two. This is a right multiplication by a transvection. Now add column two multiplied on the right by $a_{12}^{-1}(1-a_{11})$ to column one. The new top left entry is one.

For each $i>1$, subtract $a_{i1}$ times row one, with coefficient on the left, from row $i$. Then for each $j>1$ subtract column one multiplied on the right by $a_{1j}$ from column $j$. The result is $\operatorname{diag}(1,B)$ with $B$ invertible, as follows by taking the lower right block of both inverse identities. Each nonzero operation is multiplication by a transvection on the appropriate side.

Repeat on $B$ until the result is $d(\beta)$ with $\beta\ne0$. Thus $LAR=d(\beta)$ for products $L,R$ of transvections. Since $t_{ij}(u)^{-1}=t_{ij}(-u)$ for $i\ne j$, the identity $A=L^{-1}d(\beta)R^{-1}$ is the desired factorization. The specified side of every coefficient avoids any use of commutativity.
