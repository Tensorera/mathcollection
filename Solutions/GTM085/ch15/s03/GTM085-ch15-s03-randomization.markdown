# 15.3.1 (randomization and convolution identities)

**Label:** 15.3.1 (randomization and convolution identities)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L29-L61)

Write $a_n=\widehat f(n)$ and $g(x,\omega)=\sum a_n\rho_n(\omega)e^{inx}$. For each $\omega$ the functional $\sum c_ne^{-inx}\mapsto\sum c_n\rho_n(\omega)$ on $E$-spectral reflected polynomials has norm at most $B$ by the Sidon inequality. Hahn–Banach and Riesz representation give $\mu_\omega$ with $\|\mu_\omega\|\leq B$ and Fourier coefficients $\rho_n(\omega)$ on $E$. Since the signs square to one, comparison of Fourier coefficients gives both $g_\omega=\mu_\omega*f$ and $f=\mu_\omega*g_\omega$.

For normalized circle measure $dm$, raise the latter convolution estimate to the power $p$ and integrate in $\omega$. Fubini and the Rademacher bound give

```math
\|f\|_p^p\leq B^p\int_T\mathbb E|g(x,\omega)|^p\,dm(x)\leq B^pp^{p/2}\left(\sum|a_n|^2\right)^{p/2}.
```

Parseval proves (15.3.9). Conversely $\|g_\omega\|_1\leq B\|f\|_1$. For each $x$, the Rademacher lower bound gives $\|f\|_2=(\sum|a_ne^{inx}|^2)^{1/2}\leq\sqrt2\mathbb E|g(x,\omega)|$. Integration yields $\|f\|_2\leq\sqrt2B\|f\|_1$. Only the explicitly measurable polynomial $g$ is integrated over sign choices, so a measurable selection of interpolating measures is unnecessary.
