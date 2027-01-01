# 2.2.2

**Label:** 2.2.2 — adjacent transpositions

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch02-s04-a-presentation-of-the-symmetric-group.tex#L4-L10) · [Verification](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch02-s04-a-presentation-of-the-symmetric-group.tex#L40)

Let $\pi_i=(i,i+1)$. Every permutation is a product of cycles, and each cycle is a product of transpositions, obtained by successively exchanging its first letter with its other letters in the appropriate order. The identity $(i,j)=(j-1,j)(i,j-1)(j-1,j)$ follows by conjugating the middle transposition. Induction on $j-i$ therefore expresses each transposition using the $\pi_i$.

Each $\pi_i$ squares to the identity. The product $\pi_j\pi_{j+1}$ cyclically permutes the three letters $j,j+1,j+2$ and fixes the others, hence has order three. If $l<k-1$, the transpositions $\pi_k,\pi_l$ are disjoint and commute, so their product squares to the identity. These are exactly the required relations. Consequently the assignment of generators induces a surjection onto $S_n$, and the bound $|G|\le n!$ proved in the source makes this an isomorphism.
