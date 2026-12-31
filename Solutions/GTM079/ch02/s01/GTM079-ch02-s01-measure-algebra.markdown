# §2.1 — measure algebra construction

**Label:** §2.1 — measure algebra construction

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L20-L22)

Reflexivity and symmetry of equality modulo null sets are immediate from symmetric difference. Transitivity follows from $A\triangle C\subseteq(A\triangle B)\cup(B\triangle C)$. If $A_j\sim B_j$ for every $j$, the symmetric difference of the two unions is contained in $\bigcup_j(A_j\triangle B_j)$ and hence null. Complements preserve symmetric difference, so countable intersections are well-defined by De Morgan's laws. All Boolean identities pass to equivalence classes.

The inequality $|m(A)-m(B)|\le m(A\triangle B)$ proves that $\widetilde m([A])=m(A)$ is well-defined. If the classes $[A_j]$ are pairwise disjoint, each $A_j\cap A_i$ with $i\ne j$ is null. Put $C_j=A_j\setminus\bigcup_{i<j}A_i$. These representatives are genuinely disjoint, have the same classes, and have the same union. Countable additivity of $m$ gives countable additivity of $\widetilde m$. Moreover $\widetilde m([A])=0$ exactly for the zero class.
