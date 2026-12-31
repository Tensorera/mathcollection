# Tree obtained from a Schreier system

**Label:** Tree obtained from a Schreier system

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch07-s08-generators-for-a-subgroup-of-free-group.tex#L34)

**Status:** Solved

Lift every reduced word of the Schreier system $G$ from $v_1$ and take the union of the resulting paths, including the root. Prefix closure ensures that all encountered vertices correspond to members of $G$, and the coset condition ensures that distinct members give distinct vertices. Each nonempty word is joined to its unique immediate prefix by its final edge, traversed in the appropriate direction.

This union is connected. Every edge joins consecutive word lengths, and each positive-length vertex has only one edge toward a shorter word. A circuit would have a vertex of greatest length with two such edges, which is impossible. Thus the union is a tree. In any tree realizing the specified words, the unique root paths must be these same lifts, and every tree edge belongs to a root path. This proves uniqueness. If all cosets are represented, the tree spans the covering, hence is maximal.
