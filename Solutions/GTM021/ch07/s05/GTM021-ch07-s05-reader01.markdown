# 7.5 — Generation by elementary subgroups

**Label:** 7.5 (unnumbered linear algebra exercise)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch07-s05-generation-by-irreducible-subsets.tex#L4)

**Status:** Solved

Write $u_{ij}(a)=I+aE_{ij}$. Left multiplication adds $a$ times row $j$ to row $i$. Starting with an invertible matrix, eliminate entries below successive pivots by such additions. If the current pivot vanishes, some lower entry in the same column is nonzero by invertibility of the remaining block, and adding that row supplies a pivot. The previous columns stay unchanged. Once the matrix is triangular, eliminate entries above the diagonal starting with the last column. All these operations have determinant one.

For a determinant-one matrix this leaves a diagonal matrix $\operatorname{diag}(d_1,\ldots,d_n)$ with product one. In any chosen pair of coordinates the product $w(t)=u_{12}(t)u_{21}(-t^{-1})u_{12}(t)$ has block $\begin{pmatrix}0&t\\-t^{-1}&0\end{pmatrix}$, so $w(t)w(-1)=\operatorname{diag}(t,t^{-1})$ on that pair. Use the pairs $(i,n)$ with $t=d_i$ for $i<n$ to obtain the entire diagonal matrix. Reversing row operations proves generation of $\mathrm{SL}_n$.

For an upper unitriangular matrix, start directly with elimination above the diagonal from the last column toward the first. Row $j$ is then the $j$th standard row, and only additions from $j$ to $i<j$ are needed. This proves the asserted generation of $\mathrm U_n$. For $n=1$ both groups are trivial.
