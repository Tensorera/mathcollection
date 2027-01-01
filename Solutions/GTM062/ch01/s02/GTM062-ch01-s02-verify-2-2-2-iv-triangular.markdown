# 2.2.2. Examples. (IV). (3), (4)

**Label:** 2.2.2. Examples. (IV). (3), (4)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss02-generating-sets.tex#L108) · [Definition of the filtration](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss01-subgroups.tex#L95)

**Status:** Solved

For (4), let $J_m$ denote the matrices supported on positions $j-i\ge m$. The formula for matrix multiplication gives $J_rJ_s\subseteq J_{r+s}$. In particular $I+J_m$ is closed under multiplication, and the finite geometric series for $(I+X)^{-1}$ with $X\in J_m$ shows inverse closure since $X^n=0$. Thus every listed transvection belongs to $\mathbf{UT}_n^m(K)$ and the generated subgroup lies there.

Conversely, for $A\in I+J_m$ clear entries in increasing order of $j-i$, starting at $m$. At a current entry $a_{ij}\ne0$, left multiplication by $t_{ij}(-a_{ij})$ subtracts $a_{ij}$ times row $j$ from row $i$. Row $j$ has its first nonzero entry equal to one in column $j$. This clears the chosen entry and changes only entries farther right in that row. At the end the matrix is $I$. Reversing the operations proves (4), including the trivial case $m\ge n$.

For (3), an invertible upper triangular matrix $A$ over the field has nonzero diagonal entries by its determinant. Let $D$ be the diagonal matrix with those entries. Then $D^{-1}A\in\mathbf{UT}_n^1(K)$, so (4) expresses $A$ as $D$ times a product of the specified transvections. Conversely, all the indicated matrices and their inverses are upper triangular and invertible.
