# Theorem 30.2 — verification

**Label:** Theorem 30.2 — verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch30-polyhedral-interpolation-theorems.tex#L26)

**Status:** Solved

Let the nonempty closed separator have components $C_1,\ldots,C_n$. Each is closed in $C$ and hence in $X$. The assertion is immediate for $n=1$. For $n>1$ write $C=C_1\cup F$, where $F=\bigcup_{i=2}^n C_i$ is closed because the union is finite. The two sets are disjoint and avoid $H,K$. Theorem 30.1 says that either $C_1$ separates $H,K$ or $F$ does. In the latter case its connected components are exactly the remaining $C_i$, which are relatively clopen in the finite union. Apply the induction hypothesis to $F$. This proves the assertion for every finite $n$.
