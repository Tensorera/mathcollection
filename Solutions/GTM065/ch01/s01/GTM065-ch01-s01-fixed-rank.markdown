# Example 1.7 (Matrices of fixed rank) — homeomorphism

**Label:** Example 1.7 (Matrices of fixed rank) — homeomorphism

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch01-s01-manifolds.tex#L173)

The chart is the restriction of a linear coordinate selection after permuting rows and columns. Its image is the open set of triples $(A,B,C)$ with $\det A\ne0$. Indeed block elimination gives rank $m+\operatorname{rank}(D-CA^{-1}B)$, so the missing block is uniquely $CA^{-1}B$. Reinsert this block and undo the permutations. This inverse is continuous and smooth since inversion is rational on invertible matrices. A transition is this reconstruction followed by another coordinate selection on the open locus of the second nonzero minor. Thus the dimension is $m^2+m(n-m)+(k-m)m=m(n+k-m)$. Rank zero gives the singleton zero matrix. The displayed Euclidean target at line 163 is an ambient coordinate space, with bijectivity understood onto the indicated open image.
