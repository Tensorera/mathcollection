# 13.6

**Label:** 13.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L44)

## Solution

Let $G=\operatorname{Gal}(\overline{\mathbb Q}/K)$ and $H$ be the stabilizer of $\alpha$. The latter is a proper open subgroup because $\alpha$ is algebraic and lies outside $K$. Every proper closed subgroup $J<G$ has fixed field strictly larger than $K$, which by maximality contains $\alpha$. Hence $J\subseteq H$.

Choose $\sigma\in G\setminus H$. Its closed generated subgroup cannot be proper, so $G$ is procyclic. Moreover it has only one maximal proper closed subgroup, namely $H$. A procyclic group having nontrivial quotients of two distinct prime orders would have two different maximal open subgroups, their kernels. Thus every finite quotient has order a power of a single prime $p$. The structure of procyclic pro-$p$ groups gives $G\simeq\mathbb Z/p^a\mathbb Z$ for some $a\ge1$ or $G\simeq\mathbb Z_p$.

In the finite case $\overline{\mathbb Q}$ is a finite extension of $K$ and is its algebraic closure. The Artin–Schreier theorem on fields with finite algebraic closure degree says that such a field is algebraically closed or real closed. The first possibility is excluded by $\alpha\notin K$. Hence the degree is two and $G\simeq\mathbb Z/2\mathbb Z$, giving precisely the stated alternatives.
