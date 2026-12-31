# Chapter 6 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L5)

**Status:** Solved

For each $x\in X$, membership in $\Phi^{-1}(B)$ means $\Phi(x)\in B$. Applying this equivalence to membership in a union, intersection, complement, difference or symmetric difference shows that inverse images preserve all five operations. In particular, for arbitrary families $(B_i)$,

```math
\Phi^{-1}\left(\bigcup_iB_i\right)=\bigcup_i\Phi^{-1}(B_i),\qquad \Phi^{-1}\left(\bigcap_iB_i\right)=\bigcap_i\Phi^{-1}(B_i).
```

The empty-family identities follow from $\Phi^{-1}(\varnothing)=\varnothing$ and $\Phi^{-1}(Y)=X$.

If $\mathbf S$ is a sigma-ring in $Y$, its inverse-image family contains the empty set. The difference of two members is the inverse image of their original difference, and a countable union is the inverse image of the corresponding countable union. Both belong to the family. Conversely, for a sigma-ring $\mathbf S$ in $X$, the family $\{B\subseteq Y:\Phi^{-1}(B)\in\mathbf S\}$ contains the empty set and is closed under differences and countable unions by the same identities. Hence both proposed families are sigma-rings.
