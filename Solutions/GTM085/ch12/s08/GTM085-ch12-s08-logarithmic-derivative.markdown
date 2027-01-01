# 12.8.1 (verification of (12.8.6))

**Label:** 12.8.1 (verification of (12.8.6))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s08-hilbert-s-distribution-and-conjugate-series.tex#L74-L88)

Put $L(x)=\log|\sin(x/2)|$. This is integrable since $L(x)=\log|x|+O(1)$ near zero. Away from zero, $L'(x)=\tfrac12\cot(x/2)$. On the two intervals $[-\pi,-\varepsilon]$ and $[\varepsilon,\pi]$, ordinary integration by parts yields

```math
\frac1{2\pi}\int_{\varepsilon\leq|x|\leq\pi}u(x)\cot(x/2)\,dx
=\frac{L(\varepsilon)}{\pi}[u(-\varepsilon)-u(\varepsilon)]-\frac1\pi\int_{\varepsilon\leq|x|\leq\pi}L(x)u'(x)\,dx.
```

The outer endpoints contribute zero because $L(\pm\pi)=0$. The inner boundary term tends to zero because the bracket is bounded by $2\varepsilon\|u'\|_\infty$ and $\varepsilon|\log\varepsilon|\to0$. The remaining integral converges by integrability of $L$ and boundedness of $u'$. Its limit is $-2\int Lu'\,dm=2DL(u)$, which is the claimed identity for the principal-value distribution $H$.
