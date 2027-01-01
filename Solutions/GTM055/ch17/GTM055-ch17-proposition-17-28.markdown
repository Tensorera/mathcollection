# Chapter 17 · Proposition 17.28.

**Label:** Proposition 17.28.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1241-L1251)

**Status:** Solved

Put $K=\sigma(x)$. By spectral mapping, $\sigma(g(x))=g(K)\subset\widetilde U$. Choose an oriented envelope $\gamma_1$ of $g(K)$ in $\widetilde U$. Let $V$ be the open subset of $\widetilde U$ off its trace where $w_{\gamma_1}=1$. Choose an envelope $\gamma_2$ of $K$ in $U\cap g^{-1}(V)$. For $z$ on the first trace the function $h_z(w)=1/(z-g(w))$ is analytic on this latter neighborhood. The unital calculus gives $h_z(x)=(z1-g(x))^{-1}$, hence

$$R_{g(x)}(z)=\frac1{2\pi i}\int_{\gamma_2}\frac{R_x(w)}{z-g(w)}\,dw.$$

Substitute in the integral defining $f(g(x))$. The two compact sets consisting of the first trace and the image under $g$ of the second trace are disjoint, so the denominator is bounded away from zero. The integrand is continuous on the product of the traces. Uniform approximation by tagged sums and the finite-length bounds allow interchange of the integrals. The scalar inner integral is

$$\frac1{2\pi i}\int_{\gamma_1}\frac{f(z)}{z-g(w)}\,dz=f(g(w))$$

by the winding number choice. The remaining integral is $(2\pi i)^{-1}\int_{\gamma_2}f(g(w))R_x(w)\,dw=(f\circ g)(x)$, as claimed.
