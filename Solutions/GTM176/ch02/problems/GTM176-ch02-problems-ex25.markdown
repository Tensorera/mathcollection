# GTM176 · Problem 2-25

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $-\Delta u=\lambda u$, $u\not\equiv0$. In both cases $\int_{\partial M}u\thinspace Nu\thinspace dV_{\widehat g}=0$, so by Green's first identity

```math
\lambda\int_Mu^2dV_g=\int_M|\mathop{\mathrm{grad}}u|^2dV_g .
```

So $\lambda\ge0$, and $\lambda=0$ implies $\mathop{\mathrm{grad}}u\equiv0$, i.e. $u$ is constant ($M$ is connected).

**(a)** In the Dirichlet case a constant $u$ with $u|_ {\partial M}=0$, $\partial M\neq\varnothing$, is zero, which is excluded. So $\lambda\gt 0$.

**(b)** In the Neumann case $u\equiv1$ is an eigenfunction with $\lambda=0$ and $N u=0$. All other eigenvalues are nonzero and $\ge0$, so positive. $\blacksquare$
