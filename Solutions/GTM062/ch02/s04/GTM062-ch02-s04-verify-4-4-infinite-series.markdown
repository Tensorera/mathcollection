# 4.4. Infinite ascending subnormal series

**Label:** 4.4. Infinite ascending subnormal series

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s04-ss04-subnormal-series.tex#L136) · [Finite refinement construction](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s04-ss04-subnormal-series.tex#L101)

**Status:** Solved

Let $1=G_0\le G_1\le\cdots$ be a subnormal series with union $G$. For $H\le G$, the union of $H\cap G_i$ is $H$, and for normal $H$ the union of the images $G_iH/H$ is $G/H$. The consecutive-term conjugation and kernel arguments of Theorem 4.4.2 apply separately at every finite index, proving the same factor statements. Whole-group normality passes to intersections and images when the original series is normal.

For two such exhaustive series $A_i,B_j$, set $C_{ij}=(A_{i+1}\cap B_j)A_i$ and $D_{ji}=(B_{j+1}\cap A_i)B_j$ for nonnegative integers $i,j$. For fixed $i$ the $C_{ij}$ form a subnormal chain beginning at $A_i$ with union $A_{i+1}$, since every element of $A_{i+1}$ belongs to some $B_j$. The analogous statement holds for $D_{ji}$. These chains are subnormal by intersecting the other series and taking its image modulo the lower endpoint, then pulling back. If both original series are normal, all inserted groups are normal in $G$.

For each pair $i,j$ let $X=A_{i+1}\cap B_{j+1}$. The natural map $X\to C_{i,j+1}/C_{ij}$ is onto and its kernel is $(A_{i+1}\cap B_j)(A_i\cap B_{j+1})$. Indeed an element of $X$ written as $ya$ with $y\in A_{i+1}\cap B_j$ and $a\in A_i$ has $a=y^{-1}x\in B_{j+1}$. The converse inclusion is immediate. Interchanging the two series gives the same kernel for $X\to D_{j,i+1}/D_{ji}$, since the two kernel factors are normal in $X$ and their product is independent of order. Thus the successor factors match under $(i,j)\leftrightarrow(j,i)$.

**Indexing qualification.** Concatenating the countably long inserted chains may require an ordinal-indexed refinement of type $\omega^2$, with the subgroup at each limit equal to the union of preceding terms. There is no additional factor at a limit. This proves the refinement assertion with continuous well-ordered refinements. If 'without change' on line 136 insists that the refinements themselves have only natural-number indices, the construction does not generally give that restriction.
