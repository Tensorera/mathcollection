# Chapter 1, Primer on Set Theory, Exercise E.

**Label:** E.

[Source, line 38](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s07-ex02-exercises-for-the-primer-on-set-theory.tex#L38)

**Status:** Solved

Order the partial injections $f:A\to Y$, $A\subseteq X$, by extension of their graphs. The empty injection is available. For a chain, the union of the graphs is a function because comparable functions agree on overlapping domains, and it is injective because any two pairs in the union occur together in one chain member. Thus every chain has an upper bound.

By Zorn's lemma there is a maximal partial injection $f:A\to Y$. If both $X\setminus A$ and $Y\setminus f(A)$ were nonempty, adjoining a pair of elements from these two sets would strictly extend it injectively. Therefore either $A=X$, yielding an injection $X\to Y$, or $f(A)=Y$, in which case $f^{-1}:Y\to A\subseteq X$ is an injection in the opposite direction.
