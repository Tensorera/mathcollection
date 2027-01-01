# Construction of the Free Product — group axioms

**Label:** Construction of the Free Product — group axioms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch06-s03-construction-of-the-free-product.tex#L26-L32)

Concatenation and word inversion respect equivalence, so the displayed operations are well-defined. Concatenation is associative as an operation on finite sequences, hence $([g][h])[k]=[(gh)k]=[g(hk)]=[g]([h][k])$. The empty word is a two-sided identity for concatenation, so its class $[1]$ is a two-sided identity.

For $g=g_1\cdots g_r$, the word $gg^{-1}$ contains the adjacent letters $g_rg_r^{-1}$, which contract to a factor identity and can then be deleted. Repeating this $r$ times gives the empty word. The same cancellation applies to $g^{-1}g$. Thus $[g^{-1}]$ is the two-sided inverse of $[g]$. Finally for $a,b\in G_\lambda$, contraction gives $[a][b]=[ab]$, and the identity of $G_\lambda$ represents the empty-word class. Hence each indicated structural map is a homomorphism.
