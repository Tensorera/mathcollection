# GTM176 · Problem 5-7

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** Take coordinates $(x^i)$ on $M_1$, $(y^a)$ on $M_2$. The metric $g_{ij}(x)dx^idx^j+h_{ab}(y)dy^ady^b$ is block diagonal, each block depending on its own variables. By (5.10) the Christoffel symbols are those of $g_1$ for $x$-indices, those of $g_2$ for $y$-indices, and zero for mixed indices. So the geodesic equations for $(\gamma_1,\gamma_2)$ are the geodesic equations for $\gamma_1$ and for $\gamma_2$.

**(b)** Now the metric is $g_{ij}(x)dx^idx^j+f(x)^2h_{ab}(y)dy^ady^b$. For the curve $\gamma=(\gamma_1,q_0)$, $\dot\gamma^a=0$, so the geodesic equations are

```math
\ddot\gamma^k+\Gamma^k_{ij}\dot\gamma^i\dot\gamma^j=0,\qquad\Gamma^a_{ij}\dot\gamma^i\dot\gamma^j=0 .
```

Here $\Gamma^k_{ij}=\frac12g^{kl}(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij})$ are the Christoffel symbols of $g_1$ (the inverse metric is block diagonal), and $\Gamma^a_{ij}=\frac1{2f^2}h^{ab}(\partial_i0+\partial_j0-\partial_bg_{ij})=0$. So $\gamma$ is a geodesic if and only if $\gamma_1$ is a geodesic of $g_1$. $\blacksquare$
