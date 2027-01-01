# Inverse of a cycle

**Label:** Inverse of a cycle

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss06-symmetric-alternating-and-dihedral-groups.tex#L7-L9)

Let $\tau=(i_1\,i_2\,\ldots\,i_r)$, using indices cyclically modulo $r$. Then $\tau(i_j)=i_{j+1}$, so $\tau^{-1}(i_j)=i_{j-1}$. Every letter outside the list is fixed by both permutations. Reading the list backwards therefore gives $\tau^{-1}=(i_r\,i_{r-1}\,\ldots\,i_1)=(i_1\,i_r\,i_{r-1}\,\ldots\,i_2)$, since a cyclic shift of the written list leaves its successor rule unchanged.

Also $\tau^k(i_j)=i_{j+k}$, so the least positive power fixing every listed letter is $r$. For a moved letter $x$, its successive iterates list the cycle starting at $x$ through $\tau^{r-1}(x)$. A one-cycle is the identity and is its own inverse.
