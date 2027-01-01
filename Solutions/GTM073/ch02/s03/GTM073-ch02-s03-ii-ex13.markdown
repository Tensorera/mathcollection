# 13.

**Label:** 13.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex03-exercises.tex#L89)

Realize $P=\mathbf Z(p^\infty)$ as the subgroup of $\mathbf Q/\mathbf Z$ consisting of classes with a power of $p$ as denominator. Let $C_n=\langle 1/p^n+\mathbf Z\rangle$ for $n\ge0$. This is precisely the subgroup killed by $p^n$, and it is cyclic of order $p^n$. Thus $C_0\subsetneq C_1\subsetneq C_2\subsetneq\cdots$ disproves the ACC.

If a subgroup $H$ has elements of unbounded order, then for every $n$ it contains an element of order $p^m$ with $m\ge n$. That element generates $C_m$ because it belongs to $C_m$ and has its full order. Hence $C_n\subseteq H$ for every $n$, giving $H=P$. Every proper subgroup therefore has bounded element orders and lies in some finite $C_n$. In a descending chain, either all terms are $P$ or a first proper term occurs, after which the chain lies in a finite group and stabilizes. This proves the DCC.
