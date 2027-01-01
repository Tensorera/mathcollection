# Section 12.1, Left-invariant operators verification

**Label:** Section 12.1, Left-invariant operators verification

**Source:** [Invariant Operators and Lie Algebras, line 15](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch12-s01-invariant-operators-and-lie-algebras.tex#L15)

**Status:** Solved

Let $A$ be the coordinate Hopf algebra. The condition for a linear operator $T$ to be left-invariant is $\Delta T=(1\otimes T)\Delta$. If $T,U$ satisfy this identity and $a,b\in k$, linearity gives

```math
\Delta(aT+bU)=(1\otimes(aT+bU))\Delta.
```

For composition we have $\Delta TU=(1\otimes T)\Delta U=(1\otimes T)(1\otimes U)\Delta=(1\otimes TU)\Delta$. The identity operator also satisfies the condition. Thus the left-invariant operators form a unital associative subalgebra of $\operatorname{End}_k(A)$.

In particular they commute with all left translations on points. For $g:A\to R$, the pullback associated with left multiplication by $g$ is obtained by applying $g$ to the first factor of the coproduct and extending scalars to $R$. Applying $g\otimes1$ to the defining identity gives commutation with $T_R$. Conversely taking $R=A$ and $g=\mathrm{id}_A$ recovers the defining identity from commutation with all such translations.
