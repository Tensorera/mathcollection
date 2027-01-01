# 15.5.5(b)

**Label:** 15.5.5(b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L176-L182)

First assume $r_s(n,D)\leq M$ for every $n$. For a $D$-spectral polynomial $P=\sum a_je_j$, the coefficient of $P^s$ at $n$ is the sum of the products $a_{j_1}\cdots a_{j_s}$ over the relevant ordered tuples. Cauchy–Schwarz bounds its square by $M$ times the sum of the squared product magnitudes. If the convention is unordered representations, replace $M$ by $s!M$. Summing over $n$ and applying Parseval gives

```math
\|P\|_{2s}^{2s}=\|P^s\|_2^2\leq M\left(\sum_j|a_j|^2\right)^s=M\|P\|_2^{2s}.
```

For a finite union replace its pieces by disjoint subsets obtained by removing the earlier pieces. This cannot increase the representation counts. Write $P=\sum_{j=1}^tP_j$ according to the resulting partition and let $M$ be the largest ordered bound. The triangle inequality and orthogonality give $\|P\|_{2s}\leq M^{1/(2s)}\sum_j\|P_j\|_2\leq M^{1/(2s)}\sqrt t\|P\|_2$. Since $2<2s$, this proves $E\in\Lambda(2s)$.
