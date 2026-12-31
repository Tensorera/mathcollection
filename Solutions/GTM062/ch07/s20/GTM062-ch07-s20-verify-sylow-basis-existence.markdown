# Sylow bases of finite soluble groups. Existence and extension.

**Label:** Sylow bases of finite soluble groups. Existence and extension.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L60)

**Status:** Solved

Let $G$ be finite soluble, with distinct prime divisors $p_1,\ldots,p_r$ and corresponding prime-power parts $n_i$ of $|G|$. Suppose $H\le G$ has a Sylow basis $S_i$ indexed by these primes, using $S_i=1$ for missing primes. For each $i$, the product of all $S_j$ with $j\ne i$ is a subgroup of order prime to $p_i$ by pairwise permutability. Hall's containment theorem embeds it in a Hall $p_i'$-subgroup $M_i$ of $G$. Thus $[G:M_i]=n_i$.

For any index set $J$ the intersection $M_J=\bigcap_{j\in J}M_j$ has index $\prod_{j\in J}n_j$. Indeed the index is divisible by each $n_j$ and hence by their product, while the injective map on coset sets into the product of the individual coset sets gives the opposite inequality. The empty intersection means $G$.

Put $P_i=\bigcap_{j\ne i}M_j$. Then $|P_i|=n_i$ and $S_i\le P_i$. For $i\ne j$ the intersection of the $M_k$ with $k\notin\{i,j\}$ has order $n_i n_j$ and contains both $P_i,P_j$. Their product in either order has that cardinality and is therefore this intersection. Thus the $P_i$ permute pairwise. They generate $G$ because their product has order $|G|$.

This constructs a Sylow basis extending the given one in the sense $S_i\le P_i$, and indeed $S_i=H\cap P_i$ by maximality of the Sylow orders in $H$. Taking $H=1$ proves existence without any prescribed basis.
