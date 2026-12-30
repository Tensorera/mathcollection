# GTM176 · Problem 10-4

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

**(a)** $x\mapsto Rx$ is a diffeomorphism $\mathbb S^n\to\mathbb S^n(R)$ which pulls the metric back to $R^2\mathring g$, whose density is $R^ndV_{\mathring g}$. So $\mathop{\mathrm{Vol}}(\mathbb S^n(R))=R^n\mathop{\mathrm{Vol}}(\mathbb S^n)$.

**(b)** $\mathbb S^{n+1}\setminus\lbrace -p\rbrace$ is an open geodesic ball of radius $\pi$ around $p$, and a point has measure zero. The sectional curvature is $1$ (for $n=0$ the formula is trivially true), $s_1(r)=\sin r$. Corollary 10.17 for $f\equiv1$ in dimension $n+1$ gives $\mathop{\mathrm{Vol}}(\mathbb S^{n+1})=\int_{\mathbb S^n}\int_0^\pi(\sin r)^ndr\thinspace dV_{\mathring g}=\sigma_n\mathop{\mathrm{Vol}}(\mathbb S^n)$.

**(c)** For $n\ge1$, $\frac d{dr}\big((\sin r)^n\cos r\big)=n(\sin r)^{n-1}(1-\sin^2r)-(\sin r)^{n+1}=n(\sin r)^{n-1}-(n+1)(\sin r)^{n+1}$. Integrating over $[0,\pi]$: $0=n\sigma_{n-1}-(n+1)\sigma_{n+1}$. So $(n+1)\sigma_{n+1}\sigma_n=n\sigma_n\sigma_{n-1}$: the number $n\sigma_n\sigma_{n-1}$ does not depend on $n\ge1$. For $n=1$ it is $\sigma_1\sigma_0=2\cdot\pi$. So $\sigma_n\sigma_{n-1}=\frac{2\pi}n$.

**(d)** Let $V_n=\mathop{\mathrm{Vol}}(\mathbb S^n)$. $V_{n+1}=\sigma_n\sigma_{n-1}V_{n-1}=\frac{2\pi}nV_{n-1}$ for $n\ge1$. $V_0=2=\alpha_0$, $V_1=\sigma_0V_0=2\pi=\alpha_1$. If $V_{2k}=\alpha_{2k}$, then

```math
V_{2k+2}=\frac{2\pi}{2k+1}\cdot\frac{2^{2k+1}\pi^kk!}{(2k)!}=\frac{2^{2k+2}\pi^{k+1}k!}{(2k+1)!}=\frac{2^{2k+3}\pi^{k+1}(k+1)!}{(2k+2)!}=\alpha_{2k+2}.
```

If $V_{2k+1}=\alpha_{2k+1}$, then $V_{2k+3}=\frac{2\pi}{2k+2}\cdot\frac{2\pi^{k+1}}{k!}=\frac{2\pi^{k+2}}{(k+1)!}=\alpha_{2k+3}$. $\blacksquare$
