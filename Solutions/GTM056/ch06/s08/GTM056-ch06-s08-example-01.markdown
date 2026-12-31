# Example 8.1

**Label:** Example 8.1

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s08-generators-for-a-subgroup-of-free-group.tex#L88) · [Displayed basis claim](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s08-generators-for-a-subgroup-of-free-group.tex#L86)

**Status:** Solved

In the lattice cover let $s_1$ move right and $s_2$ move up. The horizontal axis together with all vertical lines is a spanning tree. Its unique root paths have words $s_1^m s_2^n$. The omitted edges are precisely the horizontal edges from $(m,n)$ to $(m+1,n)$ for $n\ne0$. Their graph basis loops project to $s_1^m s_2^n s_1 s_2^{-n}s_1^{-m-1}$, exactly the nonidentity Schreier generators.

**Source correction.** The condition $(m,n)\ne(0,0)$ on line 86 admits all $(m,0)$ with $m\ne0$, whose words are the identity. The correct condition is $m\in\mathbb Z$ and $n\ne0$.

Alternatively take the vertical axis and all horizontal lines. The Schreier system becomes $\{s_2^n s_1^m:m,n\in\mathbb Z\}$. The omitted vertical edges yield $s_2^n s_1^m s_2 s_1^{-m}s_2^{-n-1}$ for $m\ne0$. More generally take all vertical lines and exactly one horizontal edge between columns $m$ and $m+1$, at any chosen height $h_m$. The columns are trees linked in a line by single edges, so this is again a spanning tree. To read its transversal, start at the origin, move vertically to the height of each successive crossing toward the target column, cross by $s_1$ or $s_1^{-1}$, and finally move vertically to the target height. These unique paths give a prefix-closed representative for every lattice point.
