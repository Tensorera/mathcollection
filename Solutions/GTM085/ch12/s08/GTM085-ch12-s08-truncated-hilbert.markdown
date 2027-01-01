# 12.8.2(2)

**Label:** 12.8.2(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s08-hilbert-s-distribution-and-conjugate-series.tex#L103-L114) · [Verification](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s08-hilbert-s-distribution-and-conjugate-series.tex#L149-L161)

Oddness gives $\widehat H_\varepsilon(n)=-(i/\pi)\int_\varepsilon^\pi\sin(ny)\cot(y/2)\,dy$. For positive $n$, $\sin(ny)\cot(y/2)$ is the average of the Dirichlet kernels of orders $n$ and $n-1$, so its integral on $[0,\pi]$ is $\pi$. For negative $n$ the sign reverses, and at zero it vanishes. This gives pointwise convergence to $\widehat H(n)=-i\operatorname{sgn}n$.

For a uniform bound, put $k=|n|\geq1$. On the portion below $1/k$ use $|\sin(ny)|\leq ky$ and $\cot(y/2)\leq2/y$ to obtain a bound of two. On $[b,\pi]$ with $b=\max(\varepsilon,1/k)$, integration by parts against a primitive of $\sin(ny)$ bounded by $1/k$ and monotonicity of $\cot(y/2)$ give a bound $2\cot(b/2)/k\leq4$. Thus all multipliers are bounded independently of $n,\varepsilon$.

For $f\in L^2$, Plancherel identifies the squared error with $\sum_n|\widehat H_\varepsilon(n)-\widehat H(n)|^2|\widehat f(n)|^2$, which tends to zero by dominated convergence. In particular $H*f\in L^2$. Choose $\varepsilon_j\downarrow0$ so that the squared errors are at most $2^{-j}$. Tonelli then gives a finite sum of pointwise squared errors almost everywhere, proving subsequential almost-everywhere convergence. At line 159 the pointwise multiplier limit is $\widehat H$, as distinguished from the distribution $H$ itself.
