# Chapter 6 · Example B.

**Label:** Example B.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L418) · [Definitions](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L410-L412)

**Status:** Solved

Let $\mathcal D$ be the given nonempty family closed under countable intersections, and let $\mathcal S$ consist of the sets $A$ for which $A$ or $A^c$ contains a member of $\mathcal D$. The defining alternatives are exchanged by complementation, so $\mathcal S$ is closed under complements. It contains $X$ and $\varnothing$ since $\mathcal D$ is nonempty.

Given $A_n\in\mathcal S$, if some $A_n^c$ contains $D\in\mathcal D$, then $(\bigcap_j A_j)^c$ contains that same $D$. Otherwise choose $D_n\in\mathcal D$ with $D_n\subseteq A_n$ for every $n$. Then $\bigcap_n D_n\in\mathcal D$ and lies in $\bigcap_nA_n$. Either way the intersection belongs to $\mathcal S$. Complements and De Morgan's laws give countable unions, and $A\setminus B=A\cap B^c$ gives differences. Thus $\mathcal S$ is a sigma-ring containing $X$ and defines a measurable space.

For fixed $D\in\mathcal D$, the family $\mathcal I_D=\{A\in\mathcal S:A\cap D=\varnothing\}$ contains the empty set, is closed under countable unions, and contains every measurable subset of any member. Hence it is a sigma-ideal. If the intended interpretation allows the excluded member of $\mathcal D$ to vary with $A$, that family is also a sigma-ideal. For sets $A_n$ disjoint from respective $D_n$, the union is disjoint from $\bigcap_n D_n\in\mathcal D$.
