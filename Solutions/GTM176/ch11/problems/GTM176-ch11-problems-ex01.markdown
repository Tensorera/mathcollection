# GTM176 · Problem 11-1

- **Statement:** [ch11-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch11-s03-ex01-problems.tex)
- **Status:** Solved

By Corollary 6.42 the metric in polar normal coordinates is $g=dr^2+g_{\alpha\beta}(\theta,r)d\theta^\alpha d\theta^\beta$. The components of the covariant Hessian of the function $r$ are $r_{;ij}=\partial_i\partial_jr-\Gamma_{ij}^k\partial_kr=-\Gamma_{ij}^r$. As $g^{rr}=1$, $g^{r\alpha}=0$:

```math
\Gamma^r_{ij}=\tfrac12(\partial_ig_{jr}+\partial_jg_{ir}-\partial_rg_{ij}),
```

so $\Gamma^r_{rr}=0$, $\Gamma^r_{r\alpha}=\frac12\partial_\alpha g_{rr}=0$, $\Gamma^r_{\alpha\beta}=-\frac12\partial_rg_{\alpha\beta}$. So $\nabla^2r=\frac12\sum(\partial_rg_{\alpha\beta})d\theta^\alpha d\theta^\beta$. $\blacksquare$
