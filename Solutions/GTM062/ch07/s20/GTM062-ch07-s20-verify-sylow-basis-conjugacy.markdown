# Sylow bases of finite soluble groups. Conjugacy.

**Label:** Sylow bases of finite soluble groups. Conjugacy.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L60)

**Status:** Solved

For a Sylow basis $P_1,\ldots,P_r$, put $M_i=\prod_{j\ne i}P_j$. Pairwise permutability makes this a Hall $p_i'$-subgroup, of index $n_i$, the full $p_i$-part of $|G|$. We have $P_i=\bigcap_{j\ne i}M_j$, since this intersection contains $P_i$ and has order $n_i$ by the coprime-index calculation. Define $\widehat M_i$ analogously for a second basis.

Hall conjugacy gives $g_i\in G$ with $M_i^{g_i}=\widehat M_i$. The map from the cosets of $\bigcap_iM_i$ to the product of the right coset sets of the $M_i$, sending the coset of $g$ to $(M_i g)_i$, is injective. Its domain and codomain both have cardinality $\prod_i n_i=|G|$, by the coprime-index calculation. Thus it is surjective.

Choose $g$ with $M_i g=M_i g_i$ for every $i$. Then $g=m_i g_i$ for some $m_i\in M_i$, so $M_i^g=M_i^{g_i}=\widehat M_i$ simultaneously. Taking the intersections that recover the Sylow subgroups gives $P_i^g=\widehat P_i$ for every $i$. Thus a single conjugating element works for the entire basis.
