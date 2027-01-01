# Construction of the free product

**Label:** Construction of the free product

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss09-free-groups-free-products-and-generators-and-relations.tex#L96-L112)

Use disjoint tagged copies of the factors, and let $W$ be the set of reduced strings of nonidentity letters whose consecutive letters come from different factors, including the empty string.

For $a\in G_i$ define $L_a$ on $W$ as follows. Set $L_{e_i}=1_W$. For $a\ne e_i$, prefix $a$ when the string is empty or starts in another factor. If it starts with $b\in G_i$, replace $b$ by $ab$, deleting that position if $ab=e_i$.

For fixed $i$, every word is uniquely expressible as an optional initial $G_i$-letter $b$, followed by a word $v$ that is empty or starts outside $G_i$. Use $b=e_i$ for the omitted letter. In these coordinates $L_a$ sends $(b,v)$ to $(ab,v)$, omitting the identity as needed. Thus $L_aL_c=L_{ac}$ for $a,c\in G_i$, and $L_a$ is a permutation with inverse $L_{a^{-1}}$.

For a reduced word $w=a_1\cdots a_n$ put $L_w=L_{a_1}\cdots L_{a_n}$, with the empty string represented by the identity permutation. The evaluation $L_w(1)=w$ proves injectivity. Each contraction of adjacent letters from one factor preserves the represented permutation by $L_aL_c=L_{ac}$, as does deletion of an identity. Every sequence of contractions and deletions terminates because length decreases. Any two reduced outcomes represent the same permutation, so evaluation on the empty word makes them identical.

Define multiplication by reducing concatenation. Then $L_{uv}=L_uL_v$, proving associativity by injectivity. The empty word is the identity, and reversal with letterwise inversion gives the inverse. The map from each $G_i$ sending its identity to the empty word and its other elements to single letters is injective and preserves products by the contraction rule.

The illustration at line 112 displays $c_2=a_2b_2$ as a retained letter. If $c_2=e_2$, it must instead be deleted and the resulting neighboring $G_1$-letters contracted. The general rule above covers this case.
