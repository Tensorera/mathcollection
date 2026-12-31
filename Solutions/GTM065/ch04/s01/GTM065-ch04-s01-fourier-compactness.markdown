# Proposition 1.4 — equation (1.3) and compact convergence

**Label:** Proposition 1.4 — equation (1.3) and compact convergence

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L152)

Choose $\varphi\in C_c^\infty$ equal to one near the common support $K$. Then $f_v=\varphi f_v$ distributionally, so the stated Fourier convention gives $\hat f_v=\hat\varphi*\hat f_v$. For every multi-index $\alpha$, differentiation in the convolution yields $\partial^\alpha\hat f_v=(\partial^\alpha\hat\varphi)*\hat f_v$. This is justified by the rapid decay of the kernel and the weighted $L^2$ bound on $\hat f_v$.

Using $w(\xi)=(1+|\xi|^2)^{1/2}$ and the real-order form of (1.2), Cauchy–Schwarz gives $w(\xi)^s|\partial^\alpha\hat f_v(\xi)|\le2^{|s|/2}\|w^{|s|}\partial^\alpha\hat\varphi\|_2\|f_v\|_s$. Translation of the integration variable removes the dependence on $\xi$ in the first norm. It is finite since $\hat\varphi$ is Schwartz.

Every derivative is therefore uniformly bounded on each closed ball. Bounds one order higher give equicontinuity there by the mean value theorem. Apply Arzelà–Ascoli to derivatives on balls of integral radii and use a diagonal subsequence over the countable family of radii and orders. Uniform convergence of derivatives on compact subsets identifies the limits as successive derivatives of the limiting function. This proves the asserted $C^\infty_{\mathrm{loc}}$ convergence.
