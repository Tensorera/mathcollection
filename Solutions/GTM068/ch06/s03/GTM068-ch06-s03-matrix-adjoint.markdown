# Section 6.3, formal matrix adjoints

**Label:** Section 6.3, formal matrix adjoints

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s03-matrix-operators-and-integral-operators.tex#L56) · [Adjoint matrix](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s03-matrix-operators-and-integral-operators.tex#L38)

Write $f=\sum_{k\in F}f_ke_k$ with $F$ finite, and $g_j=\langle e'_j,g\rangle$. Since each column $(a_{jk})_j$ is square summable, Schwarz makes each column pairing with $g$ absolutely convergent. For $g\in D(A^+)$,

```math
\langle g,A_0f\rangle=\sum_{k\in F}f_k\sum_j\bar g_j a_{jk}=\sum_{k\in F}\overline{\left(\sum_j\bar a_{jk}g_j\right)}f_k=\langle A^+g,f\rangle.
```

This proves $A^+\subseteq A_0^*$. Conversely if $g\in D(A_0^*)$ and $h=A_0^*g$, testing on $e_k$ gives $h_k=\sum_j\bar a_{jk}g_j$. The sequence of these entries is square summable because $h\in H_1$, exactly the remaining domain requirement for $A^+$. Hence $A_0^*=A^+$, and $A_0\subseteq A$ gives $A^*\subseteq A^+$.
