# Chapter 2 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L12-L14)

**Status:** Solved

**(i)** Start with the basis $Y$ of $\mathcal M$. Inductively suppose the current basis consists of $x_1,\ldots,x_k$ and $n-k$ members of $Y$. If $k<m$, the expansion of $x_{k+1}$ must have a nonzero coefficient at some remaining member $y$ of $Y$, by independence of $X$. Solve that expansion for $y$ and replace $y$ by $x_{k+1}$. The result spans, and a relation involving the replacement, expanded in the old basis, has zero coefficient at $y$ only if the replacement's coefficient vanishes. The remaining coefficients then vanish too. Thus the replacement is a basis. There must be a remaining $y$ at each step, so $m\le n$, and the final remaining members give the required $Z$.

Every independent set in a space with an $n$-element basis has at most $n$ members, since otherwise one could choose $n+1$ of them. Thus any other basis is finite and comparison in both directions gives equal sizes. A basis of an $n$-dimensional subspace of an $n$-dimensional space already spans the whole space by the case $m=n$.

**(ii)** Each $E_x$ is the finite support of the unique $Y$-coordinate expansion of $x$. The union $U=\bigcup_{x\in X}E_x$ spans every $x$ and hence the space. Omitting any $y\in Y$ would contradict independence of $Y$, so $U=Y$. Enumerating each finite support gives $|Y|\le\aleph_0|X|=|X|$ by [Problem 1T(i)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L188). Interchanging the bases gives the reverse inequality, so [Cantor–Bernstein](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L172-L178) gives equality.
