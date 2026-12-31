# Chapter 3 · Example G.

**Label:** Example G.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L291)

**Status:** Solved

First, if a closed set $C$ lies in an open set $U$, normality separates the disjoint closed sets $C$ and $X\setminus U$ by disjoint open sets $V,W$ respectively. Then $C\subseteq V\subseteq\overline V\subseteq X\setminus W\subseteq U$. Empty closed sets cause no difficulty.

Starting with the cover $U_1,\ldots,U_n$, suppose that $V_1,\ldots,V_{k-1},U_k,\ldots,U_n$ is an open cover with $\overline V_i\subseteq U_i$ for earlier indices. Put

```math
C_k=X\setminus\left(\bigcup_{i<k}V_i\ \cup\ \bigcup_{i>k}U_i\right).
```

This is closed and contained in $U_k$. Choose $V_k$ by the preceding separation argument, so $C_k\subseteq V_k\subseteq\overline V_k\subseteq U_k$. Replacing $U_k$ by $V_k$ preserves the covering property. After all $n$ steps the $V_i$ cover, so $F_i=\overline V_i$ give a closed cover with each $F_i\subseteq U_i$.
