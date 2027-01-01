# Chapter 3 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L12-L20) · [Example J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L404-L415)

**Status:** Solved

**(i)** Both $A$ and $A^*$ lie in $\overline A$. If $x\in\overline A\setminus A$, then $A\setminus\{x\}=A$, so $x\in A^*$. Thus $\overline A=A\cup A^*$.

Suppose singletons are closed. If $x\notin A^*$, some open neighborhood $U$ of $x$ meets $A$ only possibly at $x$. For every $y\in U\setminus\{x\}$ the open neighborhood $U\setminus\{x\}$ misses $A$. Hence $U\cap A^*=\varnothing$, proving closedness. More generally, if a neighborhood of $x$ meets $A$ in finitely many points, removing those other than $x$ gives a neighborhood disjoint from $A\setminus\{x\}$. This proves the stated infinite-intersection criterion.

**(ii)** The Cantor set $C$ is an intersection of finite unions of closed intervals and is closed. At stage $n$ each $x\in C$ belongs to a retained interval of length $3^{-n}$. Both endpoints survive every subsequent deletion, and at least one differs from $x$. This supplies other points of $C$ arbitrarily close to $x$, proving perfection.

**(iii)** Let $\mathcal B$ be a countable base and let $O$ be the union of all $U\in\mathcal B$ for which $U\cap F$ is countable. Then $A=O\cap F$ is countable, and $B=X\setminus O$ is exactly the set of condensation points of $F$. Since $F$ is closed, $X\setminus F\subseteq O$, so $B\subseteq F$ and $F=A\sqcup B$. Each neighborhood of a point of $B$ meets $F$ uncountably and loses only countably many points on removal of $A$. It therefore meets $B$ uncountably. Thus $B$ is closed and dense in itself, with the stronger asserted condensation property. Euclidean space is Hausdorff and has the countable base of balls with rational centers and positive rational radii.
