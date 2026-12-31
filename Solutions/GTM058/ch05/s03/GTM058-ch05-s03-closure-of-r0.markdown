# Chapter V, §3, embedded verification of closure and convergence of R₀

**Label:** Chapter V, §3, embedded verification of closure and convergence of R₀

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch05-s03-a-linear-map-on-the-vector-space-of-power-series.tex#L50)

**Status:** Solved

Suppose $G,H$ satisfy the defining estimates with constants $M_G,M_H>0$. Put $M=\min(M_G,M_H)$. Each term $g_uh_v$ of the coefficient indexed by $w=u+v$ has valuation at least $M(|u|+|v|)=M|w|$. The finite sum has at least this valuation. Thus $GH\in R_0$.

In $G_q=G(X_1^q,\ldots,X_n^q)$ the coefficient at $qu$ is $g_u$, with valuation at least $(M_G/q)|qu|$, and all other coefficients vanish. Hence $G_q\in R_0$. Finally choose $0<c<M_G$. If all $|x_i|_p\le p^c$, then $|g_wx^w|_p\le p^{-(M_G-c)|w|}$. Since there are only finitely many indices in each degree, this proves uniform convergence on a closed polydisc of radius strictly greater than one.
