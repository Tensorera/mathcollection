# Chapter 1 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L112-L134)

**Status:** Solved

**(i)** The definition omits the usual requirement that blocks be nonempty. Literally, for $X\ne\varnothing$, $\{X\}$ and $\{X,\varnothing\}$ refine each other but differ. Also for $X=\varnothing$, $P=\varnothing$ and $P'=\{\varnothing\}$ satisfy the blockwise condition vacuously but $P'$ does not refine $P$. Discard empty blocks to obtain the intended statements.

Under that convention, if $P'$ refines $P$, every $x\in E\in P$ lies in a unique $P'$-block, necessarily contained in $E$ by disjointness. These blocks partition $E$. Conversely, take a point in each nonempty $P'$-block. The partition of its $P$-block must cover that point by the same $P'$-block, proving containment. Refinement is reflexive and transitive by inclusion. Mutual refinement gives equality of the two blocks through every point, proving antisymmetry. The nonempty intersections of blocks from two partitions form a common refinement. The singleton-block partition always exists, including the empty family for the empty set.

**(ii)** Group points according to their membership vectors in $\{0,1\}^n$. The nonempty fibers are exactly the nonempty printed intersections. They partition each $E_i$, and any partition doing so has constant membership vectors on its blocks, hence refines the fiber partition. On a fiber $F$, $\chi_{E_i}$ is identically one if $F\subseteq E_i$ and zero otherwise. Thus $s|_F$ has constant value $\sum_{i:F\subseteq E_i}\alpha_i$. An empty intersection has no uniquely determined function value, another reason to omit it.
