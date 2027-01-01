# 13.3

**Label:** 13.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L19)

## Solution

**(a)** The first layer of the rational cyclotomic $\mathbb Z_2$-extension $\mathbb B_\infty$ is $\mathbb Q(\zeta_8)^+=\mathbb Q(\sqrt2)$. Every nontrivial finite subfield of the tower contains this unique quadratic layer. If $\sqrt2\notin K$, then $K\cap\mathbb B_\infty=\mathbb Q$. Thus $K\mathbb B_\infty/K$ has first layer $K(\sqrt2)$.

**(b)** Put $K=\mathbb Q(\sqrt{-6})$ and $L=K(\sqrt2)=\mathbb Q(\sqrt2,\sqrt{-3})$. Its three quadratic subfields have fundamental discriminants $8,-3,-24$. By the conductor-discriminant formula the absolute discriminant of $L$ is $8\cdot3\cdot24=24^2$. The discriminant tower formula gives $N_{K/\mathbb Q}(\mathfrak d_{L/K})=24^2/24^2=1$, so there is no finite ramification. The base is imaginary and has no real places. Thus $L/K$ is unramified.

**(c)** The ideal $P=(2,\sqrt{-6})$ has norm two, and $P^2=(2)$ since two ramifies. In $\mathbb Z[\sqrt{-6}]$ a generator would require $a^2+6b^2=2$, which has no integral solution. In $L$, $(P\mathcal O_L)^2=(2)=(\sqrt2)^2$. Unique factorization of fractional ideals gives $P\mathcal O_L=(\sqrt2)$. Conjugation fixes $P$, and its class has order two, so $c[P]=[P]=[P]^{-1}$. This is a nonzero minus class that becomes principal in the first layer.
