# Chapter 6 · P.

**Label:** P.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L104)

**Status:** Solved

Let $U$ be open. For each $x\in U$ choose $r>0$ with $B(x,r)\subseteq U$. By hypothesis some $C\in\mathcal C$ contains $x$ and has diameter less than $r$. Every $y\in C$ satisfies $d(x,y)\le\operatorname{diam}C<r$, so $C\subseteq U$. It follows that

```math
U=\bigcup\{C\in\mathcal C:C\subseteq U\}.
```

The collection on the right is countable, so $U\in\mathbf S(\mathcal C)$. This includes the empty set by the empty union. The sigma-ring therefore contains every open set and hence the Borel sigma-ring they generate. No assumption that the sets $C$ themselves are Borel is needed.
