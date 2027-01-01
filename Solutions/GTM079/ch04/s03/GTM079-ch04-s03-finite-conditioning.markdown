# Definition 4.7

**Label:** Definition 4.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L6-L32)

Let $A_i,C_j$ be the atoms of $\mathcal A,\mathcal C$ respectively. Write $p_{ij}=m(A_i\cap C_j)$ and $c_j=m(C_j)$. For $c_j>0$, the normalized distribution inside $C_j$ has entries $p_{ij}/c_j$, because the intersections with the $A_i$ partition $C_j$. Its entropy, weighted by $c_j$, is $-\sum_i p_{ij}\log(p_{ij}/c_j)$. Summation over $j$ proves the equivalence of the two formulas in Definition 4.7. Terms of zero joint mass are zero by continuity and indices with $c_j=0$ are omitted.

For the trivial conditioning algebra $\{\varnothing,X\}$ the sole positive-mass cell is $X$ and $c_1=1$. Substitution yields $H(\mathcal A\mid\{\varnothing,X\})=H(\mathcal A)$. If conditioning instead on $\mathcal A$ itself, the conditional distribution on each positive-mass atom is a point mass, so $H(\mathcal A\mid\mathcal A)=0$.

Line 16 says the entropy of $\mathcal C$ given $\mathcal C$, whereas the displayed definition and line 30 specify $\mathcal A$ given $\mathcal C$. Line 32 also changes the symbol for the trivial algebra. The computations above distinguish the two cases.
