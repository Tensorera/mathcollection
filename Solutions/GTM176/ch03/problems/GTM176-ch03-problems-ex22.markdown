# GTM176 · Problem 3-22

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

**Pseudospheres.** On $\mathbb R^{r+1,s}$ let $f(\xi,\tau)=\sum(\xi^i)^2-\sum(\tau^j)^2$, so $\mathbb S^{r,s}(R)=f^{-1}(R^2)$. $df=2\sum\xi^id\xi^i-2\sum\tau^jd\tau^j$, and the gradient with respect to $\overline q=\overline q^{(r+1,s)}$ is

```math
\mathop{\mathrm{grad}}f=2\sum\xi^i\frac{\partial}{\partial\xi^i}+2\sum\tau^j\frac{\partial}{\partial\tau^j},
```

since $\overline q(\mathop{\mathrm{grad}}f,\partial_{\tau^j})=-2\tau^j$. So $\overline q(\mathop{\mathrm{grad}}f,\mathop{\mathrm{grad}}f)=4f=4R^2\gt 0$ on $\mathbb S^{r,s}(R)$. By Corollary 2.71, $\mathbb S^{r,s}(R)$ is an embedded pseudo-Riemannian submanifold of signature $((r+1)-1,s)=(r,s)$.

**Pseudohyperbolic spaces.** On $\mathbb R^{r,s+1}$ with the analogous $f$, $\mathbb H^{r,s}(R)=f^{-1}(-R^2)$ and $\overline q(\mathop{\mathrm{grad}}f,\mathop{\mathrm{grad}}f)=4f=-4R^2\lt 0$. By Corollary 2.71 the signature is $(r,(s+1)-1)=(r,s)$. $\blacksquare$
