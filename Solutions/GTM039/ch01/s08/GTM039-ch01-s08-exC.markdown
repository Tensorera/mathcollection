# GTM039 · 1.8.C

- **Statement:** [ch01-s08-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s08-ex01-exercises.tex)
- **Status:** Solved

We have $0\le e_\lambda$, $\Vert e_\lambda\Vert \le1$, $e_\lambda\in J$ and $\Vert k-ke_\lambda\Vert \to0$ for $k\in J$. Let $e$ be the unit of $A$, or an adjoined one. As $\mathop{\mathrm{sp}}(e_\lambda)\subseteq[0,1]$, $\Vert e-e_\lambda\Vert \le1$.

Since $xe_\lambda\in J$, $\Vert x-xe_\lambda\Vert \ge\inf_{\ell\in J}\Vert x+\ell\Vert =\Vert \dot x\Vert$ for every $\lambda$. On the other hand let $\varepsilon\gt 0$ and choose $k\in J$ with $\Vert x+k\Vert \le\Vert \dot x\Vert +\varepsilon$. Then

```math
\|x-xe_\lambda\|=\|(x+k)(e-e_\lambda)-(k-ke_\lambda)\|\le\|x+k\|+\|k-ke_\lambda\|\le\|\dot x\|+\varepsilon+\|k-ke_\lambda\|,
```

so $\limsup_\lambda\Vert x-xe_\lambda\Vert \le\Vert \dot x\Vert +\varepsilon$. As $\varepsilon$ is arbitrary, the limit exists and is $\Vert \dot x\Vert$. $\blacksquare$
