# 13.8.3 (verification of (13.8.25))

**Label:** 13.8.3 (verification of (13.8.25))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L396-L417)

For $r>0$ the set $\{(x,t):|f(x)|>t^r\}$ is product measurable because both $|f(x)|$ and $t^r$ are measurable functions on the product. Multiplication by the nonnegative measurable $|f(x)|$ preserves measurability. Tonelli therefore gives

```math
\int_1^\infty\frac1t\int_{\{|f|>t^r\}}|f|\,d\mu\,dt
=\int_X|f(x)|\int_1^\infty 1_{\{t<|f(x)|^{1/r}\}}\frac{dt}{t}\,d\mu(x).
```

The inner integral vanishes when $|f(x)|\leq1$ and otherwise equals $r^{-1}\log|f(x)|$. Hence the entire expression equals $r^{-1}\int|f|\log^+|f|\,d\mu$, with the integrand defined as zero at $f=0$. This proves (13.8.25) with zero additive constant and coefficient $1/r$, including the extended-value interpretation.
