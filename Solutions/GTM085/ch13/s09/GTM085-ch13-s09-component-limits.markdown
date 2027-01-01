# 13.9.1(5) (existence of h_(j))

**Label:** 13.9.1(5) (existence of h_(j))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L188-L212) · [Exercise 13.15](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-ex01-exercises.tex#L195-L203) · [Truncated Hilbert convergence](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s08-hilbert-s-distribution-and-conjugate-series.tex#L149-L161)

For periodic $g\in L^2$, define $R_\varepsilon g(x)=\int_{[-3\pi,3\pi]\cap\{|t-x|>\varepsilon\}}g(t)/(t-x)\,dt$ on $[-\pi,\pi)$. Split the integral at $|t-x|=\pi$. The outer part, independent of $\varepsilon<\pi$, is bounded uniformly in $x$ by $3\|g\|_{L^1(-\pi,\pi)}/\pi$. On the central interval substitute $s=t-x$ and use the bounded removable remainder $b(s)=1/s-\tfrac12\cot(s/2)$ for $|s|\leq\pi$. This gives

```math
R_\varepsilon g(x)=-\pi(H_\varepsilon*g)(x)+\int_{\varepsilon<|s|\leq\pi}b(s)g(x+s)\,ds+\text{outer part}.
```

The first term converges in $L^2$ by 12.8.2(2). The middle term converges uniformly, since the omitted integral is bounded by $\|b\|_\infty(2\varepsilon)^{1/2}\|g\|_{L^2(-\pi,\pi)}$. Thus $R_\varepsilon g$ has an $L^2$ limit.

The three functions $\phi,\Phi,r-\Phi$ are periodic and in $L^2$, because $\phi,r$ are bounded in magnitude by $|f|$ and $\Phi$ is bounded on a finite interval. Applying the preceding result to each yields $h_{(j)}$ with the asserted norm convergence. Choose a common subsequence along which the sum of the three squared errors is at most $2^{-k}$ at the $k$th step. Tonelli shows simultaneous almost-everywhere convergence along that subsequence.
