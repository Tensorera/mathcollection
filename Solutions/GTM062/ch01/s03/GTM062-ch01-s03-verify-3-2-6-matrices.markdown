# 3.2.6. Example. (13)

**Label:** 3.2.6. Example. (13)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss02-the-commutator-subgroup.tex#L163) · [Semigroup ring](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss02-the-commutator-subgroup.tex#L151)

**Status:** Solved

Write the displayed matrix as $A(x,y)$, and distinguish the additive zero $0_K$ of the ring from the formal basis vector corresponding to the semigroup symbol $0$. The ten formal basis vectors in the source give $|K|=2^{10}$. Matrix multiplication gives

```math
A(x,y)A(u,v)=A(x+u,y+v+xu).
```

Associativity follows from matrix multiplication over the associative semigroup ring. The identity is $A(0_K,0_K)$ and $A(x,y)^{-1}=A(-x,x^2-y)$ by the product formula on both sides. Thus these matrices form a group, and the two independently recoverable entries give order $2^{20}$.

The matrices $A(0_K,z)$ are central and multiply by adding $z$. Comparing the two orders of the product gives $A(x,y)A(u,v)=A(u,v)A(x,y)A(0_K,xu-ux)$. Multiplication on the left by $(A(u,v)A(x,y))^{-1}$ proves (13) with the specified commutator convention.
