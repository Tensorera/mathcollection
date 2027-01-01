# 16.9.3 (averaging and the choice of x₀ in (16.9.9))

**Label:** 16.9.3 (averaging and the choice of x₀ in (16.9.9))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s09-absolute-multipliers.tex#L86)

Use normalized Haar probability measure $m$ and the Rademacher probability measure $\lambda$. From (16.9.8), $\int|g_\omega(x)|^{1/2}\,dm(x)\leq\sqrt{k'}$ for every $\omega$. The integrand is a measurable nonnegative function of both variables because $g_\omega$ is a finite sum. Tonelli therefore gives

$$\int\left(\int|g_\omega(x)|^{1/2}\,d\lambda(\omega)\right)dm(x)\leq\sqrt{k'}.$$

At least one $x_0$ has inner integral at most $\sqrt{k'}$, since otherwise the average would be larger. The Rademacher polynomial $h(\omega)=g_\omega(x_0)$ thus satisfies (16.9.10). This choice may depend on $F$, but its bound does not.
