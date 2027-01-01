# Remark after Theorem 7.8

**Label:** Remark after Theorem 7.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L235)

A compact Hausdorff space carries its unique compatible uniformity, whose entourages contain neighborhoods of the diagonal. For a symmetric entourage $U$, put $U_n=\bigcap_{i=0}^{n-1}(T^i\times T^i)^{-1}U$. A set spans if the $U_n$-neighborhoods of its points cover $X$, and it is separated if distinct pairs do not belong to $U_n$. Compactness guarantees finite spanning sets by taking a smaller open entourage. If a symmetric entourage $V$ satisfies $V\circ V\subset U$, the injection argument of Remark (5) gives $r_n(U)\le s_n(U)\le r_n(V)$. Hence the suprema over entourages of their normalized logarithmic upper limits agree.

For every open cover $\alpha$, there is an entourage $U$ such that each $U[x]$ is contained in a member of $\alpha$. To see this, choose finitely many closed sets $F_j$ covering $X$, each inside some $A_j\in\alpha$, using compact Hausdorff regularity and a finite subcover. Remove from $X^2$ the finite union of the closed sets $F_j\times(X\setminus A_j)$ and symmetrize the resulting neighborhood of the diagonal. For $x\in F_j$, its $U$-neighborhood lies in $A_j$. Thus a spanning set for $U_n$ gives a subcover of the time join of $\alpha$ of no larger cardinality.

Conversely, for any entourage $U$ take a symmetric open $V$ with $V\circ V\subset U$. The cover by $V[x]$ has each member pairwise $U$-close. Its time join contains at most one point of any $U_n$-separated set per member. The two comparisons, after normalized logarithms, upper limits and suprema, establish the open-cover equality on compact Hausdorff spaces.
