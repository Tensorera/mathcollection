# 4.

**Label:** 4.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex07-exercises.tex#L33)

Set $C_0(G)=1$. The definition of the upper central series gives $x\in C_{j+1}(G)$ exactly when $[x,g]\in C_j(G)$ for every $g\in G$. In particular, for any subgroup $A$, the inclusion $A\le C_{j+1}(G)$ is equivalent to $(A,G)\le C_j(G)$.

Suppose $C_n(G)=G$. Starting with $\gamma_1(G)=G=C_n(G)$, induction gives $\gamma_{i+1}(G)\le C_{n-i}(G)$ for $0\le i\le n$, by taking commutators with $G$ at each step. Thus $\gamma_{n+1}(G)=1$.

Conversely, suppose $\gamma_m(G)=1=C_0(G)$. If $\gamma_{m-j}(G)\le C_j(G)$ and $m-j>1$, then $(\gamma_{m-j-1}(G),G)=\gamma_{m-j}(G)\le C_j(G)$, so $\gamma_{m-j-1}(G)\le C_{j+1}(G)$. Induction yields $G=\gamma_1(G)\le C_{m-1}(G)$. Hence $G$ is nilpotent, with the trivial group included.
