# Unitriangular matrices as automorphisms stabilizing a flag.

**Label:** Unitriangular matrices as automorphisms stabilizing a flag.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L4)

**Status:** Solved

Use row vectors with matrices acting on the right. For a basis $e_1,\ldots,e_n$ let $V_i=\langle e_{i+1},\ldots,e_n\rangle$ for $0\le i\le n$, with $V_n=0$. This gives the complete descending flag $V=V_0>V_1>\cdots>V_n=0$.

If $A$ is upper unitriangular, then $e_jA=e_j+\sum_{k>j}a_{jk}e_k$. Thus $A$ preserves each $V_i$ and induces the identity on every $V_i/V_{i+1}$, since the basis coset of $e_{i+1}$ is fixed. Preservation is equality because $A$ is invertible and these spaces have finite dimension.

Conversely, suppose a linear automorphism preserves this flag and induces the identity on each factor. Applying the condition on $V_{j-1}/V_j$ to $e_j$ yields $e_jA-e_j\in V_j$. Therefore row $j$ has zeros before position $j$ and a one in position $j$. This holds for every row, so $A$ is upper unitriangular. With column-vector conventions the corresponding flag uses the initial segments of the ordered basis.
