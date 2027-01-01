# 14.3.6 (logarithmic sufficient condition)

**Label:** 14.3.6 (logarithmic sufficient condition)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch14-s03-applications-to-fourier-series.tex#L195-L208)

Set $D=\sum_{n\ne0}|\widehat f(n)|^2(\log|n|)^{1+\varepsilon}<\infty$. For $N\geq2$, monotonicity of the weight gives $r_N^2\leq D/(\log N)^{1+\varepsilon}$. Consequently

```math
\sum_{N\geq2}\frac{r_N}{N\sqrt{\log N}}\leq\sqrt D\sum_{N\geq2}\frac1{N(\log N)^{1+\varepsilon/2}}<\infty.
```

Convergence follows by the integral test. The stated Salem–Zygmund criterion (14.3.7) gives almost sure uniform convergence, as claimed.
