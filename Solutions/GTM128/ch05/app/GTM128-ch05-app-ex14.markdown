# GTM128 · A.14

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

**Order at most $1$.** Let $\varphi\in C_0^\infty(]-R,R[)$. Since $\int_{\varepsilon\lt |x|\lt R}\frac{dx}x=0$,

```math
\Bigl\langle\mathop{\mathrm{pv}}\frac1x,\varphi\Bigr\rangle=\lim_{\varepsilon\to0}\int_\varepsilon^R\frac{\varphi(x)-\varphi(-x)}xdx,\qquad\Bigl|\frac{\varphi(x)-\varphi(-x)}x\Bigr|\le2\max|\varphi'| .
```

So the limit exists and $|\langle\mathop{\mathrm{pv}}\frac1x,\varphi\rangle|\le2R\max|\varphi'|$.

**Not of order $0$.** Let $\varphi_n\in C_0^\infty(]-2,2[)$ be odd with $0\le\varphi_n\le1$ on $x\gt 0$ and $\varphi_n=1$ on $[\frac1n,1]$. Then $\max|\varphi_n|=1$, but $\langle\mathop{\mathrm{pv}}\frac1x,\varphi_n\rangle=2\int_0^2\frac{\varphi_n}xdx\ge2\ln n\to\infty$. So there is no estimate $|\langle\mathop{\mathrm{pv}}\frac1x,\varphi\rangle|\le C\max|\varphi|$ for $\varphi$ supported in $[-2,2]$. The order is exactly $1$. $\square$
