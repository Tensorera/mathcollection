# IV§3 Lemma 3.10, direct distributivity verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s03-filters-and-ideals.tex#L406-L434)

**Label:** IV§3 Lemma 3.10, direct distributivity verification

**Status:** Solved

For ideals $J,K$, the join consists of the elements below some $j\vee k$ with $j\in J,k\in K$. This is a lower set containing both ideals, closed under joins by joining corresponding witnesses, and contained in every ideal containing both. The meet is intersection.

If $x\in I\cap(J\vee K)$, choose $j,k$ with $x\le j\vee k$. Distributivity gives $x=(x\wedge j)\vee(x\wedge k)$, where the two terms belong respectively to $I\cap J$ and $I\cap K$. Thus $I\cap(J\vee K)\subseteq(I\cap J)\vee(I\cap K)$. The reverse inclusion follows because the left side is an ideal containing both intersections. This proves the distributive law in the ideal lattice.

Complementation sends an ideal $I$ to the filter $I'=\{a':a\in I\}$, since it reverses order and exchanges joins and meets. This assignment preserves inclusion between the families, and is its own inverse when applied to filters. It therefore gives a lattice isomorphism. In particular filter meets are intersections and their joins consist of elements above $f\wedge g$ for witnesses in the respective filters. Distributivity transfers through this isomorphism. The correspondence $\theta\mapsto0/\theta$ with ideals is an order isomorphism by the criterion $a\mathrel{\theta}b$ iff $a+b\in0/\theta$. Composing with complementation gives the corresponding filter isomorphism $\theta\mapsto1/\theta$.
