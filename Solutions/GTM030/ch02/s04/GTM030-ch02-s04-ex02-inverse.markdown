# Chapter II §4 — Exercise 2. Integral inverse

**Label:** 2.

[Source, lines 16–22](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-ex06-exercises.tex#L16-L22)

**Status:** Solved

For the displayed matrix $A$, expansion along the first row gives $\det A=1(-8-6)-4(0-3)+1(0+3)=-14+12+3=1$. The transpose of the matrix of signed minors is

```math
B=\operatorname{adj}(A)=\begin{pmatrix}
-14&26&-5\\
3&-5&1\\
3&-6&1
\end{pmatrix}.
```

By the adjugate identity $AB=BA=(\det A)I_3=I_3$. All entries of $B$ are integers, so $A$ is a unit in the integer matrix ring and $A^{-1}=B$.
