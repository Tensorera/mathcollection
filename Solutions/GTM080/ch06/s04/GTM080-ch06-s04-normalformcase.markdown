# 6.4.1 — uniqueness of normal form, case λ_n = λ

**Label:** 6.4.1 — uniqueness of normal form, case λ_n = λ

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch06-s06-normal-form-in-generalized-free-products.tex#L44-L72)

Identify the copies of $H$ in the notation for the calculation. Write the normal form as $Pt$, where $t$ is its final nonidentity transversal element in $G_\lambda$ and $P$ is empty of syllables or ends in a different factor. For $x,y\in G_\lambda$ write $tx=au$ and $uy=bv$, where $a,b\in H$ and $u,v$ are the chosen transversal representatives, possibly one. Then $txy=(ab)v$ is the unique such decomposition.

The action by $x$ propagates $a$ leftward through $P$ and appends $u$ if nonidentity. Acting next by $y$ propagates $b$ through the resulting prefix and appends $v$ if nonidentity. This remains true if $u=1$, since the prefix then ends in a different factor or has no syllables. Propagation of an element of $H$ never removes a nonidentity transversal syllable, because $ra\in H$ for $a\in H$ would imply $r\in H$.

At any prefix syllable $r$, if $ra=a'r'$ and $r'b=b'r''$, then $r(ab)=(a'b')r''$. Uniqueness of the coset decomposition shows that the two successive propagations agree with propagation of the product. Induction from right to left therefore gives the same prefix as applying $xy$ directly, with the same last representative $v$, deleted when $v=1$. This proves $(xy)^*=x^*y^*$ also in the omitted case.
