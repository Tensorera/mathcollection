# 12.9.8(3)

**Label:** 12.9.8(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s09-the-theorem-of-marcel-riesz.tex#L148-L156)

Write $h=a_0+\sum_{n=1}^Na_ne_n$. Since all frequencies are nonnegative, a product of $j$ terms can have frequency zero only when each factor contributes its constant term. Hence $\int h^j\,dm=a_0^j$ for all $j\geq0$. By linearity, $\int P(h)\,dm=P(a_0)=P(\int h\,dm)$ for every complex polynomial $P$.

For the power used in the proof, let $K$ be a compact rectangle containing the range of $h$ in the open right half-plane. Its convexity puts $a_0$ there too. Choose a positive real $R$ so large that $|w|^2<2R\operatorname{Re}w$ throughout $K$, possible by compactness and the positive minimum of the real part. Thus $K\subset\{|w-R|<R\}$. The Taylor series at $R$ of the chosen analytic branch of $w^p$ converges uniformly on $K$. Applying the polynomial identity to its partial sums and passing to the limit proves $\int h^p\,dm=(\int h\,dm)^p$.
