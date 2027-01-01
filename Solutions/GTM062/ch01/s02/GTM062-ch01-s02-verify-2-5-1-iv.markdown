# 2.5.1. Examples. (IV).

**Label:** 2.5.1. Examples. (IV).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss05-classes-of-conjugate-elements.tex#L30) · [Definition of the filtration](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss01-subgroups.tex#L95)

**Status:** Solved

In the upper triangular matrix ring let $J_m$ consist of matrices with $X_{ij}=0$ whenever $j-i<m$. If $B$ is upper triangular, a nonzero term in $(BX)_{ij}$ requires $i\le k$ and $j-k\ge m$, hence $j-i\ge m$. For $(XB)_{ij}$ the conditions are $k-i\ge m$ and $k\le j$, with the same consequence. Thus $J_m$ is a two-sided ideal.

For $m\ge1$, $J_m$ consists of nilpotent matrices, and $I+J_m$ is a subgroup by multiplication and the finite geometric inverse formula. For $B\in\mathbf T_n(K)$, both $B$ and $B^{-1}$ are upper triangular, so $B^{-1}(I+X)B=I+B^{-1}XB\in I+J_m$. Applying the same argument to $B^{-1}$ yields equality of conjugates. This proves normality for every $m$.

**Qualification.** If the strict symbol on line 30 requires properness, it is not universal. Over $\mathbf F_2$ every invertible triangular matrix has unit diagonal, giving $\mathbf{UT}_n^1=\mathbf T_n$. Likewise $\mathbf{SL}_n=\mathbf{GL}_n$ over that field. For a field with a nonidentity unit, a diagonal matrix with that unit as one entry witnesses properness in both assertions.
