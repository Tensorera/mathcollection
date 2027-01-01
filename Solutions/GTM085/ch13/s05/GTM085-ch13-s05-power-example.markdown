# 13.5.3 (power singularity example)

**Label:** 13.5.3 (power singularity example)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s05-the-theorem-of-hausdorff-young.tex#L65-L71)

For $0<\alpha<1$ let $f(x)=|x|^{\alpha-1}$ on $0<|x|\leq1$ and zero outside this interval in a period. The value at zero is irrelevant. Evenness and substitution give, for $n\ne0$,

```math
|n|^\alpha\widehat f(n)=\frac1\pi\int_0^{|n|}t^{\alpha-1}\cos t\,dt.
```

The improper integral converges by Dirichlet's test at infinity and integrability at zero. Its value is $\Gamma(\alpha)\cos(\pi\alpha/2)$. Indeed for $s>0$ the exponentially damped integral is the real part of $\Gamma(\alpha)(s-i)^{-\alpha}$ by the gamma integral and analytic continuation to the right half-plane. The tail starting at $R$ is bounded uniformly in $s\geq0$ by $2R^{\alpha-1}$ using the decreasing amplitude and a bounded primitive of cosine. Thus one may let $s\downarrow0$ to obtain the undamped value. The resulting limit $\Gamma(\alpha)\cos(\pi\alpha/2)/\pi$ is strictly positive.

For finite $p>0$, local integrability of $|x|^{-(1-\alpha)p}$ is equivalent to $(1-\alpha)p<1$ and fails at equality. The function is unbounded for $p=\infty$. The positive coefficient asymptotic gives membership in $\ell^q$ exactly when $\alpha q>1$ for finite positive $q$, with divergence at equality. The coefficients are bounded for $q=\infty$.
