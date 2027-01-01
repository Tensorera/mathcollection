# Chapter 18 · Proposition 18.16 (Runge's Theorem).

**Label:** Proposition 18.16 (Runge's Theorem).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L827-L841)

**Status:** Solved

Define $K_n=\{z:|z|\le n,\ d(z,\mathbb C\setminus U)\ge1/n\}$, interpreting distance to the empty set as infinity. These sets are compact subsets of $U$. The strict inequalities $n<n+1$ and $1/n>1/(n+1)$ give $K_n\subset K_{n+1}^\circ$. Every point of $U$ has positive distance from the closed complement, so the interiors exhaust $U$. Increasingness and compactness imply every compact subset of $U$ lies in some $K_N$.

The spherical complement of $K_n$ is the union of the connected exterior $\{\infty\}\cup\{|z|>n\}$ and the disks $D_{1/n}(a)$ for $a\in\mathbb C\setminus U$. Each member of this cover meets $\widehat{\mathbb C}\setminus U$ at infinity or its center. Every component of the complement of $K_n$ contains a member of the cover through any chosen point, hence meets $\widehat{\mathbb C}\setminus U$. The entire connected component of this latter set through the intersection point lies in the same component of the complement of $K_n$. By hypothesis it contains a point of $P$.

Proposition 18.14 therefore gives an admissible rational $r_n$ with $\|r_n-f\|_{K_n}<1/n$ whenever $K_n$ is nonempty. Take $r_n=0$ otherwise. If $K\subset U$ is compact, choose $N$ with $K\subset K_N$. For $n\ge N$ the error on $K$ is at most $1/n$, proving compact-uniform convergence.
