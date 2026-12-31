# 3.1.1. Examples. (IV). (2)

**Label:** 3.1.1. Examples. (IV). (2)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss01-the-center.tex#L34) · [Definition of the filtration](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s02-ss01-subgroups.tex#L95)

**Status:** Solved

Write $U_m=\mathbf{UT}_n^m(K)$ and $A=I+X\in U_m$, so $X_{ij}$ can be nonzero only for $j-i\ge m$. For every such pair $i,j$, centrality requires $Xe_{ij}=e_{ij}X$. The left side has only column $j$ possibly nonzero, equal to column $i$ of $X$. The right side has only row $i$ possibly nonzero, equal to row $j$ of $X$. Their common position $(i,j)$ has values $X_{ii}=X_{jj}=0$. Thus both matrices must vanish.

Consequently columns $1,\ldots,n-m$ and rows $m+1,\ldots,n$ of $X$ vanish. Its support is confined to the upper right $m\times m$ corner, still subject to $j-i\ge m$. Conversely, with this support $XY=YX=0$ for every $I+Y\in U_m$, since a nonzero row index of $Y$ is at most $n-m$ and a nonzero column index of $Y$ is at least $m+1$. Therefore $A$ is central.

For $m=1$ and $n\ge2$ this leaves only position $(1,n)$, so $C(U_1)=U_{n-1}=\{I+\alpha e_{1n}:\alpha\in K\}$. If $m\ge n$, the defining support is empty and $U_m$ is trivial. Formula (2) presupposes $n\ge2$, since at $n=1$ the filtration term with superscript zero is undefined.
