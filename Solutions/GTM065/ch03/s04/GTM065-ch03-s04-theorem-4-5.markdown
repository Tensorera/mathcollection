# Theorem 4.5

**Label:** Theorem 4.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s04-complex-line-bundles.tex#L179) · [Metric computation](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s04-complex-line-bundles.tex#L229)

Let $e_\beta=e_\alpha g_{\alpha\beta}$ and let $h_\alpha$ be the squared norm of $e_\alpha$. Then $h_\beta=|g_{\alpha\beta}|^2h_\alpha$. On a good trivializing cover choose logarithms $\sigma_{\alpha\beta}=(2\pi i)^{-1}\log g_{\alpha\beta}$. The integer cocycle $n=\delta\sigma$ represents the connecting image.

To apply (4.6) after complexifying real forms, use $\tau=\sigma$ and $\mu_\alpha=(2\pi i)^{-1}\partial\log h_\alpha$. Indeed $\mu_\beta-\mu_\alpha=(2\pi i)^{-1}\partial\log|g_{\alpha\beta}|^2=d\sigma_{\alpha\beta}$, because the transition function is holomorphic. The associated two-form is $-d\mu_\alpha=(i/2\pi)\bar\partial\partial\log h_\alpha$.

The canonical line connection has matrix $\partial\log h_\alpha$, so the last expression is exactly the first Chern form. It is real since conjugation reverses the order of the two complex derivatives on the real function $\log h_\alpha$. The comparison commutes with complexification, and real cohomology injects into complex cohomology. Thus the equality already holds in real cohomology, giving $j\delta([g])=c_1(E)$.
