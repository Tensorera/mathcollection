# Theorem 1.17 (i) — averaged estimate

**Label:** Theorem 1.17 (i) — averaged estimate

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s07-mixing.tex#L76-L88)

Choose algebra sets $A_0,B_0$ with $m(A\triangle A_0),m(B\triangle B_0)<\varepsilon$. For every $i$, preservation and the symmetric-difference bound for intersections give $|m(T^{-i}A\cap B)-m(T^{-i}A_0\cap B_0)|<2\varepsilon$. Also $|m(A)m(B)-m(A_0)m(B_0)|<2\varepsilon$ by adding and subtracting $m(A_0)m(B)$ and using probabilities at most one.

Write $D_i(C,D)=m(T^{-i}C\cap D)-m(C)m(D)$. The preceding inequalities give $|D_i(A,B)-D_i(A_0,B_0)|<4\varepsilon$. Average the difference first and then use the triangle inequality to obtain

```math
\left|\frac1n\sum_{i=0}^{n-1}D_i(A,B)\right|\le4\varepsilon+\left|\frac1n\sum_{i=0}^{n-1}D_i(A_0,B_0)\right|.
```

The last term tends to zero by the algebra case. Letting $\varepsilon$ decrease to zero proves the assertion. Keeping the absolute value outside the second sum is essential because the hypothesis allows cancellation. The isolated $T^{-n}$ on line 76 must have the same index $i$ as the other preimage in that comparison.
