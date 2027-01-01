# Chapter 3 · Proposition 3.1.

**Label:** Proposition 3.1.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L210-L213)

**Status:** Solved

If $\mathcal B$ is a base, $X$ is a union of its members, and every intersection of two basic open sets is open, hence a union of members of $\mathcal B$.

Conversely let $\mathcal T$ consist of all unions of members of $\mathcal B$, including the empty union. It contains $X$ by the covering assumption and is closed under arbitrary unions. For $U=\bigcup_i B_i$ and $V=\bigcup_j C_j$ their intersection is $\bigcup_{i,j}(B_i\cap C_j)$. Each intersection is a union of basic sets by hypothesis, so $U\cap V\in\mathcal T$. Thus $\mathcal T$ is a topology with the stated base.

For a covering family $\mathcal S$, the nonempty finite intersections of its members, meaning intersections indexed by at least one member, cover $X$ and are closed under pairwise intersections. Hence they form a base, proving the subbase assertion. Under this convention any subbase must cover because its finite intersections cover. If the empty intersection $X$ is also allowed as a basic set, the covering condition becomes unnecessary. This distinction depends on the definition of subbase.
