# Chapter 8 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L54-L66)

**Status:** Solved

Admissibility supplies a cover for every set, and the empty cover padded by empty sets costs zero. If $A\subset\bigcup_m A_m$ and $\sum_m\mu^*(A_m)<\infty$, cover each $A_m$ at cost below $\mu^*(A_m)+2^{-m}\varepsilon$, with $m\ge1$. Combining these countably many covers gives cost at most $\sum_m\mu^*(A_m)+\varepsilon$. Let $\varepsilon\downarrow0$. An infinite right side needs no estimate. Thus $\mu^*$ is an outer measure. Covering $C$ by itself gives $\mu^*(C)\le\varphi(C)$. Covering subadditivity of $\varphi$ gives the opposite inequality by taking the infimum, and equality implies that subadditivity by restriction.

For the last assertion cover $X$ by $C_j$ of finite cost. Some $B=A\cap C_j$ has $0<\mu^*(B)<\infty$ by subadditivity. If every $C$ satisfied $\mu^*(A\cap C)\le r\varphi(C)$, each cover $D_i$ of $B$ would give $\mu^*(B)\le\sum_i\mu^*(A\cap D_i)\le r\sum_i\varphi(D_i)$. Taking the infimum contradicts $r<1$. This localization also handles infinite outer measure of $A$.
