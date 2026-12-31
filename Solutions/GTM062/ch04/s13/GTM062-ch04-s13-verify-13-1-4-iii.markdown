# 13.1.4. Example. Embedding theorems. (iii)

**Label:** 13.1.4. Example. Embedding theorems. (iii)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s13-ss01-the-regular-representation.tex#L49)

**Status:** Solved

The claim that the two regular permutations necessarily have the same number of cycles in the very next group needs qualification for infinite order. For example, translations by $1$ and $2$ on $\mathbf Z$ have respectively one and two infinite cycles.

Here is a construction avoiding that difficulty. Starting with $G_0=G$, choose an infinite set $I_n$ of cardinality at least $|G_n|$. Embed $G_n$ in $G_{n+1}=\operatorname{Sym}(G_n\times I_n)$ by $(x,i)g=(xg,i)$. This is faithful by evaluation at $(1,i)$.

For $g$ of order $r$, every orbit of its permutation has length $r$, with infinite order giving a doubly infinite orbit. There is at least one orbit in each copy of $G_n$, and at most $|G_n\times I_n|=|I_n|$ orbits altogether. Thus there are exactly $|I_n|$ cycles. Two elements of equal order therefore have matching cycles. Pair the cycles and match successive points starting from chosen base points to obtain a conjugating permutation.

Identifying each group with its image, let $G^*=\bigcup_nG_n$. Every pair of its elements occurs in some common stage, and embeddings preserve orders. The required conjugator exists at the next stage of this construction.
