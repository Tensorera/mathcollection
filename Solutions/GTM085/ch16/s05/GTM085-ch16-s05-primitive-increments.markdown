# 16.5.3(1) (Fourier and convolution formulas for increments)

**Label:** 16.5.3(1) (Fourier and convolution formulas for increments)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L64)

For $n\ne0$, integration by parts for the periodic absolutely continuous primitive gives $\widehat g(n)=\phi(n)\widehat f(n)/(in)$. The corresponding series converges absolutely because Hausdorff–Young gives $\widehat f\in\ell^{p'}$, while $(1/n)_{n\ne0}\in\ell^p$ and $\phi$ is bounded. It therefore represents $g-\widehat g(0)$ uniformly by uniqueness.

The continuous function $\Phi*f$ has exactly these nonzero-frequency coefficients and mean zero. Hence $g-\widehat g(0)=\Phi*f$. Evaluating the difference at $-b,-a$ gives the series in line 66 and also

$$g(-b)-g(-a)=(\Phi*f)(-b)-(\Phi*f)(-a)=((T_b\Phi-T_a\Phi)*f)(0).$$

The last equality uses $T_bh(x)=h(x-b)$ and commutation of translations with convolution.
