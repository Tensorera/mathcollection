# 15.2.2 (reduction to disjoint symmetric pieces)

**Label:** 15.2.2 (reduction to disjoint symmetric pieces)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L21-L28)

Remove zero first, using the finite-addition property 15.1.7 to restore it later. Given a Rider covering $E=\bigcup D_j$ of a symmetric $E$, replace $D_j$ by $S_j=D_j\cup(-D_j)$. Each $S_j$ is still contained in $E$ and its Rider counts are unchanged. Define $E_j=S_j\setminus\bigcup_{k<j}S_k$ and discard empty pieces. These sets are symmetric and pairwise disjoint, with union $E$. Their counts do not increase because they are subsets of the $S_j$.

If the union is nonempty, each nonempty piece has Rider constant at least one since some singleton represents an element. Thus for the maximum $B$ and $b=(3tB^2)^{-1}$ we have $b\leq1/3$ and $Bb\leq1/3$. In particular $1+2\phi(n_k)\cos(n_kx)\geq1-2b\geq1/3$ for the even sign data of magnitude $b$. The empty set satisfies the Sidon inequality immediately.
