# Chapter 13 · Example D ([1; Ch. III, Lemme 1]).

**Label:** Example D ([1; Ch. III, Lemme 1]).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L476)

**Status:** Solved

Uniqueness gives $S(ax+bx')=aSx+bSx'$, because applying $T_2$ to the right side gives $T_1(ax+bx')$. The graph of $S$ is the kernel of the continuous map $(x,y)\mapsto T_1x-T_2y$ into the Hausdorff space $F$. It is therefore closed, and the closed graph theorem makes $S$ continuous. Equivalently, for $z_n\to0$ and $(Sz_n)$ Cauchy, completeness gives a limit $y$ with $T_2y=\lim T_1z_n=0$, and uniqueness over zero forces $y=0$.

If $T_2$ is injective, range inclusion guarantees existence and uniqueness of the required preimage for each $T_1x$, so the argument supplies a continuous factorization. Any factorization $T_1=T_2S$ immediately implies the range inclusion.
