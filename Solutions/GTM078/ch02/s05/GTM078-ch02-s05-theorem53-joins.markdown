# II§5 Theorem 5.3, arbitrary join verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s05-congruences-and-quotient-algebras.tex#L81-L99) · [Path formula](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s04-complete-lattices-equivalence-relations-and-algebraic-lattices.tex#L82-L86)

**Label:** II§5 Theorem 5.3, arbitrary join verification

**Status:** Solved

**Source correction.** Line 90 uses $0\le i\le n$ although the arguments are numbered $1,\ldots,n$. The displayed nonempty product also requires a separate empty-family case. If $I=\varnothing$, the equivalence join is equality and is compatible with all operations.

Let $I\ne\varnothing$ and $R=\bigvee_{i\in I}^{\operatorname{Eq}(A)}\theta_i$. For each coordinate pair $a_jRb_j$ of an $n$-ary operation, choose a finite path from $a_j$ to $b_j$ with edges in the given congruences. Concatenate the lists of edge labels from these paths. This gives one finite list usable for every coordinate, since a coordinate can stay stationary while another follows its path and all congruences are reflexive. If needed insert a common stationary step.

At each step all corresponding coordinates are related by the same $\theta_i$. Applying $f$ to the tuples before and after that step gives a $\theta_i$-related output pair by compatibility. The resulting path shows $f(\mathbf a)R f(\mathbf b)$ and proves the claimed product inclusion. For a nullary operation both outputs coincide. Thus $R$ is a congruence. Its least-upper-bound property in the larger equivalence lattice makes it the congruence join as well.
