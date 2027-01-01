# §35.4 Torsion-free discrete subgroups

**Label:** 35.4 (unnumbered torsion-free discrete subgroup consequence)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch35-s04-local-fields.tex#L20)

**Status:** Solved

Assume $k$ is locally compact with discrete valuation, as in the final paragraph, and let $\Gamma\subseteq\mathrm{SL}_2(k)$ be a discrete torsion-free subgroup. Use the tree whose vertices are homothety classes of rank-two $R$-lattices in $k^2$. Two classes are adjacent when they admit representatives $\pi L\subsetneq M\subsetneq L$ with $L/M$ one-dimensional over the residue field.

For clarity, the elementary divisor theorem explains the tree property. Fix a base lattice $L_0$. A class has a unique representative $L\subseteq L_0$ not contained in $\pi L_0$. In a suitable basis of $L_0$ it is $Re_1+R\pi^n e_2$ for a unique $n\ge0$. Define its level to be $n$. For $n>0$ the lattice $L+\pi^{n-1}L_0$ represents its unique neighbor of level $n-1$. Indeed the index-one-step sublattices of $L$ correspond to lines in $L/\pi L$. The line of $\pi^n e_2$ gives $R\pi e_1+R\pi^n e_2$, homothetic to that predecessor. Every other line has an $e_1$ component and yields a normalized lattice of level $n+1$. At level zero all neighbors have level one. Thus every vertex connects to the base and a cycle is impossible, since a vertex of maximal level on a cycle would have two distinct predecessors.

The action of $\mathrm{SL}_2(k)$ preserves the parity of the valuation of a lattice determinant. Homothety changes that valuation by an even integer, and adjacent vertices have opposite parity. Hence no element inverts an edge. A vertex stabilizer is conjugate in $\mathrm{GL}_2(k)$ to $\mathrm{SL}_2(R)$, since a determinant-one element preserving a homothety class must preserve its lattice: a scalar relating the lattices has valuation zero. Such stabilizers are compact by local compactness of $k$. Their intersections with $\Gamma$ are finite, because a discrete subgroup has a neighborhood of the identity containing no other subgroup element, and finitely many translates of a smaller neighborhood cover a compact set. Torsion-freeness makes the intersections trivial.

Therefore $\Gamma$ acts freely on the tree without inversions. The projection to the quotient graph is a covering with simply connected covering graph, and $\Gamma$ is its deck group. Equivalently, choose a spanning tree in the quotient, lift it, and associate one generator to each remaining unoriented edge by comparing its lifted endpoint with the chosen lift. A reduced loop in these generators lifts to a nonbacktracking path in the tree and cannot close unless empty. The generators therefore freely generate $\Gamma$. This establishes the claimed consequence under the local compactness qualification of the source.
