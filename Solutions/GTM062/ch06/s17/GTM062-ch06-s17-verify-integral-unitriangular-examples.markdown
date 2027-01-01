# Integral unitriangular groups as finitely generated torsion-free nilpotent groups.

**Label:** Integral unitriangular groups as finitely generated torsion-free nilpotent groups.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L4)

**Status:** Solved

Let $U=\mathrm{UT}_n(\mathbf Z)$. The ring $J$ of strictly upper triangular integral matrices satisfies $J^n=0$, so $U=1+J$ is nilpotent by Exercise 16.1.4.

The adjacent transvections $I+E_{i,i+1}$ for $1\le i<n$ generate all $I+kE_{i,i+1}$ by taking integer powers. Induction on the distance above the diagonal, using $[I+kE_{i,j-1},I+E_{j-1,j}]=I+kE_{ij}$, gives every integral upper transvection. Successive elimination of the superdiagonals expresses every member of $U$ as a product of these. Thus $U$ is finitely generated.

For $I+N\ne I$ let $d$ be the least distance above the diagonal of a nonzero entry of $N$. In $(I+N)^m$ with $m>0$, the $d$th superdiagonal equals $m$ times the $d$th superdiagonal of $N$, because every $N^k$ with $k\ge2$ is supported at distances at least $2d$. This is nonzero over $\mathbf Z$, proving torsion-freeness.
