# 8.

**Label:** 8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex01-exercises.tex#L59)

Write $M(k,t)=\begin{pmatrix}2^k&t\\0&1\end{pmatrix}$. The product law is $M(k,t)M(l,u)=M(k+l,t+2^ku)$ and the inverse is $M(-k,-2^{-k}t)$. Consequently all elements of $G$ have this form with $k\in\mathbf Z$ and $t\in\mathbf Z[1/2]$. The exponent map to $\mathbf Z$ is a homomorphism with kernel $H$, proving that $H$ is a subgroup.

For $j\ge0$, $a^{-j}ba^j=M(0,2^{-j})$, so the powers of these conjugates give all dyadic translations. Thus $H\cong(\mathbf Z[1/2],+)$. Any finite list of dyadic rationals lies in $2^{-N}\mathbf Z$ for some $N$, and the subgroup they generate misses $2^{-N-1}$. Hence $H$ is not finitely generated although $G$ has two generators.
