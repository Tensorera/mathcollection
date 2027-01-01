# Cocycles and Coboundaries — the induced cochain differential

**Label:** Cocycles and Coboundaries — the induced cochain differential

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch11-s07-cocycles-and-coboundaries.tex#L20)

Let $f$ be the normalized cochain corresponding to a right $G$-module map $u:P_n\to M$ on the standard resolution. To obtain $df$ evaluate $u$ on the boundary of $[g_1|\cdots|g_{n+1}]$. The first face deletes $g_1$, the internal faces combine adjacent entries, and the last face multiplies the shorter symbol on the right by $g_{n+1}$. Right linearity moves that last coefficient to the value in $M$. Thus

$$df(g_1,\ldots,g_{n+1})=f(g_2,\ldots,g_{n+1})+\sum_{i=1}^n(-1)^if(g_1,\ldots,g_ig_{i+1},\ldots,g_{n+1})+(-1)^{n+1}f(g_1,\ldots,g_n)g_{n+1}.$$

Terms with a unit entry vanish under normalization. The boundary identity gives $d^2=0$ by precomposition.
