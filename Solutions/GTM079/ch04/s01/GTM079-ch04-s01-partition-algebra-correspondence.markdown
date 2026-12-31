# Definition 4.1 — finite partitions and finite subalgebras

**Label:** Definition 4.1 — finite partitions and finite subalgebras

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s01-partitions-and-subalgebras.tex#L8-L14)

Let $\xi=\{A_1,\ldots,A_k\}$ be a finite partition, omitting empty cells. The unions of its cells include $X$ and the empty set. Complements correspond to complementary choices of cell indices, and countable unions correspond to unions of index sets. Thus these sets form a finite sigma-algebra $\mathcal A(\xi)$, with the original cells as its minimal nonempty members.

Conversely enumerate a finite sigma-algebra as $\mathcal C=\{C_1,\ldots,C_n\}$. For every choice $B_i\in\{C_i,X\setminus C_i\}$ take the nonempty intersections $\bigcap_iB_i$. Every point belongs to exactly one such intersection, determined by its membership in each $C_i$. Two different choices give disjoint intersections. Each intersection belongs to $\mathcal C$, and each $C_i$ is the union of the intersections for which $B_i=C_i$. Consequently these cells generate exactly $\mathcal C$ and are its atoms.

Applying the two constructions successively therefore recovers the original algebra or the original partition. Empty cells must be discarded for literal bijectivity. The malformed alternative $X,C_i$ on line 14 is the complement $X\setminus C_i$ used in the construction.
