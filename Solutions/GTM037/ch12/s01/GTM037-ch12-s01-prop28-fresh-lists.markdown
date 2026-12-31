# Proposition 12.28 — Independence of auxiliary lists (4)–(5)

**Label:** Proposition 12.28 (4)–(5)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L478)

**Status:** Solved

For (4), suppose the temporary lists $k_0,\ldots,k_{m-1}$ and $l_0,\ldots,l_{m-1}$ are mutually disjoint and avoid every original and target coordinate. Replace $k_0$ by $l_0$, then $k_1$ by $l_1$, and continue. At step $u$ the current list consists of the first $u$ entries from the second list and the remaining entries from the first. The new coordinate $l_u$ is distinct from all of them, so (3) applies. Induction on $u$ preserves the element through all replacements.

For (5), when the two lists overlap, choose a third list of $m$ distinct coordinates outside their union and outside the finitely many original and target coordinates. Such a list exists in $\omega$. Apply (4) from the first list to the third and then from the third to the second. Transitivity gives the desired equality. In the displayed formula for (4) the final superscript of the first substitution block should be $k(m-1)$, correcting the stray $k(u-1)$.
