# 14.3.5. Theorem (Nielsen–Schreier). (i)

**Label:** 14.3.5. Theorem (Nielsen–Schreier). (i)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss03-subgroups.tex#L69)

**Status:** Solved

Suppose representatives of cosets of length less than $r$ have been selected with minimal length and closed under prefixes. For a coset of length $r$ choose a shortest reduced word $g=ua$ with $a$ a letter and $|u|=r-1$.

The coset $Hu$ has length exactly $r-1$. A shorter representative $v$ would make $va$ a representative of $Hg$ of length at most $r-1$, a contradiction. Thus the previously chosen representative $t=\bar u$ has length $r-1$. The word $ta$ lies in $Hg$ and cannot cancel at its last boundary, since cancellation would again contradict the minimal length $r$.

Select $ta$ for this coset. Every proper prefix is $t$ or a prefix of $t$ and was already selected. Making this choice for each coset of length $r$ preserves the induction hypotheses. Starting with the empty word for $H$ and continuing through the nonnegative lengths covers all cosets, giving a Schreier transversal.
