# 12.5.4(1)

**Label:** 12.5.4(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s05-fourier-coefficients-and-fourier-series-of-distributions.tex#L84-L88)

The test-function expansion $u=\sum_k\widehat u(k)e_k$ converges in $C^\infty$. Applying $F$ to its symmetric partial sums and using $F(e_k)=\widehat F(-k)$ yields

```math
F(u)=\sum_{k\in\mathbb Z}\widehat u(k)\widehat F(-k)=\sum_{n\in\mathbb Z}\widehat F(n)\widehat u(-n).
```

The coefficients of $F$ grow at most polynomially, while those of $u$ decay faster than every inverse power, so the series is absolutely convergent. No conjugation enters because the distribution acts linearly on its test function. If two distributions have identical Fourier coefficients, their difference consequently vanishes on every $u\in C^\infty$, proving uniqueness.
