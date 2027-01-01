# 14.4.4. Theorem (Magnus). (i)

**Label:** 14.4.4. Theorem (Magnus). (i)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss04-the-lower-central-series-and-the-derived-series.tex#L57)

**Status:** Solved

Fix $n\ge2$ and write $D_k=\Gamma_2(n^k)$. Let $g=I+n^ka$ and $f=I+n^lb$ belong to $D_k,D_l$ respectively. Reduction modulo the corresponding modulus shows that the inverses also belong to these subgroups. Direct multiplication gives

$$gf-fg=n^{k+l}(ab-ba).$$

Consequently

$$[g,f]-I=g^{-1}f^{-1}(gf-fg)=n^{k+l}g^{-1}f^{-1}(ab-ba).$$

All these matrices have integral entries. This proves the claimed divisibility without rearranging noncommuting factors. Equivalently, in the expanded product in the source every mixed term contains both a factor $n^k$ and a factor $n^l$, while the unmixed terms cancel by the inverse equations.

Thus $[D_k,D_l]\le D_{k+l}$. Starting with $\gamma_1D_1=D_1$, induction gives $\gamma_iD_1\le D_i$. An integer divisible by every $n^i$ is zero, so $\bigcap_i D_i=1$. A countable free group embeds in $D_1$ by Exercise 14.1.11 and Theorem 14.2.1. The subgroup inclusion in Exercise 14.4.3 transfers the trivial intersection to this free group.
