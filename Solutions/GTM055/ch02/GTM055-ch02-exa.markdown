# Chapter 2 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L5)

**Status:** Solved

Every finite collection of vectors from the union of a chain of independent sets lies in a single member of the chain. Indeed, choose a member containing each vector and take the largest of the finitely many chosen members. Consequently every finite linear relation in the union is trivial.

More generally, order by inclusion the independent subsets of $M$ containing $J$. This collection contains $J$, and the preceding argument supplies an upper bound for every nonempty chain. The empty chain is bounded by $J$. Zorn's lemma gives a maximal member $X$. If some $v\in M$ were outside $\operatorname{span}X$, adjoining $v$ would preserve independence, since a relation with nonzero coefficient of $v$ would express it in that span. Hence $M\subseteq\operatorname{span}X$, giving $\operatorname{span}X=\mathcal L$. Thus $X$ is the required Hamel basis.

Taking $M=\mathcal E$ and $J=\varnothing$ proves existence of a maximal independent set in the entire space. The same adjoining argument proves every such set spans. For the zero space its basis is empty.
