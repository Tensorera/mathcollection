# 12.5.4(2)

**Label:** 12.5.4(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s05-fourier-coefficients-and-fourier-series-of-distributions.tex#L90)

Let $|\phi(n)|\leq C(1+|n|)^m$. With the transform convention from the discrete group to the circle, define $\widehat\phi(u)=\sum_n\phi(n)\widehat u(-n)$. For $n\ne0$, integration by parts $m+2$ times bounds the summand by $C'\|D^{m+2}u\|_\infty |n|^{-2}$. The zero term is bounded by $|\phi(0)|\|u\|_\infty$. The series therefore defines a continuous linear functional on $C^\infty$.

Testing on $e_{-k}$ selects the term $n=k$, so $(\widehat\phi)^{\wedge}(k)=\phi(k)$ for every $k$. Each $\ell^p$ sequence for $0<p<\infty$ is bounded because $|\phi(n)|^p\leq\sum_j|\phi(j)|^p$, and boundedness is the definition for $p=\infty$. All these sequences satisfy the required polynomial bound with $m=0$.
