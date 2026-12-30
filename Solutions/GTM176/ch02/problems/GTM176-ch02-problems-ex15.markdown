# GTM176 · Problem 2-15

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

$M_1\times M_2$ has the product orientation: if $(E_1,\dots,E_{k_1})$ and $(F_1,\dots,F_{k_2})$ are oriented bases of $T_{p_1}M_1$, $T_{p_2}M_2$, then $(E_1,\dots,E_{k_1},F_1,\dots,F_{k_2})$ is oriented.

Let $(\varepsilon^i)$, $(\varphi^j)$ be oriented orthonormal coframes for $g_1$, $g_2$. Then (omitting pullbacks)

```math
g=g_1\oplus f^2g_2=\sum_i(\varepsilon^i)^2+\sum_j(f\varphi^j)^2 ,
```

so $(\varepsilon^1,\dots,\varepsilon^{k_1},f\varphi^1,\dots,f\varphi^{k_2})$ is an oriented orthonormal coframe for $g$ ($f\gt 0$). By Proposition 2.41(a)

```math
dV_g=\varepsilon^1\wedge\dots\wedge\varepsilon^{k_1}\wedge f\varphi^1\wedge\dots\wedge f\varphi^{k_2}=f^{k_2}\,dV_{g_1}\wedge dV_{g_2}.\qquad\blacksquare
```
