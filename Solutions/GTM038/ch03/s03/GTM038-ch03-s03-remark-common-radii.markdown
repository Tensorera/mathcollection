# Remark after Theorem 3.2

**Label:** Remark after Theorem 3.2

[Source](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch03-s03-convergent-power-series.tex#L66)

**Status:** Solved

Choose a common positive polyradius $R$ below any prescribed bound on which all $g_i$ have finite norm. Write $a_i=(g_i)_{s_i}$. Since $a_i(0)\ne0$, shrink $R'$ until every $\|a_i/a_i(0)-1\|_{R'}<1$. The geometric series gives simultaneous inverses, which persist on smaller radii.

Write $h_i=z_1^{s_i}-g_i/a_i=\sum_k d_{ik}z_1^k$. Then $d_{i,s_i}=0$ and $d_{ik}(0)=0$ for $k<s_i$. Put $C_i=\|\sum_{k>s_i}d_{ik}z_1^{k-s_i-1}\|_R<\infty$. Choose $0<t_1\le R_1$ with $t_1 C_i<\varepsilon/2$ for every $i$. The high-degree tail has norm at most $t_1^{s_i+1}C_i$.

Now hold $t_1$ fixed and decrease $t'$ until $\sum_{k<s_i}\|d_{ik}\|_{t'}t_1^k<\varepsilon t_1^{s_i}/2$ for every $i$. This is possible by absolute convergence and vanishing constant terms, with only finitely many conditions. Adding both bounds proves the assertion. Empty low-degree sums require no restriction.
