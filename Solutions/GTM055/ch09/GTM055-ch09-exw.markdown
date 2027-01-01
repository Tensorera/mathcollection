# Chapter 9 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L356-L359)

**Status:** Solved

Put $D=\bigcap_n E_n$. Every member $A$ of the generated ring is a union of cells of some single partition $\mathcal P_m$, since only finitely many generating sets occur in its expression and the partitions refine one another. Thus $A$ either contains $E_m$ or misses it. In the first case $A\triangle F$ contains $D\setminus F$, and in the second it contains $F$. Its measure is at least $\min(\delta-\mu(F),\mu(F))$.

The largest cell measures decrease under refinement. If their limit were positive, choose $c>0$ below that limit. There are cells of measure at least $c$ at every level. Since the levels are finite, one first-level cell has such descendants at arbitrarily late levels. Recursively choose a child with the same property, possible by finite branching. The resulting nested cells all have measure at least $c$. Continuity from above gives an intersection of measure $\delta\ge c$. In an atom-free space it has a measurable subset of measure strictly between zero and $\delta$. The first assertion then produces a positive distance from its class to the entire ring, contradicting density. Hence the maximum tends to zero.
