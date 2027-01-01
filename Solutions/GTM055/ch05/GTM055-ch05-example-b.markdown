# Chapter 5 · Example B.

**Label:** Example B.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L383-L401)

**Status:** Solved

The exponential series converges absolutely at every complex argument by the ratio test. Thus the product of the series for $e^\alpha$ and $e^\beta$ may be grouped by total degree. Indeed the double series of absolute values has finite sum $e^{|\alpha|}e^{|\beta|}$. The binomial theorem then gives

```math
e^\alpha e^\beta=\sum_{n=0}^{\infty}\sum_{k=0}^n\frac{\alpha^k\beta^{n-k}}{k!(n-k)!}=\sum_{n=0}^{\infty}\frac{1}{n!}\sum_{k=0}^n\binom nk\alpha^k\beta^{n-k}=\sum_{n=0}^{\infty}\frac{(\alpha+\beta)^n}{n!}=e^{\alpha+\beta}.
```

This derivation uses only absolute convergence and the defining series, so it applies to arbitrary complex $\alpha,\beta$.
