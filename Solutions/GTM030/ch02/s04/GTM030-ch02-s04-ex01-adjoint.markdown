# Chapter II §4 — Exercise 1. Adjoint

**Label:** 1.

[Source, lines 5–9](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-ex06-exercises.tex#L5-L9) · [Adjoint definition, line 55](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-ex05-exercises.tex#L55)

**Status:** Solved

For the given matrix $A$, compute each cofactor as $C_{ij}=(-1)^{i+j}\det A_{\widehat i,\widehat j}$, deleting row $i$ and column $j$. For instance $C_{12}=-(3\cdot2-0\cdot5)=-6$ and $C_{31}=2\cdot0-4\cdot2=-8$. The cofactor matrix is

```math
C=\begin{pmatrix}
4&-6&-13\\
-8&-22&9\\
-8&12&-8
\end{pmatrix}.
```

The source defines the adjoint as the transpose of this cofactor matrix. Hence

```math
\operatorname{adj}(A)=\begin{pmatrix}
4&-8&-8\\
-6&-22&12\\
-13&9&-8
\end{pmatrix}.
```
