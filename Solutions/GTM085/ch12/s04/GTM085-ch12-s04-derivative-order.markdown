# 12.4.6

**Label:** 12.4.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s04-differentiation-of-distributions.tex#L164) · [Primitive operator](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s04-differentiation-of-distributions.tex#L64-L82)

Use $p_m(u)=\max_{0\leq j\leq m}\|D^ju\|_\infty$, equivalent to the finite-order norm. If $|F(u)|\leq Cp_m(u)$ then $|DF(u)|=|F(Du)|\leq Cp_{m+1}(u)$, so $DF\in D^{m+1}$.

Suppose $m>0$ and also $DF\in D^m$. For the periodic primitive $Ju(x)=\int_0^x(u(t)-\widehat u(0))\,dt$, differentiation and integration on one period give $p_m(Ju)\leq C_m p_{m-1}(u)$. Since $F(u)=\widehat u(0)F(1)-DF(Ju)$, this would give $|F(u)|\leq C' p_{m-1}(u)$ and hence $F\in D^{m-1}$. Contraposition proves the exact increase of order stated for $m>0$. The restriction matters because the derivative of a constant measure is zero.
