# Theorem 6.1

**Label:** Theorem 6.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L4-L26)

Let $\mathcal R$ consist of Borel sets $A$ such that for every $\epsilon>0$ there are closed $F$ and open $U$ with $F\subset A\subset U$ and $m(U\setminus F)<\epsilon$. It contains $X$. Complementation preserves this property by replacing $F,U$ with $X\setminus U,X\setminus F$, whose difference has the original measure.

For $A_n\in\mathcal R$ choose $F_n\subset A_n\subset U_n$ with errors below $\epsilon 2^{-n-2}$ for $n\ge1$. Put $U=\bigcup_nU_n$ and $F'=\bigcup_nF_n$. By continuity from below and finiteness of $m$, some $F=\bigcup_{n=1}^k F_n$ satisfies $m(F'\setminus F)<\epsilon/2$. Then $F$ is closed, $U$ is open, and $F\subset\bigcup_nA_n\subset U$. Moreover

$m(U\setminus F)\le\sum_nm(U_n\setminus F_n)+m(F'\setminus F)<\epsilon$.

Thus $\mathcal R$ is a sigma-algebra. For nonempty closed $C$ the open sets $U_j=\{x:d(x,C)<1/j\}$ decrease to $C$. Continuity from above gives $m(U_j\setminus C)\to0$, so $C\in\mathcal R$. The empty set is immediate. Closed sets generate the Borel sigma-algebra, proving regularity without compactness.

Only the representation of closed sets as countable intersections of open sets was needed in the last step. In a space with that property replace the distance neighborhoods by successive finite intersections. The complement in line 16 is $X\setminus A$, and the class denoted inconsistently in lines 10–24 is $\mathcal R$ throughout.
