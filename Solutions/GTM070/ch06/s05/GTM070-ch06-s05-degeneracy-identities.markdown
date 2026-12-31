# Lemma 5.2. Face and degeneracy identities

**Label:** Lemma 5.2. Face and degeneracy identities

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L165-L188)

The operator $E_j$ makes a cube independent of its new $j$th coordinate by deleting that coordinate from its input. Conversely a cube independent of coordinate $j$ equals $E_jA_jT$. Deleting coordinate $i$ and then coordinate $j$ of the shortened list deletes the original positions $i,j+1$ when $i\le j$. Deleting $j+1$ first and then $i$ gives the same list. This proves $E_iE_j=E_{j+1}E_i$.

Write $F_i$ for either $A_i$ or $B_i$, which insert the appropriate fixed value. In $F_iE_j$, if $i<j$ the ignored position shifts to $j-1$ in the free input and the fixed value remains at position $i$ in the original cube, giving $E_{j-1}F_i$. If $i=j$ the inserted coordinate is immediately deleted, giving the identity. If $i>j$ the ignored position remains $j$ and the fixed value goes to original position $i-1$, giving $E_jF_{i-1}$. These coordinate computations establish every listed identity for both endpoint values.
