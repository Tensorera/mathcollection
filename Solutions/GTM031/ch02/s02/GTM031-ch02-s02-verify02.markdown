# Chapter II, §2, verification of the scalar multiplication rules over Φ

**Label:** Chapter II, §2, verification of the scalar multiplication rules over Φ

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-compositions-of-linear-transformations.tex#L81)

**Status:** Solved

Let $\Phi=Z(\Delta)$ and define $x(cA)=c(xA)$ for $c\in\Phi$. This gives an additive map, and for $a\in\Delta$ we have $(ax)(cA)=ca(xA)=ac(xA)=a(x(cA))$. Thus $cA$ belongs to the transformation space.

Evaluating at an arbitrary $x$ and using the target space axioms gives

```math
\begin{aligned}
 x(c(A+B))&=c(xA+xB)=x(cA+cB),\\
 x((c+d)A)&=(c+d)(xA)=x(cA+dA),\\
 x((cd)A)&=c(d(xA))=x(c(dA)),\\
 x(1A)&=xA.
\end{aligned}
```

These pointwise equalities establish all four scalar axioms. For composable $A,B$, linearity of $B$ also gives $(c(xA))B=c((xA)B)$, which proves $c(AB)=(cA)B=A(cB)$.
