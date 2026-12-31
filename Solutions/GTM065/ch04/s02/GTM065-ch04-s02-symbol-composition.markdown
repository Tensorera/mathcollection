# Equation (2.4) — symbol of a composition

**Label:** Equation (2.4) — symbol of a composition

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s02-differential-operators.tex#L111)

Choose compatible local frames for the domain, intermediate bundle and target. Write $L_1=\sum_{|\alpha|\le k}A_\alpha D^\alpha$ and $L_2=\sum_{|\beta|\le m}B_\beta D^\beta$. The product rule gives $L_2L_1u=\sum_{\alpha,\beta}\sum_{\gamma\le\beta}\binom{\beta}{\gamma}B_\beta(D^\gamma A_\alpha)D^{\beta-\gamma+\alpha}u$. The factors $(-i)$ in the derivative convention split multiplicatively, so this formula has the displayed coefficients.

A term reaches order $k+m$ only if $|\alpha|=k$, $|\beta|=m$ and $\gamma=0$. Thus its symbol is $\sum B_\beta A_\alpha\xi^{\beta+\alpha}=(\sum_{|\beta|=m}B_\beta\xi^\beta)(\sum_{|\alpha|=k}A_\alpha\xi^\alpha)$. These products are composition of fibre maps in the specified order. Intrinsicness of the individual symbols makes the local equality global. If the product vanishes, the composition has lower order and the degree-$k+m$ equality still holds.
