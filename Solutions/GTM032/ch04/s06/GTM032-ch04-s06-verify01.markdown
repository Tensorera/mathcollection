# Chapter IV, §6 — Jacobi identity (15)

**Label:** Chapter IV, §6, verification of the Jacobi identity (15)

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex07-exercises.tex#L202)

**Status:** Solved

For linear operators write $[A,B]=AB-BA$. Immediately $[A,A]=0$. By associativity of composition,

```math
\begin{aligned}
[[A,B],C]&=ABC-BAC-CAB+CBA,\\
[[B,C],A]&=BCA-CBA-ABC+ACB,\\
[[C,A],B]&=CAB-ACB-BCA+BAC.
\end{aligned}
```

Each of the six ordered products occurs twice with opposite signs. Adding yields zero, including in characteristic two. Taking $A=D_1,B=D_2,C=D_3$ proves the identity for the derivations in (15).
