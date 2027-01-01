# 13.3.8. Theorem.

**Label:** 13.3.8. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss03-transitivity-primitivity.tex#L103)

**Status:** Solved

Let $B$ be the block containing $m$, $H=G_m$ and $K=G_B$. Both stabilizers are subgroups. If $h\in H$, then $Bh$ contains $m$, so $Bh=B$. This gives $H\le K\le G$.

In fact $B=mK$. One inclusion follows from stabilization. Conversely, if $b\in B$, transitivity supplies $g$ with $mg=b$. Then $Bg$ meets $B$ at $b$, hence $Bg=B$ and $g\in K$. The stabilizer of $m$ in $K$ is $H$, so $|B|=[K:H]$.

All blocks are translates of $B$, since their points can be reached from $m$. The map $Kx\mapsto Bx$ is a bijection onto the blocks because $Bx=By$ exactly when $xy^{-1}\in K$. Hence there are $[G:K]$ blocks, all of size $[K:H]$. Under the coset identification the block of $H$ consists precisely of the $H$-cosets in $K$, giving the asserted union formula.
