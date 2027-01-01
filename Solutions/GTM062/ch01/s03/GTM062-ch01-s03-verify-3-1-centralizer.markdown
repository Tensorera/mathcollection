# 3.1. The centralizer of a subset

**Label:** 3.1. The centralizer of a subset

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss01-the-center.tex#L10)

**Status:** Solved

Write $C=C_H(M)$ and $N=N_H(M)$. Elements fixing every member of $M$ under conjugation also preserve $M$ as a set, so $C\subseteq N$. The identity fixes each member, and compositions and inverses of pointwise-fixing permutations again fix every point. Hence $C$ is a subgroup.

If $x\in N$ and $c\in C$, then for every $m\in M$ we have $m^{x^{-1}}\in M$. Consequently $m^{x^{-1}cx}=((m^{x^{-1}})^c)^x=m$. Thus $C^x\subseteq C$, and applying this to $x^{-1}$ gives equality. This proves $C\trianglelefteq N$, also for empty $M$. For a singleton, setwise preservation already fixes its unique member, so $C=N$.
