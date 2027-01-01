# Theorem 19.5 — verification

**Label:** Theorem 19.5 — verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s19-a-wild-arc-with-a-simply-connected-complement.tex#L204)

**Status:** Solved

There is a source error. The intersection of nested compact 3-cells is compact, whereas $\mathbb R^3-A$ is unbounded. The intended intersection is $A$.

In the construction take one of the small polyhedral balls $C_j$ about the accumulation point $P$, cutting the two branches at their prescribed transverse end points. Outside this ball the remaining parts of $A$ are two disjoint finite polygonal arcs, each attached to the ball by one endpoint. Given any open neighborhood $O$ of $A$, take $j$ large enough that $C_j\subset O$. Attach narrow disjoint polyhedral tubes around these two outside arcs, meeting $C_j$ in disjoint end disks and capped beyond their free endpoints. They can be chosen inside $O$ by compactness of the finite polygonal parts, and with all of $A$ in the interior of the resulting union. Attaching a product ball along one boundary disk to a ball gives a ball, so the union is a polyhedral 3-cell.

Apply this construction successively with $O$ equal to the intersection of the preceding cell's interior and the $1/n$-neighborhood of $A$. It gives cells $B_{n+1}\subset\operatorname{Int}B_n$ with $\bigcap_n B_n=A$. Problem 17.6 now gives $\mathbb R^3-A\cong\mathbb R^3-\{0\}$.
