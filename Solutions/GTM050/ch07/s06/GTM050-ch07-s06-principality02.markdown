# 7.6 — Nonprincipality of the square class for D = 985

**Label:** Embedded verification for D = 985

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch07-s06-the-divisor-class-group-examples.tex#L76)

**Status:** Solved

Let $A=(2,0)\sim(3,1)$. The divisor $A^2$ itself has norm 4. With $R=2r$, its initial numerator is $29$, since $29\equiv1\pmod4$ selects $(2,0)$ and $(29^2-985)/4=-36$ is divisible by 4. The conjugate prime above 2 does not divide this primitive element. The recurrence $a'=(R^2-985)/(4a)$ produces the following pairs $(a,R)$ before returning to the first pair.

```math
\begin{array}{rrrrrrr}
(4,29)&(-9,25)&(10,15)&(-19,23)&(6,25)&(-15,5)&(16,27)\\
(-4,29)&(9,25)&(-10,15)&(19,23)&(-6,25)&(15,5)&(-16,27)
\end{array}
```

No norm 1 occurs. The cyclic-method theorem therefore proves that $A^2$ is nonprincipal. The displayed calculation beginning with norm 6 in the source can instead use the equivalent representative $(2,0)(3,1)$.
