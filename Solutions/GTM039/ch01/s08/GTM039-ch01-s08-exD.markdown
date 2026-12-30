# GTM039 · 1.8.D

- **Statement:** [ch01-s08-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s08-ex01-exercises.tex)
- **Status:** Solved

For a vector of the form $\eta=\sum_{i=1}^n\pi(x_i)\xi_i$ we have

```math
\|\pi(e_\lambda)\eta-\eta\|\le\sum_i\|\pi(e_\lambda x_i-x_i)\|\|\xi_i\|\le\sum_i\|e_\lambda x_i-x_i\|\|\xi_i\|\to0,
```

where $\Vert e_\lambda x-x\Vert =\Vert x^\ast e_\lambda-x^\ast \Vert \to0$. As $\pi$ is nondegenerate, these vectors are dense in $\mathcal H$. The operators $\pi(e_\lambda)$ are bounded by $\Vert \pi(e_\lambda)\Vert \le\Vert e_\lambda\Vert \le1$. For arbitrary $\zeta\in\mathcal H$ and $\varepsilon\gt 0$ take such an $\eta$ with $\Vert \zeta-\eta\Vert \lt \varepsilon$. Then

```math
\|\pi(e_\lambda)\zeta-\zeta\|\le\|\pi(e_\lambda)(\zeta-\eta)\|+\|\pi(e_\lambda)\eta-\eta\|+\|\eta-\zeta\|\le2\varepsilon+\|\pi(e_\lambda)\eta-\eta\|.
```

So $\pi(e_\lambda)\zeta\to\zeta$. $\blacksquare$
