# Theorem 3.4 — Sobolev estimate (3.5)

**Label:** Theorem 3.4 — Sobolev estimate (3.5)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L120) · [Weighted convolution](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L155)

Write $w(\xi)=(1+|\xi|^2)^{1/2}$. From the triangle inequality one obtains $w(\xi)\le\sqrt2 w(\xi-\eta)w(\eta)$. For all real $s$ this implies $w(\xi)^s\le2^{|s|/2}w(\xi-\eta)^{|s|}w(\eta)^s$, using the interchanged inequality when $s<0$.

Using (3.6) and (3.7) therefore gives $w(\xi)^s|\widehat{L(p)u}(\xi)|\le C_N\int w(\xi-\eta)^{-2N+|s|}w(\eta)^{m+s}|\hat u(\eta)|d\eta$. Choose $2N>|s|+n$. The first factor is an integrable convolution kernel by polar coordinates. Young's $L^1*L^2\to L^2$ inequality gives $\|L(p)u\|_s\le C\|u\|_{s+m}$.

The absolute value on $s$ in the kernel exponent supplies the negative-order case, which does not follow by directly raising (1.2) to a negative power. Since $N$ is arbitrary this entails no loss. Density gives the continuous extensions. Replacing $s+m$ by the input order proves the order-$m$ assertion.
