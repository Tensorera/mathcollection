# Chapter I, §1 — Verifications for additive mappings

**Label:** Chapter I, §1, verifications for additive mappings

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch01-some-vector-spaces-associated-with-mappings-of-fields.tex#L1)

**Status:** Solved

Use the book's convention $x(AB)=(xA)B$. For additive $A,B:E\to P$,

```math
(x+y)(A+B)=xA+yA+xB+yB=x(A+B)+y(A+B).
```

The zero map and $x\mapsto-(xA)$ are additive. Pointwise addition inherits associativity and commutativity from $P$, and evaluation gives $A+0=A$ and $A+(-A)=0$. Thus the maps form an abelian group.

For composable additive maps, $(x+y)(AB)=(xA+yA)B=x(AB)+y(AB)$, proving closure under composition with the indicated domains. Evaluation of $(A_1+A_2)(B_1+B_2)$ at $x$ yields $(xA_1+xA_2)B_1+(xA_1+xA_2)B_2=\sum_{i,j}x(A_iB_j)$ by additivity. This gives both distributive laws by setting one summand equal to zero. Finally $x((AB)C)=((xA)B)C=x(A(BC))$ for every $x$, proving associativity.
